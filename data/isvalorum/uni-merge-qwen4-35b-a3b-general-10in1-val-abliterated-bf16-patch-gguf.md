# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-Abliterated-BF16-Patch-GGUF

## Resumen
Este repositorio no contiene un modelo completo, sino un parche de 32 tensores en BF16 para aplicar una ablación direccional sobre `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`, un modelo base de tipo Qwen4 con arquitectura híbrida y mezcla de expertos (3B activos de 35B). Lo publica el usuario IsValorum bajo licencia Apache 2.0 y se distribuye en formato GGUF dentro de la librería `gguf`, con pipeline declarada `image-text-to-text`.

El problema que resuelve es la necesidad de reproducir de forma quirúrgica la "abliteración" (eliminación de direcciones de rechazo) del modelo base sin redistribuir los pesos completos: el parche ocupa 474.420.448 bytes (0,44 GB, frente a 0,5 GB de repositorio) y se aplica mediante un script sobre un GGUF BF16 local. La operación sigue la fórmula `W_new = W_target + alpha * (W_abliterated_qwen4 - W_qwen4_base)` con `alpha = 2.75`, y afecta a las proyecciones `attn_output`, `ssm_out` y `ffn_down_shexp`.

Es relevante ahora por su enfoque diferencial de publicación y verificación: incluye un fichero `patch_gguf.py` que aplica los tensores in situ y valida cada uno con SHA-256, permitiendo auditar la modificación sin manejar modelos de decenas de gigas. No hay métricas de descargas ni de likes (0/0) y el repositorio se creó el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 con mezcla de expertos (referencias a modulos `ssm_out`, `attn_output`, `ffn_down_shexp`); arquitectura hibrida con atencion y estado recurrente (SSM) segun los nombres de tensores |
| Parametros totales | 231.735.296 en los metadatos de pesos del Hub (correspondientes al parche, no al modelo completo); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (parche y GGUF objetivo); la familia `-Abliterated-GGUF` ofrece MiniPlus, NanoPlus, MicroPlus y PicoPlus |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (parche de 32 tensores en BF16; script de aplicacion en Python) |

## Arquitectura y entrenamiento
El repositorio no entrena un modelo: agrupa una técnica de edición de pesos llamada ablación direccional, aplicada sobre los tensores `attn_output`, `ssm_out` y `ffn_down_shexp` del modelo `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`. La diferencia de pesos entre una versión abliterada de Qwen4 y el Qwen4 de referencia se escala con un factor `alpha` de 2,75 y se suma al modelo objetivo. El parche contiene exactamente 32 tensores en precisión BF16, con un tamaño de 474.420.448 bytes y SHA-256 `3a815941b9b1ba51dd6f75537357a5c50d035c1a5f32be12955de27cfcc2956c`.

El proceso de aplicación se realiza con `python patches/patch_gguf.py <model-bf16.gguf> patches/Uni-Merge-Qwen4-35B-A3B-General-10in1-ablit-32-a2p75-bf16.gguf`, que modifica el GGUF local in situ y verifica cada tensor parcheado mediante SHA-256. Se recomienda conservar una copia de respaldo del GGUF BF16 original. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni el uso de RLHF o DPO del modelo base; tampoco se publica la receta completa de la ablación.

