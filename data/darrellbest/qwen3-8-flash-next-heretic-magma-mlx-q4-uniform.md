# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform es una cuantizacion comunitaria no oficial en formato MLX de un modelo Qwen3.8-Flash-Next que ha sido sometido a un proceso de "abliteration" (eliminacion de mecanismos de rechazo) mediante la herramienta Heretic. El autor de la cuantizacion es darrellbest, mientras que la ablacion del modelo original corresponde a trohrbaugh y la arquitectura base a Qwen (Alibaba). El modelo resuelve el problema de ejecutar en Apple silicon un modelo de gran tamano con pesos de precision reducida, manteniendo la tabla n-gram (PLE) en BF16 para preservar calidad.

La relevancia de esta ficha radica en que se trata de un modelo derivado con implicaciones eticas y legales importantes: al estar "abliterated", cumple solicitudes daninas con mucha mas frecuencia que el modelo original, y su licencia Qwen Community 1.0 impone restricciones para uso comercial a gran escala y para servicios gestionados. La cuantizacion emplea el layout `qwen4_exp` de mlx-serve, con expertos enrutados en 4 bits, el resto de lineales en 8 bits y normas en bf16.

No se dispone de datos verificados sobre numero de parametros, longitud de contexto ni idiomas soportados en la informacion proporcionada; el tamano del repositorio es de 177,7 GB, incluyendo una tabla n-gram de 102 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atencion lineal, segun se deduce de las capas `down_proj` de expertos y `out_proj` de atencion lineal mencionadas; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine group 64 (expertos enrutados, imatrix-weighted), 8-bit (resto de lineales cuantizados), 4-bit (embed_tokens), bf16 (normas y tensores pequenos); tabla n-gram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | MLX safetensors, layout `qwen4_exp` de mlx-serve; tabla n-gram como `ngram_table.bin` (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de transformer con mezcla de expertos (MoE) y capas de atencion lineal, segun se desprende de la descripcion de los tensores modificados: expertos y expertos compartidos con `down_proj` en las capas 31-35, y proyecciones de salida de atencion (`o_proj` / `out_proj` de atencion lineal) en las capas 32-47. Incluye una tabla n-gram (PLE) de 102 GB en BF16 y una cabeza MTP (multi-token prediction), ambas byte-identicas al modelo original Qwen3.8-Flash-Next.

El proceso de ablacion realizado con Heretic (fork personalizado v1.3.0+custom de trohrbaugh) modifico 26 tensores respecto al original; el resto son byte-identicos. La cuantizacion de darrellbest aplica el layout iQ-MLX de 4,7 bpw de ddalcu: expertos enrutados en 4 bits con grupo affine 64 ponderado por imatrix, el resto de lineales cuantizados en 8 bits, `embed_tokens` en 4 bits y normas en bf16. Los tensores densos y expertos provienen del checkpoint bf16 heretic, cuantizados con la imatrix heretic recalculada. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento, segun el modelo base Qwen3.8-Flash-Next (no verificado en esta ficha).
- Generacion de codigo y uso en agentes, ya que la cuantizacion esta calibrada para uso en programacion y agentes.
- Capacidad de prediccion multi-token (cabeza MTP presente en el modelo).
- Tabla n-gram (PLE) de 102 GB para mejora de prediccion a nivel de n-gramas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (thinking): no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Ejecucion local en Apple silicon: el modelo esta disenado para cargarse en mlx-serve o magma-mlx, lo que permite inferencia en Mac con memoria unificada, usando la tabla n-gram mapeada en memoria desde un NVMe rapido.
- Desarrollo de agentes de codigo en local: al estar calibrado para programacion y agentes, puede integrarse en flujos de edicion de codigo y automatizacion de tareas en entornos de desarrollo sobre macOS.
- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio para medir el efecto de la ablacion sobre tasas de rechazo y calidad, comparando con el modelo original.
- Evaluacion de cuantizacion: util para comparar el impacto de la cuantizacion 4-bit/8-bit en calidad (KL) frente al checkpoint bf16 heretic, aunque las metricas en Apple silicon estan pendientes.
- Despliegue en entornos con restricciones de conectividad: al ejecutarse de forma local y autonoma con la tabla n-gram incluida, es adecuado para escenarios sin acceso a la nube.
- Pruebas de robustez y red-teaming: al ser un modelo abliterated, puede emplearse en entornos controlados para evaluar la eficacia de filtros de seguridad y politicas de contenido.
- Prototipado de asistentes conversacionales sin censura en contextos de investigacion, asumiendo la responsabilidad legal y etica del uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion (puntuaciones KL y de rechazo en Apple silicon) esta pendiente; el repositorio GGUF asociado contiene numeros medidos para los mismos pesos en llama.cpp.

## Requisitos de hardware

- VRAM / memoria unificada: no disponible de forma verificada; el tamano del repositorio es de 177,7 GB, de los cuales 102 GB corresponden a la tabla n-gram en BF16, que se mapea en memoria y no consume memoria unificada completa.
- GPU recomendadas: no disponible; el modelo esta orientado a Apple silicon mediante MLX.
- Cabe en GPU de consumo: no disponible; requiere hardware Apple con memoria unificada suficiente para los pesos cuantizados (el tamano exacto no esta verificado).
- Opciones de despliegue: mlx-serve (ddalcu) y magma-mlx (Magma), ambos compatibles con el layout `qwen4_exp`; la tabla n-gram puede sustituirse por versiones cuantizadas de 8, 6 o 4 bits para ahorrar disco.
- Latencia y throughput: no disponible.
- Almacenamiento: se recomienda NVMe rapido para la tabla n-gram, ya que se leen pocas filas por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform (este) | no disponible | no disponible | MLX safetensors, Q4 uniform | Qwen Community 1.0 | Hugging Face, 66 descargas |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | bf16 (checkpoint base) | Qwen Community 1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen Community 1.0 | Hugging Face |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX | no disponible | no disponible | MLX (repositorio unificado) | Qwen Community 1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: cumple solicitudes daninas con mucha mas frecuencia que el modelo original; el usuario es responsable de su uso.
- Cuantizacion no oficial y comunitaria: no esta afiliada ni respaldada por Qwen, Alibaba ni los autores de Heretic.
- Evaluacion pendiente: no hay puntuaciones KL ni de rechazo medidas en Apple silicon; los datos disponibles son los del repositorio GGUF en llama.cpp.
- Licencia Qwen Community 1.0: obliga a mantener el aviso; productos con mas de 100M de usuarios activos mensuales o 20M USD de ingresos mensuales deben mostrar el nombre del modelo; los servicios gestionados (Model-as-a-Service) o de asistente de IA requieren licencia separada de Qwen antes del uso comercial.
- Riesgo de alucinacion: no disponible; no se han publicado metricas especificas.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- La tabla n-gram en BF16 ocupa 102 GB de disco; sustituirla por versiones cuantizadas reduce la calidad.
- El repositorio tiene un aviso de migracion: todas las builds MLX de heretic pasan a un repositorio unificado, y este se mantiene hasta verificar la carpeta correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-Q4-uniform
- Modelo base (abliterated): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio unificado MLX: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX
- Tabla n-gram cuantizada: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
- Heretic: https://github.com/p-e-w/heretic
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Magma: enlace no disponible (pendiente de publicacion)
