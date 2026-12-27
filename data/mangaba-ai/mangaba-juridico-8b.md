# mangaba-ai/Mangaba-Juridico-8B

## Resumen

Mangaba-Juridico-8B es un adaptador LoRA sobre Qwen3-8B, desarrollado por Mangaba AI (Brasil), especializado en legislacion brasilena de derecho civil, procesal y del consumidor. Responde en portugues de Brasil a partir de fragmentos recuperados por busqueda, citando el articulo y la norma correspondientes. El nombre "8B" es historico: la raiz del repositorio usa Qwen3-8B y la version v5 (diciembre de 2026) usa Qwen3.5-9B.

El modelo cubre cuatro normas del texto vigente del Planalto (CPC, CDC, Codigo Civil y Lei dos Juizados Especiais) y esta pensado para despachos de abogados, departamentos juridicos y litigacion en masa. Su relevancia radica en que combina un adaptador de bajo rango con una base de busqueda (bge-m3), demostrando que un ajuste sectorial puede elevar de forma sustancial la calidad de respuestas juridicas sobre un modelo general.

La evaluacion declarada por el autor (60 preguntas fuera del entrenamiento, juez Mangaba Titan 122B) reporta 77% de respuestas correctas con busqueda frente al 45% de Qwen3-8B con busqueda, y un 83% de citas correctas del articulo. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-8B; v5 sobre Qwen3.5-9B |
| Parametros totales | ~8B (modelo base); adaptador LoRA r=32/alpha=64 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues de Brasil (pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

Es un adaptador LoRA (r=32, alpha=64) sobre Qwen3-8B, aplicado a las proyecciones lineales de atencion y MLP de la torre de lenguaje. El entrenamiento se hizo en dos etapas: la primera, 3 epocas con preguntas y respuestas generadas por articulo; la segunda, 1 epoca con la pregunta acompanada de fragmentos recuperados por busqueda (el fragmento correcto mezclado con otros parecidos), ensenando al modelo a responder con los fragmentos y citar la etiqueta exacta. Se ejecuto en 2 GPU NVIDIA L40S en servidores de Mangaba en Brasil.

La version v5 (diciembre de 2026) usa Qwen3.5-9B como base, LoRA r=32/alpha=64 en atencion y MLP, 2 epocas y aproximadamente 4.000 ejemplos con fragmentos recuperados. La base de busqueda incluye un corpus de articulos y embeddings bge-m3, junto con bge-reranker-v2-m3 (BAAI). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre legislacion brasilena en portugues de Brasil.
- Recuperacion aumentada (RAG): responde a partir de fragmentos recuperados por busqueda y cita articulo y norma.
- Cita exacta de articulos y normas (CPC, CDC, Codigo Civil, Lei dos Juizados Especiais).
- Conversacion multi-turno con plantilla de chat (se recomienda `enable_thinking: false`).
- Uso como adaptador LoRA en vLLM con `--enable-lora`.
- No se declaran capacidades de tool calling, agentes, vision, audio ni matematicas avanzadas.

## Casos de uso

- Atencion juridica automatizada en despachos: el modelo responde consultas sobre derecho civil, procesal y del consumidor citando la norma exacta, usando el corpus de busqueda para fundamentar cada respuesta.
- Litigacion en masa: permite redactar respuestas y escritos preliminares sobre CPC y CDC de forma consistente y trazable en citas.
- Departamentos juridicos internos: ofrece una primera respuesta documentada sobre derechos del consumidor y juizados especiais, con referencia al articulo para revision humana.
- Sistemas RAG juridicos con vLLM: se despliega como modulo LoRA sobre Qwen3-8B y se integra en pipelines de busqueda con bge-m3.
- Clasificacion y saneamiento de consultas: permite enrutar preguntas hacia la norma aplicable antes de la revision por un abogado.
- Formacion y asistencia documental en despachos: responde con base en el texto vigente y cita la fuente, facilitando la verificacion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), evaluados sobre 60 preguntas fuera del entrenamiento con juez Mangaba Titan 122B. Las metricas corresponden a la version en la raiz (base Qwen3-8B):

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Juridico 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 45% | 77% |
| Correcta y con el articulo exacto | 0% | 23% | 78% |
| Cita el articulo correcto | 0% | 83% | 83% |
| Cita la norma correcta | 47% | 97% | 97% |
| Nota media de contenido (1-5) | 1,07 | 3,50 | 4,23 |

Version v5 (base Qwen3.5-9B), mismas 60 preguntas:

| Metrica | Base 9B + busqueda | Mangaba Juridico 8B + busqueda | Mangaba Juridico v5 + busqueda |
|---|---|---|---|
| Respuesta correcta | 62% | 75% | 83% |
| Cita el articulo correcto | 88% | 83% | 87% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base Qwen3-8B en precision completa ronda los 16 GB y en cuantizacion de 4 bits aproximadamente 5-6 GB.
- GPU recomendadas: el autor indica NVIDIA L40S para entrenamiento; para inferencia se puede usar vLLM con LoRA sobre Qwen3-8B.
- Compatible con GPU de consumo: si el modelo base se cuantiza (por ejemplo, GGUF), cabe en GPU como RTX 4090 o inferiores; no hay datos de despliegue en consumer disponibles.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules juridico=mangaba-ai/Mangaba-Juridico-8B` y `chat_template_kwargs={"enable_thinking": false}`; v5 se sirve sobre Qwen/Qwen3.5-9B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Juridico-8B | ~8B (base) | No disponible | 77% respuesta correcta (con busqueda, declarado) | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3-8B (base) | ~8B | No disponible | 45% respuesta correcta (con busqueda) | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base v5) | ~9B | No disponible | 62% respuesta correcta (con busqueda) | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos juridicos brasilenos en la informacion proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la busqueda, la calidad cae mucho, segun el propio autor.
- Solo cubre legislacion infralegal y jurisprudencia excluidas: no incluye normas infralegales ni jurisprudencia.
- No sustituye un dictamen profesional.
- Riesgo de alucinacion en citas normativas; se recomienda verificacion humana.
- Sesgos: no se documentan sesgos conocidos; el modelo se limita al portugues de Brasil y a cuatro normas.
- Licencia Apache-2.0 permite uso comercial y modificacion, heredada del modelo base Qwen3-8B.
- La titularidad del ajuste y pesos resultantes es de Mangaba AI (registrada a nombre de Dheiver Santos); el modelo base pertenece a sus autores bajo Apache-2.0.
- La etiqueta "8B" del nombre es historica: la rama raiz usa Qwen3-8B y v5 usa Qwen3.5-9B.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Juridico-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base v5 Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion Especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Dataset: https://huggingface.co/mangaba-ai/mangaba-especialistas-legislacao
- MongoDB (fabricante): https://mangaba.ia.br
- Todos los modelos: https://huggingface.co/mangaba-ai
