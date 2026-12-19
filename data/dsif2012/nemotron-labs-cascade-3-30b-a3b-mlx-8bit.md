# dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, una arquitectura hibrida Mamba-2 + MoE + Attention (tipo `nemotron_h`) de 30.000 millones de parametros totales con 3.000 millones activos por token. El modelo original esta post-entrenado por NVIDIA para tareas de programacion agentica, uso de terminal y flujos de ciberseguridad, y esta cuantizacion la publica el usuario `dsif2012` para ejecucion en Apple Silicon mediante `mlx-lm`.

La relevancia de esta variante radica en que permite ejecutar un modelo de 30B-A3B con ventana de contexto de hasta 1.048.576 tokens en equipos Mac de 48, 64 o 128 GB de memoria unificada, con un peso en disco de 31,27 GiB y un pico de RAM activa de 31,38 GB. El autor reporta 119,6 tokens por segundo en decodificacion sobre un Mac Studio M5 Max de 128 GB, con una carga en frio de 2,33 segundos.

La cuantizacion emplea el esquema estandar affine de `mlx-lm` con `group_size=64`, lo que garantiza compatibilidad con `mlx-lm`, LM Studio MLX, vllm-mlx y oMLX. La licencia es OpenMDW 1.1, heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE + Attention (`nemotron_h`, 52 capas) |
| Parametros totales | 30B (familia 30B-A3B) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (6 capas de atencion, 2 KV heads) |
| Tipos de cuantizacion | MLX 8-bit affine, `group_size=64` (tambien existen variantes oQ8e, oQ6e y oQ4e del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (`other`) |
| Formato de pesos | MLX safetensors (31,27 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida `nemotron_h` de 52 capas que combina capas Mamba-2 (state space model) con capas de mezcla de expertos (MoE) y un numero reducido de capas de atencion (6 capas con 2 KV heads), lo que reduce drasticamente la huella de la cache KV y permite sostener contextos de hasta 1.048.576 tokens. Con 30B parametros totales y 3B activos, el coste computacional por token es el de un modelo de 3B, mientras que la capacidad representacional se acerca a la de un 30B.

NVIDIA realizo un post-entrenamiento orientado a programacion agentica, uso de terminal y ciberseguridad, segun indica la model card del repositorio. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion MLX 8-bit es un proceso de cuantizacion post-entrenamiento (PTQ) con esquema affine y `group_size=64`, sin calibracion por imatrix (a diferencia de las variantes oQ del mismo autor).

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento explicito mediante modo de pensamiento con etiquetas think (`enable_thinking=True`).
- Programacion agentica y uso de terminal, segun el post-entrenamiento del modelo base.
- Flujos de ciberseguridad, segun la model card del autor de la cuantizacion.
- Tool calling / function calling con formato `qwen3_coder`.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1.048.576 tokens, adecuado para tareas sobre repositorios completos o documentos extensos.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion agentica en local: el modelo puede gestionar sesiones multi-paso con tool calling en formato `qwen3_coder` y un contexto de hasta 1M tokens, lo que permite cargar repositorios completos y mantener estado entre iteraciones sin salir del Mac.
- Automatizacion de terminal y operaciones DevOps: el post-entrenamiento en uso de terminal lo hace adecuado para generar y ejecutar comandos de shell en pipelines controlados, con el modelo actuando como planificador de acciones.
- Analisis de seguridad y triaje de vulnerabilidades: el entrenamiento en ciberseguridad permite usarlo como asistente para revisar codigo, interpretar salidas de escaneres y proponer mitigaciones, ejecutandose en local para no exponer datos sensibles.
- Procesamiento de documentos extensos: gracias a la ventana de 1.048.576 tokens y a las 6 capas de atencion con 2 KV heads, es viable resumir o consultar manuales tecnicos, expedientes o bases de codigo de gran tamano en una sola pasada.
- Razonamiento matematico y aritmetico: el autor verifica en la model card una comprobacion aritmetica (`37 * 43 + 19 = 1610`) en modo razonamiento; es util como asistente de calculo y verificacion paso a paso.
- Despliegue en estaciones de trabajo Apple Silicon sin GPU dedicada: al ejecutarse con `mlx-lm` en Mac de 48, 64 o 128 GB, encaja en entornos donde no hay acceso a GPUs NVIDIA pero se requiere un modelo de 30B con contexto muy largo.
- Prototipado de agentes con `vllm-mlx` o LM Studio MLX: la cuantizacion estandar affine permite servir el modelo con la misma API que otros modelos MLX, facilitando pruebas de agentes antes de mover cargas a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de ejecucion en Apple Silicon:

| Metrica | Valor | Hardware |
|---|---|---|
| Carga en frio | 2,33 s | Mac Studio M5 Max (128 GB) |
| Velocidad de decodificacion | 119,6 tok/s | Mac Studio M5 Max (128 GB) |
| Tamano en disco | 31,27 GiB | — |
| RAM activa | 31,26 GB (pico 31,38 GB) | — |
| Comprobacion aritmetica (`37 * 43 + 19 = 1610`) | PASS | Mac Studio M5 Max (128 GB) |

## Requisitos de hardware

- VRAM / RAM unificada estimada: 31,26 GB activos con pico de 31,38 GB para la cuantizacion 8-bit.
- Hardware objetivo declarado: Mac de 48, 64 o 128 GB de memoria unificada (Apple Silicon).
- No cabe en GPUs de consumo con 8, 12, 16 o 24 GB de VRAM en su variante 8-bit; para 24 o 32 GB el autor ofrece la variante oQ4e.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), LM Studio MLX, `vllm-mlx` y oMLX.
- Rendimiento reportado: 119,6 tok/s de decodificacion y 2,33 s de carga en frio sobre Mac Studio M5 Max de 128 GB.
- No se dispone de datos de latencia ni throughput en GPUs NVIDIA para esta cuantizacion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base NVIDIA) | 30B totales / 3B activos | 1.048.576 tokens | Pesos originales NVIDIA | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit (esta ficha) | 30B / 3B | 1.048.576 tokens | MLX safetensors 8-bit | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ8e | 30B / 3B | 1.048.576 tokens | oMLX oQ8e (8-bit mixto con imatrix) | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ6e | 30B / 3B | 1.048.576 tokens | oMLX oQ6e (6-bit mixto) | OpenMDW 1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ4e | 30B / 3B | 1.048.576 tokens | oMLX oQ4e (4-bit mixto) | OpenMDW 1.1 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, otros MoE de tamano similar), ni de resultados de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como cualquier modelo generativo, requiere verificacion en tareas de codigo y ciberseguridad.
- Limitaciones de contexto o idioma: la longitud de contexto esta documentada, pero la lista de idiomas soportados no esta disponible.
- Restricciones de licencia: OpenMDW 1.1 es una licencia con terminos propios; conviene revisar el texto completo en `openmdw.ai` antes de uso comercial.
- La cuantizacion 8-bit affine con `group_size=64` no emplea calibracion por imatrix, por lo que puede presentar mayor degradacion que las variantes oQ del mismo autor en tareas sensibles.
- El recuento de parametros de la ficha de Hugging Face esta marcado como no verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El modelo esta pensado para Apple Silicon con `mlx-lm`; no es directamente desplegable en servidores NVIDIA sin reconvertir los pesos.
- El post-entrenamiento en ciberseguridad y uso de terminal implica que el modelo puede generar comandos potencialmente destructivos; debe ejecutarse en entornos aislados con supervision.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Variante oQ8e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Variante oQ6e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Variante oQ4e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
