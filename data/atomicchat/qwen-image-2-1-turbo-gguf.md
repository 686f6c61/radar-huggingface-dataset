# AtomicChat/Qwen-Image-2.1-Turbo-GGUF

## Resumen

Qwen-Image-2.1-Turbo-GGUF es la version cuantizada en formato GGUF del checkpoint acelerado Qwen-Image-2.1-Turbo, un generador de imagenes de 7B parametros desarrollado por Qwen (Alibaba) y destilado para funcionar en 8 pasos de denoising con CFG 1. La cuantizacion la firma AtomicChat, que construye los ficheros a partir de los pesos BF16 originales aplicando su propia importance matrix derivada de 32 renders de Turbo, y los empaqueta para el motor stable-diffusion.cpp.

El modelo resuelve un problema muy concreto: ejecutar generacion de imagen de calidad en hardware de consumo, sin necesidad de GPUs de datacenter ni de cientos de pasos de muestreo. El repositorio ofrece distintos niveles de cuantizacion (Q8_0, AD-Q6_K, AD-Q5_K, AD-Q4_K, AD-Q3_K y AD-Q2_K) con metricas publicas de fidelidad frente a BF16 (LPIPS, SSIM, PSNR), lo que permite elegir el compromiso entre tamano en disco (de 14,23 GB a 2,55 GB) y degradacion perceptual.

