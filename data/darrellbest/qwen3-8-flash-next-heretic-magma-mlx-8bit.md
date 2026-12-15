# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-8bit

## Resumen
Qwen3.8-Flash-Next-heretic-Magma-MLX-8bit es una cuantizacion comunitaria en 8 bits (grupo 64) del modelo abliterado trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez deriva de Qwen/Qwen3.8-Flash-Next. La publica el usuario darrellbest en Hugging Face con la libreria MLX de Apple y el layout de checkpoint `qwen4_exp` de mlx-serve, pensado para ejecutarse en silicio de Apple mediante mlx-serve o magma-mlx. No es un modelo oficial de Qwen ni de Alibaba, y su proposito es ofrecer una version sin censura ("abliterated") calibrada para uso en programacion y agentes.

El repositorio ocupa 239,7 GB e incluye la tabla n-gram (PLE) completa en BF16 (`ngram_table.bin`, 102 GB), lo que permite ejecutarlo de forma autonoma. Segun la model card, la abliteracion solo modifica 26 tensores respecto al Qwen3.8-Flash-Next original (proyecciones `down_proj` de expertos y expertos compartidos en capas 31-35, y `o_proj`/`out_proj` de atencion en capas 32-47); la tabla n-gram y la cabeza MTP son identicas byte a byte al original. La evaluacion en Apple silicon (KL y tasas de rechazo) queda pendiente segun el autor.

La relevancia actual es acotada: se trata de un modelo sin verificacion de parametros, con 71 descargas y 0 likes, y con una licencia restrictiva (Qwen Community License 1.0) que condiciona el uso comercial. Su interes principal es para experimentacion local en macOS con modelos abliterados y para quienes necesitan un checkpoint MLX listo para usar con mlx-serve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de atencion y atencion lineal (se citan capas con `o_proj` y `out_proj`), expertos enrutados y expertos compartidos (MoE), tabla n-gram (PLE) y cabeza MTP; layout `qwen4_exp` de mlx-serve |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits uniforme, grupo 64; tabla n-gram en BF16 (16 bits); existen tablas alternativas en 8, 6 y 4 bits en otro repo |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (MLX), mas `ngram_table.bin` en BF16 |

## Arquitectura y entrenamiento
El modelo base Qwen3.8-Flash-Next emplea una arquitectura de tipo transformer con atencion hibrida (atencion completa y atencion lineal), capas MoE con expertos enrutados y compartidos, una tabla n-gram de 102 GB (PLE) y una cabeza MTP (multi-token prediction). La model card indica que la tabla n-gram y la cabeza MTP son identicas byte a byte al modelo original, tras comparar los 128 fragmentos de la tabla.

La abliteracion se realizo con Heretic (fork personalizado v1.3.0+custom) por trohrbaugh y afecta a 26 tensores: las proyecciones `down_proj` de expertos y expertos compartidos en las capas 31-35 y las proyecciones de salida de atencion (`o_proj` y `out_proj` de atencion lineal) en las capas 32-47. Esta cuantizacion aplica 8 bits uniformes con grupo 64 usando un imatrix de Heretic recalculado, calibrado para programacion y agentes. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento general, segun el modelo base Qwen3.8-Flash-Next (no se detallan capacidades especificas en la informacion disponible).
- Programacion y uso en agentes: la cuantizacion esta calibrada explicitamente para coding y agent use.
- Ejecucion local en Apple silicon mediante MLX (mlx-serve y magma-mlx).
- Tabla n-gram (PLE) completa incluida, mapeada en memoria y leida unas pocas filas por token.
- Comportamiento abliterado: mayor probabilidad de cumplir solicitudes daninas que el modelo original.
- Soporte de tool calling, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente de programacion local en macOS: el checkpoint MLX se carga en mlx-serve o magma-mlx y atiende tareas de generacion y revision de codigo sin salir del equipo, aprovechando la calibracion para coding declarada por el autor.
- Agentes autonomos en estacion de trabajo Apple: al estar calibrado para agent use y ejecutarse con mlx-serve, puede integrarse en flujos de agentes locales que requieran privacidad de datos.
- Investigacion sobre abliteracion y seguridad: permite comparar el comportamiento del modelo abliterado frente al original Qwen3.8-Flash-Next, ya que solo 26 tensores difieren y la tabla n-gram es identica.
- Evaluacion de cuantizacion MLX: sirve para medir el impacto de 8 bits grupo 64 con imatrix recalculado frente a las tablas n-gram de 8, 6 y 4 bits disponibles en el repo de tablas.
- Despliegue en entornos con restricciones de red: al incluir la tabla n-gram completa, el repo es autonomo y no requiere descargar componentes adicionales del modelo original.
- Experimentacion con modelos sin censura en entornos controlados: util para estudiar tasas de rechazo y comportamiento ante solicitudes sensibles, con la advertencia de responsabilidad del usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion (KL y tasas de rechazo en Apple silicon) esta pendiente, y remite al repo GGUF para las cifras medidas con los mismos pesos en llama.cpp.

## Requisitos de hardware
- VRAM/unified memory estimada: no disponible; el recuento de parametros no esta verificado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el.
- Almacenamiento: 239,7 GB de repo, de los cuales 102 GB corresponden a `ngram_table.bin` en BF16; el autor recomienda NVMe rapido porque la tabla se mapea en memoria y se leen pocas filas por token.
- GPU recomendadas: no disponible; el formato es MLX, orientado a Apple silicon (mlx-serve, magma-mlx).
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: mlx-serve (layout `qwen4_exp`) y magma-mlx; el autor indica que los packs se construyeron en Linux/CUDA pero la evaluacion en Apple silicon esta pendiente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-8bit | no disponible | no disponible | MLX safetensors, 8 bits grupo 64 | qwen-community-1.0 | Cuantizacion MLX de un modelo abliterado; 71 descargas |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | BF16 (checkpoint heretic) | no disponible | Modelo base abliterado del que deriva esta cuantizacion |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen Community License 1.0 | Modelo original sin abliterar |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable | no aplica | no aplica | Tablas n-gram en 8, 6 y 4 bits | no disponible | Repo complementario para reducir disco a costa de calidad |

## Limitaciones y advertencias
- Modelo abliterado: segun la model card, cumple solicitudes daninas con mucha mas frecuencia que el original; el usuario es responsable del uso.
- No es oficial: cuantizacion comunitaria no afiliada ni respaldada por Qwen, Alibaba ni los autores de Heretic.
- Evaluacion pendiente: no hay cifras de KL ni de tasas de rechazo en Apple silicon; las mediciones existentes son del repo GGUF en llama.cpp.
- Licencia restrictiva: Qwen Community License 1.0 exige mantener el aviso; productos con mas de 100M de usuarios activos mensuales o 20M USD de ingresos mensuales deben mostrar el nombre del modelo; los negocios de Model-as-a-Service o AI Work Assistant necesitan licencia separada de Qwen antes del uso comercial.
- Parametros y contexto no verificados: no se deben inferir tamano de pesos ni VRAM del recuento del repo.
- Idioma y sesgos: no hay informacion sobre idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Repo en transicion: el autor indica que todos los builds heretic MLX se consolidan en otro repositorio y que este se mantiene hasta verificar la carpeta correspondiente.
- Requiere almacenamiento considerable (239,7 GB) y disco NVMe rapido para la tabla n-gram.

## Enlaces
- Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-8bit
- Modelo base abliterado: https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repo consolidado de builds MLX: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX
- Repo de tablas n-gram cuantizadas: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Heretic: https://github.com/p-e-w/heretic
- mlx-serve: https://github.com/ddalcu/mlx-serve
