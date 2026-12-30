# InfronAI/Qwen2.5-7B-Instruct-Medicine

## Resumen

InfronAI/Qwen2.5-7B-Instruct-Medicine es un ajuste fino completo (full-parameter SFT) de Qwen/Qwen2.5-7B-Instruct especializado en razonamiento biomédico y médico, publicado por InfronAI bajo licencia Apache 2.0. El modelo conserva la arquitectura y el tamaño del base (7.615.616.512 parámetros en BF16, repartidos en 4 shards safetensors) y se distribuye en formato transformers con pesos completos, listo para usarse con el chat template original de Qwen2.5.

El problema que aborda es la baja fiabilidad de un modelo generalista en tareas de comprensión y decisión clínica: según la model card, el ajuste eleva el pass@1 en Medicina del 28,0% del base al 61,0% (+33,0 puntos porcentuales), utilizando no más de 720 ejemplos de entrenamiento generados con la metodología CAPS. Es relevante ahora porque demuestra que un ajuste fino pequeño y dirigido sobre un 7B abierto puede duplicar el rendimiento en un dominio vertical, lo que resulta atractivo para equipos que quieren desplegar asistencia documental biomédica en infraestructura propia.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card; no se ha encontrado información adicional en la búsqueda web (el único resultado devuelto es una página genérica de ChatGPT, sin relación con este modelo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (no disponible el detalle de capas y dimensiones en la informacion proporcionada) |
| Parametros totales | 7.615.616.512 (BF16, 4 shards safetensors) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); pipeline text-generation y text-generation-inference |

## Arquitectura y entrenamiento

El modelo es un Qwen2 denso de 7.615.616.512 parámetros, inicializado desde Qwen/Qwen2.5-7B-Instruct y sometido a supervisión de parámetros completos (full-parameter SFT) para razonamiento de decisión biomédica y médica. El checkpoint publicado corresponde a la época 3 del entrenamiento y se ofrece con pesos completos en BF16, sin cuantizar, en cuatro shards safetensors. Se mantiene el chat template del modelo base, por lo que no hay cambios en el formato de prompts.

Los datos de entrenamiento proceden de la suite CAPS: la model card indica que se usaron como máximo 720 ejemplos generados por CAPS por dominio. El mismo proceso se aplicó a cinco dominios (Matemáticas, Código, Finanzas, Medicina y Derecho), y los resultados comparativos se reportan a nivel de pass@1 frente al base. No se detalla en la información disponible la composición exacta del dataset, el número total de tokens de entrenamiento ni si se aplicó RLHF, DPO o alguna fase de alineamiento posterior al SFT.

## Capacidades

- Generación de texto conversacional en inglés con el chat template de Qwen2.5.
- Razonamiento y comprensión lectora biomédica orientada a preguntas tipo PubMedQA (etiqueta pubmedqa en el Hub).
- Razonamiento de decisión en contexto médico, con una mejora reportada de +33,0 pp en pass@1 en el dominio de Medicina.
- Integración directa con la librería transformers (AutoModelForCausalLM, AutoTokenizer) y con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de razonamiento biomédico en banco de pruebas: usar el modelo como checkpoint de referencia en PubMedQA o suites médicas internas, aprovechando la mejora de 33 puntos porcentuales frente al base para medir el efecto de un ajuste fino pequeño.
- Recuperación y síntesis de literatura científica: dado un contexto con fragmentos de artículos, generar respuestas de comprensión lectora en inglés; el ajuste sobre datos biomédicos reduce el desvío hacia respuestas genéricas.
- Prototipos de asistencia documental para equipos clínicos: ayuda a redactar resúmenes de casos, glosarios de términos o preguntas de estudio, siempre con supervisión humana y sin uso diagnóstico.
- Generación de preguntas y respuestas médicas para formación: crear conjuntos de preguntas de evaluación tipo examen a partir de material verificado y filtrar después con revisores expertos.
- Investigación sobre ajuste fino eficiente: replicar el protocolo CAPS con menos de 720 ejemplos por dominio para estudiar cuánto rendimiento especializado se obtiene con presupuesto reducido.
- Despliegue on-premise con text-generation-inference: servir el endpoint compatible con la API estándar de generación en infraestructura propia, manteniendo la licencia Apache 2.0 sin restricciones comerciales.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las tasas pass@1 de la suite CAPS. La columna CAPS corresponde al checkpoint por dominio y la comparativa se hace frente al modelo base Qwen2.5-7B-Instruct.

