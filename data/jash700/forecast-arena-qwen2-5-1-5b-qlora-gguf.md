# Jash700/forecast-arena-qwen2.5-1.5b-qlora-gguf

## Resumen

`Jash700/forecast-arena-qwen2.5-1.5b-qlora-gguf` es una cuantización Q4_K_M en formato GGUF de un modelo Qwen2.5-1.5B ajustado con QLoRA para una tarea muy concreta: emitir pronósticos probabilísticos binarios sobre precios mayoristas de electricidad del mercado diario alemán. Lo publica el usuario Jash700 como parte de un proyecto de investigación denominado Forecast Arena, en el que los pronósticos se publican antes de conocer la respuesta y no se editan a posteriori.

El modelo no es un asistente generalista, sino un componente experimental de un pipeline de evaluación: se ejecuta en CPU dentro de un trabajo diario como el pronosticador `llm_local_ft`, etiquetado como experimental y fuera del marcador principal del proyecto. Su salida se convierte en probabilidad mediante una función logística calibrada específicamente sobre los márgenes de esta propia versión cuantizada.

Su relevancia es metodológica más que de rendimiento: documenta de forma transparente el efecto de la cuantización sobre la calibración probabilística y compara el resultado frente a líneas base estadísticas y a un modelo de machine learning. En los datos publicados, el GGUF Q4_K_M obtiene un Brier de 0,2474 en el conjunto de test completo (276 preguntas), peor que la tasa base (0,2182) y que el modelo `ml` (0,1663).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-1.5B) ajustado con QLoRA y cuantizado a GGUF Q4_K_M |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base es Qwen2.5-1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen2.5-1.5b-qlora-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B y se ajusta mediante QLoRA, un esquema de adaptacion de bajo rango sobre un modelo base cuantizado a 4 bits. El adaptador resultante (`Jash700/forecast-arena-qwen2.5-1.5b-qlora`) se fusiona con el modelo base y despues se cuantiza a Q4_K_M con llama.cpp (commit `cbb1c1c50bba81929387dea473873d1df87a6212`). El dataset de ajuste es `Jash700/forecast-arena-sft`, orientado a preguntas binarias de pronostico sobre precios de electricidad.

Un detalle tecnico relevante es que la fusion y la cuantizacion alteran los margenes de salida del modelo, por lo que la funcion de calibracion del adaptador de 4 bits no es aplicable a este GGUF. El autor ajusta un mapa de Platt propio sobre los margenes de validacion de esta misma version cuantizada (552 filas, ejecucion en CPU con 4 shards): `sigmoid(0.5902640387475047 * margin + 0.17304395312180548)`, recortado al intervalo [0,01, 0,99], donde `margin = logit(YES) - logit(NO)`. No se documentan detalles sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a responder preguntas binarias de pronostico (SI/NO) sobre precios de electricidad.
- Emision de una puntuacion interna (margen entre logits YES y NO) convertible en probabilidad calibrada mediante el mapa de Platt documentado.
- Ejecucion en CPU mediante llama.cpp, con un coste medido de 33,0 segundos por pregunta.
- Compatible con endpoints (`endpoints_compatible`) y con el pipeline `text-generation` de Hugging Face.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Pronostico probabilístico de eventos binarios sobre el mercado diario de electricidad aleman: el modelo responde preguntas del estilo "¿subira el precio medio diario por encima de X?" y su margen se transforma en probabilidad mediante la calibracion publicada.
- Linea base experimental en un sistema de evaluacion de pronosticadores: sirve como brazo `llm_local_ft` frente a modelos estadisticos (`base_rate`) y de machine learning (`ml`), permitiendo comparar Brier y log score sobre el mismo conjunto de preguntas.
- Investigacion sobre calibracion tras cuantizacion: el proyecto publica el efecto medido de pasar de un adaptador de 4 bits a Q4_K_M (diferencia de Brier de 0,0096 en el test completo, con intervalo del 95 % [0,0048, 0,0142]), lo que lo convierte en un caso de estudio reproducible.
- Ejecucion en entornos sin GPU: al ser un GGUF Q4_K_M de un modelo de 1.5B, puede correr en CPU dentro de un trabajo programado diario, como hace el propio proyecto.
- Integracion en pipelines de evaluacion reproducibles: el repositorio incluye ficheros de resultados, registro de linaje y un hash de pre-registro, lo que facilita auditorias de metodologia.
- Prototipado de clasificadores binarios calibrados de bajo coste en dominios tabulares o de series temporales, siempre que se disponga de un conjunto de validacion para ajustar el mapa de Platt.

## Benchmarks y rendimiento

Resultados publicados en `evals/results/lab-qlora-r1.json` (Brier y log score; menor es mejor):

