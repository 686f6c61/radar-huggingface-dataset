# exalandru/Qwen4-35B-A3B-Dflash2-MLX-4bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-4bit es un modelo borrador (drafter) para decodificación especulativa, no un modelo generativo autónomo. Lo publica el usuario exalandru como cuantización MLX 4-bit del drafter original RadixArk/Qwen4-35B-A3B-Dflash2, que RadixArk desarrolló como acelerador para el modelo objetivo Qwen4-35B-A3B. Su función es proponer bloques de 8 tokens (un ancla más 7 propuestas) que el modelo grande verifica en una sola pasada, manteniendo exactamente las mismas respuestas que la inferencia sin especulación pero con mayor velocidad.

Arquitectónicamente es un transformer pequeño de 5 capas con atención GQA de ventana deslizante, 395 millones de parámetros y 47 capas lineales, que lee las activaciones de las capas 19, 23, 27, 31 y 35 del modelo objetivo y reutiliza sus embeddings, cabeza de salida y tokenizador. Esta versión concreta está cuantizada en affine 4-bit con grupo de 64 y ocupa 405 MB (frente a 790 MB en BF16), pensada para ejecutarse junto al objetivo en oMLX 0.8.6 o superior sobre Apple Silicon.

Su relevancia es práctica: permite acelerar entre 1,3x y 2,9x la decodificación de Qwen4-35B-A3B en hardware Apple sin alterar la salida, con un coste de memoria reducido. No es un modelo para usar de forma independiente: requiere siempre un modelo objetivo compatible y el runtime oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter DFlash2: 5 capas GQA de ventana deslizante, 47 capas lineales, selector de candidatos con codebooks |
| Parametros totales | 395.158.784 (395M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda la del modelo objetivo) |
| Tipos de cuantizacion | Affine 4-bit con grupo de 64 en todas las capas lineales; codebooks del selector, normas y kernels base en BF16 |
| Idiomas soportados | No disponibles (hereda los del modelo objetivo Qwen4-35B-A3B) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería mlx) |
| Tamano del repo | 0,4 GB |
| Modelo base | RadixArk/Qwen4-35B-A3B-Dflash2 (revision cb9d9b21) |
| Runtime requerido | oMLX 0.8.6 o superior (soporte DFlash2) |
| Longitud de propuesta | Bloques de 8 tokens (1 ancla + 7 propuestas) |

## Arquitectura y entrenamiento

El drafter es un transformer compacto de 5 capas con atención GQA de ventana deslizante que consume las activaciones internas del modelo objetivo en las capas 19, 23, 27, 31 y 35, y reutiliza sus embeddings, cabeza de salida y tokenizador. En cada paso propone un bloque de 8 tokens que el modelo grande verifica en una sola pasada, aceptando los que coinciden con su propia distribución. Incluye un mecanismo de selección de candidatos basado en dos codebooks de 248.320 × 256 entradas que se mantienen en BF16 (254 MB del total), lo que explica que el tamaño apenas se reduzca al bajar el nivel de cuantización.

El entrenamiento se realizó, según la model card, sobre el Qwen4-35B-A3B original. RadixArk reporta una longitud media de aceptación de 4,35 tokens por paso de verificación con T=1,0 y 4,66 en modo greedy, medida sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench en SGLang. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Esta versión MLX 4-bit es una cuantización del checkpoint original, no un reentrenamiento.

## Capacidades

- Generación de propuestas especulativas: predice bloques de 8 tokens para que el modelo objetivo los verifique, sin producir respuestas por sí mismo.
- Aceleración de decodificación: incrementa el throughput del objetivo entre 1,3x y 2,9x según el tipo de prompt (mayor ganancia en matemáticas, menor en prosa).
- Compatibilidad con múltiples cuantizaciones del objetivo: oQ4h, oQ5h, oQ6h, oQ8h y sus equivalentes oQe.
- Reutilización de embeddings y tokenizador del objetivo, lo que garantiza coherencia de vocabulario.
- Funcionamiento en modo greedy y con temperatura, con tasas de aceptación distintas (4,66 frente a 4,35 tokens por paso).
- No soporta tool calling, agentes, visión, audio ni modo thinking de forma nativa; esas capacidades dependen exclusivamente del modelo objetivo.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: desplegar Qwen4-35B-A3B con oMLX y este drafter para reducir la latencia de decodificación en Macs con memoria unificada, aprovechando que el drafter solo ocupa 405 MB adicionales.
- Generación de código asistida en local: los mayores incrementos de velocidad (hasta 2,9x en matemáticas y ganancias notables en código) benefician a asistentes de programación que ejecutan HumanEval-style sobre el modelo objetivo.
- Razonamiento matemático interactivo: con prompts de tipo GSM8K o MATH-500 el drafter alcanza sus mejores tasas de aceptación, por lo que es adecuado para entornos de resolución de problemas paso a paso.
- Servicio de chat multi-turno en estación de trabajo: al mantener exactamente las mismas respuestas que el objetivo, se puede usar en producción interna donde la fidelidad de salida es crítica y solo se busca mejorar el tiempo de respuesta.
- Evaluación comparativa de configuraciones de cuantización: permite medir el impacto de oQ4h, oQ6h y oQ8h con y sin especulación usando la misma configuración de KV cache en 8-bit affine.
- Prototipado de pipelines de decodificación especulativa: sirve como referencia para estudiar el comportamiento de DFlash2 frente al MTP integrado del objetivo, ya que oMLX solo permite un método de especulación a la vez.

