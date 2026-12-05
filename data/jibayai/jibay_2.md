# JibayAi/Jibay_2

## Resumen

Jibay 2 es un modelo de lenguaje de 2.031.739.904 parámetros (aproximadamente 2 mil millones) desarrollado por JibayAi, un proyecto iraní que lo presenta como una alternativa ligera, entrenable y personalizable. Se trata de un ajuste fino (finetune) del modelo Qwen3-1.7B de Alibaba, por lo que hereda su arquitectura transformer densa y su tokenizador, y añade soporte declarado para conversación multilingüe (persa, inglés, chino y árabe) y function calling.

El modelo se publicó por primera vez en Ordibehesht 1404 (abril/mayo de 2025) y se liberó como open source en Khordad 1405 (mayo/junio de 2026) bajo licencia Apache 2.0. Su propuesta de valor es doble: por un lado, un tamaño que permite inferencia en hardware de consumo; por otro, un enfoque explícito en el persa (farsi) como idioma de primera clase, algo poco habitual en modelos de esta escala.

La relevancia actual del modelo es limitada pero concreta: cubre el nicho de modelos pequeños con contexto de 32.768 tokens, soporte de tool calling y licencia permisiva, útil para prototipado rápido, despliegue en edge y experimentación académica. No compite en capacidad bruta con modelos frontera, sino en facilidad de ajuste y coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (modelo denso, sin MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas) |
| Tipos de cuantizacion | GGUF (recomendado por el autor); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Persa (fa), ingles (en), chino (zh), arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 4,1 GB); GGUF disponible segun la model card |

## Arquitectura y entrenamiento

Jibay 2 es un transformer denso construido sobre Qwen3-1.7B, el modelo pequeño de la familia Qwen 3. Al no emplear mezcla de expertos (MoE), todos los parámetros están activos en cada paso de inferencia, lo que simplifica el despliegue, el debugging y el ajuste fino respecto a arquitecturas dispersas. El autor declara explícitamente que el modelo no soporta MoE y que está pensado para ser reentrenado o adaptado sin infraestructura pesada.

La información sobre el proceso de entrenamiento es escasa: no se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT supervisado. La model card indica un corte de conocimiento a principios de 2025 (final de 1404 en el calendario persa) y afirma que los benchmarks fueron "probados y verificados por el equipo de Jibay", con metodología interna no publicada. No se documentan innovaciones técnicas propias más allá del ajuste sobre la base Qwen 3.

## Capacidades

- Generación de texto conversacional multi-turno en persa, inglés, chino y árabe.
- Razonamiento matemático de nivel escolar (declarado en GSM8K).
- Generación de código Python (declarado en HumanEval).
- Function calling y tool use, con soporte declarado en el benchmark BFCL.
- Flujos agénticos ligeros de múltiples pasos, según la sección de usos previstos.
- Comprensión lectora con preguntas de sí/no (BoolQ) y razonamiento de sentido común (HellaSwag).
- Capacidad de ajuste fino sobre dominios específicos (médico, legal, código de nicho, lenguas de bajos recursos).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Atención al cliente en persa: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para hilos largos con historial de incidencias, y su licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de atribución adicionales.
- Despliegue en edge y dispositivos con recursos limitados: con aproximadamente 2.000 millones de parámetros, cuantizado en GGUF de 4 bits ocupa del orden de 1,2-1,5 GB, lo que permite ejecutarlo en portátiles y mini-PC sin GPU dedicada.
- Prototipado de agentes con tool calling: el soporte de function calling (55,0 % en BFCL) permite construir asistentes que consulten APIs, bases de datos o servicios internos en fases tempranas de desarrollo antes de escalar a un modelo mayor.
- Ajuste fino domain-specific: al ser un modelo denso y pequeño, se puede reentrenar con LoRA o QLoRA en una única GPU de consumo para tareas de clasificación, extracción o generación en nichos como texto legal o médico.
- Investigación académica en lenguas de bajos recursos: su cobertura declarada del persa y el árabe lo hace útil para experimentos de adaptación lingüística y evaluación de sesgos en idiomas poco representados.
- Generación de código en pipelines de CI/CD: con un 68 % en HumanEval, puede emplearse para autocompletar tests, generar documentación técnica o proponer parches en herramientas internas, siempre con revisión humana.
- Educación y tutoría automatizada: su rendimiento en GSM8K (70 %) y ARC (43 %) lo hace adecuado para asistentes de refuerzo escolar en matemáticas básicas, no para razonamiento científico avanzado.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Puntuación (%) | Dominio |
|---|---|---|---|
| MMLU | Accuracy | 56,9 | Conocimiento general |
| GSM8K | Accuracy | 70,0 | Razonamiento matemático |
| ARC Challenge | Accuracy | 43,0 | Razonamiento científico |
| HumanEval | Pass@1 | 68,0 | Generación de código Python |
| BoolQ | Accuracy | 79,0 | Comprensión lectora sí/no |
| HellaSwag | Accuracy | 61,1 | Sentido común |
| BFCL | Overall | 55,0 | Function calling |
| BFCL | Category average | 51,2 | Media por categorías |
| PPRC-BENCH | Accuracy | 41,0 | Conversación en persa (benchmark privado) |

