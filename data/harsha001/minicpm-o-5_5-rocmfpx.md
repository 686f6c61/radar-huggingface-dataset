# Harsha001/MiniCPM-o-5_5-ROCmFPX

## Resumen

MiniCPM-o 5.5 ROCmFPX GGUF es una cuantizacion comunitaria del modelo omni MiniCPM-o 5.5 de OpenBMB, publicada por Harsha001 en formato GGUF y optimizada para GPUs AMD (ROCm, Vulkan y equipos Strix Halo). El modelo base es un modelo any-to-any de aproximadamente 34.660.008.576 parametros (segun los metadatos del Hub) que combina comprension de texto, imagen, audio y generacion de voz, con arquitectura MoE y un modo de razonamiento previo a la respuesta.

El problema que resuelve es ejecutar un modelo omni de ~35B en hardware AMD de consumo o semiprofesional: la cuantizacion 2-bit (IQ2_XXS_ROCMIQ) ocupa 11,4 GB y el archivo Q4 ocupa 20,8 GB, con divergencia KL de 0,226 y 0,068 respectivamente frente a BF16. El autor reporta 82 tokens/s de generacion de texto y 1830 tokens/s de lectura de prompt en un portatil de 13 pulgadas con Radeon 8060S y Vulkan.

Es relevante ahora porque cubre un hueco habitual: los modelos omni suelen estar disponibles primero en CUDA, y esta adaptacion ofrece una via practica para placas AMD y APUs con memoria unificada. El repo pesa 36,7 GB e incluye los ficheros del modelo, el proyector multimodal y los componentes de audio, TTS y vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) para el backbone; modulos adicionales de vision, audio y TTS; inferencia en formato GGUF con soporte omni |
| Parametros totales | 34.660.008.576 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con `llama-server` (`-c 32768`); longitud maxima nativa no disponible |
| Tipos de cuantizacion | Q4_0_ROCMFP4_Q8BASE (20,8 GB); IQ2_XXS_ROCMIQ 2-bit (11,4 GB); mmproj F16 (1,1 GB); componentes de voz y vision en F16 |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y proyector multimodal `mmproj`), mas ficheros F16 para audio, TTS, vision y `token2wav-gguf` |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o 5.5 de OpenBMB emplea una arquitectura MoE con capacidad omni: procesa texto, imagenes y audio (entrada any-to-any) y genera texto y voz. En esta publicacion no se dispone de los detalles de preentrenamiento del modelo original (numero de tokens, composicion del dataset, fases de RLHF/DPO), ya que la model card de la cuantizacion no los reproduce.

La innovacion tecnica propia de esta version es el esquema de cuantizacion. En el archivo Q4 se aplica ROCmFP4 a los expertos y 8-bit al resto de pesos. En el archivo 2-bit se usan ROCmIQ2_XXS y 3-bit para los expertos, con un redondeo de los pesos de expertos que, segun el autor, redujo la divergencia KL de 0,255 a 0,226 al mismo tamano. Los componentes de voz y vision son los ficheros F16 originales de OpenBMB sin modificar; el `mmproj` se construyo a partir de ellos para `llama-server`. La evaluacion de la cuantizacion (KL y coincidencia del token top-1 con BF16) se midio en CPU sobre 30 bloques de 2048 tokens no usados en la generacion de los ficheros.

## Capacidades

- Generacion de texto y razonamiento previo a la respuesta (modo thinking con etiquetas think); se puede desactivar con `--chat-template-kwargs '{"enable_thinking": false}'`.
- Generacion de codigo y llamadas a herramientas (tool calling), segun la tabla de pruebas del autor.
- Comprension de imagenes: lectura de documentos como facturas, identificacion de colores, formas y posiciones.
- Entrada de audio: preguntas habladas, con respuesta hablada sintetizada.
- Entrada de video en tiempo real: el autor reporta una prueba con un clip de 36 segundos procesado segundo a segundo, con unos 0,4 segundos de computo por segundo de entrada.
- Sintesis de voz (TTS) mediante los subdirectorios `tts` y `token2wav-gguf` y la herramienta `llama-omni-cli`.
- Multilingue limitado a ingles y chino.
- Modo any-to-any: combinacion de texto, imagen y audio en una misma conversacion.
- Integracion con `llama-server` (endpoints compatibles) y con la CLI `llama-omni-cli`.

## Casos de uso

- Atencion al cliente por voz: el modelo acepta preguntas habladas en WAV de 16 kHz mono y devuelve fragmentos de audio numerados; es adecuado para telefonos o quioscos en ingles y chino con una latencia de primera respuesta hablada de 1,2 a 1,9 segundos.
- Analisis de documentos e imagenes: con `llama-server` y el `mmproj` F16, el modelo lee facturas y extrae campos; el autor verifico la lectura correcta de todas las lineas de una factura pequena con el archivo 2-bit.
- Descripcion y asistencia sobre video en directo: la capacidad de procesar audio y una imagen por segundo permite prototipos de asistencia en tiempo real, como reconocimiento de elementos en un flujo de camara.
- Agentes con tool calling: el soporte de llamadas a herramientas y el modo thinking lo hacen util para automatizaciones multi-paso en pipelines de back-office.
- Generacion de codigo asistida en local: el modelo responde a peticiones de codigo en GPUs AMD sin depender de servicios en la nube, con 82 tokens/s en Strix Halo.
- Asistente accesible embebido: al caber en 11,4 GB en 2-bit, permite desplegar un asistente multimodal con voz en portatiles y mini-PCs con memoria unificada de 16 a 32 GB.
- Traduccion y conversacion ingles-chino: el soporte bilingue cubre escenarios de atencion o documentacion en ambos idiomas.
- Prototipado de investigacion en modelos omni: la disponibilidad en GGUF y Vulkan facilita experimentar con arquitecturas any-to-any fuera del ecosistema CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son las metricas de cuantizacion y de velocidad reportadas por el autor:

