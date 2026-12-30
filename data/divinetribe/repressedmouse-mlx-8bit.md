# divinetribe/RepressedMouse-MLX-8bit

## Resumen

RepressedMouse-MLX-8bit es una conversion cuantizada a 8 bits del modelo multimodal Eas00000n/RepressedMouse, realizada por divinetribe y distribuida bajo licencia Apache 2.0. El modelo emplea la arquitectura Gemma4UnifiedForConditionalGeneration (gemma4_unified) con 12.000 millones de parametros y esta empaquetado en formato MLX con safetensors, pensado exclusivamente para ejecutarse en Apple Silicon a traves de la libreria mlx-vlm o de LM Studio.

El modelo resuelve la inferencia multimodal local en Macs: procesa texto e imagenes (pipeline image-text-to-text) manteniendo intacta la torre de vision durante el proceso de cuantizacion. La cuantizacion a 8 bits con group size 64 reduce el peso del repositorio a 12,8 GB repartidos en 3 shards, aproximadamente la mitad de lo que ocuparia en bf16, con una perdida de precision descrita por el autor como practicamente nula.

Es relevante ahora porque permite ejecutar un modelo de 12B con capacidades de vision en Macs con 24 GB o mas de memoria unificada, sin dependencia de GPU dedicadas ni de servicios en la nube. El autor prueba el modelo en un MacBook Pro M5 de 128 GB, obteniendo 28,6 tokens/s en texto y 20,3 tokens/s con imagen, con un pico de memoria de 13,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified), multimodal con torre de vision |
| Parametros totales | 12.000 millones (12.0B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1335 tensores, 3 shards |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma4UnifiedForConditionalGeneration (denominada gemma4_unified), orientada a tareas multimodal image-text-to-text. La conversion a MLX procede de Eas00000n/RepressedMouse mediante mlx-vlm 0.8.6, mlx 0.33.0, mlx-lm 0.32.3.dev26 y transformers 5.24.1. La torre de vision se mantiene intacta, de modo que la cuantizacion afecta al resto de los pesos sin degradar el codificador de imagenes.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni de innovaciones tecnicas adicionales del modelo base. Que el modelo este etiquetado con qwen y gemma4_unified sugiere una base de tipo transformer con encoder de vision integrado, pero no hay detalle adicional verificable.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta conversational).
- Procesamiento de imagenes para respuesta en lenguaje natural (image-text-to-text): descripcion, lectura de texto en imagen, reconocimiento de formas y colores.
- Operaciones aritmeticas basicas; el autor valida el calculo 17 x 23 = 391 con decodificacion voraz.
- Modo solo texto mediante num_images=0 y sin argumento image en mlx-vlm.
- Instrucciones mediante plantilla de chat aplicada con apply_chat_template.
- Ejecucion local en Apple Silicon con motor MLX.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision avanzada en documentos o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: un desarrollador puede cargar el modelo con mlx-vlm y hacer preguntas sobre capturas o fotos sin salir a la red; la torre de vision intacta y el pico de 13,5 GB lo hacen viable en equipos de 24 GB o mas.
- Descripcion y etiquetado de imagenes en lotes: procesar un directorio de imagenes y generar descripciones o etiquetas para ordenacion de activos, aprovechando el pipeline image-text-to-text.
- Extraccion de texto visible en imagenes simples: lectura de rotulos, titulos de graficos y capturas sencillas para tareas de digitalizacion ligera sobre escritorio Mac.
- Prototipado de aplicaciones conversacionales con imagen: desarrollo y depuracion de interfaces que alternan turnos de texto e imagenes, usando la integracion de mlx-vlm en Python o LM Studio con motor MLX.
- Automatizacion de asistencia personal en macOS: resumenes y respuestas sobre material visual en flujos de productividad locales, sin servidor ni suscripcion, dado que el modelo ocupa 12,8 GB en disco y corre en hardware Apple Silicon.
- Validacion cuantitativa de calidad de cuantizacion: comparar salidas 8 bits frente a bf16 para evaluar perdidas en tareas de aritmetica y vision, util para decidir el formato de despliegue en produccion.
- Inferencia en entornos sin GPU dedicada: equipos portatiles Apple Silicon que no disponen de CUDA; el modelo ofrece una alternativa directa frente a rutas GGUF en Windows, Linux o GPUs AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta dos comprobaciones cualitativas: un calculo aritmetico (17 x 23 = 391) y la descripcion de una imagen de prueba con un circulo, un cuadrado y el texto "MLX 42", ambas marcadas como correctas en decodificacion voraz.

Datos de rendimiento medidos por el autor en un MacBook Pro M5 de 128 GB:

| Metrica | Valor |
|---|---|
| Velocidad en texto | 28,6 tokens/s |
| Velocidad con imagen | 20,3 tokens/s |
| Memoria maxima | 13,5 GB |

## Requisitos de hardware

- Memoria unificada: 24 GB o mas recomendados por el autor; el pico observado es de 13,5 GB durante la inferencia multimodal.
- Hardware objetivo: Apple Silicon M1 o posterior; el autor lo prueba en un MacBook Pro M5 de 128 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; este repositorio usa formato MLX, no CUDA.
- Opciones de despliegue: mlx-vlm en Python o LM Studio con motor MLX en Mac; para Windows, Linux, Nvidia o AMD el autor remite al build GGUF divinetribe/RepressedMouse-GGUF.
- Tamano en disco: 12,8 GB en 3 shards con 1335 tensores.
- Latencia y throughput: 28,6 tokens/s en texto y 20,3 tokens/s con imagen, en decodificacion voraz segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| divinetribe/RepressedMouse-MLX-8bit | 12.0B | no disponible | MLX safetensors, 8 bits | Apache 2.0 | Solo Apple Silicon, vision integrada |
| Eas00000n/RepressedMouse | 12.0B (según model card hija) | no disponible | no disponible | Apache 2.0 | Modelo base del que deriva esta conversion |
| divinetribe/RepressedMouse-GGUF | no disponible | no disponible | GGUF | no disponible | Build para Windows, Linux, Nvidia y AMD |

No hay en la informacion proporcionada datos de calidad frente a modelos comparables de otros autores; no disponible.

## Limitaciones y advertencias

- Alcance plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es utilizable en GPUs Nvidia, AMD ni en CPU x86 sin recurrir al build GGUF.
- Memoria: requiere al menos 24 GB de memoria unificada para operar con comodidad; en Macs de 16 GB no hay confirmacion de funcionamiento.
- Evaluacion limitada: las pruebas publicadas se reducen a dos tareas simples, por lo que no hay evidencia de robustez en razonamiento, codigo o vision compleja.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo respondio con un color erroneo en la prueba de vision ("pink" para un circulo rojo), lo que indica posibles imprecisiones en atributos visuales.
- Idiomas soportados no declarados; no hay confirmacion de rendimiento en castellano.
- Longitud de contexto no disponible, lo que impide garantizar conversaciones largas o documentos extensos.
- El autor declara que la cuantizacion 8 bits es "practicamente sin perdidas", pero no aporta metricas comparativas frente a bf16.
- Licencia Apache 2.0 en este repositorio; conviene revisar las condiciones del modelo base Eas00000n/RepressedMouse antes de un uso comercial, aunque se declara la misma licencia.
- Identificador de la libreria mlx-vlm y dependencias muy recientes (transformers 5.24.1, mlx-vlm 0.8.6); posibles problemas de compatibilidad con entornos desactualizados.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/RepressedMouse-MLX-8bit
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Build GGUF: https://huggingface.co/divinetribe/RepressedMouse-GGUF
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
