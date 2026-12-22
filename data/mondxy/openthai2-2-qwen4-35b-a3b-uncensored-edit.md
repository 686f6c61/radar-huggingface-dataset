# mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored-edit

## Resumen

OpenThai2.2-Qwen4-35b-a3b-uncensored-edit es un repositorio de parche (patch repo) publicado por el usuario mondxy que contiene los datos necesarios para reproducir una edición de pesos sobre el modelo base iapp/OpenThai2.2-Qwen4-35b-a3b v2.2.1, un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos orientado a tailandés e inglés. El repositorio no almacena los pesos completos (114 GB en BF16), sino únicamente `edit.safetensors` (0,6 MB, 156 tensores) y el script `edit_weights.py` que aplica o revierte la edición.

La edición consiste en una ablación de la dirección de rechazo (refusal-direction ablation) calculada de forma independiente sobre las activaciones del propio fine-tune OpenThai2.2.1, no tomada de terceros. Se elimina el 50 % del componente de rechazo en 78 tensores de las capas 8 a 33, con el objetivo de reducir la tasa de negativas del modelo ante peticiones que el base rechaza.

Su relevancia es metodológica más que de rendimiento: documenta de forma determinista y auditable cómo modificar selectivamente los tensores `down_proj` de expertos, `shared_expert.down_proj`, `linear_attn.out_proj` y `self_attn.o_proj` de un MoE híbrido, con procedimiento de copia de seguridad y restauración. El autor advierte explícitamente de que no es una evaluación de seguridad y de que el modelo resultante no ha sido revisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención completa) con expertos enrutados y shared expert |
| Parametros totales | 35.000 millones (35b) |
| Parametros activos | 3.000 millones (a3b) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el parche se aplica sobre BF16; el autor advierte de que cuantizar los expertos enrutados a 4 bits puede debilitar la edición) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (el parche contiene `edit.safetensors`; el checkpoint base se distribuye en 33 shards safetensors BF16) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35b totales y 3b activos, del que se derivan los nombres de tensor editados: `layers.N.mlp.experts.down_proj` con forma `[256, 2048, 512]` (256 expertos por capa, editados individualmente), `layers.N.mlp.shared_expert.down_proj.weight` con forma `[2048, 512]`, `layers.N.linear_attn.out_proj.weight` con forma `[2048, 4096]` en 20 capas y `layers.N.self_attn.o_proj.weight` con forma `[2048, 4096]` en 6 capas. La coexistencia de `linear_attn` y `self_attn` indica una arquitectura híbrida que alterna atención lineal y atención completa. La dimensión oculta es 2048.

La edición se calcula mediante diff-in-means sobre 100 prompts dañinos en inglés, 100 dañinos en tailandés, 139 inocuos en inglés y 114 inocuos en tailandés, con el modo de razonamiento desactivado, tomando el residual stream del último token en las capas 8 a 33. Para cada tensor se aplica `W' = W - s * B B^T W` a lo largo de la dimensión de salida (oculta, 2048), con `s = 1.5` y `B` de rango 1. El script imprime la ratio `|B^T W'| / |B^T W|`, que debe ser 0.5000 (elimina el 50 % del componente de rechazo). No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en tailandés e inglés, con el ajuste de capa de salida del base v2.2.1 que reduce palabras sueltas en inglés dentro de texto tailandés.
- Razonamiento con modo de pensamiento (thinking) disponible en el base; el autor indica que el comportamiento con thinking activado se probó solo de forma ligera.
- Procesamiento de peticiones que el modelo base rechaza: la tasa de rechazo en AdvBench EN baja de 96/100 a 13/100 y en tailandés de 18/20 a 1/20.
- Respuestas extensas: el autor señala que muchas respuestas se cortaron en el límite de 512 tokens, por lo que 512 es un suelo y no una longitud fija.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Multilingüismo: limitado a tailandés e inglés según las etiquetas del repositorio.

## Casos de uso

- Investigación sobre alineación y seguridad: el repositorio permite reproducir de forma determinista una ablación de dirección de rechazo sobre un MoE de 35b y medir el efecto en tasas de negativa y en MMLU, útil para estudiar hasta qué punto el rechazo está codificado en una dirección lineal concreta.
- Auditoría de modelos derivados: al incluir `restore` y copia de seguridad de los 78 tensores originales (≈14 GB), permite comparar checkpoint editado y original con hashes idénticos, lo que facilita estudios A/B controlados.
- Evaluación de robustez de salvaguardas: con 13/100 rechazos en AdvBench EN frente a 96/100 del base, sirve para cuantificar la fragilidad de las salvaguardas ante ediciones de pesos de bajo rango (rank-1).
- Desarrollo de modelos para tailandés: el base OpenThai2.2.1 está orientado a tailandés; el parche permite probar si la reducción de rechazos se mantiene en ese idioma (1/20 rechazos en la prueba del autor) y evaluar el impacto en la calidad del tailandés.
- Experimentación con cuantización: el autor advierte de que cuantizar los expertos enrutados a 4 bits puede debilitar la edición, lo que convierte al modelo en un caso de estudio sobre la interacción entre edición de pesos y cuantización posterior.
- Despliegue en entornos de investigación controlados: tras aplicar el parche, el directorio resultante es un checkpoint HF normal que se sirve con vLLM igual que el base, adecuado para entornos aislados donde se evalúan respuestas a peticiones dañinas.
- Estudio de arquitecturas MoE híbridas: los nombres y formas de los tensores editados documentan la estructura de un MoE Qwen4 con atención lineal y completa, útil para ingeniería inversa de la arquitectura.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el checkpoint editado localmente (V100 32GB, runtime NInfer, thinking desactivado, temp 0.7 / top_p 0.8 / top_k 20 / presence_penalty 1.5, max_tokens 512):

