# mangaba-ai/Mangaba-Trabalhista-8B

## Resumen

Mangaba-Trabalhista-8B es un adaptador LoRA para generacion de texto especializado en derecho laboral brasileno, desarrollado por Mangaba AI. Se construye sobre el modelo base Qwen/Qwen3-8B (arquitectura transformer, ~8 mil millones de parametros) y cubre la legislacion vigente de la CLT (Decreto-Lei 5.452/1943), la Lei 6.019/1974 (trabajo temporal y terceirizacion) y la Lei do FGTS (Lei 8.036/1990), con un corpus de busqueda asociado en `busca/corpus/`.

El modelo resuelve un problema concreto: asistentes legales en portugues de Brasil que deben responder citando el articulo y la norma exactos, no solo parafraseando. Para ello se entrena en dos etapas, la segunda de ellas con fragmentos recuperados por busqueda (RAG), de modo que aprende a responder a partir de los pasajes y a citar su etiqueta literal. El repositorio incluye ademas una version 5, en la carpeta `v5/`, que usa como base Qwen3.5-9B y un LoRA de mayor rango.

Es relevante ahora porque publica una evaluacion propia sobre 60 preguntas fuera del conjunto de entrenamiento, comparando el base sin busqueda, el base con busqueda y el adaptador con busqueda, con un juez LLM externo (Mangaba Titan 122B). La licencia Apache-2.0 y la compatibilidad con vLLM permiten desplegarlo en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | ~8 mil millones en el modelo base; el adaptador en la raiz usa LoRA r=32/alpha=64. La v5 monta sobre Qwen3.5-9B |
| Parametros activos | No es un modelo MoE: no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | Apache-2.0 (modelo base Qwen3-8B, Apache-2.0; v5 sobre Qwen3.5-9B, Apache-2.0) |
| Formato de pesos | PEFT / safetensors (libreria `peft`; tamano del repo 0.6 GB) |

Nota sobre el nombre: "8B" es el nombre historico de la linea. El adaptador de la raiz del repositorio usa Qwen3-8B; la v5, en la carpeta `v5/`, usa Qwen3.5-9B.

## Arquitectura y entrenamiento

Se trata de un ajuste mediante LoRA sobre el transformer Qwen3-8B, no de un modelo entrenado desde cero. El entrenamiento se estructuro en dos etapas:

- Etapa 1: LoRA r=32/alpha=64 en todas las proyecciones lineales, 3 epocas, con preguntas y respuestas generadas por articulo y recuperacion del texto de cada articulo por su numero.
- Etapa 2: 1 epoca con la pregunta acompanada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos parecidos), para ensenar al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta.

El entrenamiento se ejecuto en 2x NVIDIA L40S, en servidores de Mangaba en Brasil. La version 5 (diciembre de 2026) aplica LoRA r=32/alpha=64 en las proyecciones de atencion y MLP de la torre de lenguaje, 2 epocas y aproximadamente 4 mil ejemplos acompanados de fragmentos recuperados, tambien en GPUs de Mangaba en Brasil.

La recuperacion usa bge-m3 para embeddings y bge-reranker-v2-m3 (BAAI) para reordenacion. El corpus de normas proviene del texto vigente del Planalto, recogido el 19/10/2026.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre legislacion laboral brasilena (CLT, Lei 6.019/1974, Lei do FGTS).
- Citacion explicita de articulo y norma a partir de fragmentos recuperados: cita el articulo correcto en el 93% de las preguntas evaluadas (raiz) y la norma correcta en el 100%.
- Integracion con pipelines RAG: el modelo esta entrenado para consumir fragmentos recuperados junto con la pregunta.
- Conversacion multi-turno segun el pipeline declarado (`text-generation`, `conversational`).
- Uso como modulo LoRA servido junto al modelo base en vLLM, con `enable_thinking` desactivado mediante `chat_template_kwargs` (etiquetas think desactivadas en la configuracion recomendada).
- No se declaran capacidades de vision, audio, tool calling ni modo agente en la informacion disponible.

## Casos de uso

