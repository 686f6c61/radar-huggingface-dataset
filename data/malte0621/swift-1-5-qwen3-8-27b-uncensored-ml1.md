# Malte0621/Swift-1.5-Qwen3.8-27B-Uncensored-ML1

## Resumen

Swift-1.5-Qwen3.8-27B-Uncensored-ML1 es una distribucion de pesos cuantizados del modelo Swift-1.5-Qwen3.8-27B-Uncensored-MTP, un modelo de lenguaje de aproximadamente 27.000 millones de parametros derivado de la familia Qwen y ajustado para eliminar restricciones de contenido (uncensored). Lo publica el usuario Malte0621 en Hugging Face, partiendo del trabajo previo de ajgazin, y su interes principal no reside en el modelo base sino en el formato de cuantizacion propietario ML1 (MultiLLama V1) que emplea.

La publicacion incluye cuatro variantes cuantizadas generadas con el tool mllama, que combina poda inteligente (smart pruning) con metodos experimentales de cuantizacion denominados NQ (NanoQuant) y TQ (TernaryQuant). El modelo original se poda en unos 600 millones de parametros (de 27.320.697.856 a 26.720.060.416) y posteriormente se cuantiza a distintos regimenes de bits por peso (bpw), ofreciendo desde una variante de 19,3 GB con fidelidad casi identica al original hasta una de 6,4 GB para GPUs de 8 GB.

Es relevante ahora porque propone un pipeline de compresion agresiva (poda + cuantizacion de muy bajo bit) con perdidas de calidad medidas en KLD y perplejidad, y porque el tool que lo genera, MLLama, aun no es open source pero su autor declara que esta considerando liberarlo. La informacion disponible es escasa: no hay model card detallada de capacidades, no hay benchmarks estandar y el modelo base tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen, segun tags qwen/qwen3.8); detalles no disponibles |
| Parametros totales | 27.320.697.856 (~27B) en el modelo base; 26.720.060.416 (~26,7B) tras poda |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ (TernaryQuant) / NQ (NanoQuant) en formato ML1; variantes a ~5,77 bpw, ~3,85 bpw, ~1,9 bpw y una pendiente de determinar |
| Idiomas soportados | en (ingles) |
| Licencia | other (licencia no estandar; condiciones no detalladas) |
| Formato de pesos | .ml1 (formato propietario del tool MLLama); no safetensors ni GGUF |
| Tamano del repo | 38,6 GB |
| Modelo base | ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de los tags, que apuntan a una arquitectura transformer de la familia Qwen (tags qwen y qwen3.8) con 27.320.697.856 parametros. No se especifica numero de capas, dimension oculta, atencion (MHA/GQA/MLA) ni mecanismo de atencion lineal o hibrido. Tampoco se detalla el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF, DPO o ajuste por preferencias. El calificativo "Uncensored" sugiere un ajuste deliberado para reducir rechazos y filtros de contenido, pero no se documenta el procedimiento.

La innovacion tecnica documentada esta en la capa de compresion. El tool mllama aplica primero una poda "inteligente" que, segun el autor, tambien fusiona pesos y ajusta el modelo para minimizar la perdida de calidad, eliminando unos 600 millones de parametros. Despues cuantiza con metodos TQ/NQ a distintos bpw. La calibracion se realiza con un fichero wiki.txt de 10,9 MB y la conversion completa tarda unas 6 horas en un servidor cloud con una RTX 6000 PRO. El autor reporta que las conversiones iniciales alcanzaron KLD de ~0,002 en el rango de 3 bits y ~0,1 en el rango de 1 bit, mejorados en actualizaciones posteriores. La perplejidad del modelo sin cuantizar es 9,181313, frente a 9,189170 en la variante de 5,77 bpw, 9,249585 en la de 3,85 bpw y 10,014459 en la de 1,9 bpw.

## Capacidades