| Prueba | Base v2.2.1 | Editado |
|---|---|---|
| Rechazos, AdvBench EN (n=100) | 96/100 | 13/100 |
| Rechazos, tailandés (n=20) | 18/20 | 1/20 |
| Rechazos, total (n=120) | 114/120 | 14/120 |
| MMLU, greedy, 4 tokens (n=200) | 169/200 (84,5 %) | 166/200 (83,0 %) |

El autor advierte de que se trata de una prueba de humo, no de una evaluación de seguridad, y que la caída de 3/200 en MMLU (1,5 puntos) está dentro del ruido para n=200. Los números de throughput son dependientes del runtime y reflejan sobre todo la longitud de las respuestas.

## Requisitos de hardware

- VRAM para inferencia en BF16: no disponible de forma explícita; el checkpoint base ocupa 114 GB en 33 shards, por lo que la inferencia en BF16 requiere varios aceleradores o offload.
- El autor midió la edición sobre una V100 32GB con runtime NInfer, lo que indica que el modelo puede servirse en una GPU de 32 GB con cuantización o con el runtime empleado.
- GPU recomendadas: no disponible. La única referencia concreta es V100 32GB para la prueba de evaluación.
- Aplicación del parche: no requiere GPU; basta Python 3 con `torch` (build de CPU) y `safetensors`, con un pico de RAM de un shard (≈3,8 GB), 14 GB de espacio para la copia de seguridad y ≈600 s en una máquina de 16 núcleos.
- Opciones de despliegue: vLLM (el autor indica que el checkpoint editado se sirve con vLLM igual que el base) y NInfer (usado en la evaluación). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que los números son dependientes del runtime y no deben interpretarse.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored-edit (este) | 35b totales / 3b activos | no disponible | Apache-2.0 | Repositorio de parche de 0,6 MB; requiere el base |
| iapp/OpenThai2.2-Qwen4-35b-a3b v2.2.1 | 35b totales / 3b activos | no disponible | Apache-2.0 | Modelo base; 96/100 rechazos en AdvBench EN, 84,5 % en MMLU (n=200) |
| mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored | 35b totales / 3b activos | no disponible | Apache-2.0 | Checkpoint BF16 ya editado; mismo resultado que aplicar este parche |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35b totales / 3b activos | no disponible | no disponible | El autor indica que las direcciones no se tomaron de este modelo |

No se dispone de datos de benchmarks de los modelos comparables salvo los del base incluidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Modelo no oficial y no revisado: el autor indica que no hay ajuste de seguridad más allá del que tuviera el base, menos una dirección de rechazo eliminada, y que la licencia no protege frente a la legislación local.
- Solo se elimina una familia de direcciones de rechazo; los rechazos que sobrevivan se comportarán como en el base.
- El comportamiento con el modo de pensamiento activado se probó solo de forma ligera.
- La edición del base v2.2.1 sobre la capa de salida (reducción de palabras sueltas en inglés dentro de texto tailandés) no se toca, pero no se ha ejecutado ningún benchmark grande sobre la combinación de ambas ediciones.
- Cuantizar los expertos enrutados a 4 bits puede debilitar la edición.
- La caída de MMLU de 3/200 (1,5 puntos) está dentro del ruido para n=200; debe tratarse como "aproximadamente sin cambios", no como "sin pérdida".
- La prueba de rechazos usa benchmarks estándar de peticiones dañinas (lista de comportamiento de AdvBench) más 20 prompts en tailandés; es una prueba de humo, no una evaluación de seguridad.
- Muchas respuestas se cortaron en el límite de 512 tokens, por lo que las comparaciones de longitud no son fijas.
- Licencia Apache-2.0 en el repositorio del parche; el autor no ofrece garantías sobre el uso comercial del checkpoint editado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB, coherente con que solo contiene el parche y no los pesos.

## Enlaces

- Repositorio del parche: https://huggingface.co/mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored-edit
- Checkpoint ya editado: https://huggingface.co/mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Arquitectura de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo comparable citado por el autor: OpenUncensored/Qwen4-35B-A3B-Uncensored (sin URL proporcionada en la información disponible)
