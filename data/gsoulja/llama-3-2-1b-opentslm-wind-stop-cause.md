# gsoulja/Llama-3.2-1B-OpenTSLM-wind-stop-cause

## Resumen

`gsoulja/Llama-3.2-1B-OpenTSLM-wind-stop-cause` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-1B` de Meta, publicado por el usuario `gsoulja` en Hugging Face. El modelo está orientado a series temporales (time-series) aplicadas a energía eólica y datos SCADA, concretamente a la clasificación de causas de parada ("stop cause") en aerogeneradores mediante un esquema de pregunta-respuesta. Forma parte del ecosistema OpenTSLM, que adapta modelos de lenguaje a tareas de modelado de series temporales.

El pipeline declarado es `question-answering` y las etiquetas incluyen `time-series-classification`, `wind-energy`, `scada` y `opentslm`. El repositorio está marcado como restringido (gated), requiere aceptar condiciones en Hugging Face y no presenta descargas ni likes en el momento de la consulta. El tamaño del repositorio figura como 0.0 GB, lo que sugiere que los pesos no están materializados o que la información de tamaño no está actualizada.

Se trata de un modelo de nicho, de muy pequeño tamaño (1B parámetros, heredado del base), pensado para investigación aplicada en mantenimiento predictivo de parques eólicos más que para uso generalista. La información pública disponible es muy limitada y muchos datos técnicos no están especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 1B); adaptación OpenTSLM para series temporales |
| Parametros totales | ~1.000 millones (heredados de Llama-3.2-1B; cifra no confirmada en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el base Llama 3.2 1B soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.2 Community License (`llama3.2`) |
| Formato de pesos | Safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B`, un transformer decoder-only de la familia Llama 3.2 con aproximadamente 1.000 millones de parámetros. Sobre esa base se aplica un ajuste fino orientado a OpenTSLM, un marco que incorpora series temporales como entrada al modelo de lenguaje para resolver tareas de clasificación y question-answering sobre datos temporales. En este caso concreto, la tarea es identificar la causa de parada de aerogeneradores a partir de registros SCADA.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de tokens vistos ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas (decodificación especulativa, atención lineal, mecanismos de fusión de series temporales, etc.) más allá de la propia adaptación OpenTSLM. Toda esta información debe considerarse no disponible.

## Capacidades

- Clasificación de series temporales aplicada a datos SCADA de parques eólicos.
- Respuesta a preguntas (question-answering) sobre causas de parada de aerogeneradores.
- Procesamiento de entradas temporales multimodalidad texto + serie temporal (según el marco OpenTSLM).
- Generación de texto en inglés como capacidad heredada del base Llama 3.2 1B.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- No se documentan modos especiales (thinking mode, visión, audio).

## Casos de uso

- Mantenimiento predictivo en parques eólicos: el modelo recibe ventanas de datos SCADA (temperatura, vibración, potencia, revoluciones) y devuelve la causa probable de una parada, permitiendo priorizar inspecciones y reducir tiempos de inactividad.
- Clasificación automática de alarmas: integrado en un pipeline de ingesta SCADA, etiqueta eventos de parada con su causa raíz para alimentar dashboards de operación y O&M.
- Análisis post-mortem de incidentes: dado un histórico de una turbina, el modelo responde preguntas del tipo "¿por qué se detuvo el aerogenerador el 12 de marzo?" apoyándose en la serie temporal asociada.
- Enrutado de tickets de mantenimiento: la causa clasificada se usa para asignar el ticket al equipo especializado (eléctrico, mecánico, hidráulico, control) sin intervención manual.
- Investigación en OpenTSLM: el modelo sirve como punto de partida para experimentos de adaptación de LLM a series temporales industriales, al ser un fine-tune pequeño y reproducible sobre Llama 3.2 1B.
- Prototipado en entornos con recursos limitados: al ser un modelo de 1B parámetros, puede desplegarse en una GPU consumer para validar pipelines de clasificación de causas de parada antes de escalar a modelos mayores.
- Etiquetado asistido de datasets SCADA: el modelo propone causas de parada sobre datos históricos no etiquetados, que luego son revisadas por un ingeniero para construir datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 2-3 GB para los pesos de un modelo de 1B parámetros, más overhead de activaciones y contexto.
- En cuantización de 8 bits: aproximadamente 1-1,5 GB de VRAM.
- En cuantización de 4 bits: aproximadamente 0,7-1 GB de VRAM (estimaciones orientativas; no confirmadas por la model card).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter (A100, H100) aunque estén sobredimensionadas.
- Cabe en GPU consumer: sí, con amplio margen, incluso en GPUs de 6-8 GB de VRAM.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors, es compatible con `transformers`, vLLM, TGI y, tras conversión a GGUF, con llama.cpp y Ollama. No se documenta compatibilidad específica con el pipeline OpenTSLM en producción.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsoulja/Llama-3.2-1B-OpenTSLM-wind-stop-cause | ~1B | No disponible | Clasificación de series temporales / QA sobre SCADA eólico | Llama 3.2 | Gated en HF |
| meta-llama/Llama-3.2-1B | ~1B | 128K tokens | LLM generalista | Llama 3.2 | Público en HF |
| Otros fine-tunes OpenTSLM | No disponible | No disponible | Series temporales | Variable | No disponible |

No se dispone de información suficiente para comparar el rendimiento con alternativas específicas de clasificación de series temporales (por ejemplo, modelos especializados tipo TimeGPT, Chronos o PatchTST), ya que no hay benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al derivar de Llama 3.2 1B hereda los sesgos del modelo base, además de posibles sesgos específicos del dataset SCADA utilizado (posiblemente de un parque o fabricante concreto).
- Riesgo de alucinación: presente, como en cualquier LLM; en tareas de clasificación de causas de parada, una etiqueta incorrecta puede tener consecuencias operativas.
- Limitaciones de contexto o idioma: el modelo solo declara inglés; no se especifica la longitud máxima de serie temporal que OpenTSLM puede procesar.
- Restricciones de licencia: la licencia Llama 3.2 Community License impone condiciones para uso comercial (umbral de usuarios mensuales, atribución, restricciones de uso aceptable). Es necesario revisar los términos antes de un despliegue comercial.
- Acceso restringido: el repositorio está marcado como gated en Hugging Face, por lo que es necesario aceptar condiciones y autenticarse para descargar los pesos.
- Tamaño del repositorio de 0.0 GB: sugiere que los pesos pueden no estar disponibles o que la información del repo está incompleta; conviene verificar antes de integrarlo en un pipeline.
- Sin benchmarks ni model card detallada: la ausencia de métricas publicadas impide validar el rendimiento real del modelo en producción; se recomienda evaluarlo con un conjunto de validación propio antes de adoptarlo.
- Dominio muy específico: el modelo está ajustado a energía eólica y SCADA; su uso fuera de ese dominio no está respaldado por evidencia.

## Enlaces

- Hugging Face: https://huggingface.co/gsoulja/Llama-3.2-1B-OpenTSLM-wind-stop-cause
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
