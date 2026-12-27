# mangaba-ai/Mangaba-Financeiro-8B

## Resumen

Mangaba-Financeiro-8B es un adaptador LoRA especializado en regulación financiera brasileña, desarrollado por Mangaba AI sobre el modelo base Qwen3-8B. El modelo responde preguntas en portugués de Brasil sobre el marco normativo del Sistema Financiero Nacional, arreglos de pago, secreto bancario, prevención de blanqueo de capitales (PLD/FT) y cambios, citando el artículo y la norma exacta a partir de fragmentos recuperados por búsqueda.

El repositorio incluye además una versión 5 (carpeta `v5/`) sobre Qwen3.5-9B, entrenada con preguntas acompañadas de los fragmentos recuperados, que mejora la precisión en respuestas correctas del 78 % al 85 % en la evaluación interna. La propuesta es de tipo RAG obligatorio: el modelo está diseñado para trabajar junto a un corpus de búsqueda (`busca/corpus/` con embeddings bge-m3) y no como generador autónomo de conocimiento jurídico.

Es relevante ahora porque ejemplifica la tendencia de especialistas sectoriales basados en adaptadores PEFT de bajo coste, con licencia Apache-2.0, despliegue en vLLM y entrenamiento en infraestructura local brasileña. El tamaño del repositorio es de 0,6 GB y las normas cubiertas corresponden a textos vigentes recopilados en octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-8B) con adaptador LoRA; version v5 sobre Qwen3.5-9B |
| Parametros totales | 8B (modelo base Qwen3-8B); v5 sobre base de 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye adaptador LoRA en safetensors) |
| Idiomas soportados | portugues (pt, Brasil) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-8B, con rango r=32 y alfa=64 aplicado a las proyecciones de atención y MLP de la torre de lenguaje. La versión v5 mantiene la misma configuración de LoRA (r=32/α=64) sobre Qwen3.5-9B. El entrenamiento se realizó en GPUs NVIDIA L40S (2 unidades) en servidores de Mangaba AI en Brasil.

El entrenamiento se estructuró en etapas: primero LoRA r=32/α=64 en todas las proyecciones lineales durante 3 épocas, con preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por su número; después 1 época con la pregunta acompañada de fragmentos recuperados (mezclando el dispositivo correcto con fragmentos parecidos) para enseñar al modelo a responder desde los fragmentos y citar la etiqueta exacta. La v5 se entrenó 2 épocas con aproximadamente 4.000 ejemplos que incluían fragmentos recuperados. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en portugués de Brasil especializado en regulación financiera.
- Respuesta con citación de artículo y norma a partir de fragmentos recuperados por búsqueda.
- Modo de razonamiento desactivable mediante `chat_template_kwargs={"enable_thinking": false}` (etiquetas think).
- Integración en pipelines RAG con corpus de búsqueda preempaquetado (`busca/corpus/` con embeddings bge-m3) y reranker bge-reranker-v2-m3.
- Cobertura normativa: Lei 4.595/1964 (SFN), Lei 12.865/2013 (arreglos de pago), LC 105/2001 (secreto bancario), Lei 9.613/1998 (blanqueo de capitales) y Lei 14.286/2021 (cambios).
- Soporte de despliegue con LoRA dinámico en vLLM (`--enable-lora --max-lora-rank 32`).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Consultas de compliance bancario: un analista pregunta por los requisitos de un arreglo de pago y el modelo responde citando los artículos aplicables de la Lei 12.865/2013 a partir de fragmentos recuperados, reduciendo el tiempo de búsqueda normativa.
- Atención al cliente en fintechs: integrado en un flujo RAG, responde dudas sobre secreto bancario y obligaciones de reporte con base en la LC 105/2001 y la Lei 9.613/1998, citando la norma exacta para derivar a un especialista cuando la confianza sea baja.
- Revisión de procedimientos PLD/FT: el equipo de prevención consulta los deberes de identificación y reporte ante el marco de la Lei 9.613/1998 y obtiene respuestas con la referencia artículo a artículo para documentar políticas internas.
- Soporte a operaciones de cambio: consultas sobre la Lei 14.286/2021 para validar requisitos de autorización y reportes de operaciones de divisas en entornos de institución financiera.
- Formación y onboarding de equipos: como asistente interno que responde preguntas de nuevos analistas sobre el SFN (Lei 4.595/1964), con citas verificables que el usuario puede contrastar contra el texto de Planalto.
- Punto de entrada en auditorías y revisiones legales: primer filtro de consultas normativas donde se exige alta precisión de citación (declara 92 % de citación correcta de artículo en la evaluación interna) antes de escalar a asesoría jurídica.
- Despliegue on-premise en instituciones brasileñas: gracias a la licencia Apache-2.0 y al despliegue vLLM sobre GPU, puede alojarse en datacenter propio sin salida de datos a terceros, algo relevante para datos sujetos a secreto bancario.

