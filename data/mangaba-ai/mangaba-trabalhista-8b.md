# mangaba-ai/Mangaba-Trabalhista-8B

## Resumen

Mangaba Trabalhista 8B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen3-8B, especializado en derecho laboral brasileño. El modelo responde en portugués de Brasil a preguntas sobre la Consolidación de las Leyes del Trabajo (CLT), la Ley 6.019/1974 (trabajo temporal y tercerización) y la Ley del FGTS (Ley 8.036/1990), citando el artículo y la norma exacta a partir de fragmentos recuperados mediante un sistema de búsqueda (RAG).

El adaptador no es un modelo autónomo: funciona como una pieza de un pipeline de recuperación aumentada, en el que un corpus de artículos con embeddings bge-m3 proporciona los fragmentos que acompañan a cada pregunta. Su relevancia radica en que demuestra cómo un ajuste fino pequeño (0,4 GB de pesos LoRA) sobre un modelo de 8B puede elevar la precisión en un dominio jurídico concreto, pasando de un 0 % de respuestas correctas sin búsqueda a un 78 % con búsqueda y adaptador.

La arquitectura subyacente es la de Qwen3-8B (transformer denso, licencia Apache-2.0), y el adaptador se distribuye con licencia Apache-2.0, aunque el acceso a los archivos está controlado mediante un formulario de registro (gated). El modelo está pensado para profesionales de recursos humanos, departamento personal y abogados laboralistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) + adaptador LoRA |
| Parametros totales | 8B (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, α=64) aplicado sobre todas las proyecciones lineales del Qwen3-8B. El entrenamiento se realizó en dos etapas: la primera, durante 3 épocas, con preguntas y respuestas generadas por artículo y recuperación del texto de cada artículo por su número; la segunda, durante 1 época, con la pregunta acompañada de fragmentos recuperados (el dispositivo correcto mezclado con fragmentos similares), enseñando al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. El entrenamiento se llevó a cabo en 2× NVIDIA L40S en servidores de Mangaba AI en Brasil.

La base de conocimiento cubre el texto vigente del Planalto (recopilado el 19/10/2026) de la CLT (Decreto-Lei 5.452/1943), la Ley 6.019/1974 y la Ley 8.036/1990 (FGTS). El sistema de búsqueda utiliza embeddings bge-m3 y bge-reranker-v2-m3 de BAAI. El corpus de artículos y embeddings se distribuye en la carpeta `busca/corpus/` del repositorio.

## Capacidades

- Generación de texto conversacional en portugués de Brasil orientada a consultas de derecho laboral.
- Respuesta fundamentada en fragmentos recuperados (RAG), citando artículo y norma exacta.
- Citación del dispositivo legal correcto a partir de un fragmento recuperado.
- Capacidad de razonamiento jurídico limitada al dominio cubierto (CLT, Ley 6.019/1974, Ley del FGTS).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: limitadas al portugués de Brasil.
- Modo thinking: el uso recomendado desactiva el modo thinking mediante `chat_template_kwargs={"enable_thinking": false}`.

## Casos de uso

- Consulta de derechos laborales por parte de departamentos de personal: el modelo responde preguntas sobre vacaciones, jornada, rescisión o FGTS citando el artículo de la CLT correspondiente, siempre que el pipeline de búsqueda recupere el fragmento adecuado.
- Asistencia a abogados laboralistas en la fase de investigación: dado un supuesto de hecho, el sistema recupera los artículos aplicables y el adaptador redacta una respuesta fundamentada que el profesional puede revisar y citar.
- Atención al empleado en portales de RR. HH.: integrado en un chatbot con RAG sobre la normativa interna y la CLT, permite resolver dudas frecuentes con referencia normativa explícita.
- Formación y onboarding de equipos de departamento personal: el modelo puede generar explicaciones didácticas de cada artículo a partir del texto recuperado, sirviendo como material de apoyo.
- Verificación de citas normativas: el adaptador puede comprobar si un artículo citado por un usuario corresponde a la norma correcta, comparando con el fragmento recuperado.
- Generación de borradores de comunicaciones laborales: con el fragmento normativo como contexto, el modelo redacta avisos o respuestas formales citando la base legal.
- Evaluación comparativa de sistemas RAG jurídicos: el modelo sirve como referencia para medir la mejora que aporta un adaptador de dominio frente al modelo base con la misma búsqueda.

## Benchmarks y rendimiento

Evaluación sobre 60 preguntas fuera del conjunto de entrenamiento, con juicio automático mediante Mangaba Titan 122B:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Trabalhista 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0 % | 45 % | 78 % |
| Correcta y con el artículo exacto | 0 % | 40 % | 80 % |
| Cita el artículo correcto | 0 % | 90 % | 93 % |
| Cita la norma correcta | 5 % | 100 % | 100 % |
| Nota media de contenido (1–5) | 1,03 | 3,33 | 4,30 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa aproximadamente 0,4 GB; el modelo base Qwen3-8B requiere alrededor de 16 GB en FP16 y unos 6-8 GB en cuantización de 4 bits (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: el autor documenta el uso con vLLM en GPU; el entrenamiento se realizó en 2× NVIDIA L40S.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantización, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: vLLM con soporte LoRA (`vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules trabalhista=mangaba-ai/Mangaba-Trabalhista-8B`), con `chat_template_kwargs={"enable_thinking": false}`. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Acceso |
|---|---|---|---|---|---|
| Mangaba Trabalhista 8B | 8B (LoRA r=32) | no disponible | Derecho laboral brasileño (RAG) | Apache-2.0 | Gated (formulario) |
| Qwen3-8B (base) | 8B | no disponible | Generalista | Apache-2.0 | Abierto |
| Modelos jurídicos brasileños especializados | no disponible | no disponible | Jurídico general | no disponible | no disponible |

La comparación directa con otros adaptadores jurídicos brasileños no está disponible en la información proporcionada. Frente a su modelo base, la mejora documentada es sustancial: del 45 % al 78 % en respuestas correctas con la misma búsqueda.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae drásticamente; el modelo depende del pipeline RAG.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- No sustituye el parecer de un profesional cualificado; el propio autor lo advierte.
- El acceso a los archivos está restringido mediante formulario (gated), lo que limita la reproducibilidad inmediata.
- El modelo solo responde en portugués de Brasil; no se documenta soporte multilingüe.
- Riesgo de alucinación en citas normativas cuando el fragmento recuperado no es el adecuado.
- Sesgos conocidos: no documentados en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero la titularidad del ajuste se atribuye a Mangaba AI (registrada a nombre de su fundador hasta la constitución de la empresa).
- No se documentan restricciones adicionales de uso comercial más allá de la licencia Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Trabalhista-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Sitio del autor: https://mangaba.ia.br
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