| Metrica | Q4 (20,8 GB) | 2-bit IQ2_XXS_ROCMIQ (11,4 GB) |
|---|---|---|
| Divergencia KL frente a BF16 | 0,068 | 0,226 |
| Coincidencia de token top-1 con BF16 | 94,7 % | 86,7 % |

Mediciones de velocidad con el archivo 2-bit en un portatil Strix Halo (128 GB, Radeon 8060S, Windows, Vulkan):

| Metrica | Valor |
|---|---|
| Generacion de texto | 82 tokens/s |
| Lectura de prompt | 1830 tokens/s |
| Respuesta sobre imagen | 70-75 tokens/s |
| Inicio de respuesta hablada | 1,2-1,9 s |
| Sintesis de voz | 12,3 s de audio en 7,5 s |
| Primera pregunta tras carga | ~4 s |

## Requisitos de hardware

- VRAM/memoria para inferencia: 11,4 GB con el archivo 2-bit; 20,8 GB con el Q4; anadir 1,1 GB para imagenes (`mmproj`) y aproximadamente 2,4 GB para voz, mas el contexto.
- Hardware objetivo del autor: Radeon 8060S (APU Strix Halo) con 128 GB de memoria unificada, Windows y backend Vulkan.
- Cabe en GPU de consumo: si, en GPUs de 16 GB con el archivo 2-bit y los componentes multimodales basicos; el Q4 requiere 32 GB o mas.
- GPUs recomendadas: APUs Strix Halo (Radeon 8060S), GPUs AMD con ROCm; no hay datos de rendimiento en NVIDIA publicados para esta cuantizacion.
- Despliegue: rama `minicpm-o-55` de ROCmFPX (build con `-DGGML_VULKAN=ON`) para `llama-server` y `llama-omni-cli`. No se menciona compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: 1,2-1,9 s hasta el inicio de la respuesta hablada; ~0,4 s de computo por segundo de entrada en la prueba de video; primera pregunta tras la carga con ~4 s.
- Nota: la voz solo funciona con ficheros grabados (WAV), no con microfono en directo, y solo mediante `llama-omni-cli`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| MiniCPM-o-5_5-ROCmFPX (esta ficha) | 34.660.008.576 | 32.768 en el ejemplo de despliegue | Apache 2.0 | GGUF, optimizado para AMD/Vulkan |
| openbmb/MiniCPM-o-5_5 (modelo base) | 34.660.008.576 (segun metadatos del derivado) | no disponible | Apache 2.0 | Pesos originales de OpenBMB en Hugging Face |
| Alternativas de otros autores del mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de terceros comparables en la informacion proporcionada, por lo que la comparacion se limita a licencia, tamano y formato. Los datos de calidad de la cuantizacion (KL y coincidencia top-1) solo existen frente a BF16 del propio modelo, no frente a otros modelos.

## Limitaciones y advertencias

- La cuantizacion 2-bit degrada la fidelidad: 86,7 % de coincidencia de token top-1 con BF16 y KL de 0,226, frente al 94,7 % y 0,068 del Q4. El propio autor advierte de errores de detalle factual, por ejemplo fechas en respuestas largas.
- Errores en detalles visuales: en una foto de esqui confundio una mochila roja con una chaqueta roja.
- El modo de razonamiento previo anade latencia; para respuestas directas hay que desactivarlo explicitamente con `enable_thinking: false`.
- Idiomas limitados a ingles y chino; el resto de idiomas no estan declarados como soportados.
- La herramienta de voz funciona solo con ficheros WAV de 16 kHz mono grabados previamente; no hay soporte de microfono en directo documentado.
- La prueba de video en tiempo real se hizo con un unico clip y solo con el programa de pruebas, no con camara o microfono en vivo.
- Requiere una rama especifica de ROCmFPX (`minicpm-o-55`), que el autor marca como sujeta a feedback; no es un despliegue estandar de llama.cpp.
- Muchas combinaciones (Q4 con texto, imagenes o voz) estaban "not tested yet" en el momento de publicar.
- Sin datos de benchmarks estandar ni de rendimiento en NVIDIA; el rendimiento medido procede de un unico equipo y sistema operativo.
- Riesgo de alucinacion presente en un modelo cuantizado a 2-bit, especialmente en tareas de precision factual.
- El repo pesa 36,7 GB porque incluye todos los ficheros; descargar solo el GGUF deseado y los subdirectorios necesarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/MiniCPM-o-5_5-ROCmFPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- ROCmFPX (rama minicpm-o-55): https://github.com/HV3002/ROCmFPX/tree/minicpm-o-55
- llama.cpp-omni: https://github.com/tc-mb/llama.cpp-omni
