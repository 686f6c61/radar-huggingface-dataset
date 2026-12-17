# Hash222/ZeroLLM-250M

## Resumen

ZeroLLM-250M es un modelo de lenguaje causal en ruso desarrollado por Hash222, entrenado desde cero con 251,7 millones de parámetros sobre 5.000 millones de tokens de texto en ruso. Se distribuye en dos variantes con el mismo tokenizador ByteLevel BPE de 32.768 tokens: Base (continuación de texto y punto de partida para fine-tuning) e Instruct (diálogo e instrucciones breves).

El modelo resuelve un nicho concreto: disponer de un LM ruso pequeño, entrenable y desplegable en hardware de consumo. Su entrenamiento completo se realizó en una única NVIDIA GeForce RTX 5090, y la variante Instruct en cuantización Q8_0 ocupa 270 MB en un solo archivo GGUF que incluye pesos, tokenizador y plantilla de chat, lo que permite ejecutarlo en CPU con llama.cpp.

Su relevancia radica en la combinación de licencia MIT, tamaño reducido y contexto de 1.024 tokens, orientado a experimentación, fine-tuning y despliegue en entornos con recursos muy limitados. La variante Instruct se obtuvo mediante fine-tuning de todos los parámetros de Base durante dos épocas sobre el subconjunto `general` del dataset T-Wix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm, familia llama) |
| Parametros totales | 251.692.032 (251,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | FP32 (safetensors), GGUF F16, GGUF Q8_0 |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP32) y GGUF (F16, Q8_0) |
| Tokenizador | ByteLevel BPE, vocabulario de 32.768 tokens |
| Variantes | Base e Instruct |
| Tamano del repo | 3,6 GB |

## Arquitectura y entrenamiento

ZeroLLM-250M es un transformer causal de 251,7 millones de parámetros con arquitectura de la familia llama, entrenado desde cero para predicción del siguiente token. El tokenizador es un ByteLevel BPE con vocabulario de 32.768 tokens, compartido entre las variantes Base e Instruct. La ventana de contexto efectiva es de 1.024 tokens, compartida entre la petición y la respuesta generada.

El corpus de entrenamiento de la variante Base suma 5.000 millones de tokens tras filtrado, con 2.097.160 tokens reservados para validación. La composición es: FineWeb-2 Russian Quality (3.366.678.440 tokens, 67,33%), Wikipedia en ruso del split `20231101.ru` (750.000.000 tokens, 15,00%), materiales educativos de Cultura RU Edu y EduTexts (750.000.000 tokens, 15,00%) y Ru-Classic (133.321.560 tokens, 2,67%). El pipeline de preparación aplicó filtros de idioma, longitud y diversidad léxica, eliminó publicidad, fragmentos de código y duplicados por hash de texto normalizado, y en FineWeb incorporó puntuaciones de calidad y probabilidades de contenido no deseado. Todo el entrenamiento se ejecutó en una sola NVIDIA GeForce RTX 5090.

La variante Instruct se obtuvo ajustando todos los parámetros de Base durante dos épocas sobre diálogos en ruso del subconjunto `general` de T-Wix. La model card no detalla la función de pérdida empleada en este ajuste ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO.

## Capacidades

- Generación de texto en ruso: continuación de texto libre en la variante Base y respuestas a instrucciones breves en la variante Instruct.
- Diálogo conversacional: la variante Instruct incluye plantilla de chat y admite modo conversacional en llama.cpp con `--jinja`.
- Razonamiento y matemáticas: no disponible como capacidad documentada; el modelo no declara benchmarks ni modo de razonamiento explícito.
- Generación de código: no disponible como capacidad documentada; el corpus de entrenamiento excluyó explícitamente fragmentos de código.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al ruso; no se documenta soporte de otros idiomas.
- Capacidades especiales: no se documentan visión, audio ni modo de pensamiento.

## Casos de uso

