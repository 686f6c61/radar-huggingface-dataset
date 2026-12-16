# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX

## Resumen

Este repositorio contiene una conversion a MLX del drafter de decodificacion especulativa LiLiCorr de NVIDIA, disenado para acelerar Nemotron 3.5 Bolt 74B-A9B en Apple silicon. No es un modelo generativo autonomo: es un predictor ligero (1,11B parametros) que propone bloques de 8 tokens que el modelo objetivo verifica en una sola pasada. El resultado, segun el autor, son exactamente las mismas respuestas que ejecutando Bolt solo, pero con mayor velocidad.

La conversion es bit a bit identica en pesos al checkpoint original de NVIDIA en formato ModelOpt NVFP4: no se ha recuantizado nada. El unico trabajo realizado ha sido renombrar y reetiquetar tensores para adaptarlos al layout nativo de MLX (`nvfp4`: valores E2M1 de 4 bits, una escala E4M3 por cada 16 pesos y una escala FP32 por tensor). El repositorio ocupa 962 MB y contiene 179 tensores verificados byte a byte.

La relevancia practica es que permite desplegar el drafter en motores MLX (como mlx-vlm) que soporten LiLiCorr, sin necesidad de convertir el checkpoint en tiempo de carga. El modelo base fue entrenado por NVIDIA contra el objetivo de 24 GB (2 bits, quantization-aware training) y lee los hidden states de las capas 1, 18, 35, 51, 68 y 85 del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas GQA con sliding window de 1.024 tokens, attention sinks, convoluciones dinamicas agrupadas y cabeza LiLiCorr de 2 capas |
| Parametros totales | 1,11B (drafter); el objetivo Nemotron 3.5 Bolt 74B-A9B tiene 74B totales y 9B activos |
| Parametros activos | No aplica al drafter (denso). El objetivo es MoE con 9B activos |
| Longitud de contexto | 1.024 tokens de ventana deslizante en el drafter; la del objetivo no se especifica en la informacion disponible |
| Tipos de cuantizacion | NVFP4 (4 bits E2M1, grupo 16, escala E4M3 por bloque y FP32 por tensor) en 25 lineales; BF16 en atencion, convoluciones, cabezas y normas |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo original) |
| Formato de pesos | MLX safetensors con `config.json` que incluye la entrada `quantization` nativa de MLX (`nvfp4`, grupo 16) |

## Arquitectura y entrenamiento

El drafter consta de cinco capas densas con atencion GQA, ventana deslizante de 1.024 tokens, attention sinks y convoluciones dinamicas agrupadas. Lee los hidden states de las capas 1, 18, 35, 51, 68 y 85 del modelo objetivo y propone bloques de 8 tokens. Una cabeza LiLiCorr de dos capas correlaciona los 8 candidatos top en cada posicion para seleccionar una trayectoria coherente, en lugar de muestrear cada token de forma independiente.

NVIDIA entreno este drafter contra el objetivo de 24 GB (2 bits, quantization-aware training) y lo publico en formato ModelOpt NVFP4. La conversion a MLX no altera los pesos: los bytes empaquetados FP4 se almacenan como `uint32` en lugar de `uint8`, las escalas de bloque E4M3 pasan a `uint8` bajo la clave `scales` en lugar de `weight_scale`, y la escala FP32 del tensor conserva la clave `weight_scale_2`. El autor verifico que los 179 tensores mantienen sus bytes exactos y que la dequantizacion `nvfp4` de MLX coincide sin diferencia con un decodificador independiente del formato de NVIDIA. El metodo LiLiCorr se describe en el paper arXiv:2608.20530.

## Capacidades

