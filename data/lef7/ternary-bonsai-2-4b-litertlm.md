# lef7/Ternary-Bonsai-2-4B-litertlm

## Resumen

Ternary Bonsai 2 4B litertlm es una conversion no oficial, realizada por el usuario lef7, de los pesos ternarios de Ternary Bonsai 2 4B de Prism ML al formato `.litertlm` que consume el runtime LiteRT-LM de Google. El objetivo es ejecutar un modelo de 4.000 millones de parametros en dispositivos Android y escritorios con pesos empaquetados en 2 y 4 bits, manteniendo los valores ternarios originales sin recuantizar. Los archivos resultantes ocupan entre 1,15 GB (2 bits) y 2,2 GB (4 bits).

El modelo base parte de Qwen3.5-4B de Alibaba Cloud (licencia Apache 2.0) y emplea capas transformer con rotaciones de Hadamard en el grafo para reducir el error de cuantizacion. La conversion conserva bit a bit los 201 tensores de pesos empaquetados y las escalas de 16 bits por grupo de 128 pesos del pack MLX original de Prism ML; solo cambia el contenedor. Se ofrece en variantes de contexto de 4.096 y 8.192 tokens.

La relevancia practica esta en que permite inferencia local en un movil de gama alta de 2021: con el archivo de 2 bits y GPU en un Galaxy S21 FE (Snapdragon 888, 6 GB de RAM), se miden 85,6 tokens/s de lectura de prompt y 9,4 tokens/s de generacion, con 2.037 MB de pico de memoria. No incluye la parte de vision ni el cabezal de borrador (MTP) del pack original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (capas Qwen3.5) con rotaciones de Hadamard en el grafo |
| Parametros totales | 4B (según nombre y modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 u 8.192 tokens segun archivo |
| Tipos de cuantizacion | Ternario empaquetado en codigos de 2 bits o 4 bits, con escala de 16 bits por grupo de 128 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); ficheros de 1,15 GB (2 bits) y 2,2 GB (4 bits) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Ternary Bonsai 2 4B de Prism ML, construida sobre Qwen3.5-4B de Alibaba Cloud. Los pesos son ternarios (-1, 0, +1) con escalas de 16 bits por grupo de 128 pesos y rotaciones de Hadamard integradas en el grafo del modelo. La exportacion a `.litertlm` se realizo con litert-torch, reempaquetando los pesos ternarios como codigos de 2 bits o como los mismos valores -1/0/+1 codificados en 4 bits, sin recuantizar. El paquete base `prism-ml/Ternary-Bonsai-2-4B-mlx-2bit` se asigna en MLX para ejecucion en Mac; esta conversion solo traduce el grafo a LiteRT.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplico RLHF o DPO en la informacion proporcionada. Tampoco se incluye el componente de vision ni el cabezal de borrador para decodificacion especulativa (MTP) presentes en el pack de Prism ML. La verificacion de la conversion comprobo que los 201 tensores de pesos empaquetados eran identicos bit a bit a los originales y que los 24 tokens greedy coincidian con MLX (diferencia maxima de logits de 0,0004).

## Capacidades

- Generacion de texto auto-regresiva a partir de prompts en conversacion y completado.
- Modo de razonamiento (thinking) activado por defecto mediante la plantilla de chat de Qwen3.5 embebida en los archivos; se desactiva con `enable_thinking` a false (`--thinking false`).
- Razonamiento matematico basico y de varios pasos: en una prueba manual, los cuatro archivos respondieron correctamente a "What is 36 x 25?" con 900.
- Muestreo configurable: el sampler integrado usa top-k 20, top-p 0.95 y temperatura 1,0 para thinking; Prism ML recomienda top-k 20, top-p 0.8, temperatura 0,7 y penalizacion de presencia 1,5 con thinking desactivado.
- Ejecucion en CPU y GPU mediante LiteRT-LM; los archivos de 2 bits admiten aceleracion GPU con una compilacion de LiteRT-LM desde fuentes.
- Compatibilidad con las APIs de LiteRT-LM: CLI en escritorio y API Kotlin en Android.
- No incluida: capacidad de vision. No se documenta tool calling ni function calling.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de chat local en Android: integrando los archivos de 2 bits con la API Kotlin de LiteRT-LM y activando `ExperimentalFlags.enableYnnpack`, se puede ofrecer un chatbot sin conexion en un telefono con 6 GB de RAM, con 2.037 MB de pico de memoria y 9,4 tokens/s de generacion en un Snapdragon 888.
- Razonamiento matematico elemental en el dispositivo: con thinking desactivado y la configuracion de muestreo recomendada, el modelo resuelve operaciones como "36 x 25" en unos 6,7 s en un Mac M4 Pro con el archivo de 4 bits, util para calculadoras conversacionales offline.
- Generacion de texto y autocompletado en escritorio: con el archivo de 4 bits de 8K en un M4 Pro se obtienen 88,7 tokens/s de lectura y 19,75 tokens/s de generacion, adecuado para herramientas de escritura o resumen con prompts de varios miles de tokens.
- Prototipado de aplicaciones Android sin servidor: los archivos `.litertlm` se cargan directamente en LiteRT-LM, de modo que un equipo puede validar flujos de chat en local antes de contratar infraestructura en la nube.
- Evaluacion de modelos ternarios en hardware movil: el repositorio sirve para medir el impacto de la cuantizacion en codigos de 2 y 4 bits frente a los mismos pesos en MLX, con latencias y consumo de memoria comparables.
- Inferencia en entornos sin red o con requisitos de privacidad: al ejecutarse en CPU o GPU local sin llamadas externas, encaja en escenarios donde los datos no pueden salir del dispositivo.
- Integracion en pipelines de prueba de LiteRT-LM: los ficheros sirven como caso de prueba para validar kernels de YNNPACK (blockwise quantization) y para comprobar la paridad numerica con el pack MLX de referencia.