No se han publicado resultados de benchmarks verificados de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: en torno a 4-4,5 GB para los pesos, más overhead de activaciones y KV cache (que crece con el contexto hasta 32.768 tokens).
- VRAM estimada en cuantización GGUF de 4 bits: aproximadamente 1,2-1,5 GB para los pesos, lo que deja margen para contexto largo en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) para cuantizaciones de 4-8 bits; A100/H100 no son necesarias y estarían infrautilizadas.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6-8 GB o más usando GGUF; también en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp y Ollama (vía GGUF, método recomendado por el autor), vLLM y TGI (etiqueta text-generation-inference presente en el repo), además de la clase nativa `Jibay2ForCausalLM` en Python.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jibay 2 | 2,03 B | 32.768 | Apache 2.0 | Finetune de Qwen3-1.7B con foco en persa |
| Qwen3-1.7B | 1,7 B | 32.768 (nativo) | Apache 2.0 | Modelo base; referencia directa de capacidad |
| Qwen2.5-1.5B | 1,5 B | 32.768 | Apache 2.0 | Generación anterior, ampliamente desplegado |
| Llama 3.2 1B | 1,2 B | 128.000 | Llama 3.2 Community License | Mayor contexto, licencia con restricciones |

La comparación directa más relevante es con Qwen3-1.7B, del que Jibay 2 deriva: cualquier mejora o degradación debe atribuirse al ajuste fino del autor, no a la arquitectura base. Frente a Llama 3.2 1B, Jibay 2 ofrece licencia Apache 2.0 más permisiva y mejor cobertura declarada del persa, pero menor contexto nativo. No se dispone de comparaciones de rendimiento verificadas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor con metodología interna no publicada y marcados como no verificados; deben tomarse con cautela.
- El benchmark de persa (PPRC-BENCH) es privado y exclusivo del autor, por lo que no es reproducible ni comparable externamente.
- Tamaño de 2.000 millones de parámetros: capacidad limitada para razonamiento complejo, matemáticas avanzadas y tareas de múltiples pasos largos.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en conocimiento factual y fechas posteriores al corte (principios de 2025).
- Cobertura multilingüe declarada solo para cuatro idiomas; el rendimiento fuera de ellos no está documentado.
- Contexto de 32.768 tokens compartido entre entrada y salida, lo que reduce el espacio efectivo para respuestas en conversaciones largas.
- La model card incluye afirmaciones promocionales sobre un modelo posterior (Jibay 5) no open source que no deben considerarse evidencia de calidad de Jibay 2.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base Qwen3-1.7B y de los datasets de ajuste, no documentados.
- No se documentan sesgos específicos ni evaluaciones de seguridad; en producción conviene añadir filtros y revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JibayAi/Jibay_2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio del autor: https://jibay.ir
- Página del modelo posterior (no open source): https://jibay.ir/Jibay-5