Es relevante ahora por su difusion: supera las 209.000 descargas y 68 likes en el Hub, con actualizacion el 30 de diciembre de 2026. El text encoder (Qwen3-VL-8B) y el VAE no se incluyen en este repo y reutilizan los de Qwen-Image-2.1, de modo que quienes ya tienen los ficheros de 2.1 pueden emplearlos aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para texto a imagen (denoiser) en formato GGUF; el repo contiene unicamente el denoiser |
| Parametros totales | 7.115.124.736 (7,12 B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, AD-Q6_K, AD-Q5_K, AD-Q4_K, AD-Q3_K, AD-Q2_K (AD = Atomic Dynamic, tipo por tensor con importance matrix) |
| Idiomas soportados | No disponibles (el prompt admite texto en chino dentro de la imagen, segun las metricas publicadas) |
| Licencia | qwen-research (licencia `other` del Hub; enlace en la model card) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El componente incluido es el denoiser de Qwen-Image-2.1-Turbo, un modelo de difusion de 7B parametros. Turbo es el checkpoint acelerado de Qwen-Image-2.1: el mismo generador de imagen destilado para converger en 8 pasos de denoising a CFG 1, con un calendario de muestreo fijo propio. El text encoder es Qwen3-VL-8B y el VAE es identico al de Qwen-Image-2.1.

La cuantizacion de AtomicChat presenta dos particularidades tecnicas. En primer lugar, la nomenclatura `AD-` (Atomic Dynamic) elige el tipo de cuantizacion por tensor en lugar de aplicarlo uniformemente por bloque, apoyandose en una importance matrix obtenida de 32 renders de Turbo que no comparten prompt con el conjunto de evaluacion. La modulacion compartida por todos los bloques se mantiene en Q8_0 (o BF16 en AD-Q6_K), mientras que los ficheros GGUF convencionales la rebajan al tipo base. En segundo lugar, los pesos BF16 de referencia renderizan de forma determinista en el banco de pruebas usado, de modo que toda la diferencia medida frente a BF16 es atribuible a la cuantizacion.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en 8 pasos de denoising con CFG 1.
- Edicion de imagenes, segun las etiquetas del repositorio (`image-editing`).
- Renderizacion de texto dentro de la imagen, con metricas especificas para prompt en chino (LPIPS de 0,037 en Q8_0 y 0,166 en AD-Q4_K).
- Salida determinista en BF16 para igual prompt y semilla, lo que permite reproducir resultados.
- Ejecucion local mediante stable-diffusion.cpp, incluida la aplicacion de escritorio Atomic Chat.
- No disponible: tool calling, modo de razonamiento tipo etiquetas think, entrada de audio o video, ni agentes multi-paso; la model card no describe ninguna de estas capacidades.

## Casos de uso

- Generacion de ilustraciones en equipos de consumo: con AD-Q4_K (4,20 GB) el modelo cabe en tarjetas de gama media y produce imagenes en 8 pasos, apto para prototipado de arte y conceptos sin servidor.
- Edicion de imagenes en produccion editorial: el repo etiqueta `image-editing`; combinado con el VAE de Qwen-Image-2.1 permite modificar composiciones sin depender de APIs externas.
- Carteles y rotulacion: el banco de pruebas mide explicitamente la fidelidad del texto renderizado en chino, util para materiales con tipografia integrada.
- Privacidad y on-premise: al ejecutarse con stable-diffusion.cpp en local, evita enviar prompts confidenciales a servicios en la nube.
- Integracion en flujos de escritorio: la aplicacion Atomic Chat ejecuta el motor con el que se construyeron y verificaron estos ficheros, sin configuracion adicional.
- Pipeline de bajo coste con restricciones de VRAM: AD-Q2_K (2,55 GB) y AD-Q3_K (3,60 GB) permiten renderizar cuando no cabe nada mayor, aceptando menor fidelidad de composicion.
- Comparativa y evaluacion de cuantizaciones: el repositorio publica renders y mediciones para 48 prompts × 2 semillas con la misma semilla inicial, util como referencia para decidir el nivel de cuantizacion.

## Benchmarks y rendimiento

Metricas publicadas por el autor en la model card, obtenidas comparando cada cuantizacion con la imagen BF16 del mismo prompt y semilla (48 prompts × 2 semillas, la misma semilla inicial). LPIPS mide distancia perceptual (0 = identico); "vs. new seed" normaliza frente a LPIPS 0,499 de cambiar la semilla con pesos BF16; "text (zh)" es LPIPS en los ocho prompts con texto en chino.

| Fichero | Tamano en disco | LPIPS [IC 95%] | vs. new seed | SSIM | PSNR | text (zh) |
|---|---:|---|---:|---:|---:|---:|
| BF16 | 14,23 GB | 0 (identico) | 0% | 1,000 | — | 0 |
| Q8_0 | 7,59 GB | 0,037 [0,030, 0,046] | 7% | 0,964 | 30,2 dB | 0,037 |
| AD-Q6_K | 6,71 GB | 0,044 [0,035, 0,055] | 9% | 0,956 | 29,6 dB | 0,052 |
| AD-Q5_K | 5,40 GB | 0,076 [0,064, 0,090] | 15% | 0,922 | 25,2 dB | 0,080 |
| AD-Q4_K | 4,20 GB | 0,147 [0,128, 0,167] | 29% | 0,850 | 20,8 dB | 0,166 |
| AD-Q3_K | 3,60 GB | 0,206 [0,182, 0,232] | 41% | 0,801 | 18,6 dB | 0,267 |
| AD-Q2_K | 2,55 GB | 0,359 [0,328, 0,389] | 72% | 0,671 | 14,7 dB | 0,421 |

Segun el autor, AD-Q4_K mantiene la imagen un 21% mas cerca de BF16 que un Q4_K convencional, a cambio de 150 MB adicionales de tamano. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el denoiser: de aproximadamente 2,6 GB a 3,6 GB en las cuantizaciones bajas (AD-Q2_K y AD-Q3_K), entre 4 y 6 GB en el rango intermedio (AD-Q4_K, AD-Q5_K, AD-Q6_K) y 7,6 GB en Q8_0, sin contar el text encoder ni el VAE.
- El repo no incluye text encoder ni VAE: Qwen3-VL-8B y el VAE de Qwen-Image-2.1 deben aportarse por separado, lo que incrementa sensiblemente el requisito total de memoria.
- GPU recomendadas: no disponibles en la model card; por tamano de pesos, ASC-escenario fiable en GPUs de consumo con 8-12 GB o mas para las cuantizaciones intermedias.
- Cabe en GPU de consumo: AD-Q2_K, AD-Q3_K y AD-Q4_K caben en tarjetas de gama media; Q8_0 exige mas memoria y descartaria GPUs de gama baja.
- Opciones de despliegue: stable-diffusion.cpp (motor objetivo) y la aplicacion Atomic Chat; no se mencionan vLLM, TGI, Ollama ni llama.cpp para este pipeline.
- Latencia y throughput: no disponibles. El modelo ejecuta 8 pasos de denosing a CFG 1, lo que reduce el numero de evaluaciones del denoiser frente a un muestreo convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Compresion | Notas |
|---|---|---|---|---|
| Qwen-Image-2.1-Turbo (BF16) | 7,12 B | safetensors BF16 | 14,23 GB | Referencia del repo, sin cuantizar |
| AD-Q4_K (este repo) | 7,12 B | GGUF | 4,20 GB | LPIPS 0,147; 29% sobre la escala de cambio de semilla |
| Q4_K convencional (mismo repo) | 7,12 B | GGUF | No disponible | Segun el autor, 21% peor distancia a BF16 que AD-Q4_K |
| Qwen-Image-2.1-Turbo-Uncensored-GGUF | No disponible | GGUF | No disponible | Variante del mismo autor que elimina la direccion de rechazo del text encoder |

No se dispone en la informacion proporcionada de modelos comparables de otros fabricantes con datos verificables de rendimiento; queda como "no disponible".

## Limitaciones y advertencias

- A 4 bits o menos, Turbo se aleja de la imagen original mas de lo que cabria esperar: AD-Q3_K presenta desplazamientos visibles en composicion, rostros y rotulacion, y AD-Q2_K genera una imagen notablemente distinta con la misma semilla.
- Requiere el calendario de muestreo de 8 pasos con CFG 1 especifico de Turbo; usar otra configuracion degrada el resultado.
- Antes de usar el modelo hay que aportar por separado el text encoder Qwen3-VL-8B y el VAE de Qwen-Image-2.1; no estan en este repositorio.
- La licencia es qwen-research: conviene revisar las restricciones para uso comercial en el enlace de la licencia.
- La model card advierte de que el pipeline abierto de Qwen-Image no dispone de filtro de contenido; exista una variante "Uncensored" del mismo autor, y se debe asumir la responsabilidad de moderar prompts y salidas en produccion.
- No se publican datos de idiomas soportados ni de seguridad frente a prompts adversarios.
- El tamano total del repositorio es de 44,3 GB (incluye todas las cuantizaciones y artefactos), aunque un unico fichero de pesos ocupa entre 2,55 GB y 7,59 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Licencia: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/blob/main/LICENSE
- Datos de renders y mediciones: https://huggingface.co/datasets/AtomicChat/Qwen-Image-2.1-Turbo-GGUF-metrics
- Variante sin direccion de rechazo: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Motor de ejecucion: https://github.com/leejet/stable-diffusion.cpp
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