## Benchmarks y rendimiento

La model card cita resultados de Prism ML medidos sobre el pack MLX con los mismos pesos (200 preguntas por benchmark, 100 en IFEval, decodificacion greedy, thinking desactivado):

| Benchmark | Ternary Bonsai 2 4B |
|---|---|
| GSM8K | 73,0 |
| IFEval | 79,0 |
| MMLU-Pro | 43,0 |
| ARC-Challenge | 84,0 |

Rendimiento medido en Samsung Galaxy S21 FE (Snapdragon 888, 6 GB RAM), benchmark de LiteRT-LM con 256 tokens de prompt y 64 de respuesta:

| Configuracion | Lectura prompt | Generacion | Primer token | Memoria pico |
|---|---|---|---|---|
| 2 bits 4K, GPU (compilada desde fuentes) | 85,6 tok/s | 9,4 tok/s | 3,1 s | 2.037 MB |
| 2 bits 4K, CPU con YNNPACK (fuentes) | 15,7-18,7 tok/s | 5,4-5,8 tok/s | 13,9-16,5 s | 1.816-2.238 MB |
| 2 bits 8K, CPU, LiteRT-LM 0.20.1 (kernel de referencia) | 0,89 tok/s | 0,45 tok/s | 290 s | 2.262 MB |

Mac M4 Pro con LiteRT-LM 0.20.1: el archivo de 4 bits de 8K (256 tokens de entrada, 64 de salida) logra 88,7 tok/s de lectura, 19,75 tok/s de generacion y primer token tras 2,94 s. No se midieron los archivos de 4 bits en el telefono; una exportacion anterior de 4 bits para GPU agoto la memoria en ese dispositivo de 6 GB.

## Requisitos de hardware

- VRAM/RAM estimada en inferencia: 1.816-2.238 MB de pico en telefono con el archivo de 2 bits; 1,46 GB de pico en Mac con el de 4 bits; 1,93 GB en Mac con el de 2 bits sobre el kernel de referencia.
- Teléfonos compatibles: medido en Samsung Galaxy S21 FE (Snapdragon 888, 6 GB). Los archivos de 4 bits no se pudieron ejecutar en GPU en 6 GB de RAM.
- Escritorio: medido en Mac M4 Pro; la CLI funciona en CPU con LiteRT-LM 0.20.x.
- GPU: los archivos de 2 bits requieren LiteRT en `921d2892`/`8f4773ce` o posterior para ejecutar en GPU; los de 4 bits funcionan con LiteRT-LM publicado.
- Opciones de despliegue: CLI de LiteRT-LM (`pip install litert-lm`), API Kotlin para Android, o LiteRT-LM compilado desde fuentes con `enable_blockwise_quantization` y flag `--enable_ynnpack=true`.
- Cache de primer arranque: XNNPACK escribe un cache de pesos reempaquetados de 2,19 GB junto al archivo de 4 bits; si la carpeta no es escribible, hay que indicar una carpeta de cache al runtime.
- Throughput: 85,6 tok/s de prompt y 9,4 tok/s de generacion en GPU movil (2 bits, 4K); 88,7/19,75 tok/s en CPU de M4 Pro (4 bits, 8K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 4B litertlm (esta ficha) | 4B | 4K u 8K segun archivo | GSM8K 73,0; IFEval 79,0; MMLU-Pro 43,0; ARC-C 84,0 (pack MLX) | Apache 2.0 | Hugging Face, formato .litertlm |
| Ternary Bonsai 2 4B (pack MLX, prism-ml) | 4B | no disponible en la informacion | Mismos pesos y mismas puntuaciones | Apache 2.0 | Hugging Face, MLX |
| Qwen3.5-4B (Alibaba Cloud) | 4B | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada a Prism ML ni a Google; el conversor no se ha publicado.
- No incluye la parte de vision del pack original ni el cabezal MTP para decodificacion especulativa.
- El modo de thinking esta activado por defecto; para aplicaciones de baja latencia debe desactivarse explicitamente.
- Con LiteRT-LM publicado en diciembre de 2026 (0.20.x), los archivos de 2 bits usan un kernel de referencia muy lento (0,89 tok/s de lectura, 290 s hasta el primer token en telefono); para su uso rapido hace falta compilar LiteRT-LM desde fuentes.
- El camino de CPU de LiteRT-LM convierte activaciones a 8 bits en tiempo de ejecucion, por lo que las respuestas pueden diferir ligeramente de las medidas en MLX.
- Memoria: los archivos de 4 bits para GPU agotaron la memoria en un telefono de 6 GB; en dispositivos con poca RAM no son viables en GPU.
- Cache de primer arranque de 2,19 GB adicionales para archivos de 4 bits; hay que prever espacio y permisos de escritura.
- Idiomas y sesgos: no hay informacion disponible sobre idiomas soportados ni evaluaciones de sesgo.
- Riesgo de alucinacion: propio de modelos de 4B; las puntuaciones de MMLU-Pro (43,0) indican un conocimiento general limitado que conviene tener en cuenta en produccion.
- Licencia Apache 2.0 permite uso comercial y modificacion, con las obligaciones habituales de atribucion y conservacion de avisos (los archivos incluyen un fichero `NOTICE`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lef7/Ternary-Bonsai-2-4B-litertlm
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Repositorio companion de evaluacion `Ternary-Bonsai-2-4B-Looped`: mencionado en la model card (no se proporciona URL)
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Checksums: fichero `SHA256SUMS` en el repositorio
- Licencias y créditos: fichero `NOTICE` en el repositorio
