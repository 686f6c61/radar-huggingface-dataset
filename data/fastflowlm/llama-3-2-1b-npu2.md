# FastFlowLM/Llama-3.2-1B-NPU2

## Resumen

FastFlowLM/Llama-3.2-1B-NPU2 es una variante optimizada del modelo Llama 3.2 1B Instruct de Meta AI, publicada por FastFlowLM para su ejecución en las unidades de procesamiento neuronal (NPU) XDNA2 integradas en los procesadores AMD Ryzen AI. El modelo conserva la arquitectura y los pesos originales de Llama 3.2 1B Instruct, incorporando optimizaciones de cuantización y ajustes de bajo nivel orientados al runtime de FastFlowLM sobre NPU.

Con 1.000 millones de parámetros y una ventana de contexto de 128.000 tokens (heredada del modelo base), esta variante está pensada para inferencia local en dispositivos con NPU AMD, lo que permite ejecutar un LLM conversacional sin depender de GPU dedicada ni de servicios en la nube. Su relevancia radica en la creciente adopción de NPUs en portátiles y equipos de sobremesa con Ryzen AI, donde la eficiencia energética y la latencia de inferencia local son críticas.

El repositorio ocupa 2,6 GB y está sujeto a la licencia Llama 3.2 Community License de Meta, con las restricciones de uso comercial que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Instruct) |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no confirmada en la model card) |
| Tipos de cuantizacion | Cuantizacion optimizada para NPU XDNA2 (formato especifico no disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | No disponible (repo de 2,6 GB; formato especifico no indicado) |

## Arquitectura y entrenamiento

El modelo es una variante de Llama 3.2 1B Instruct, un transformer decoder-only denso de 1.000 millones de parámetros desarrollado por Meta AI. La model card indica que se preservan la arquitectura y los pesos originales, con posibles optimizaciones mediante cuantización, ajuste de bajo nivel o mejoras de runtime adaptadas a NPUs mediante FastFlowLM. No se proporcionan detalles sobre datos de entrenamiento adicionales, número de tokens, composición del dataset ni procesos de RLHF o DPO específicos de esta variante.

La innovación principal de esta publicación no reside en el entrenamiento, sino en la adaptación para ejecución en NPU XDNA2 de AMD Ryzen AI. Esto implica un runtime especializado (FastFlowLM) que aprovecha la unidad neuronal integrada en el SoC, reduciendo la dependencia de GPU y mejorando la eficiencia energética en inferencia local.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento básico y respuesta a instrucciones (hereda las capacidades de Llama 3.2 1B Instruct).
- Generación de código y matemáticas a nivel de modelo de 1B (capacidad limitada por el tamaño).
- Soporte de tool calling y function calling heredado del modelo base Instruct.
- Capacidades multilingües limitadas al inglés.
- Ejecución en NPU XDNA2 de AMD Ryzen AI mediante el runtime FastFlowLM.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Experimentación en dispositivo local: ejecutar un LLM conversacional directamente en la NPU de un portátil o equipo con Ryzen AI, sin GPU dedicada ni conexión a la nube, para pruebas de concepto y desarrollo.
- Asistentes locales de bajo consumo: integrar el modelo en aplicaciones de escritorio que requieran respuestas conversacionales con eficiencia energética, aprovechando la NPU para reducir el consumo frente a inferencia en CPU o GPU.
- Investigación académica en inferencia en hardware heterogéneo: estudiar el rendimiento y las características de la inferencia de LLMs en NPUs XDNA2 frente a GPU y CPU.
- Prototipado de agentes locales: usar el soporte de tool calling del modelo base para construir agentes simples que operen en local con latencia baja.
- Automatización de tareas de texto en entornos sin conectividad: clasificación, resumen y generación de respuestas en aplicaciones offline sobre hardware Ryzen AI.
- Evaluación de pipelines de cuantización para NPU: servir como referencia para medir el impacto de la cuantización y el runtime FastFlowLM en la calidad de salida de un modelo de 1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,6 GB, por lo que la huella en memoria es del orden de 2-3 GB según el formato de cuantización.
- Hardware objetivo: NPUs XDNA2 integradas en procesadores AMD Ryzen AI (requisito explícito de la model card: "XDNA2 Only").
- No está diseñado para ejecutarse en GPU dedicadas (A100, H100, RTX 4090) ni en CPU convencional según la información disponible; el runtime FastFlowLM está orientado a NPU.
- Opciones de despliegue: runtime FastFlowLM sobre NPU AMD Ryzen AI. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| FastFlowLM/Llama-3.2-1B-NPU2 | 1B | 128.000 tokens (heredado) | Llama 3.2 Community License | NPU AMD XDNA2 |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128.000 tokens | Llama 3.2 Community License | GPU/CPU genérico |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | GPU/CPU genérico |

La variante NPU2 se diferencia del modelo base de Meta únicamente en la optimización para NPU XDNA2 y el runtime FastFlowLM; en parámetros, contexto y licencia es equivalente a Llama 3.2 1B Instruct. Frente a Llama 3.2 3B, ofrece menor tamaño y menor coste computacional a cambio de menor capacidad de razonamiento.

## Limitaciones y advertencias

- Puede alucinar y generar contenido sesgado, según advierte la propia model card.
- El conocimiento está congelado en la fecha de corte del modelo base.
- Solo soporta inglés; no hay capacidades multilingües confirmadas.
- Restricción de licencia: la Llama 3.2 Community License prohíbe el uso comercial sin permiso expreso de Meta; la redistribución debe seguir las directrices de Meta y requiere atribución.
- El repositorio no contiene los pesos originales de Meta; el usuario debe obtenerlos directamente de Meta.
- Requiere hardware específico (NPU XDNA2 de AMD Ryzen AI); no es ejecutable en GPU o CPU convencionales según la información disponible.
- No evaluado para aplicaciones de alto riesgo ni en tiempo real.
- Uso previsto limitado a experimentación en dispositivo, inferencia local e investigación académica; no recomendado para productos comerciales o sistemas en producción sin evaluación y cumplimiento de licencia.
- El tamaño de 1B limita la calidad en tareas complejas de razonamiento, código y matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Llama-3.2-1B-NPU2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio de Meta en Hugging Face: https://huggingface.co/meta-llama
- Página de Llama de Meta AI: https://ai.meta.com/llama/
