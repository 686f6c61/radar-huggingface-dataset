# kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit

## Resumen

kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit es una cuantizacion en 4 bits en formato MLX de un modelo de la familia Qwen4 con arquitectura MoE, segun se deduce del identificador del repositorio (35B de parametros totales con 3B activos) y del tag `qwen4_moe`. El nombre del repositorio indica ademas que se trata de una variante "Fable-5 Coding Distilled", es decir, presumiblemente destilada para tareas de codigo.

El autor del repositorio es kane-mar y se publico el 26 de diciembre de 2026. El repositorio ocupa 31,3 GB, lo que es coherente con pesos cuantizados a 4 bits de un modelo de ~35B parametros, aunque el tamaño final depende de la configuracion exacta de cuantizacion y del modelo base.

El modelo esta pensado para ejecucion local en hardware Apple Silicon mediante la libreria mlx-lm. La model card es minima: incluye unicamente un ejemplo de uso con `mlx_lm` y no aporta detalles sobre arquitectura, entrenamiento, benchmarks ni licencia. La relevancia practica es limitada por la ausencia de documentacion y la falta de validacion por parte de la comunidad (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), familia Qwen4; detalles internos no disponibles |
| Parametros totales | 35B segun el identificador del repo (no verificado en la model card) |
| Parametros activos | 3B segun el identificador del repo (no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | ingles (`en`) segun los metadatos |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura detallada, el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El tag `qwen4_moe` indica que el modelo base sigue una arquitectura de mezcla de expertos de la familia Qwen4, y el sufijo del nombre ("Fable-5 Coding Distilled") sugiere un proceso de destilacion orientado a codigo, pero ninguno de esos detalles esta documentado en el repositorio.

La cuantizacion a 4 bits en formato MLX es la innovacion tecnica observable: permite ejecutar el modelo con `mlx-lm` en Apple Silicon, reduciendo el uso de memoria respecto a los pesos en precision completa. No se especifica si la cuantizacion es uniforme o mixta, ni que grupos de cuantizacion se han usado.

## Capacidades

- Generacion de texto en ingles segun los metadatos del modelo.
- Orientacion a tareas de codigo, segun indica el nombre del repositorio ("Coding Distilled").
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Soporte de chat template si el tokenizer lo incluye (la model card lo comprueba con `tokenizer.chat_template`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: solo ingles declarado; no hay evidencia de soporte de castellano.

## Casos de uso

- Asistente de codigo en local en un Mac con Apple Silicon: el modelo puede cargarse con `mlx-lm` y usarse para autocompletado o explicacion de codigo sin conexion a la nube, aprovechando el formato MLX 4-bit.
- Prototipado de pipelines de generacion de texto en desarrollo: util para probar integraciones con `mlx_lm.generate` en entornos de investigacion donde no hay GPU NVIDIA.
- Evaluacion comparativa en investigacion: sirve como punto de partida para medir el impacto de la cuantizacion 4-bit en un MoE de ~35B sobre tareas de codigo, siempre que se valide el comportamiento frente al modelo base.
- Generacion de fragmentos de codigo en scripts personales: la naturaleza destilada para codigo lo hace adecuado para tareas acotadas de sintesis de codigo en ingles.
- Docencia y aprendizaje de despliegue local de LLM: el ejemplo de la model card permite ilustrar el flujo `mlx_lm` de carga y generacion en macOS.
- Experimentos de ajuste fino ligero o prompting sobre MLX: al estar en formato MLX y safetensors, puede integrarse en flujos de trabajo de investigacion con la libreria de Apple.
- Advertencia: no se recomienda su uso en produccion sin validacion previa, dado que no hay benchmarks ni documentacion de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 31,3 GB, lo que da una estimacion minima de memoria unificada o VRAM en torno a 32 GB solo para los pesos; a ello hay que sumar overhead de ejecucion y KV cache.
- Requiere hardware Apple Silicon con memoria unificada suficiente (segun el tamaño del repo, equipos con 32 GB o mas; con 36-64 GB hay margen para contexto).
- No es ejecutable en GPU NVIDIA con MLX; para esas plataformas seria necesario disponer de una conversion a GGUF u otro formato, que no esta incluida en el repositorio.
- Opcion de despliegue documentada: `mlx-lm` (pip install mlx-lm).
- No hay datos de latencia ni throughput publicados.
- No se proporciona informacion sobre si el modelo cabe en GPU de consumo tipo RTX, dado que MLX esta orientado a Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit | 35B totales / 3B activos (segun ID) | no disponible | no disponible | Hugging Face, formato MLX 4-bit |
| Modelo base Qwen4-35B-A3B | 35B totales / 3B activos (segun ID) | no disponible | no disponible en esta ficha | Referencia por nombre; datos no verificados |
| Otros modelos MoE de ~30-35B con ~3B activos (p. ej. variantes tipo Qwen3-30B-A3B) | ~30-35B / ~3B | variable | variable | Amplia disponibilidad en GGUF, safetensors |

No se dispone de datos verificados de modelos comparables en la informacion proporcionada; la comparativa se limita a lo inferido del identificador del repositorio y debe tratarse como orientativa.

## Limitaciones y advertencias

- La model card no documenta licencia; no se puede asumir uso comercial permitido sin consultar al autor y al modelo base.
- Repositorio sin validacion de la comunidad (0 descargas, 0 likes) y creado y actualizado en menos de una hora; no hay evidencia de calidad ni de que el proceso de cuantizacion o destilacion haya sido verificado.
- Solo se declara ingles; no hay garantia de comportamiento en castellano.
- No hay benchmarks, por lo que no se puede confirmar el rendimiento en tareas de codigo ni compararlo con el modelo base.
- Al ser una cuantizacion 4-bit de un MoE, es esperable cierta degradacion respecto al modelo original, especialmente en tareas sensibles a precision; no se cuantifica.
- La etiqueta `qwen4_moe` y el tamaño del repo no permiten confirmar la arquitectura exacta ni el numero de expertos.
- Riesgo de alucinacion no evaluado; no se recomienda su uso en produccion sin pruebas propias.
- No se documentan restricciones de uso, pero la ausencia de licencia es en si misma un riesgo legal para despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit
- Libreria mlx-lm: no se proporciona enlace en la informacion disponible
- Papers, blogs o demos: no disponible
