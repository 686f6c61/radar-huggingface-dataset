# mradermacher/hemma-gemma-4-12b-v0.7-i1-GGUF

## Resumen

Hemma Gemma 4 12B v0.7 es un modelo de lenguaje de 11.907.350.576 parámetros (aproximadamente 12B) desarrollado por el equipo de NAISS (National Academic Infrastructure for Supercomputing in Sweden) y publicado en el Hub bajo el identificador `naiss-se/hemma-gemma-4-12b-v0.7`. Se trata de un ajuste fino del modelo base Gemma de Google orientado específicamente al sueco, con datos abiertos suecos (Kolada, SCB), y entrenado mediante técnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO, además de evaluación con EuroEval. La versión aquí descrita es una cuantización GGUF con imatrix generada por mradermacher.

El modelo está pensado para tareas de comprensión y generación en sueco e inglés, con un enfoque en datos estructurados y de dominio público sueco (estadísticas oficiales, indicadores municipales). La model card indica además que se trata de un modelo con capacidades de visión, ya que los archivos mmproj (proyector multimodal) se distribuyen en el repositorio estático asociado.

Esta ficha documenta la cuantización GGUF i1 (imatrix) del modelo, que ofrece un abanico de cuantizaciones desde IQ1_S (3,1 GB) hasta Q6_K (9,9 GB), lo que permite desplegarlo en hardware de consumo. La licencia es la Gemma License, con las restricciones que ello implica para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma; detalles específicos no disponibles) |
| Parámetros totales | 11.907.350.576 (~12B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más imatrix) |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | gemma (Gemma License) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); repositorio estático con cuantizaciones estáticas y posibles mmproj |

## Arquitectura y entrenamiento

El modelo base es `naiss-se/hemma-gemma-4-12b-v0.7`, un ajuste fino de la familia Gemma de Google. La información disponible no detalla la arquitectura interna más allá de tratarse de un transformer derivado de Gemma; no se especifican número de capas, dimensión oculta ni mecanismos de atención alternativos. El tamaño de pesos completos es de 11.907.350.576 parámetros.

El entrenamiento se realizó con técnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), según las etiquetas de la model card. Los datos de entrenamiento incluyen conjuntos abiertos suecos, con mención explícita a Kolada (base de datos de indicadores municipales) y SCB (Statistiska centralbyrån, oficina de estadística de Suecia). La evaluación se realizó con EuroEval, el marco de evaluación de modelos en lenguas europeas. No se dispone del número de tokens de entrenamiento ni de la composición exacta del dataset. La model card indica que se trata de un modelo de visión, con archivos mmproj en el repositorio estático, lo que sugiere capacidades multimodales, aunque no se detallan.

## Capacidades

- Generación de texto conversacional en sueco e inglés.
- Razonamiento y respuesta sobre datos abiertos suecos (estadísticas, indicadores municipales).
- Capacidades de visión (según la model card, con archivos mmproj en el repositorio estático; no se detallan tareas concretas).
- Ajuste mediante RLVR/GRPO, orientado a tareas con recompensas verificables.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a sueco e inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Consulta de estadísticas oficiales suecas: el modelo puede responder preguntas sobre indicadores municipales y datos de Kolada/SCB, aprovechando su ajuste específico sobre estos conjuntos; adecuado para portales de datos abiertos y administraciones públicas.
- Asistencia ciudadana en sueco: atención automatizada en lengua sueca para trámites y consultas administrativas, gracias a su entrenamiento específico en el idioma y en datos públicos suecos.
- Análisis de documentos estadísticos: extracción y resumen de tablas y cifras de informes oficiales, con salida en sueco o inglés.
- Generación de contenido divulgativo en sueco: redacción de notas de prensa o explicaciones sobre datos públicos para medios y organismos.
- Investigación en PLN sueco: modelo de referencia para experimentos de ajuste con RLVR/GRPO y evaluación con EuroEval en el ámbito académico.
- Despliegue en hardware de consumo: gracias a las cuantizaciones GGUF desde 3,1 GB (IQ1_S) hasta 9,9 GB (Q6_K), puede ejecutarse en estaciones de trabajo con GPU de gama media para prototipos y demos.
- Procesamiento multimodal básico: si se emplean los archivos mmproj del repositorio estático, podría usarse para tareas de descripción de imágenes en sueco, aunque la información disponible no detalla el alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona el uso de EuroEval como marco de evaluación, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de las tareas de EuroEval.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): IQ1_S ~3,1 GB; IQ2_M ~4,5 GB; Q3_K_M ~6,2 GB; IQ4_XS ~6,7 GB; Q4_K_M ~7,5 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB (más overhead de contexto y KV cache).
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una RTX 3090/4090 (24 GB) o A100/H100 para mayor contexto y throughput; para cuantizaciones IQ2/IQ3, GPU de 8-12 GB como RTX 3060/4070.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con Q4_K_M o inferiores; en RTX 4090 con Q6_K y contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la model card indica compatibilidad con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hemma Gemma 4 12B v0.7 (esta ficha) | ~12B | no disponible | sv, en | Gemma License | GGUF en HF |
| Gemma 2 9B (Google) | 9B | 8K | multilingüe | Gemma License | HF, GGUF |
| Gemma 3 12B (Google) | 12B | 128K | multilingüe | Gemma License | HF, GGUF |
| Modelos nórdicos tipo GPT-SW3 | ~3-40B | variable | sv, en | variable | HF |

La comparativa se limita a modelos de la misma familia y a alternativas nórdicas; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos abiertos suecos, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo generativo; especialmente relevante en consultas estadísticas, donde conviene verificar cifras contra la fuente original.
- Limitaciones de contexto o idioma: la model card solo declara sueco e inglés; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: la Gemma License impone condiciones de uso, incluidas restricciones para uso comercial y obligaciones de atribución; revisar los términos antes de desplegar en producción.
- Caveat para producción: las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- La información sobre tool calling, agentes y modo thinking no está disponible, por lo que no debe asumirse su soporte.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.7-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.7-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- Página de descargas del autor: https://hf.tst.eu/model#hemma-gemma-4-12b-v0.7-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
