# Harsha001/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX es una distribucion en formato GGUF cuantizado de un modelo vision-lenguaje de 9B parametros, derivado a su vez de un fine-tune de Qwen3.5-9B destilado a partir de respuestas de DeepSeek-V4-Pro y orientado a matematicas y disciplinas STEM. La cadena de autoría es triple: el modelo original lo publica Jackrong, la version "decensored" (sin entrenamiento de seguridad) la produce xtools-at mediante el proceso Heretic, y esta variante cuantizada la sube el usuario Harsha001.

El interes tecnico de esta ficha no esta en el modelo base sino en el formato de cuantizacion: los ficheros ROCmFPX estan pensados para hardware AMD, en concreto para APUs Strix Halo, y requieren un fork especifico de llama.cpp (HarshaVardhan3002/ROCmFPX) compilado a partir del 7 de noviembre de 2026. No cargan en llama.cpp estandar, LM Studio, Ollama ni versiones antiguas del fork. El autor advierte explicitamente de que los ficheros no se han probado aun en hardware AMD real.

El modelo conserva la torre de vision (fichero mmproj separado en F16) y una cabeza de prediccion multi-token (MTP) de una capa. La licencia es Apache-2.0. La relevancia actual es doble: por un lado, explora cuantizacion de bajo bit para aceleradores AMD integrados; por otro, distribuye un modelo sin capa de rechazo, lo que exige controles de moderacion externos en cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Qwen3.5-9B) con torre de vision y cabeza MTP de una capa; el detalle exacto de la arquitectura no esta disponible en la informacion proporcionada |
| Parametros totales | 9.197.094.144 (9,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (ROCmFPX, 8 bits), Q6_K/ROCmFPX (6 bits), ROCmFP4-FAST Strix (4 bits con atencion y salida en 8 bits); encoder de vision en F16 |
| Idiomas soportados | Ingles, chino, coreano, japones, espanol, ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (variantes ROCmFPX y mmproj F16) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.5-9B destilado a partir de respuestas de DeepSeek-V4-Pro, con enfasis declarado en matematicas y STEM. Sobre esa base, xtools-at aplico el proceso Heretic, que elimina el comportamiento de rechazo (abliteracion/decensoring). No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion destacable de esta publicacion es el pipeline de cuantizacion ROCmFPX: kernels especificos para AMD que producen ficheros de 8, 6 y 4 bits. El autor reporta que su Q8_0 ROCmFPX alcanza una divergencia KL de 0,00018 respecto a BF16 con un 99,3% de coincidencia en el token superior, mejor que un Q8_0 estandar (0,00026 y 99,2%) y con menor tamano (9,6 GB frente a 9,9 GB). En 6 bits, el resultado es practicamente identico al Q6_K estandar (0,0020 frente a 0,0019). Las mediciones se hicieron con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de wikitext-2, en una GPU NVIDIA GB10, tras expandir cada fichero a F16. Los ficheros incluyen la cabeza MTP, que no fue probada.

## Capacidades

- Generacion de texto conversacional multi-turno con bloque de razonamiento (thinking) previo a la respuesta.
- Razonamiento matematico y STEM, herencia del destilado de DeepSeek-V4-Pro.
- Vision-lenguaje: pipeline `image-text-to-text`, con encoder en fichero mmproj separado; descripcion de imagenes verificada en las pruebas del autor.
- Capacidades multilingues en ingles, chino, coreano, japones, espanol y ruso.
- Prediccion multi-token (cabeza MTP de una capa) incluida en los pesos, aunque no validada.
- Sin capa de rechazo: responde a peticiones que un modelo con entrenamiento de seguridad rechazaria (0 rechazos en 10 peticiones de prueba).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre cuantizacion en AMD: evaluar la calidad de los kernels ROCmFPX frente a cuantizaciones GGUF estandar en APUs Strix Halo, comparando KL y coincidencia de token superior con los valores publicados.
- Despliegue local en equipos con GPU integrada AMD: el fichero de 4 bits (6,8 GB) permite ejecutar un modelo de 9B con vision en memoria unificada de una APU, sin GPU discreta.
- Prototipado de asistentes sobre imagenes en entornos de desarrollo: el par GGUF + mmproj permite montar un pipeline image-text-to-text con llama.cpp y el fork ROCmFPX.
- Analisis de documentos tecnicos con componentes visuales: el modelo puede describir figuras y responder preguntas sobre ellas, util para preprocesar material STEM.
- Evaluacion de seguridad y red-teaming: al carecer de capa de rechazo, sirve como caso de estudio controlado para medir la eficacia de moderadores externos y filtros de salida.
- Experimentacion multilingue en seis idiomas: pruebas de calidad de traduccion o generacion en espanol, ruso, japones, coreano y chino dentro de un mismo modelo.
- Benchmarking de destilacion STEM: comparar las respuestas del modelo con las de DeepSeek-V4-Pro para estudiar la fidelidad de la destilacion en matematicas.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, GSM8K, HumanEval) en la informacion disponible; solo metricas de fidelidad de cuantizacion.

