# Chungulus/Qwen4-35B-A3B-Uncensored-JANG_6M

## Resumen
Qwen4-35B-A3B-Uncensored-JANG_6M es una cuantizacion del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de mezcla de expertos (MoE) multimodal de la familia Qwen4 con 35B de parametros nominales y 3B activos por token. La conversion la firma Chungulus mediante el cuantizador JANG MSE con un tamano de grupo base de 64, y esta empaquetada en formato MLX para su ejecucion en hardware Apple Silicon a traves de la libreria MLX-VLM.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en equipos con memoria unificada limitada: el repositorio ocupa 47 GB, lo que permite cargarlo en Macs con 64 GB o mas de RAM unificada sin recurrir a GPUs dedicadas. La variante "Uncensored" del modelo base implica que se ha reducido o eliminado el alineamiento de seguridad, algo relevante para investigadores que estudian comportamiento de modelos sin filtros.

El checkpoint se publico el 4 de diciembre de 2026, cuenta con licencia Apache 2.0 y declara el pipeline image-text-to-text, por lo que hereda capacidades de vision del modelo original. Los parametros reales medidos en los safetensors son 56.823.261.843, superiores a los 35B del nombre comercial, lo que sugiere que la nomenclatura de la familia no refleja el total de pesos almacenados (habitual en MoE con expertos no activados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia Qwen4 |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B nominales en el nombre |
| Parametros activos | 3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JANG MSE, group size 64 (cuantizacion propia del repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos de la familia Qwen4, con 35B de parametros nominales y 3B activos por token, lo que reduce el coste computacional por inferencia frente a un denso equivalente. La variante Uncensored procede de OpenUncensored y presumiblemente ha sido sometida a un proceso de desalineamiento (fine-tuning sobre el modelo Qwen4 original) para reducir los rechazos de seguridad, aunque no se detalla la composicion del dataset ni el numero de tokens empleados.

La innovacion tecnica de este checkpoint concreto es la cuantizacion JANG MSE con group size 64, aplicada por Chungulus sobre la revision 5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff del modelo base. El autor indica que se verificaron la configuracion del modelo, el inventario de tensores y los checksums de subida. No se dispone de informacion sobre el proceso de entrenamiento original (tokens, RLHF, DPO) ni sobre innovaciones de atencion o decodificacion del modelo base.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Razonamiento y respuesta a instrucciones en formato chat.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin filtros de seguridad (variante Uncensored), orientado a investigacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como responde una variante sin censura frente a la original en tareas sensibles, comparando tasas de rechazo y contenido generado.
- Despliegue local en Apple Silicon: gracias al formato MLX y a los 47 GB del repo, se puede ejecutar en un Mac Studio o MacBook Pro con 64 GB o mas de memoria unificada para prototipado sin GPU dedicada.
- Analisis de documentos con imagenes: al heredar el pipeline image-text-to-text, sirve para extraer y resumir informacion de capturas, graficos o PDFs escaneados en flujos de trabajo locales.
- Generacion de codigo y asistencia tecnica en entornos aislados: un MoE con 3B activos ofrece latencia baja por token y puede integrarse en asistentes de desarrollo que requieran privacidad total.
- Experimentacion con cuantizacion JANG: util para comparar la calidad de esta tecnica frente a otras cuantizaciones (GGUF, AWQ) sobre el mismo modelo base en tareas de evaluacion estandar.
- Chat conversacional sin restricciones para escritura creativa: la variante Uncensored evita rechazos en generacion de ficcion con tematicas adultas o controvertidas, siempre bajo responsabilidad del usuario.
- Evaluacion comparativa de MoE multimodales: sirve como referencia para medir throughput y calidad de un MoE de 35B/3B activos en hardware de consumo frente a densos de similar tamano.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: el repo pesa 47 GB, por lo que se necesita al menos 48 GB de memoria unificada para cargarlo; se recomienda 64 GB o mas para margen de contexto y KV cache.
- GPU recomendadas: no aplica directamente, ya que el formato es MLX y esta pensado para Apple Silicon (series M1/M2/M3/M4 Pro, Max y Ultra). Para CUDA habria que reconvertir a otro formato.
- Cabe en consumer GPU: no en el sentido habitual; en Apple Silicon cabe en equipos con 64 GB o mas de memoria unificada (Mac Studio, MacBook Pro M-Max).
- Opciones de despliegue: MLX-VLM (comando `python -m mlx_vlm.generate --model Chungulus/Qwen4-35B-A3B-Uncensored-JANG_6M --trust-remote-code`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-JANG_6M (este) | 56,8B reales / 35B nominales | 3B | no disponible | Apache 2.0 | MLX safetensors |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B nominales | 3B | no disponible | no disponible | safetensors |
| Qwen4-35B-A3B (original de Alibaba) | 35B nominales | 3B | no disponible | no disponible | safetensors |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias
- La variante Uncensored elimina o reduce los filtros de seguridad, por lo que puede generar contenido danino, ofensivo o ilegal; no es apta para produccion orientada al publico general sin moderacion adicional.
- Riesgo elevado de alucinacion, agravado por la falta de datos de evaluacion publicados.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar su comportamiento en textos largos o en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Uncensored puede arrastrar obligaciones o restricciones adicionales no documentadas en esta ficha.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente compatible con CUDA ni con la mayoria de stacks de servido en GPU.
- El nombre comercial (35B) no coincide con el recuento real de parametros (56,8B), lo que puede llevar a infraestimar los requisitos de memoria.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion externa del checkpoint.

## Enlaces
- Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-JANG_6M
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- Libreria MLX-VLM: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