| Brazo | Split | Preguntas | Brier | Log score | ECE |
|---|---|---|---|---|---|
| `gguf_q4` | test_oct | 186 | 0,2474 | 0,6879 | 0,0787 |
| `qlora_1_5b` | test_oct | 186 | 0,2400 | 0,6729 | 0,0902 |
| `base_rate` | test_oct | 186 | 0,2255 | 0,6406 | 0,0851 |
| `ml` | test_oct | 186 | 0,1814 | 0,5219 | 0,1177 |
| `gguf_q4` | test_nov | 90 | 0,2473 | 0,6877 | 0,0214 |
| `qlora_1_5b` | test_nov | 90 | 0,2330 | 0,6586 | 0,1175 |
| `base_rate` | test_nov | 90 | 0,2030 | 0,5880 | 0,0564 |
| `ml` | test_nov | 90 | 0,1352 | 0,4376 | 0,1741 |
| `gguf_q4` | test_all | 276 | 0,2474 | 0,6879 | 0,0568 |
| `qlora_1_5b` | test_all | 276 | 0,2378 | 0,6683 | 0,0687 |
| `base_rate` | test_all | 276 | 0,2182 | 0,6235 | 0,0591 |
| `ml` | test_all | 276 | 0,1663 | 0,4944 | 0,0673 |

Comparaciones con intervalos bootstrap por bloques de dia (test_all, 276 preguntas, 46 dias):

| Comparacion | Diferencia de Brier | Intervalo 95 % | Lectura |
|---|---|---|---|
| `gguf_q4` menos `qlora_1_5b` | 0,0096 | [0,0048, 0,0142] | Soportado: peor |
| `gguf_q4` menos `base_1_5b` | -0,0013 | [-0,0039, 0,0015] | Sin diferencia soportada |
| `gguf_q4` menos `base_rate` | 0,0292 | [0,0160, 0,0427] | Soportado: peor |
| `gguf_q4` menos `ml` | 0,0810 | [0,0435, 0,1163] | Soportado: peor |

Paridad GGUF frente a la ejecucion en Colab sobre 276 filas de test: diferencia media absoluta de margen de 0,1423, Brier de 0,2454 (GGUF) frente a 0,2378 (Colab), perdida de +0,0076 y 33,0 segundos por pregunta en CPU.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El autor no publica cifras de VRAM; el archivo GGUF Q4_K_M de un modelo de 1.5B es pequeno (el repositorio completo ocupa 1,0 GB).
- GPU recomendadas: no disponibles. El proyecto ejecuta esta version en CPU, no en GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del archivo GGUF y el modelo base de 1.5B, aunque no se documenta una medicion concreta.
- Opciones de despliegue: llama.cpp (herramienta con la que se genero y evaluo el archivo); compatible con endpoints de Hugging Face segun las etiquetas.
- Latencia y throughput: 33,0 segundos por pregunta en CPU, medido por el autor. No se publica throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `forecast-arena-qwen2.5-1.5b-qlora-gguf` (Q4_K_M) | Base Qwen2.5-1.5B | No disponible | Brier 0,2474 (test_all) | Apache 2.0 | GGUF en Hugging Face |
| `forecast-arena-qwen2.5-1.5b-qlora` (adaptador 4 bits) | Base Qwen2.5-1.5B | No disponible | Brier 0,2378 (test_all) | Apache 2.0 | Hugging Face |
| `base_rate` (linea base estadistica del proyecto) | No aplica | No aplica | Brier 0,2182 (test_all) | No disponible | Interno del proyecto |
| `ml` (campeon de machine learning del proyecto) | No aplica | No aplica | Brier 0,1663 (test_all) | No disponible | Interno del proyecto |

No se dispone de comparativas frente a otros modelos de lenguaje de proposito general en esta tarea.

## Limitaciones y advertencias

- Dominio muy restringido: solo electricidad (precios day-ahead alemanes), con 276 preguntas de test procedentes de unos 45 dias; los intervalos son amplios.
- El GGUF Q4_K_M rinde peor que el adaptador sin cuantizar y que las lineas base `base_rate` y `ml` en Brier y log score; la diferencia frente a `qlora_1_5b` esta soportada estadisticamente.
- Una sola ejecucion de entrenamiento y una sola semilla: otra semilla podria cambiar el orden entre los dos modelos ajustados.
- La calibracion depende de un mapa de Platt ajustado sobre los margenes de validacion de esta version concreta; no es transferible a otras cuantizaciones ni a otros datos.
- Los brazos sin ajuste tambien usan su propio mapa de Platt, por lo que no son probabilidades crudas del modelo.
- El proyecto se declara investigacion, no asesoramiento de ningun tipo; no debe usarse para decisiones financieras o de trading.
- Entrenado y evaluado sobre datos de Bundesnetzagentur | SMARD.de (CC BY 4.0); el uso comercial de las predicciones derivadas debe considerar las condiciones de esa fuente.
- Idioma limitado al ingles.
- La evaluacion en Colab uso transformers 4.57.6, no la version fijada por el proyecto.
- El codigo del proyecto fue escrito por agentes de IA bajo revision del propietario, segun la propia declaracion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jash700/forecast-arena-qwen2.5-1.5b-qlora-gguf
- Adaptador QLoRA base: https://huggingface.co/Jash700/forecast-arena-qwen2.5-1.5b-qlora
- Dataset de ajuste: https://huggingface.co/datasets/Jash700/forecast-arena-sft
- Repositorio del proyecto: https://github.com/JASHD12/forecast-arena
- Lab card: https://github.com/JASHD12/forecast-arena/blob/main/docs/lab/qlora-r1.md
- Fichero de resultados: https://github.com/JASHD12/forecast-arena/blob/main/evals/results/lab-qlora-r1.json
- Registro de linaje: https://github.com/JASHD12/forecast-arena/blob/main/docs/lab/runs/qlora-r1.json
- Fuente de datos: Bundesnetzagentur | SMARD.de (CC BY 4.0)
