# dokdo2013/Hana-0.1-500M-Instruct

## Resumen

Hana-0.1-500M-Instruct es un modelo de lenguaje conversacional de 499 millones de parámetros desarrollado por dokdo2013 (Hana Labs), entrenado desde cero sobre una base propia y afinado para instrucciones con datos exclusivamente públicos. Se trata de la variante instruct del checkpoint `Hana-0.1-500M-Base`, un modelo preentrenado con 10.000 millones de tokens de datos públicos y limpios, sin salidas sintéticas de modelos propietarios (GPT, Claude o Gemini). Su relevancia radica en demostrar que es posible construir un asistente conversacional funcional en coreano con un presupuesto de entrenamiento de aproximadamente 0,24 dólares estadounidenses y una licencia Apache 2.0 plenamente permisiva.

El modelo emplea una arquitectura transformer de tipo Qwen3 con proyecciones de residuo plegadas (residual-folded projections) y tokenizador específico para coreano, lo que reduce el coste por token en ese idioma. Su ventana de contexto no está documentada en la información disponible. Está diseñado para despliegue en hardware de consumo y entornos con recursos muy limitados, con soporte para vLLM, Ollama y llama.cpp a través de cuantizaciones GGUF.

La propuesta de valor es doble: por un lado, un pipeline de datos 100 % auditable con cero contaminación de modelos frontera; por otro, una arquitectura de seguridad desacoplada que evita el sobreajuste a rechazos en un modelo de tamaño tan reducido. Es una pieza interesante para investigación en eficiencia, para despliegues edge en coreano y como referencia de entrenamiento reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 con proyecciones de residuo plegadas (residual-folded) |
| Parametros totales | 499.192.832 (~500M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q8_0 y otras variantes en el repo GGUF); bfloat16 y float32 en safetensors |
| Idiomas soportados | Coreano (ko) e inglés (en); datos de SFT con 84,7 % coreano |
| Licencia | Apache 2.0 (con NOTICE de atribución de datasets) |
| Formato de pesos | safetensors (transformers); GGUF (Ollama / llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 500M parámetros con arquitectura basada en Qwen3 y tokenizador específico para coreano. Una particularidad técnica relevante es el uso de proyecciones de residuo plegadas (1/L residual-folded projection weights), lo que obliga a cargar el modelo en bfloat16 o float32 y desaconseja float16 por problemas de precisión numérica. El checkpoint base se entrenó desde cero con 10.000 millones de tokens de datos públicos y limpios.

El ajuste fino supervisado (SFT) se realizó sobre un bundle sellado de 26.117 conversaciones de entrenamiento y 500 de validación, con un 84,7 % en coreano (22.124 conversaciones) y un 15,3 % en inglés (3.993), sumando 3,93 millones de tokens supervisados por época. Las fuentes incluyen el dataset propio `Hana-Public-Ko-SFT-20k` (19.372 conversaciones generadas con Qwen3-14B-FP8 sobre documentos públicos verificados en coreano), `smol-smoltalk`, `Dolci-Instruct-SFT`, `Nemotron-Post-Training-Dataset-v1`, `aya_dataset`, `oasst1` y `oasst2`, además de semillas humanas originales. Se aplicaron filtros estrictos: 0 truncamientos, 0 fugas de validación y 204 colisiones de benchmark eliminadas.

El entrenamiento consistió en 2 épocas (222 pasos, 7,85 millones de tokens supervisados acumulados) sobre una única NVIDIA RTX 5090 en 17 minutos, con un coste estimado de 0,24 USD. La pérdida de validación bajó de 2,02959 (perplejidad 7,611) a 1,63352 (perplejidad 5,122). Se verificó paridad numérica con Hugging Face: `tied_ok=true`, `top1_agreement=1.0`, `max_abs_diff=6,29e-5` y `max_cache_diff=3,91e-5`.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento básico y recuerdo factual en coreano (por ejemplo, recuperación de artículos constitucionales).
- Resumen fundamentado (grounded summarization) sin alucinación apreciable en las pruebas del autor.
- Adherencia a restricciones de longitud (por ejemplo, respuestas en dos frases).
- Seguimiento de instrucciones conversacionales simples y seguimientos multi-turno básicos.
- Terminación limpia con el token `<|im_end|>`.
- Uso de herramientas (tool calling) a nivel básico, con semillas específicas de tool-use en el SFT, aunque la sintaxis estructurada estricta es un eje débil declarado.
- Capacidad multilingüe limitada a coreano e inglés.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente conversacional edge en coreano: el modelo cabe en GPUs de consumo y puede ejecutarse con Ollama o llama.cpp en cuantización Q8_0, lo que lo hace adecuado para aplicaciones de escritorio o dispositivos con recursos limitados que requieran privacidad total.
- Chatbot de atención al cliente de baja latencia en coreano: con 500M parámetros y respuestas concisas, puede gestionar saludos y consultas frecuentes en entornos donde el coste por inferencia es crítico.
- Investigación en eficiencia de entrenamiento: su pipeline reproducible (17 minutos en una RTX 5090, 0,24 USD) y sus manifiestos públicos en GitHub lo convierten en una referencia para estudiar SFT de bajo presupuesto.
- Generación de resúmenes fundamentados sobre documentos públicos coreanos: el modelo muestra buen comportamiento en summarization anclada, útil para pipelines de procesamiento documental.
- Filtrado y reescritura de texto en coreano: puede emplearse como componente de preprocesamiento en pipelines más grandes, reescribiendo o normalizando contenido antes de pasarlo a un modelo mayor.
- Prototipado rápido de asistentes con restricciones de formato: su capacidad de respetar límites de longitud (dos frases) lo hace útil para generar respuestas breves en interfaces de usuario compactas.
- Base para experimentos de seguridad desacoplada: su diseño de guardrails mínimos en pesos permite investigar arquitecturas de seguridad externas (clasificadores, filtros) sin sufrir rechazos falsos excesivos.

## Benchmarks y rendimiento

Evaluación en la suite de desarrollo coreana determinista de 17 ítems del autor (`eval/dev/hana_500m_dev_v1.jsonl`, temperatura 0,0, `repetition_penalty=1.12`):

| Metrica | Resultado |
|---|---|
| Tasa de aprobación estricta por ítem (todos los criterios) | 8 / 17 (47,1 %) |
| Satisfacción de criterios finos | 86 / 96 (89,6 %) |
| Pérdida de validación (SFT) | 1,63352 (perplejidad 5,122) |
| Pérdida de validación (base, antes de SFT) | 2,02959 (perplejidad 7,611) |

Ejes declarados como débiles por el autor: sintaxis estricta de tool-call estructurado, abstención ante hechos desconocidos o futuros, aritmética multi-paso y rechazo consistente de peticiones dañinas. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 (500M parámetros × 2 bytes), en torno a 0,5-0,6 GB en cuantización GGUF Q8_0, y menos de 0,5 GB en cuantizaciones de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; entrenamiento verificado en una NVIDIA RTX 5090.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, así como en iGPU y CPU con llama.cpp.
- Opciones de despliegue: transformers (bfloat16 o float32, nunca float16), vLLM (`vllm serve ... --dtype bfloat16`), Ollama (`ollama run hf.co/dokdo2013/Hana-0.1-500M-Instruct-GGUF:Q8_0`), llama.cpp y text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera throughput muy alto y latencia de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Hana-0.1-500M-Instruct | 500M | No disponible | ko, en | Apache 2.0 | Entrenado desde cero, 100 % datos públicos, SFT de 0,24 USD |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 tokens | Multilingüe (incluye ko) | Apache 2.0 | Referencia de la familia Qwen; ampliamente desplegado |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens | Principalmente inglés | Apache 2.0 | Enfoque en eficiencia, menor cobertura de coreano |
| Gemma-2-2B-it | 2.000M | 8.192 tokens | Multilingüe | Gemma License | Mayor tamaño y calidad, licencia no Apache |

La comparativa de rendimiento directo con estos modelos no está disponible en la información proporcionada. La ventaja diferencial de Hana es su tokenizador coreano específico y su pipeline de datos auditable sin salidas de modelos propietarios; su desventaja es el tamaño reducido y la falta de benchmarks estándar publicados.

## Limitaciones y advertencias

- Tamaño muy reducido (500M): capacidad limitada para razonamiento complejo, aritmética multi-paso y conocimiento factual extenso.
- Eje débil declarado en tool calling estructurado: la sintaxis estricta de llamadas a herramientas no es fiable.
- Dificultad para abstenerse ante hechos desconocidos o futuros: riesgo de alucinación en preguntas fuera de distribución.
- Rechazo inconsistente de peticiones dañinas: la seguridad en pesos es mínima por diseño (arquitectura de seguridad desacoplada); requiere filtros externos en producción.
- Cobertura lingüística limitada a coreano e inglés; el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no documentada: no se debe asumir una ventana amplia para documentos largos.
- Carga en float16 desaconsejada por las proyecciones de residuo plegadas; usar bfloat16 o float32.
- Requiere `repetition_penalty` en torno a 1,12 y temperatura 0,7 para generación limpia en coreano; sin estos ajustes puede degradarse la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el NOTICE incluye atribuciones de datasets (CC-BY-SA-4.0, ODC-BY, CC-BY-4.0) que deben respetarse.
- Sin datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K): la evaluación se limita a la suite propia del autor de 17 ítems.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dokdo2013/Hana-0.1-500M-Instruct
- Modelo base: https://huggingface.co/dokdo2013/Hana-0.1-500M-Base
- Cuantizaciones GGUF: https://huggingface.co/dokdo2013/Hana-0.1-500M-Instruct-GGUF
- Dataset de SFT coreano: https://huggingface.co/datasets/dokdo2013/Hana-Public-Ko-SFT-20k
- Repositorio de código, manifiestos y evaluación: https://github.com/dokdo2013/hana
- Sitio web: https://hanalabs.kr