- Consultas de departamento personal: responder dudas sobre jornada, ferias, rescisao o FGTS citando el articulo de la CLT o de la Lei 8.036/1990, usando el corpus de busqueda para anclar la respuesta en el texto vigente.
- Apoyo a abogados laboralistas en fase de investigacion: recuperar rapidamente el dispositivo aplicable y su numero de articulo antes de redactar un escrito, con la cita exacta como punto de partida.
- Asistentes de RH para politicas internas: verificar si una clausula de contrato de trabajo temporal cumple la Lei 6.019/1974, pasando al modelo los fragmentos recuperados de la norma.
- Triaje de preguntas frecuentes en un portal intranet: clasificar y responder consultas recurrentes de empleados sobre derechos laborales en portugues de Brasil, siempre con cita normativa para derivar a un profesional cuando proceda.
- Generacion asistida de resumenes normativos: producir fichas breves de un articulo concreto a partir de los fragmentos recuperados, reduciendo el trabajo manual de transcripcion.
- Evaluacion comparativa de sistemas RAG legales: usar el adaptador como referencia en pruebas internas de recuperacion y reordenacion (bge-m3, bge-reranker-v2-m3), midiendo acierto de respuesta y de cita.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados). Evaluacion sobre 60 preguntas fuera del entrenamiento, con juez LLM Mangaba Titan 122B.

Adaptador de la raiz (base Qwen3-8B):

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Trabalhista 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 45% | 78% |
| Correcta y con el articulo exacto | 0% | 40% | 80% |
| Cita el articulo correcto | 0% | 90% | 93% |
| Cita la norma correcta | 5% | 100% | 100% |
| Nota media de contenido (1-5) | 1,03 | 3,33 | 4,30 |

Version 5 (base Qwen3.5-9B), mismas 60 preguntas, todas las configuraciones con la misma busqueda:

| Metrica | Base 9B + busqueda | Mangaba Trabalhista 8B + busqueda | Mangaba Trabalhista v5 + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 4 o 5) | 63% | 80% | 90% |
| Cita el articulo correcto | 97% | 93% | 95% |

En el `model-index` oficial figuran como resultados del repositorio 78% de respuesta correcta y 93% de cita del articulo correcto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio de adaptador ocupa 0,6 GB; la inferencia requiere cargar el modelo base Qwen3-8B (~16 GB en bf16, estimacion) mas el adaptador.
- GPU recomendadas: el autor entreno en 2x NVIDIA L40S. El despliegue con vLLM con `--enable-lora --max-lora-rank 32` es la ruta documentada.
- GPU de consumo: no se indica en la informacion disponible.
- Opciones de despliegue: vLLM (`vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules trabalhista=mangaba-ai/Mangaba-Trabalhista-8B`), con `chat_template_kwargs={"enable_thinking": false}`. Para la v5: `hf download mangaba-ai/Mangaba-Trabalhista-8B --include "v5/*" --local-dir .` y `vllm serve Qwen/Qwen3.5-9B --enable-lora --max-lora-rank 32 --lora-modules trabalhista=./v5`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Trabalhista-8B | ~8B (LoRA sobre Qwen3-8B) | No disponible | 78% respuesta correcta, 93% cita articulo (60 preguntas) | Apache-2.0 | Hugging Face, 117 descargas, 0 likes |
| Qwen3-8B (base) | 8B | No disponible | 45% respuesta correcta con busqueda en la misma prueba | Apache-2.0 | Hugging Face |
| Mangaba-Trabalhista v5 | ~9B (LoRA sobre Qwen3.5-9B) | No disponible | 90% respuesta correcta, 95% cita articulo | Apache-2.0 | Hugging Face (carpeta `v5/`) |

No se han identificado en la informacion disponible otros modelos especializados en legislacion laboral brasilena comparables.

## Limitaciones y advertencias

- Dependencia fuerte de la recuperacion: sin el fragmento correcto en la busqueda, la calidad cae mucho, segun el propio autor.
- Cobertura normativa acotada: solo CLT, Lei 6.019/1974 y Lei do FGTS. No incluye normas infralegales ni jurisprudencia.
- Texto vigente recogido el 19/10/2026: cambios normativos posteriores no estan reflejados.
- Idioma unico: portugués de Brasil. No hay soporte declarado para otros idiomas.
- No sustituye un dictamen profesional; las respuestas deben verificarse contra el texto oficial.
- Riesgo de alucinacion inherente a modelos generativos, atenuado pero no eliminado por el uso de fragmentos recuperados.
- Los benchmarks son declarados por el autor (`verified: false`) y usan un juez LLM, no verificacion humana independiente.
- Restricciones de licencia: Apache-2.0 en el modelo base y en el adaptador; la model card reserva la propiedad intelectual del ajuste y del card a Mangaba AI, por lo que conviene revisar los terminos antes de un uso comercial.
- Tamano del adaptador r=32/alpha=64: la inferencia requiere servidor compatible con LoRA (vLLM documentado) y mantener desactivado el modo thinking segun la configuracion recomendada.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Trabalhista-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base de la v5: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion Especialistas setoriais: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Dataset: mangaba-ai/mangaba-especialistas-legislacao
- Sitio del autor: https://www.mangaba.ia.br
- Repositorio del autor en Hugging Face: https://huggingface.co/mangaba-ai
