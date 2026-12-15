# alphaedge-ai/gemma-3-1b-it-bak-16384

## Resumen

`gemma-3-1b-it-bak-16384` es una version recortada (trimmed) de `google/gemma-3-1b-it` publicada por el usuario `alphaedge-ai`, optimizada especificamente para el idioma bashkir (codigo `ba`). El modelo reduce el vocabulario original de 262.144 tokens a 16.384 tokens mediante la tecnica de trimming descrita por Hugging Face, lo que elimina el 93,75% de las entradas del vocabulario y reduce el numero total de parametros un 28,31%, pasando de 999.885.952 a 716.770.432 parametros.

El objetivo es obtener una huella de memoria notablemente menor y un modelo mas ligero para despliegue en entornos con recursos limitados, manteniendo un comportamiento similar al original para el idioma objetivo. La seleccion de tokens se realizo a partir de 179.964 textos del dataset `lbourdois/fineweb-2-trimming`. Es relevante porque ilustra una via practica de adaptacion de modelos multilingues grandes a idiomas de bajos recursos mediante poda de vocabulario, reduciendo el tamano del repositorio a 1,4 GB.

El modelo deriva de la familia Gemma 3 (arquitectura transformer, publicada en el informe tecnico arXiv:2503.19786) y hereda la licencia Gemma Terms of Use. No es un modelo afinado ni entrenado desde cero: es una version cuantizada/recortada del modelo instructivo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 716.770.432 (original: 999.885.952) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors, `torch_dtype="auto"`) |
| Idiomas soportados | Bashkir (`ba`); degradado para otros idiomas por la poda de vocabulario |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 16.384 tokens (original: 262.144) |
| Tamano del repositorio | 1,4 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer de la familia Gemma 3. No se ha realizado un entrenamiento nuevo: la modificacion consiste en la reduccion del vocabulario (trimming) de 262.144 a 16.384 tokens, lo que implica eliminar las filas correspondientes de la matriz de embeddings de entrada y de la capa de salida (lm_head), reduciendo el numero de parametros en 283.115.520.

La seleccion de tokens se hizo minando 179.964 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al idioma bashkir. Al conservar solo los tokens relevantes para ese idioma, el modelo mantiene presumiblemente un rendimiento similar al original en bashkir, pero pierde cobertura para otros idiomas cuyos tokens fueron eliminados. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas adicionales en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en bashkir (hereda el formato instructivo de `gemma-3-1b-it`).
- Razonamiento y generacion de texto general, limitado por el recorte de vocabulario.
- Soporte de plantilla de chat (`apply_chat_template`) con roles de usuario y sistema.
- Capacidades multilingues muy reducidas: solo el bashkir esta garantizado; otros idiomas pueden degradarse por la eliminacion de tokens.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de texto en bashkir en entornos con poca memoria: el modelo ocupa un 28,31% menos de parametros que el original, lo que permite desplegarlo en dispositivos con VRAM limitada manteniendo la funcionalidad para ese idioma.
- Chat conversacional en bashkir: la plantilla de chat y el formato instructivo permiten construir asistentes conversacionales multi-turno para usuarios de ese idioma.
- Prototipado rapido en investigacion de NLP para lenguas de bajos recursos: sirve como punto de partida para experimentos de trimming y evaluacion de impacto de la poda de vocabulario.
- Despliegue en edge o en CPU: con 716 millones de parametros y pesos en safetensors, el modelo es candidato para inferencia en hardware modesto mediante transformers o conversiones a GGUF.
- Traduccion o generacion asistida de contenido en bashkir en pipelines internos donde el tamano del modelo y el coste de memoria son criticos.
- Educacion y demos: el tamano reducido del repositorio (1,4 GB) facilita su carga en notebooks y entornos de demostracion para mostrar tecnicas de trimming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 716 millones de parametros, la inferencia en fp16 rondaria los 1,5-2 GB de pesos, y en cuantizaciones de 8 o 4 bits seria inferior.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, cabe en GPU consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, por el numero de parametros (716 millones) y el tamano del repositorio (1,4 GB).
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan otras opciones como llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-bak-16384` | 716.770.432 | 16.384 | No disponible | Gemma Terms of Use | Hugging Face (62 descargas) |
| `google/gemma-3-1b-it` | 999.885.952 | 262.144 | No disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de la misma serie | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es frente al modelo base `google/gemma-3-1b-it`: el recorte reduce parametros un 28,31% y vocabulario un 93,75%, a cambio de perder cobertura multilingue fuera del bashkir.

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento en idiomas distintos del bashkir, ya que se eliminaron tokens no frecuentes en el idioma objetivo.
- Riesgo de alucinacion inherente a modelos de 1B parametros; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Gemma 3.
- Restricciones de licencia: uso sujeto a Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- No se documenta longitud de contexto, cuantizaciones soportadas ni rendimiento en benchmarks.
- El modelo no ha sido afinado ni validado por el equipo de Gemma; es una derivacion de terceros (`alphaedge-ai`).
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-bak-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe tecnico Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