- Fine-tuning sobre dominio específico: la variante Base sirve como punto de partida para reentrenar o adaptar el modelo a un corpus ruso concreto (legal, técnico, educativo) con coste de cómputo muy bajo gracias a sus 251,7 M de parámetros.
- Prototipado de asistentes conversacionales en ruso: la variante Instruct, con plantilla de chat incluida en el GGUF Q8_0, permite levantar un chatbot local en CPU para pruebas de concepto y validación de flujos de diálogo.
- Completado de texto en aplicaciones de escritorio: el archivo GGUF Q8_0 de 270 MB se integra en herramientas locales mediante llama.cpp sin dependencia de GPU ni de servicios en la nube.
- Generación de texto educativo en ruso: el 15% del corpus procede de materiales educativos (Cultura RU Edu y EduTexts), lo que resulta adecuado para tareas de redacción y explicación de conceptos en ese dominio, siempre con revisión humana.
- Experimentación académica en entrenamiento de LLM: el modelo documenta de forma detallada el pipeline de datos, los filtros aplicados y el coste de entrenamiento en una sola GPU consumer, lo que lo convierte en una referencia reproducible para investigación sobre modelos pequeños.
- Evaluación de cuantizaciones y despliegue: al ofrecer FP32, F16 y Q8_0 del mismo modelo, permite medir el impacto de la cuantización en calidad y latencia en un entorno controlado.
- Generación de texto creativo breve en ruso: el 2,67% del corpus procede de Ru-Classic, lo que aporta estilo literario para tareas de continuación de texto con prompts de pocas decenas de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP32 (pesos de 1,01 GB), unos 506 MB en GGUF F16 y unos 270 MB en GGUF Q8_0, más el overhead de la ventana de contexto de 1.024 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el entrenamiento completo se realizó en una NVIDIA GeForce RTX 5090, pero la inferencia no requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- Ejecución en CPU: viable; la model card recomienda explícitamente el GGUF Q8_0 para el primer arranque en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli` con `-c 1024 -cnv --jinja`), Transformers 4.57.6 con PyTorch, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroLLM-250M | 251,7 M | 1.024 | Ruso | MIT | Hugging Face (safetensors, GGUF) |
| Modelos comparables de ~250 M en ruso | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría y tamaño en la documentación proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1.024 tokens compartidos entre entrada y salida): con una entrada de 900 tokens solo quedan 124 tokens para generar, lo que limita conversaciones multi-turno y documentos largos.
- Monolingüe en ruso: no se documenta soporte de otros idiomas, por lo que su uso en castellano u otras lenguas no está garantizado.
- Riesgo de alucinación: es un modelo de 251,7 M de parámetros entrenado con 5.000 millones de tokens; la capacidad de razonamiento y el conocimiento factual son limitados y las respuestas requieren verificación.
- Sesgos: el corpus incluye un 67,33% de texto web (FineWeb-2) y un 15% de Wikipedia, por lo que puede heredar sesgos presentes en esas fuentes; la model card no documenta una evaluación de sesgos.
- Sin benchmarks publicados: no hay métricas de calidad (MMLU, HumanEval, GSM8K u otras) que permitan comparar su rendimiento de forma objetiva.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales de uso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni de validación por parte de la comunidad.
- La model card menciona acceso a un repositorio privado mediante `hf auth login`, lo que puede indicar que el acceso al repositorio no es completamente abierto en el momento de la consulta.
- Exclusión de código en el entrenamiento: el pipeline filtró fragmentos de código, por lo que no es adecuado para tareas de programación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hash222/ZeroLLM-250M
- Variante Base (safetensors): https://huggingface.co/Hash222/ZeroLLM-250M/tree/main/Base
- Variante Instruct (safetensors): https://huggingface.co/Hash222/ZeroLLM-250M/tree/main/Instruct
- GGUF Base F16: https://huggingface.co/Hash222/ZeroLLM-250M/resolve/main/GGUF/ZeroLLM-250M-Base-F16.gguf
- GGUF Instruct F16: https://huggingface.co/Hash222/ZeroLLM-250M/resolve/main/GGUF/ZeroLLM-250M-Instruct-F16.gguf
- GGUF Base Q8_0: https://huggingface.co/Hash222/ZeroLLM-250M/resolve/main/GGUF/ZeroLLM-250M-Base-Q8_0.gguf
- GGUF Instruct Q8_0: https://huggingface.co/Hash222/ZeroLLM-250M/resolve/main/GGUF/ZeroLLM-250M-Instruct-Q8_0.gguf
- Dataset FineWeb-2 Russian Quality: https://huggingface.co/datasets/krysyuk/fineweb-2-russian-quality-full
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Cultura RU Edu: https://huggingface.co/datasets/deepvk/cultura_ru_edu
- Dataset EduTexts: https://huggingface.co/datasets/nyuuzyou/edutexts
- Dataset Ru-Classic: https://huggingface.co/datasets/Imperius/ru-classic
- Dataset T-Wix: https://huggingface.co/datasets/t-tech/T-Wix
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Referencia arXiv asociada en los tags: arxiv:2506.20920