| Metrica | ROCmFPX Q8_0 | ROCmFPX Q6_K | Stock Q8_0 | Stock Q6_K | Stock Q4_K_M |
|---|---|---|---|---|---|
| Tamano | 9,6 GB | 7,6 GB | 9,9 GB | 7,6 GB | 5,8 GB |
| KL a BF16 | 0,00018 | 0,0020 | 0,00026 | 0,0019 | 0,014 |
| Coincidencia token superior | 99,3% | 97,7% | 99,2% | 97,8% | 94,4% |

Perplejidad del BF16 de referencia: 7,13. El fichero de 4 bits para Strix Halo no tiene metricas de KL publicadas. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 9,6 GB para Q8_0 ROCmFPX; 7,6 GB para 6 bits; 6,8 GB para 4 bits Strix; mas 0,9 GB del encoder de vision F16 si se usan imagenes.
- GPU recomendadas: APUs AMD Strix Halo (objetivo declarado del formato ROCmFPX). Las mediciones de KL se hicieron en una NVIDIA GB10, pero los kernels de ejecucion son de AMD.
- GPU de consumo: el fichero de 4 bits cabe en GPUs de 8 GB o mas; el de 8 bits requiere al menos 12 GB. En NVIDIA no se aprovechan los kernels ROCmFPX.
- Despliegue: exclusivamente con el fork HarshaVardhan3002/ROCmFPX (build del 7 de noviembre de 2026 o posterior). No compatible con llama.cpp estandar, LM Studio, Ollama ni builds antiguas. vLLM y TGI no estan soportados para este formato.
- Latencia y throughput: no disponibles; el autor indica que los ficheros no se han probado en hardware AMD y pide reportes en la pestana Community.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ROCmFPX GGUF) | 9,2B | No disponible | Si | Apache-2.0 | Hugging Face, requiere fork ROCmFPX |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,2B | No disponible | Si | Apache-2.0 | Hugging Face (pesos originales) |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9,2B | No disponible | Si | Apache-2.0 | Hugging Face (modelo original con seguridad) |
| Qwen3.5-9B (base) | 9B | No disponible | No disponible | No disponible | No disponible |

Las tres variantes comparten pesos y capacidades; la diferencia esta en el entrenamiento de seguridad y en el formato de distribucion. Los datos de rendimiento comparativo entre ellas no estan publicados.

## Limitaciones y advertencias

- Ausencia total de entrenamiento de seguridad: el proceso Heretic elimina el rechazo, por lo que el modelo puede cumplir peticiones daninas, ilegales o poco eticas. No debe exponerse a usuarios finales sin moderacion propia.
- Riesgo de alucinacion: inherente a los modelos de 9B destilados; no se han publicado evaluaciones de fidelidad factual.
- Compatibilidad muy restringida: solo funciona con un fork especifico de llama.cpp; cualquier otra herramienta fallara al cargar los ficheros.
- Sin validacion en hardware AMD: el autor declara que los ficheros no se han probado en AMD, pese a estar disenados para ello.
- Cabeza MTP sin probar: su comportamiento en produccion es desconocido.
- Contexto no documentado: se desconoce la ventana maxima, lo que impide planificar cargas de contexto largo.
- Sesgos: no documentados en la informacion proporcionada; al derivar de un destilado de DeepSeek-V4-Pro y Qwen3.5, hereda los sesgos de ambos sin auditoria publicada.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal por el contenido generado recae en el desplegador.
- Metricas de cuantizacion medidas en texto general en ingles (wikitext-2), no en matematicas ni razonamiento, por lo que no predicen el rendimiento STEM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX
- Modelo base decensored: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo original: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
