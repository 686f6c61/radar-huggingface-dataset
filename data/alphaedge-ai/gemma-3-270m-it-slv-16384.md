# alphaedge-ai/gemma-3-270m-it-slv-16384

## Resumen

`gemma-3-270m-it-slv-16384` es una version reducida del modelo `google/gemma-3-270m-it` de Google, publicada por el usuario `alphaedge-ai` y optimizada para el idioma esloveno (codigo `sl`) mediante la tecnica de *trimming* de vocabulario. El proceso elimina los tokens poco frecuentes en esloveno y reduce el vocabulario de 262.144 a 16.384 tokens, lo que disminuye el numero de parametros del modelo de 268.098.176 a 110.811.776 (una reduccion del 58,67%) y el tamano del repositorio a unos 0,2 GB.

El modelo conserva la arquitectura `gemma3_text` del original, con la misma logica de transformer y el mismo ajuste conversacional (`it`), pero con una matriz de embeddings y una cabeza de salida mucho mas pequenas. Es relevante para despliegues en entornos con recursos muy limitados (CPU, dispositivos perifericos, edge) que solo necesitan generar texto en esloveno, ya que el ahorro de memoria es sustancial frente al modelo base.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card proporcionada; no se han publicado resultados de benchmarks ni detalles adicionales de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma3_text` (derivada de `google/gemma-3-270m-it`) |
| Parametros totales | 110.811.776 (modelo original: 268.098.176) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | esloveno (`sl`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 con 268 millones de parametros y ajuste instruccional. Sobre esa base se aplica la tecnica de *trimming* de vocabulario descrita en el blog de Hugging Face "Introduction to Trimming": se seleccionan los 16.384 tokens mas relevantes para el esloveno y se recortan las filas correspondientes de la matriz de embeddings y de la cabeza de salida, reduciendo el vocabulario un 93,75%.

El proceso de minado de vocabulario utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se indica en la informacion disponible si hubo un reentrenamiento posterior tras el recorte, ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio recorte de vocabulario.

## Capacidades

- Generacion de texto conversacional en esloveno, heredada del ajuste instruccional del modelo base.
- Razonamiento basico y respuesta a instrucciones en formato de chat (la model card muestra el uso de `apply_chat_template`).
- Capacidad multilingue muy limitada: al haberse eliminado los tokens no frecuentes en esloveno, el rendimiento en otros idiomas puede degradarse notablemente.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- El modelo es de texto unicamente (`gemma3_text`).

## Casos de uso

- Generacion de texto en esloveno en dispositivos con recursos muy limitados: con 110,8 millones de parametros y un repositorio de 0,2 GB, el modelo cabe en CPU o en GPU de gama baja, lo que lo hace adecuado para aplicaciones de edge o entornos sin acelerador.
- Asistentes conversacionales locales en esloveno: el ajuste instruccional y el formato de chat permiten integrarlo en interfaces de dialogo sencillas para tareas de atencion al usuario en esloveno.
- Prototipado rapido de pipelines de generacion de texto: al ser un modelo pequeno y compatible con `transformers` y `text-generation-inference`, sirve para validar flujos antes de escalar a modelos mayores.
- Generacion de borradores y resumenes de documentos en esloveno: util para tareas de bajo riesgo donde la calidad del modelo base de 270M es suficiente.
- Clasificacion y etiquetado de texto en esloveno mediante generacion condicionada: el modelo puede usarse para producir respuestas cortas y estructuradas en tareas de anotacion.
- Educacion y experimentacion: por su tamano reducido y su licencia Gemma, es adecuado para investigacion sobre trimming de vocabulario y para comparar el impacto del recorte en el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 110,8 millones de parametros, en precision completa (fp32) ocuparia aproximadamente 440 MB; en fp16/bf16 unos 220 MB; en cuantizacion de 8 bits unos 110 MB y en 4 bits unos 55 MB (estimaciones teoricas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) puede ejecutarlo con holgura; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en dispositivos integrados.
- Opciones de despliegue: `transformers` (libreria indicada en el Hub), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente `llama.cpp`/`Ollama` tras conversion a GGUF, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-slv-16384` | 110,8 M | no disponible | esloveno | Gemma Terms of Use | Hugging Face (36 descargas) |
| `google/gemma-3-270m-it` | 268,1 M | no disponible | multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de la misma familia (p. ej. variantes por idioma con vocabulario de 16.384 tokens) | ~110 M | no disponible | idioma especifico | Gemma Terms of Use | Hugging Face |

La comparativa se limita a la familia Gemma 3, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en esloveno, por lo que el rendimiento en otros idiomas puede degradarse de forma significativa.
- El modelo base es de 270 millones de parametros, por lo que su capacidad de razonamiento, conocimiento factual y coherencia en textos largos es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion: al ser un modelo pequeno con ajuste instruccional, puede generar contenido incorrecto o inventado, especialmente en tareas de conocimiento.
- No se han publicado benchmarks que validen el rendimiento tras el trimming; la model card afirma que "deberia comportarse de forma similar al original", pero no aporta mediciones.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones adicionales; debe revisarse antes de cualquier despliegue en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la propia model card.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- El numero de descargas (36) y likes (0) es muy bajo, por lo que la comunidad de usuarios y el soporte son practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-slv-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