| Dominio | Base (Qwen2.5-7B-Instruct) | CAPS (checkpoint del dominio) | Diferencia |
|---|---|---|---|
| Matematicas | 62,8% | 74,4% | +11,7 pp |
| Codigo | 16,0% | 22,0% | +6,0 pp |
| Finanzas | 10,0% | 35,0% | +25,0 pp |
| Medicina | 28,0% | 61,0% | +33,0 pp |
| Derecho | 72,0% | 84,0% | +12,0 pp |

El checkpoint publicado corresponde a la fila de Medicina: 61,0% de pass@1 frente al 28,0% del base. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan aproximadamente 15,2 GB (coincide con el tamaño del repo); a 8 bits rondaría 7,6 GB y a 4 bits unos 3,8-4,2 GB, valores estimados a partir del número de parámetros, no publicados por el autor.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para BF16 con el contexto completo; RTX 4090 (24 GB) permite inferencia BF16 con margen ajustado o cuantización a 8 bits.
- GPU de consumo: cabe en GPUs de consumo de 24 GB (RTX 3090/4090) en BF16 o 8 bits, y en tarjetas de 12-16 GB si se cuantiza a 4 bits; esta última estimación no está verificada por el autor.
- Opciones de despliegue: transformers (código de ejemplo incluido en la model card), text-generation-inference y endpoints compatibles. No se mencionan GGUF, llama.cpp ni Ollama en la información proporcionada, aunque la conversión a GGUF sería posible a partir de los safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el dominio | Licencia |
|---|---|---|---|---|
| InfronAI/Qwen2.5-7B-Instruct-Medicine | 7,6B (dense) | No disponible | 61,0% pass@1 (Medicina, 28,0% base) | Apache 2.0 |
| Qwen/Qwen2.5-7B-Instruct | 7,6B (dense) | No disponible | 28,0% pass@1 (Medicina, 62,8% Matematicas) | Apache 2.0 |
| Qwen2.5-7B-Instruct (CAPS en otros dominios) | 7,6B (dense) | No disponible | 84,0% Derecho, 74,4% Matematicas, 35,0% Finanzas, 22,0% Codigo | Apache 2.0 |

El resto de checkpoints de la suite CAPS no aparecen listados en la información disponible más allá de este modelo; no se han encontrado benchmarks comparativos con otros modelos médicos como Meditron, BioMistral o Llama-3-8B-Med en la información proporcionada, por lo que se indica "no disponible" para esas comparaciones.

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo es de investigación, destinado solo a benchmarks de comprensión lectora biomédica y razonamiento de decisión, y que no debe usarse para diagnóstico clínico ni consejo médico.
- Riesgo de alucinación: es un modelo generativo de 7B ajustado con pocos ejemplos por dominio; cualquier salida debe verificarse antes de usarse en contextos sanitarios o regulatorios.
- Idioma: solo inglés; el rendimiento en castellano no está evaluado ni documentado.
- Sesgos conocidos: no se han publicado análisis de sesgos en la información disponible; se heredan los del base Qwen2.5-7B-Instruct, que no se detallan aquí.
- Dependencia del chat template de Qwen2.5: la model card recomienda usar el template original; no se documenta ningún system prompt o instrucción especial adicional.
- Métricas limitadas: el único dato publicado es pass@1 en la suite CAPS; sin MMLU, HumanEval u otros benchmarks no se puede evaluar la degradación en capacidades generales tras el SFT.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el aviso de no uso clínico conviene trasladarlo a producto y documentación.
- Fecha y madurez: el repositorio es muy reciente (creado y actualizado el 2026-12-30) y no tiene descargas, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InfronAI/Qwen2.5-7B-Instruct-Medicine
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Figura de resultados CAPS (pass@1): ./figure_pass_at_1.png y ./figure_pass_at_1.pdf (rutas relativas dentro del repositorio del modelo)
- Paper, blog o demo adicionales: no disponible en la información proporcionada
- Único resultado de búsqueda web devuelto (sin relación con el modelo): https://openai.com/fr-FR/index/chatgpt/
