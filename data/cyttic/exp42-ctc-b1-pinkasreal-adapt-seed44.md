# cyttic/exp42-ctc-b1-pinkasreal-adapt-seed44

## Resumen

`cyttic/exp42-ctc-b1-pinkasreal-adapt-seed44` es un modelo de reconocimiento de texto manuscrito historico (HTR, *Handwritten Text Recognition*) basado en un codificador Vision Transformer (ViT) con cabecera CTC, especializado en el corpus **Pinkas** (registros comunitarios manuscritos judios). Lo publica el usuario `cyttic` como parte de una serie de experimentos (`exp42`, run `b1_k18_s44`) orientada a medir la adaptacion a datos reales del corpus frente a variantes sinteticas o de preentrenamiento generico.

El modelo se ha entrenado *from scratch* (sin pesos preentrenados de partida, segun la model card) sobre 564 lineas reales de 18 paginas del corpus Pinkas, con semilla 44. Es un modelo pequeno: 87.279.756 parametros en `safetensors`, con un repositorio de apenas 0,3 GB, lo que lo hace desplegable en GPU de consumo para tareas de transcripcion de documentos historicos.

Su relevancia es metodologica mas que de producto: fija una linea base reproducible (seed 44) con metricas de desarrollo explicitas (CER 0,3699 y WER 0,8725 sobre 3 paginas y 108 lineas) para comparar estrategias de adaptacion en HTR de documentos historicos. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera de decodificacion CTC |
| Parametros totales | 87.279.756 (según metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia; la longitud depende de la resolucion de la pagina y del numero de tokens de salida) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en `safetensors`) |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito historico en hebreo; la model card no declara idiomas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (mas `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

Arquitectura de tipo ViT + CTC: el modelo procesa la imagen de la pagina manuscrita, la divide en parches y emite una secuencia de caracteres mediante *Connectionist Temporal Classification*, sin necesidad de alineamientos a nivel de caracter durante el entrenamiento. Se entrena **desde cero** (*finetune from scratch* en la nomenclatura del autor), con la semilla 44, sobre 564 lineas reales procedentes de 18 paginas del corpus Pinkas.

El conjunto de validacion consta de 3 paginas y 108 lineas, preprocesadas con *contrast stretch* y decodificadas en modo *greedy*. Los resultados reportados por el autor son **CER 0,3699** y **WER 0,8725**, lo que indica un rendimiento modesto pero coherente con un modelo entrenado desde cero y con muy pocos datos reales. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en HTR). Tampoco se documenta ninguna innovacion especifica como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) linea a linea sobre imagenes de documentos historicos.
- Transcripcion de registros manuscritos del corpus Pinkas (paginas de registros comunitarios).
- Decodificacion CTC codiciosa (*greedy*) sobre secuencias de caracteres.
- Preprocesado especifico: el pipeline de evaluacion del autor aplica *contrast stretch* a las imagenes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el corpus de entrenamiento es en hebreo historico, pero el autor no declara idiomas).
- Otras capacidades (vision general, audio, modo *thinking*): no disponibles.

## Casos de uso

- **Transcripcion de archivos comunitarios historicos**: el modelo convierte imagenes de paginas de *pinkasim* en texto plano, util para digitalizar registros de comunidades judias europeas y facilitar su consulta.
- **Linea base reproducible para experimentos de HTR**: al publicarse con semilla fija (44), resultados en `results.json` y predicciones en `dev_predictions.tsv`, sirve para comparar tecnicas de adaptacion (sintetico vs. real, aumento de datos, preentrenamiento) en igualdad de condiciones.
- **Etiquetado asistido de corpus manuscritos**: las salidas del modelo pueden servir como preanotaciones que un paleografo revisa y corrige, reduciendo el coste de crear nuevos conjuntos de datos.
- **Investigacion en adaptacion de dominio con pocos datos**: el escenario de 564 lineas reales de 18 paginas es un caso de estudio realista de *few-shot adaptation* en vision para documentos.
- **Prototipado de pipelines de digitalizacion**: al tener solo 87 M de parametros y 0,3 GB de pesos, puede desplegarse en entornos de investigacion con recursos limitados para probar el flujo completo (preprocesado, inferencia, postprocesado, metricas CER/WER).
- **Evaluacion de robustez a preprocesado**: el uso de *contrast stretch* en la validacion permite estudiar como afecta el realce de contraste a la tasa de error de caracter, un parametro critico en digitalizacion de documentos degradados.

## Benchmarks y rendimiento

Unicos resultados publicados en la model card (conjunto de desarrollo: 3 paginas, 108 lineas, *contrast stretch*, decodificacion *greedy*):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3699 |
| WER (Word Error Rate) | 0,8725 |
| Conjunto de evaluacion | 3 paginas de desarrollo, 108 lineas |
| Decodificacion | Greedy |
| Preprocesado | Contrast stretch |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares del mismo autor o de terceros.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la documentacion; con 87,3 M de parametros en `safetensors` (aproximadamente 0,35 GB en FP32), la huella de memoria es pequena y cabe holgadamente en GPU de consumo. La memoria real dependera del tamano de las imagenes y del batch.
- **GPU recomendadas**: cualquier GPU moderna con al menos 4-8 GB de VRAM es suficiente en la practica; no hay recomendaciones oficiales del autor.
- **GPU de consumo**: si, cabe en RTX 3060, RTX 4070, RTX 4090 y similares, e incluso en GPUs integradas o CPU para inferencia por lotes pequenos.
- **Opciones de despliegue**: no disponible oficialmente; al publicarse en `safetensors`, puede cargarse con `transformers` o `safetensors` en Python y exportarse a ONNX para produccion. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM de texto, no a HTR).
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia de categoria, el modelo pertenece a la familia de modelos ViT+CTC para HTR de documentos historicos, pero no se dispone de datos verificables de otros modelos comparables (parametros, contexto, CER/WER, licencia) en la informacion proporcionada.

| Modelo | Parametros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-adapt-seed44 | 87,3 M | no disponible | 0,3699 / 0,8725 (dev, 108 lineas) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Rendimiento limitado**: CER 0,3699 y WER 0,8725 sobre desarrollo indican que la transcripcion requiere revision humana; no es apta para produccion sin postprocesado o correccion.
- **Entrenamiento desde cero con datos escasos**: 564 lineas reales de 18 paginas es un volumen muy reducido; el modelo probablemente no generaliza bien a otras manos, epocas o layouts.
- **Dependencia del preprocesado**: las metricas se obtuvieron con *contrast stretch*; sin ese paso, el rendimiento puede degradarse y no esta cuantificado.
- **Decodificacion greedy**: no se documenta el efecto de decodificacion con modelo de lenguaje o *beam search*, que podria mejorar el WER.
- **Idioma y dominio**: el corpus Pinkas es manuscrito historico en hebreo; no hay informacion sobre soporte de otros idiomas o de texto impreso.
- **Sesgos**: no disponibles; no se documenta analisis de sesgos.
- **Riesgo de alucinacion**: en HTR el riesgo se manifiesta como sustituciones, omisiones e inserciones de caracteres, no como alucinacion generativa; el CER de 0,37 es una medida directa de ese error.
- **Licencia**: CC-BY-NC-SA-4.0 prohibe el uso comercial y exige atribucion y compartir igual; los datos fuente (Pinkas, Zenodo 2019) son CC-BY-4.0, por lo que hay que respetar ambas.
- **Trazabilidad**: el repositorio se publica con `results.json`, `dev_predictions.tsv` y log de entrenamiento, pero no se documentan hiperparametros completos ni arquitectura exacta en la model card.
- **Caveat de produccion**: el pipeline del Hub no esta declarado (`pipeline: no disponible`), por lo que el consumo requiere cargar pesos manualmente y construir el preprocesado de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-adapt-seed44
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.
- Repositorio del proyecto `cyttic`: no disponible.
- Paper o blog asociado: no disponible.
- Demo: no disponible.