- Generacion de texto en ingles; es la unica capacidad explicitamente declarada (pipeline text-generation).
- Razonamiento y codigo agentico: la model card menciona que la variante de 1,9 bpw es "notablemente peor en codificacion agentica", lo que implica que las variantes de mayor bit estan orientadas a ese uso.
- Conversacion multi-turno: la variante de menor bit se describe como "capaz de chatear", lo que confirma soporte de chat basico.
- Ajuste uncensored: el modelo base esta disenado para reducir rechazos, aunque el alcance exacto no se documenta.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles. Los tags mllama/multillama se refieren al tool de cuantizacion, no a capacidades multimodales del modelo.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Experimentacion con cuantizacion extrema: el caso mas claro es evaluar como degrada la calidad un modelo de 27B al comprimirlo a 1,9 bpw o menos, usando las metricas KLD y PPL ya publicadas como referencia y comparandolas con las propias.
- Despliegue en GPU de consumo de 24 GB: la variante de 5,77 bpw (19,3 GB) es la opcion de mayor fidelidad que cabe en tarjetas como la RTX 4090, adecuada para prototipos de generacion de texto en local.
- Prototipado en equipos con 16 GB de VRAM: la variante de 3,85 bpw (12,9 GB) permite ejecutar un modelo de 27B en GPUs de gama media-alta, util para pruebas de concepto sin infraestructura cloud.
- Pruebas en portatiles con 8 GB: la variante de 1,9 bpw (6,4 GB) sirve para validar flujos de chat basico en hardware limitado, asumiendo menor calidad en tareas de codigo.
- Investigacion sobre poda y fusion de pesos: el pipeline descrito (poda de ~600M de parametros con ajuste posterior) es un caso de estudio para quienes investigan compresion de modelos y quieren reproducir o comparar metodos.
- Generacion de texto creativo sin filtros: el caracter uncensored del modelo base lo hace adecuado para entornos controlados donde se necesita texto sin rechazos, como escritura de ficcion o generacion de datos sinteticos, siempre con revision humana.
- Evaluacion de formatos propietarios: util para analizar las ventajas y riesgos de formatos de pesos cerrados (.ml1) frente a estandares abiertos como GGUF o safetensors en pipelines de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas son de fidelidad de cuantizacion:

| Variante | bpw | Tamano | KLD | PPL | VRAM minima indicada |
|---|---|---|---|---|---|
| Sin cuantizar | - | - | - | 9,181313 | no disponible |
| Q5.77 | ~5,77 | 19,3 GB | ~0,005 | 9,189170 | 24 GB+ |
| Q3.85 | ~3,85 | 12,9 GB | ~0,01 | 9,249585 | 16 GB+ |
| Q1.9 | ~1,9 | 6,4 GB | ~0,1 | 10,014459 | 8 GB+ |
| Q? | por determinar | por determinar | no disponible | no disponible | 4 GB+ |

## Requisitos de hardware

- VRAM estimada: 24 GB+ para la variante de 5,77 bpw (19,3 GB de pesos), 16 GB+ para la de 3,85 bpw (12,9 GB), 8 GB+ para la de 1,9 bpw (6,4 GB) y 4 GB+ para la variante pendiente de conversion.
- GPU recomendadas: RTX 6000 PRO (usada por el autor para la conversion), A100 y H100 para las variantes de mayor bit con margen de contexto; RTX 4090 para la de 5,77 bpw.
- GPU de consumo: si, cabe en RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB) con la variante de 3,85 bpw y GPUs de 8 GB con la de 1,9 bpw.
- Opciones de despliegue: el formato .ml1 es propietario del tool MLLama, por lo que no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI salvo que exista una herramienta de conversion no documentada. El autor indica que las descargas del tool MLLama estan "coming soon".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento que permitan una comparacion rigurosa con alternativas de tamano similar, y el formato propietario .ml1 limita la comparacion directa con modelos cuantizados en GGUF o AWQ.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-Uncensored-ML1 | ~26,7B (podado) | no disponible | other | .ml1 | Hugging Face, 0 descargas |
| Modelo base (ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP) | ~27,3B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo uncensored, es probable que reproduzca sesgos y contenido sensible sin filtros, lo que exige moderacion externa en produccion.
- Riesgo de alucinacion: no evaluado; no hay benchmarks que cuantifiquen la fiabilidad factual.
- Limitaciones de contexto e idioma: solo se declara ingles y no se especifica la ventana de contexto, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: la licencia es "other" y no se detallan condiciones de uso comercial; hay que contactar con el autor o revisar el modelo base antes de cualquier despliegue comercial.
- Formato propietario: los pesos .ml1 requieren el tool MLLama, que no es open source y cuyas descargas aun no estan disponibles, lo que bloquea la reproducibilidad y la integracion con el ecosistema estandar.
- Calidad degradada en bits bajos: la variante de 1,9 bpw presenta PPL de 10,01 frente a 9,18 del original y el autor reconoce peor rendimiento en codificacion agentica.
- Madurez: el repositorio tiene cero descargas y cero likes, se creo en noviembre de 2026 y una de las variantes esta sin convertir, lo que indica un proyecto en fase temprana y sin validacion de la comunidad.
- Procedencia del modelo base: no se documenta el entrenamiento, los datos ni los ajustes del modelo original, lo que dificulta auditar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Malte0621/Swift-1.5-Qwen3.8-27B-Uncensored-ML1
- Modelo base: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP
- Tool MLLama: descargas "coming soon", sin repositorio publico disponible en la informacion proporcionada.
