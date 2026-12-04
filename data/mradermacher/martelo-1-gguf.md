# mradermacher/Martelo-1-GGUF

## Resumen

Martelo-1 es un modelo de decisión y clasificación orientado a la administración pública brasileña, desarrollado originalmente por fabriciocarraro y distribuido en formato GGUF por mradermacher. Con 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), está diseñado para tareas de clasificación, toma de decisiones y uso de herramientas (tool use) en contextos administrativos, con soporte para portugués (incluida la variante brasileña pt-br) e inglés.

El modelo se presenta como una alternativa especializada frente a los modelos de propósito general, enfocándose en calibración de decisiones y clasificación dentro del dominio de la administración pública. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo hace atractivo para integraciones en sistemas gubernamentales o de servicios públicos digitales.

Esta ficha cubre la versión cuantizada publicada por mradermacher, que ofrece un conjunto de cuantizaciones estáticas en formato GGUF (desde Q2_K hasta f16) para facilitar el despliegue en hardware de consumo y entornos con recursos limitados. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada en la model card proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, inferido del uso de transformers y safetensors) |
| Parámetros totales | 4.205.751.296 (~4,2 B) |
| Parámetros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | portugués (pt), portugués brasileño (pt-br), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la model card proporcionada. Por el uso de la librería transformers y el tamaño de parámetros (4,2 B), se trata presumiblemente de un transformer decoder-only, pero no se confirma el tipo exacto (dense, MoE, híbrido). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado.

La model card del repositorio GGUF es una ficha de cuantización generada por mradermacher, que remite al modelo base fabriciocarraro/Martelo-1 para los detalles originales. Las innovaciones técnicas destacables no están documentadas en la información disponible; el énfasis del modelo está en la calibración de decisiones y la clasificación en el dominio de la administración pública, según las etiquetas de la model card.

## Capacidades

- Clasificación y toma de decisiones en dominios administrativos y de servicios públicos.
- Uso de herramientas (tool use) y function calling, según las etiquetas del modelo.
- Calibración de confianza en las decisiones, orientada a entornos donde la incertidumbre debe cuantificarse.
- Generación de texto conversacional (etiqueta "conversational").
- Soporte multilingüe limitado a portugués (pt, pt-br) e inglés (en).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Clasificación de solicitudes ciudadanas: el modelo puede categorizar peticiones o documentos administrativos en portugués brasileño, aprovechando su especialización en el dominio de la administración pública para enrutar trámites al departamento correspondiente.
- Toma de decisiones asistida en servicios públicos: con su enfoque en calibración, puede emplearse para puntuar o priorizar casos con un nivel de confianza explícito, útil en sistemas de triaje.
- Integración de tool calling en backends administrativos: el soporte de uso de herramientas permite conectar el modelo a APIs internas (consultas de estado de expedientes, bases de datos de ciudadanos) en flujos automatizados.
- Asistentes conversacionales en portugués para atención al ciudadano: su naturaleza conversacional y su cobertura de pt-br lo hacen adecuado para chatbots de información pública en hardware modesto gracias a las cuantizaciones Q4.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K a Q4_K permiten ejecutar el modelo en GPUs de consumo o incluso en CPU con llama.cpp, facilitando pilotos en infraestructuras públicas sin GPUs de datacenter.
- Clasificación y moderación de contenido en portugués: puede emplearse para etiquetar o filtrar textos en portugués brasileño en pipelines de contenido, aunque su especialización administrativa limita su generalidad.
- Evaluación de calibración en investigación: útil como modelo de referencia para estudiar la calibración de decisiones en modelos pequeños especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K), 2,7-2,8 GB (Q4_K_S / Q4_K_M), 3,6 GB (Q6_K), 4,6 GB (Q8_0) y 8,5 GB (f16), según los tamaños de archivo publicados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor throughput; A100/H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 6-8 GB de VRAM para cuantizaciones Q4-Q8; las cuantizaciones Q2-Q3 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers. No se confirma soporte de vLLM o TGI para la versión GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (clasificación y decisiones en administración pública en portugués). Se indica "no disponible" para evitar inferencias sin datos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Martelo-1 (GGUF) | ~4,2 B | no disponible | Apache 2.0 | Hugging Face (mradermacher y fabriciocarraro) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información sobre arquitectura, datos de entrenamiento y benchmarks es muy limitada; no se puede evaluar rigurosamente su calidad frente a alternativas.
- Riesgo de alucinación inherente a los modelos generativos; en tareas de clasificación y decisión administrativa, la calibración declarada debe validarse empíricamente antes de producción.
- Cobertura lingüística restringida a portugués e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Sesgos potenciales derivados de los datos de entrenamiento no documentados; especialmente relevante en dominios administrativos donde la equidad es crítica.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base original y las implicaciones legales en el sector público.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar la calidad de clasificación y calibración; se recomienda Q4_K_M o superior para producción.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluación de riesgos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Martelo-1-GGUF
- Modelo base: https://huggingface.co/fabriciocarraro/Martelo-1
- Página de descargas del cuantizador: https://hf.tst.eu/model#Martelo-1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