## Benchmarks y rendimiento

Rendimiento de decodificación medido en oMLX 0.8.6rc1 sobre Apple Silicon, petición única, greedy, 3 prompts (código, explicación, matemáticas), media de tok/s sobre 448 tokens, KV cache en affine 8-bit y PLE SSD offload activado:

| Configuracion | oQ8e | oQ8h | oQ6e | oQ6h | oQ4e | oQ4h |
|---|---:|---:|---:|---:|---:|---:|
| Sin especulacion | 97 (1,0x) | 64 (1,0x) | 90 (1,0x) | 81 (1,0x) | 109 (1,0x) | 85 (1,0x) |
| MTP integrado | 130 (1,35x) | 99 (1,55x) | 122 (1,35x) | 112 (1,4x) | 157 (1,45x) | 129 (1,5x) |
| DFlash, drafter BF16 | 151 (1,55x) | 117 (1,8x) | 145 (1,6x) | 140 (1,7x) | 179 (1,65x) | 156 (1,8x) |
| DFlash, drafter 8-bit | 155 (1,6x) | 132 (2,1x) | 154 (1,7x) | 148 (1,8x) | 177 (1,6x) | 157 (1,85x) |
| DFlash, drafter 6-bit | 158 (1,6x) | 139 (2,2x) | 166 (1,85x) | 139 (1,7x) | 176 (1,6x) | 154 (1,8x) |
| DFlash, drafter 5-bit | 163 (1,7x) | 140 (2,2x) | 165 (1,8x) | 134 (1,65x) | 178 (1,65x) | 157 (1,85x) |
| DFlash, drafter 4-bit | 162 (1,65x) | 143 (2,2x) | 169 (1,85x) | 135 (1,65x) | 175 (1,6x) | 158 (1,85x) |

Las diferencias entre niveles de cuantización del drafter quedan dentro del ruido entre ejecuciones. Las ganancias dependen del prompt: aproximadamente 1,3x en prosa y hasta 2,9x en matemáticas. DFlash acelera más los objetivos oQh que los oQe a 8 y 4 bits (2,1x frente a 1,6x y 1,8x frente a 1,6x), aunque los oQe siguen siendo más rápidos en términos absolutos en todos los niveles. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este drafter en la información disponible; la tasa de aceptación reportada por RadixArk es de 4,35 tokens por paso (4,66 en greedy).

## Requisitos de hardware

- VRAM o memoria unificada adicional: 405 MB para el drafter en 4-bit, más el espacio del modelo objetivo Qwen4-35B-A3B (no especificado en la información disponible).
- Hardware objetivo: Apple Silicon con memoria unificada; el runtime oMLX solo está documentado para esta plataforma.
- GPU recomendadas: no aplica a GPU NVIDIA o AMD en la información disponible; el formato MLX está orientado a chips Apple (series M).
- Cabe en GPU de consumo: sí en el sentido de que el drafter es pequeño, pero el modelo objetivo de 35B-A3B condiciona el requisito real de memoria.
- Opciones de despliegue: oMLX 0.8.6 o superior con soporte DFlash2; requiere desactivar MTP y la cuantización del drafter en el cargador.
- Latencia y throughput: entre 135 y 169 tok/s según configuración en las pruebas del autor; ganancias de 1,3x a 2,9x sobre la inferencia sin especulación.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-MLX-4bit (este) | 395M | Drafter DFlash2, MLX 4-bit | No disponible | No disponible | Hugging Face (exalandru) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395M | Drafter DFlash2, BF16 | No disponible | No disponible | Hugging Face (RadixArk) |
| MTP integrado de Qwen4-35B-A3B | No disponible | Especulación multi-token nativa | No disponible | No disponible | Integrado en el objetivo |
| DFlash en 8, 6 y 5 bits | 395M | Variantes de cuantización del mismo drafter | No disponible | No disponible | Referenciadas en la model card |

La comparativa relevante es frente al MTP integrado del objetivo y frente a los otros niveles de cuantización del drafter: DFlash supera al MTP en todas las configuraciones (por ejemplo, 2,2x frente a 1,55x en oQ8h), y las diferencias entre niveles de bits del drafter son menores que el ruido de ejecución.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un modelo objetivo Qwen4-35B-A3B y el runtime oMLX 0.8.6 o superior no produce salidas útiles.
- Solo funciona en Apple Silicon a través de MLX; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- oMLX ejecuta un solo método de especulación a la vez: es obligatorio desactivar MTP en el objetivo para usar DFlash.
- No se debe activar la cuantización del drafter en el cargador, porque el checkpoint ya está cuantizado en 4-bit.
- El drafter se entrenó sobre el Qwen4-35B-A3B original; con fine-tunes (como las versiones uncensored oQh) la tasa de aceptación puede ser inferior a las cifras de RadixArk.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; conviene verificar la licencia del modelo base antes de desplegarlo en producción.
- Los idiomas soportados no están documentados y dependen enteramente del objetivo.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo, ya que el drafter no genera contenido propio y sus propuestas se verifican.
- Las cifras de velocidad proceden de una sola ejecución por configuración y de tres prompts, por lo que deben tomarse como orientativas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-4bit
- Modelo base (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime oMLX: https://github.com/jundot/omlx
- Objetivo oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Objetivo oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Objetivo oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Objetivo oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