## Capacidades
- Generacion de texto conversacional (la tarjeta lo clasifica como `conversational`).
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`, por lo que el modelo base recibiría entradas multimodales; no se documentan detalles sobre resolución, tokenizador de visión o vit.
- Razonamiento y generacion general derivados del modelo Qwen4-35B-A3B; no hay evidencia publicada de modos de pensamiento explícitos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el Hub no lista idiomas).
- Capacidad especial: eliminación (abliteración) de direcciones de rechazo mediante parche de pesos, con `alpha = 2.75`.
- Aplicación verificable de la modificación con `patch_gguf.py` y comprobación SHA-256 por tensor.

## Casos de uso
- Auditoría de modificaciones de pesos: un equipo de seguridad puede aplicar el parche, verificar los hashes SHA-256 de los 32 tensores y comparar el modelo resultante con el BF16 original para detectar derivas de comportamiento. Es adecuado porque el parche es pequeño (0,44 GB) y trazable.
- Reproducibilidad de experimentos de abliteración: investigadores que quieran repetir la receta con `alpha = 2.75` sobre el modelo Uni-Merge-Qwen4-35B-A3B-General-10in1 sin descargar un modelo abliterado completo. El script in situ evita errores de mezcla manual de pesos.
- Evaluación de sesgos tras ablation: usar el modelo parcheado y su original para medir cambios en tasas de rechazo, toxicidad y utilidad en tareas de texto, manteniendo el resto de pesos idénticos salvo las proyecciones afectadas.
- Integración en pipelines de despliegue local: aplicar el parche a un GGUF BF16 y convertirlo a cuantizaciones de menor precisión para servidores de inferencia (llama.cpp u Ollama) antes de pasar a las variantes MiniPlus, NanoPlus, MicroPlus o PicoPlus.
- Modelado multimodal experimental: si el modelo base mantiene las capacidades imagen-texto (pipeline `image-text-to-text`), el parche se aplica sobre proyecciones internas y permite estudiar cómo cambia el comportamiento visual-texto tras la ablación.
- Generación de modelos derivados: crear una serie de GGUF abliterados con distintos niveles de cuantización a partir de un único BF16 parcheado, reduciendo el coste de almacenamiento frente a mantener modelos completos.
- Uso educativo: explicar con un ejemplo verificable el efecto de la técnica `W_new = W_target + alpha * (W_abliterated - W_base)` sobre tensores concretos de un transformer con MoE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay números de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales en la tarjeta ni en los metadatos facilitados.

## Requisitos de hardware
- VRAM para el parche: el fichero de parche ocupa 474.420.448 bytes (0,44 GB) y el repositorio completo 0,5 GB; aplicar el parche requiere cargar en RAM/VRAM el GGUF BF16 completo del modelo base (35B totales, 3B activos) más el parche.
- Inferencia con el modelo parcheado: al ser un modelo MoE de 35B totales, la memoria necesaria para pesos en BF16 supera con holgura las GPU de consumo; las variantes cuantizadas MiniPlus, NanoPlus, MicroPlus y PicoPlus permiten reducir huella, aunque no se especifican tamaños exactos.
- GPU recomendadas para el modelo completo: no disponibles en la información proporcionada; por tamaño (35B totales) encajaría en GPU de centro de datos tipo A100/H100, pero no se confirma.
- ¿Cabe en GPU de consumo?: no disponible; no hay datos de VRAM por cuantización para las variantes de la familia.
- Opciones de despliegue: llama.cpp y Ollama (por formato GGUF), y compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub); vLLM o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-Abliterated-BF16-Patch-GGUF | Parche de 32 tensores (231.735.296 parametros en metadatos); base 35B-A3B | No disponible | Apache 2.0 | GGUF | Parche de ablation, no modelo completo |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B totales, 3B activos | No disponible | No disponible en la información | No disponible | Modelo base sin ablación |
| Variantes `-Abliterated-GGUF` (familia Uni-Merge-Qwen4-35B-A3B-General-10in1) | 35B-A3B | No disponible | No disponible en la información | GGUF | Modelos ya parcheados y cuantizados (MiniPlus, NanoPlus, MicroPlus, PicoPlus) |

No se dispone de información pública en el repositorio sobre modelos de terceros comparables en cuanto a benchmarks, contexto o rendimiento.

## Limitaciones y advertencias
- No es un modelo autónomo: el repositorio contiene únicamente un parche de 32 tensores, no un modelo listo para usar. Su uso requiere disponer del GGUF BF16 del modelo base.
- El parche se aplica in situ sobre el fichero de entrada; sin copia de respaldo se pierde el modelo original.
- La modificación solo afecta a las proyecciones `attn_output`, `ssm_out` y `ffn_down_shexp`; cualquier otro comportamiento del modelo base persiste.
- La abliteración está pensada para eliminar direcciones de rechazo, lo que puede aumentar la probabilidad de respuestas no filtradas, sesgadas o dañinas; se recomienda evaluar antes de ponerlo en producción.
- No hay datos de idiomas soportados ni de contexto máximo; la información disponible no permite garantizar comportamiento multilingüe ni ventanas largas.
- Licencia Apache 2.0 heredada de la declaración del repositorio, pero no se documenta la licencia del modelo base ni la de la receta de abliteration subyacente.
- Riesgo de alucinación: no hay evaluación publicada, por lo que no puede medirse el impacto del parche en la fidelidad de las respuestas.
- No se documentan benchmarks ni métricas de seguridad tras la aplicación del parche.
- El repositorio es reciente (creado el 30-12-2026) y tiene 0 descargas y 0 likes; no hay evidencia de comunidad ni de uso en producción.

## Enlaces
- https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-Abliterated-BF16-Patch-GGUF
- https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
