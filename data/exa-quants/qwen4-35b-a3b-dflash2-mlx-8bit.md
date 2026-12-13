# exa-quants/Qwen4-35B-A3B-Dflash2-MLX-8bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-8bit es una cuantización en 8 bits del drafter DFlash 2 de Inco AI para el modelo Qwen4-35B-A3B, empaquetada por exa-quants en formato MLX para su uso con el motor oMLX sobre Apple Silicon. No es un modelo generativo autónomo: es un modelo auxiliar de decodificación especulativa que predice los próximos 7 tokens de golpe para que el modelo objetivo (Qwen4-35B-A3B y sus variantes cuantizadas oQ8e, oQ6e, oQ5e, oQ4e) los verifique en una sola pasada. El resultado es una aceleración de la inferencia sin alterar la salida: las respuestas son idénticas a las que produciría el modelo objetivo en solitario.

El checkpoint contiene 395.158.784 parámetros reales según los safetensors del repositorio (1,1 GB de tamaño total), con los 47 tensores de capas lineales cuantizados en affine 8-bit con group size 64 y los codebooks del selector de candidatos (2 × 248.320 × 256) mantenidos en BF16. La arquitectura subyacente es un drafter especializado con mecanismo de selección de candidatos y proyecciones convolucionales, entrenado originalmente por RadixArk y refinado por Inco AI con datos de contexto largo.

Su relevancia es práctica: permite reducir el tiempo de decodificación entre un 30 % y un 70 % en un M3 Ultra según la configuración y el tipo de prompt, manteniendo exactitud bit a bit respecto al modelo base. Está pensado exclusivamente para oMLX 0.8.6 o superior y mlx-vlm, no para vLLM, llama.cpp ni despliegues CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa (DFlash 2) con selector de candidatos y proyecciones convolucionales; 47 capas lineales |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es un MoE; el modelo objetivo Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | no disponible (entrenado con datos de contexto largo; probado con prompts de hasta 124.776 tokens en el modelo objetivo) |
| Tipos de cuantizacion | Affine 8-bit, group size 64, en todas las capas lineales; codebooks del selector y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa, no un transformer generativo estándar. Su función es predecir 7 tokens candidatos por paso, que el modelo objetivo Qwen4-35B-A3B verifica en una única pasada y acepta o descarta. La arquitectura incluye 47 capas lineales (proyecciones `fc`, atención q/k/v/o, MLP gate/up/down, proyecciones del kernel convolucional y proyección del selector) más dos codebooks de selección de candidatos de dimensión 2 × 248.320 × 256, mantenidos en BF16. Esta estructura de selector es la que permite el muestreo de candidatos múltiples característico de DFlash 2.

Los pesos originales proceden de RadixArk/Qwen4-35B-A3B-Dflash2 y fueron refinados por Inco AI con entrenamiento adicional sobre datos de contexto largo, publicados bajo Apache 2.0. El drafter se entrenó sobre el Qwen4-35B-A3B original; emparejarlo con fine-tunes (como las variantes uncensored de exa-quants) funciona, pero la tasa de aceptación puede ser inferior. La cuantización la realiza exa-quants replicando exactamente el layout que oMLX genera al cuantizar el drafter en tiempo de carga, pero guardado de antemano para evitar ese coste.

## Capacidades