- Decodificacion especulativa: propone bloques de 8 tokens que el modelo objetivo verifica en una pasada.
- Coherencia de trayectoria mediante la cabeza LiLiCorr de dos capas, que selecciona entre los 8 candidatos top por posicion.
- Compatibilidad con objetivos Nemotron 3.5 Bolt 74B-A9B en motores MLX que soporten drafters LiLiCorr.
- Emparejamiento con cuantizaciones derivadas del release BF16, aunque la tasa de aceptacion puede diferir.
- No genera texto de forma autonoma: requiere siempre un modelo objetivo.
- No dispone de tool calling, vision, audio ni modo de razonamiento propios; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en Apple silicon: integrar el drafter en mlx-vlm junto a un objetivo Nemotron 3.5 Bolt 74B-A9B para reducir la latencia de generacion manteniendo respuestas identicas al modelo solo.
- Servidores de desarrollo en Mac Studio o MacBook Pro con memoria unificada: el drafter anade solo 962 MB al espacio ocupado por el objetivo, lo que permite acelerar la decodificacion sin cambiar de hardware.
- Evaluacion de pipelines de decodificacion especulativa: usar el repositorio para comparar tasas de aceptacion entre el objetivo de 24 GB (2 bits) y cuantizaciones derivadas del BF16.
- Prototipado de motores MLX: servir como caso de prueba para validar la implementacion de `nvfp4` y de drafters LiLiCorr en motores propios, dado que los pesos estan verificados byte a byte.
- Despliegue en entornos con requisitos de reproducibilidad: al no haberse recuantizado, los pesos coinciden exactamente con el checkpoint de NVIDIA, lo que simplifica la auditoria de resultados.
- Investigacion sobre decodificacion especulativa: el par drafter-objetivo permite medir el impacto de la ventana deslizante de 1.024 tokens y de las convoluciones dinamicas agrupadas en la tasa de aceptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la velocidad no se midio para este release.

## Requisitos de hardware

- VRAM del drafter: 962 MB en disco; en memoria, aproximadamente 1 GB para los pesos mas el overhead de ejecucion.
- VRAM total: debe sumarse al modelo objetivo Nemotron 3.5 Bolt 74B-A9B (74B parametros totales, 9B activos). El objetivo de 24 GB en 2 bits esta pensado para equipos con memoria unificada de al menos 24 GB.
- GPU recomendadas: Apple silicon con memoria unificada suficiente para el objetivo (Mac Studio, MacBook Pro con Apple silicon de gama alta). No aplica a GPU NVIDIA porque el formato es MLX.
- Cabe en consumer GPU: no en el sentido habitual; requiere Apple silicon con memoria unificada amplia para alojar el objetivo.
- Opciones de despliegue: motores MLX que soporten LiLiCorr (por ejemplo, mlx-vlm). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no usan el layout MLX.
- Latencia y throughput: no disponibles; el autor no midio la aceleracion de este release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX | 1,11B (drafter) | 1.024 tokens (ventana) | Drafter especulativo en MLX | OpenMDW-1.1 | Hugging Face, MLX |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr | No disponible | 1.024 tokens (ventana) | Drafter especulativo original en ModelOpt NVFP4 | OpenMDW-1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74B totales / 9B activos (objetivo) | No disponible | Modelo objetivo en BF16 | OpenMDW-1.1 | Hugging Face |

La diferencia clave frente al checkpoint original de NVIDIA es el formato: el original usa ModelOpt NVFP4 y este usa el layout nativo de MLX, con pesos identicos. Frente al objetivo BF16, este repositorio no es un sustituto sino un complemento para acelerar la decodificacion.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un objetivo Nemotron 3.5 Bolt 74B-A9B emparejado no puede generar texto.
- La tasa de aceptacion puede diferir cuando se empareja con cuantizaciones derivadas del BF16 en lugar del objetivo de 24 GB para el que fue entrenado.
- La ventana de atencion del drafter es de solo 1.024 tokens, lo que limita el contexto que puede aprovechar para proponer tokens.
- La licencia OpenMDW-1.1 impone condiciones que deben revisarse antes de uso comercial; el texto esta incluido en el repositorio.
- El rendimiento real (aceleracion, throughput, latencia) no ha sido medido ni publicado para este release.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento en produccion.
- El recuento de parametros no esta verificado por la plataforma; el dato de 1,11B procede de la model card del autor.
- Al ser un formato MLX, no es portable a ecosistemas CUDA sin reconversion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Modelo base (drafter original de NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr
- Modelo objetivo en BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Paper LiLiCorr: https://arxiv.org/abs/2608.20530
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
