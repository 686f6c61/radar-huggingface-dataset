# htrung/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-6bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-6bit es una cuantizacion en 6 bits (formato MLX) del checkpoint Heretic de Nemotron-Labs-Cascade-3-30B-A3B, un modelo de lenguaje de NVIDIA con arquitectura hibrida Mamba-2 + MoE + atencion. El modelo base emplea 31,58B parametros totales con aproximadamente 3B activos por token, 52 capas y una ventana de contexto configurada de hasta 1.048.576 tokens. La variante "Heretic" es una edicion de abliteracion direccional realizada por joshuaswarren, y este repositorio es unicamente una conversion de formato realizada por el usuario htrung con mlx-lm 0.32.2, sin reentrenamiento ni ediciones adicionales de pesos.

La relevancia de esta ficha radica en que ofrece una version cuantizada a 6 bits (group size 64) pensada para ejecucion local en Apple Silicon mediante MLX, con un peso en disco de aproximadamente 25,7 GB. Es una pieza practica para desarrolladores que quieran ejecutar un modelo MoE de 30B en un Mac con 32 GB o mas de memoria unificada, manteniendo una fidelidad cercana al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE + atencion (52 capas, `nemotron_h`) |
| Parametros totales | 31,58B |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (configurada en el modelo base) |
| Tipos de cuantizacion | 6 bits affine, group size 64 (MLX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors en formato MLX (repo de 25,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que combina capas Mamba-2 (state space model) con capas de mezcla de expertos (MoE) y atencion, organizado en 52 capas. Esta combinacion busca reducir el coste computacional del contexto largo frente a un transformer denso puro, manteniendo la capacidad de razonamiento y generacion del modelo. El modelo activa aproximadamente 3B de los 31,58B parametros por token, lo que explica su eficiencia en inferencia.

No se dispone de informacion detallada en la model card sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre el proceso de alineacion (RLHF/DPO). La edicion "Heretic" es una abliteracion direccional aplicada por joshuaswarren sobre el checkpoint original de NVIDIA, orientada a modificar el comportamiento de rechazo del modelo. La cuantizacion de este repositorio se realizo con `mlx_lm convert -q --q-bits 6 --q-group-size 64` y no introduce entrenamiento adicional.

## Capacidades

- Generacion de texto en ingles con modo conversacional.
- Modo de razonamiento (thinking) activado por defecto en la plantilla de chat, que consume unos cientos de tokens de razonamiento antes de respuestas cortas; puede desactivarse mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Razonamiento multi-paso y respuestas conversacionales.
- Capacidad de contexto largo (hasta 1.048.576 tokens configurados en el modelo base).
- Ejecucion local en Apple Silicon mediante MLX.
- Comportamiento "abliterated" heredado del checkpoint fuente (sin evaluacion independiente de rechazos en esta conversion).

## Casos de uso

- Ejecucion local en Mac con memoria unificada: con 32 GB o mas, el modelo cuantizado a 6 bits cabe en disco y memoria, permitiendo inferencia offline sin GPU dedicada mediante `mlx_lm.generate` o `mlx_lm.server`.
- Asistente conversacional con razonamiento en ingles: el modo thinking por defecto es adecuado para tareas que requieren planificacion previa, como analisis de problemas o redaccion estructurada.
- Procesamiento de documentos largos: la ventana de contexto de hasta 1.048.576 tokens del modelo base permite resumir o consultar documentos extensos en una sola pasada (sujeto a memoria disponible).
- Servidor local de generacion de texto: `mlx_lm.server` expone una API compatible con OpenAI para integrar el modelo en prototipos y herramientas internas.
- Experimentacion con modelos abliterated: util para investigadores que estudian el efecto de la abliteracion direccional en el comportamiento del modelo, comparando con el checkpoint base de NVIDIA.
- Desarrollo de aplicaciones de texto en ingles en entornos sin acceso a la nube: al ser un modelo MoE de ~3B activos, el coste por token es menor que el de un denso de 30B, lo que favorece el despliegue en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ejecuto ninguna evaluacion de calidad sobre esta cuantizacion ni se revalidaron los benchmarks reportados por NVIDIA para el modelo base.

Rendimiento medido por el autor en un M4 Pro Mac mini (48 GB), el 20 de diciembre de 2026, bajo carga adicional en la maquina (valores considerados como suelo):

| Metrica | Valor |
|---|---|
| Decodificacion | 64,2 tok/s (generacion de 400 tokens) |
| Memoria pico | 25,8 GB (reportada por MLX) |

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 25,7 GB en disco y 25,8 GB de memoria pico reportada por MLX en inferencia.
- Equipos recomendados: Mac con 32 GB de memoria unificada o superior; el autor indica que en 24 GB se use la build de 4 bits.
- Medicion de referencia: M4 Pro Mac mini con 48 GB, 64,2 tok/s de decodificacion.
- No cabe en GPUs consumer de 24 GB en esta cuantizacion de 6 bits; para esas configuraciones se recomienda la version de 4 bits.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server` (libreria mlx-lm). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-6bit (este) | 31,58B totales / ~3B activos | Hasta 1.048.576 tokens (base) | OpenMDW-1.1 | MLX 6-bit, 25,7 GB |
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-4bit | 31,58B totales / ~3B activos | Hasta 1.048.576 tokens (base) | OpenMDW-1.1 | MLX 4-bit, para equipos de 24 GB |
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic (BF16) | 31,58B totales / ~3B activos | Hasta 1.048.576 tokens (base) | OpenMDW-1.1 | BF16, mayor huella de memoria |
| Nemotron-Labs-Cascade-3-30B-A3B (NVIDIA) | 31,58B totales / ~3B activos | Hasta 1.048.576 tokens | OpenMDW-1.1 | Checkpoint original sin abliteracion |

## Limitaciones y advertencias

- No se ejecuto ninguna evaluacion de comportamiento de rechazo sobre esta conversion; el caracter "Heretic / abliterated" proviene del checkpoint fuente y no esta verificado de forma independiente en este repositorio.
- La cuantizacion puede alterar el comportamiento del modelo en cualquier direccion; no hay mediciones de calidad para esta build de 6 bits.
- Las afirmaciones sobre contexto largo y benchmarks de la model card de NVIDIA no se han revalidado en esta conversion.
- El modelo solo declara soporte para ingles.
- La licencia OpenMDW-1.1 exige conservar el texto de la licencia y los avisos de atribucion al redistribuir; debe revisarse antes de uso comercial.
- Este repositorio no es una publicacion de NVIDIA ni de joshuaswarren; es una conversion de formato de terceros.
- El modo thinking activado por defecto incrementa la latencia en respuestas cortas al consumir cientos de tokens de razonamiento.
- Requiere 32 GB o mas de memoria unificada para ejecutarse en esta cuantizacion de 6 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/htrung/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-6bit
- Modelo base (Heretic): https://huggingface.co/joshuaswarren/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build de 4 bits: https://huggingface.co/htrung/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-4bit
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