- Predicción especulativa de los próximos 7 tokens para el modelo objetivo Qwen4-35B-A3B y sus variantes cuantizadas.
- Aceleración de la decodificación sin alterar la salida: respuestas idénticas palabra por palabra al modelo objetivo en solitario.
- Compatibilidad con las variantes oQ8e, oQ6e, oQ5e y oQ4e (y sus equivalentes oQh) del modelo objetivo.
- Funcionamiento con prompts de contexto largo (probado con 124.776 tokens de código Swift en una tarea de revisión).
- Soporte de cuantización del KV cache del modelo objetivo (affine 8-bit) y de PLE SSD offload.
- Integración con oMLX 0.8.6 o superior y con mlx-vlm.
- No soporta tool calling, agentes, visión ni audio por sí mismo: esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleración de asistentes de código en local sobre Apple Silicon: con un Mac Studio M3 Ultra, el drafter eleva la decodificación de 100 a 156 tok/s en prompts cortos con oQ8e, lo que reduce la latencia percibida al autocompletar bloques de código.
- Revisión de código sobre repositorios grandes: con prompts de 125K tokens, la velocidad de decodificación sube de 70 a 96 tok/s (oQ8e) o de 75 a 114 tok/s (oQ4e), lo que hace viable procesar ficheros completos en una sola pasada.
- Servicio multiusuario ligero en estación de trabajo: con 2 peticiones concurrentes, DFlash alcanza 187 tok/s combinados frente a 144 sin especulación en oQ8e, útil para equipos pequeños que comparten un Mac Studio.
- Razonamiento matemático interactivo: según la model card, los prompts de matemáticas son los que más se benefician de la especulación, lo que acelera iteraciones de resolución paso a paso.
- Despliegue de modelos uncensored en local: se empareja con las variantes oQ8e/oQ4e uncensored de exa-quants para entornos de investigación que requieren menos filtrado y baja latencia.
- Prototipado con mlx-vlm: al ser compatible con mlx-vlm, sirve para acelerar pipelines multimodales que usen Qwen4-35B-A3B como motor de texto.
- Evaluación comparativa de métodos de especulación: permite medir DFlash frente al MTP integrado en oMLX con las mismas condiciones de KV cache y offload.

## Benchmarks y rendimiento

Datos de la model card medidos en oMLX 0.8.6rc1 sobre M3 Ultra, greedy, KV cache en affine 8-bit y PLE SSD offload activado. Cada cifra promedia dos rondas en órdenes opuestos. La salida es idéntica en todas las configuraciones.

Un solo request, prompts cortos (3 prompts de 512 tokens: código, explicación, matemáticas):

| Configuracion | oQ8e (tok/s) | oQ4e (tok/s) |
|---|---:|---:|
| Sin especulación | 100 (1,0x) | 109 (1,0x) |
| MTP integrado | 155 (1,55x) | 167 (1,53x) |
| DFlash, drafter BF16 | 156 (1,56x) | 177 (1,62x) |
| DFlash, drafter 8-bit (este checkpoint) | 156 (1,56x) | 183 (1,68x) |
| DFlash, drafter 6-bit | 160 (1,60x) | 185 (1,70x) |
| DFlash, drafter 5-bit | 160 (1,60x) | 178 (1,63x) |
| DFlash, drafter 4-bit | 158 (1,58x) | 184 (1,68x) |

Un solo request, prompt de 124.776 tokens (revisión de código Swift, 1.024 tokens de salida, solo decodificación):

| Configuracion | oQ8e (tok/s) | oQ4e (tok/s) |
|---|---:|---:|
| Sin especulación | 70 (1,0x) | 75 (1,0x) |
| MTP integrado | 91 (1,30x) | 110 (1,47x) |
| DFlash, drafter 8-bit | 96 (1,37x) | 114 (1,52x) |
| DFlash, drafter 6-bit | 96 (1,38x) | 115 (1,54x) |

Varios requests concurrentes, salida combinada en tok/s (prompts de 512 tokens):

| Configuracion | oQ8e, 2 req. | oQ8e, 4 req. | oQ4e, 2 req. | oQ4e, 4 req. |
|---|---:|---:|---:|---:|
| Sin especulación | 144 (1,00x) | 210 (1,00x) | 167 (1,00x) | 241 (1,00x) |
| MTP integrado | 173 (1,20x) | 210 (1,00x) | 189 (1,13x) | 235 (0,97x) |
| DFlash, drafter 8-bit | 187 (1,30x) | 207 (0,99x) | 201 (1,20x) | 241 (1,00x) |
| DFlash, drafter 6-bit | 189 (1,31x) | 217 (1,03x) | 203 (1,22x) | 240 (1,00x) |

Observaciones de la model card: DFlash es la opción más rápida sobre oQ4e y empata con el MTP integrado sobre oQ8e con un solo request; con dos requests lidera en ambos casos; con cuatro el GPU ya está saturado y ninguna especulación aporta. Las diferencias entre niveles de cuantización del drafter están dentro del ruido entre ejecuciones. El drafter reentrenado por Inco y el original de RadixArk rinden igual en este prompt. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque el modelo no genera respuestas propias: su calidad se mide por la tasa de aceptación del modelo objetivo.