## Benchmarks y rendimiento

Los datos declarados por el autor en la model card (evaluación de 60 preguntas fuera de entrenamiento, con juez LLM Mangaba Titan 122B) son los siguientes.

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Financeiro 8B + busqueda |
|---|---|---|---|
| Respuesta correcta | 0 % | 67 % | 82 % |
| Correta y con articulo exacto | 0 % | 55 % | 78 % |
| Cita el articulo correcto | 15 % | 93 % | 92 % |
| Cita la norma correcta | 47 % | 95 % | 95 % |
| Nota media de contenido (1-5) | 1,03 | 4,10 | 4,30 |

Resultados declarados en el model-index (verificación: no verificados por un tercero): respuesta correcta 82 % («Resposta correta»), citación del artículo correcto 92 %.

Comparativa de la versión 5 (mismas 60 preguntas, todas las configuraciones con la misma búsqueda):

| Metrica | Base 9B + busqueda | Mangaba Financeiro 8B + busqueda | Mangaba Financeiro v5 + busqueda |
|---|---|---|---|
| Respuesta correcta | 73 % | 78 % | 85 % |
| Cita el articulo correcto | 93 % | 92 % | 90 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación proporcionada. Al tratarse de un adaptador LoRA sobre Qwen3-8B (y Qwen3.5-9B en v5), los requisitos equivalen a los del modelo base en la precisión/ cuantización elegida, más una sobrecarga mínima por el adaptador.
- GPU recomendadas: el autor documenta entrenamiento en 2× NVIDIA L40S; no especifica GPU de inferencia recomendada.
- GPU de consumo: no disponible (no hay confirmación de ejecución en GPU de consumo en la información aportada).
- Opciones de despliegue: vLLM con LoRA habilitado (`--enable-lora --max-lora-rank 32 --lora-modules financeiro=...`), parámetro `chat_template_kwargs={"enable_thinking": false}`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Descarga de la v5: `hf download mangaba-ai/Mangaba-Financeiro-8B --include "v5/*" --local-dir .`

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Resultado declarado (respuesta correcta) |
|---|---|---|---|---|---|
| Mangaba-Financeiro-8B | 8B (base Qwen3-8B) | no disponible | Especialista financiero pt-BR con RAG | Apache-2.0 | 82 % (v5: 85 %) |
| Qwen3-8B + busqueda | 8B | no disponible | Base generalista con RAG | Apache-2.0 | 67 % (misma evaluación) |
| Base 9B (Qwen3.5-9B) + busqueda | 9B | no disponible | Base generalista de nueva generación con RAG | Apache-2.0 | 73 % (misma evaluación) |
| Mangaba-Financeiro v5 | 9B (base Qwen3.5-9B) | no disponible | Especialista financiero pt-BR sobre base 9B | Apache-2.0 | 85 % |

Los modelos comparados proceden de la propia evaluación del autor. No se dispone de comparativas con otros especialistas financieros externos.

## Limitaciones y advertencias

- Dependencia fuerte de la búsqueda: sin el fragmento correcto en el índice, la calidad cae notablemente (el propio autor lo advierte). No debe usarse como base de conocimiento autónoma.
- Cobertura limitada a 5 normas: normas infralegales (circulares, resoluciones de reguladores) y jurisprudencia no forman parte del corpus.
- El corpus está congelado a la recopilación del 19/10/2026; cambios normativos posteriores no estarán reflejados hasta una actualización.
- No sustituye asesoramiento profesional; los outputs deben validarse antes de uso en producción o ante reguladores.
- Idiomas: solo portugués de Brasil; no se documenta soporte multilingüe.
- Sesgos: no disponibles (no hay evaluación de sesgos publicada).
- Riesgo de alucinación: el modelo puede citar artículo o norma incorrecta cuando los fragmentos recuperados son ambiguos; las métricas de citación no son 100 % y no han sido verificadas por terceros.
- Licencia Apache-2.0, con uso comercial permitido; el autor reclama la titularidad del ajuste y de los pesos resultantes, mientras el modelo base Qwen3-8B mantiene su propia licencia.
- La nomenclatura «8B» es histórica: la carpeta `v5/` usa una base de 9B (Qwen3.5-9B), por lo que hay que distinguir versión antes de desplegar.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Financeiro-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3.5-9B (usado por la v5): https://huggingface.co/Qwen/Qwen3.5-9B
- Colección Mangaba AI Especialistas setoriales 8B: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Dataset de evaluación/entrenamiento: https://huggingface.co/datasets/mangaba-ai/mangaba-especialistas-legislacao
- Sitio del desarrollador: https://mangaba.ia.br
- Repositorio de modelos Mangaba AI: https://huggingface.co/mangaba-ai