## Requisitos de hardware

- VRAM/espacio: el repo ocupa 1,1 GB en disco; el checkpoint cuantizado pesa 539 MB (BF16 original: 790 MB). Los codebooks del selector (254 MB) permanecen en BF16, por lo que el tamaño apenas baja entre niveles de cuantización.
- Memoria unificada: requiere Apple Silicon (MLX). No funciona en GPU NVIDIA ni AMD.
- GPU recomendadas: M3 Ultra es la plataforma de referencia de los benchmarks; cualquier chip de la familia M con memoria suficiente para el modelo objetivo (35B-A3B) más el drafter.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere Mac con memoria unificada. El drafter en sí es pequeño (539 MB), pero debe convivir con el modelo objetivo.
- Opciones de despliegue: oMLX 0.8.6 o superior (soporte DFlash2) y mlx-vlm. No compatible con vLLM, llama.cpp, Ollama ni TGI. El motor Splash de Inco descarga su propio drafter y no usa estos pesos.
- Latencia y throughput: en M3 Ultra, 156 tok/s con oQ8e y 183 tok/s con oQ4e en prompts cortos; 96 tok/s con oQ8e y 114 tok/s con oQ4e en prompts de 125K tokens; 187 tok/s combinados con 2 requests en oQ8e.
- Configuración en oMLX: descargar el repo junto al modelo objetivo, desactivar MTP (oMLX ejecuta un solo método de especulación a la vez), activar DFlash, apuntar al drafter y dejar la cuantización del drafter desactivada (ya está cuantizado).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Cuantizacion | Licencia | Plataforma |
|---|---|---:|---|---|---|
| exa-quants/Qwen4-35B-A3B-Dflash2-MLX-8bit (este) | Drafter DFlash 2 | 395 M | Affine 8-bit, group 64 | Apache 2.0 | MLX / oMLX / mlx-vlm |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter DFlash 2 | no disponible | BF16 | Apache 2.0 | MLX (oMLX, Splash) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash 2 | no disponible | BF16 | no disponible | MLX |
| MTP integrado en oMLX | Especulación nativa del objetivo | no disponible | no aplica | no disponible | MLX / oMLX |

En rendimiento, el drafter 8-bit de este repo iguala o supera ligeramente al BF16 en oQ8e (156 frente a 156 tok/s) y en oQ4e (183 frente a 177 tok/s) con prompts cortos, y al MTP integrado en casi todas las configuraciones salvo con 4 requests concurrentes, donde empata. Frente al drafter original de RadixArk, el reentrenamiento de Inco no muestra diferencias medibles en el prompt de revisión de código.

## Limitaciones y advertencias

- No es un modelo generativo: no produce respuestas por sí mismo, solo acelera al modelo objetivo. No puede usarse sin Qwen4-35B-A3B o una de sus variantes cuantizadas.
- Exclusivo de Apple Silicon y MLX: requiere oMLX 0.8.6 o superior o mlx-vlm. No hay soporte para CUDA, ROCm ni otros runtimes.
- La tasa de aceptación puede bajar al emparejarlo con fine-tunes del modelo original (por ejemplo, las variantes uncensored), lo que reduce la aceleración efectiva.
- Con 4 requests concurrentes el GPU se satura y la especulación deja de aportar ganancia (0,99x–1,01x).
- Las diferencias entre niveles de cuantización del drafter (4, 5, 6, 8 bits) están dentro del ruido entre ejecuciones; no hay motivo para preferir uno por precisión.
- No se han publicado datos de sesgos, alucinación ni cobertura idiomática del drafter; la calidad final depende íntegramente del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene sus propias condiciones que deben verificarse por separado.
- La fecha de creación del repo (2026-12-07) y la actualización del 2026-12-10 indican que los pesos cambiaron; es necesario volver a descargar si se tiene una copia anterior.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Dflash2-MLX-8bit
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor oMLX: https://github.com/jundot/omlx
- Motor Splash de Inco AI: https://github.com/incoai/splash
- Variante oQ8e del objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Variante oQ6e del objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Variante oQ5e del objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Variante oQ4e del objetivo: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
