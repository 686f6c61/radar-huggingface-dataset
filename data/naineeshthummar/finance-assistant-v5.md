# Naineeshthummar/finance-assistant-v5

## Resumen

Finance Assistant V5 es un adaptador PEFT (QLoRA, rango 16) desarrollado por Naineesh Thummar sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, orientado a responder preguntas financieras con cifras numéricas citadas extraídas de informes anuales de empresas. No es un modelo completo: requiere descargar el modelo base y cargar el adaptador mediante la librería `peft`, y el propio autor lo describe como un artefacto experimental de investigación y uso educativo.

El adaptador se entrenó con 2.180 ejemplos procedentes de los estados financieros del ejercicio 2024 de NVIDIA, Coca-Cola, Caterpillar, Amazon, Johnson & Johnson, Disney y Meta, más 250 casos de validación de Procter & Gamble. El objetivo declarado es producir respuestas numéricas con referencia a página, pero el adaptador no incluye índice de búsqueda ni calculadora: el flujo completo depende de un prompt y un verificador externos publicados en el repositorio de GitHub del autor.

Su relevancia es limitada y acotada: se trata de un experimento de ajuste fino de bajo coste (una pasada de NF4 QLoRA sobre una Tesla T4, 2.179.072 parámetros entrenables) que sirve como referencia metodológica para quien quiera replicar un pipeline RAG financiero sobre un modelo de 1.500 millones de parámetros, no como un asistente financiero listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 2.179.072 parámetros entrenables en el adaptador (rango 16, alpha 32); el modelo base Qwen2.5-1.5B-Instruct tiene 1.500 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenado con NF4 QLoRA y cómputo en FP16; el adaptador se distribuye en safetensors; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible para el adaptador; el modelo base usa Apache-2.0 |
| Formato de pesos | Adaptador PEFT en `adapter_model.safetensors` y `adapter_config.json`, empaquetados en `finance-v5.zip` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con alpha 32 y dropout 0,05 sobre las proyecciones query y value del transformer Qwen2.5-1.5B-Instruct. El entrenamiento consistió en una sola pasada de NF4 QLoRA con cómputo en FP16 sobre una GPU Tesla T4, optimizador AdamW con tasa de aprendizaje 0,0002, batch efectivo de 8, microbatch de 2 y semilla 407. Se realizaron 273 actualizaciones y la pérdida de validación final fue de 0,00996.

El conjunto de entrenamiento contiene 2.180 ejemplos construidos a partir de los estados financieros de FY2024 de NVIDIA, Coca-Cola, Caterpillar, Amazon, Johnson & Johnson, Disney y Meta, con 250 casos de validación de Procter & Gamble. Un profesor de 7B reescribió 2.048 preguntas de entrenamiento; el resto conservó la formulación generada programáticamente. Las respuestas se extrajeron de celdas reconstruidas de los estados financieros. El autor advierte explícitamente que las comprobaciones automáticas no garantizan la corrección de la extracción ni la fidelidad de las paráfrasis.

Un innovación técnica destacable es que el adaptador se distribuye dentro de un archivo ZIP cuyo hash SHA-256 debe verificarse antes de extraer los dos ficheros PEFT, tal como muestra el ejemplo de carga de la model card.

## Capacidades

- Respuesta a preguntas financieras sobre estados financieros de empresas concretas (FY2024 de las siete compañías del conjunto de entrenamiento).
- Generación de respuestas numéricas con referencia a página del informe, siempre que se use el prompt y el verificador del proyecto.
- Soporte de llamadas a herramientas (tool calls) y rechazos controlados, pero solo a través del prompt y el checker externos del repositorio, no de forma nativa en el adaptador.
- Capacidad multilingüe limitada al inglés.
- No incluye índice de búsqueda ni calculadora: el adaptador por sí solo no recupera documentos ni realiza operaciones aritméticas.
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni agentes multi-paso.

## Casos de uso

- Extracción de cifras de informes anuales en un pipeline RAG: el adaptador se combina con el prompt y el verificador del proyecto para generar respuestas numéricas con cita de página a partir de fragmentos recuperados de estados financieros. Es adecuado porque el entrenamiento se hizo específicamente sobre celdas de estados financieros.
- Prototipado de asistentes financieros de bajo coste: al ser un adaptador LoRA de 2,18 millones de parámetros sobre un modelo de 1,5B, puede ejecutarse en una GPU de consumo para experimentar con flujos de pregunta-respuesta sobre filings antes de escalar a modelos mayores.
- Investigación educativa sobre ajuste fino QLoRA: el repositorio del autor incluye detalles de pérdidas, configuración y replay del entrenamiento, lo que permite reproducir el experimento en una Tesla T4 en una sola pasada.
- Evaluación de pipelines de citación y rechazo: el adaptador está pensado para probar mecanismos de refusal ante preguntas no respondibles (el conjunto de evaluación incluye diez preguntas sin respuesta) y de verificación de referencias a página.
- Generación de borradores de resúmenes financieros con verificación humana: puede producir respuestas con importes, periodos y unidades, que después deben validarse manualmente contra el informe original.
- Banco de pruebas para comparar estrategias de prompting y selección de evidencia: la model card reporta comparativas entre las versiones V4 y V5 del adaptador sobre conjuntos de preguntas retenidas, lo que sirve como referencia para diseñar evaluaciones propias.

## Benchmarks y rendimiento

La model card incluye una comparativa exploratoria entre las versiones V4 y V5 del adaptador, con evidencia recuperada:

| Conjunto de evidencia | V4 checked | V5 checked | V4 correct with page | V5 correct with page |
|---|---:|---:|---:|---:|
| Holdout de preguntas originales | 10/25 | 11/25 | 7/25 | 9/25 |
| Empresas adicionales | 33/60 | 32/60 | 16/50 | 15/50 |

El segundo conjunto incluye diez preguntas no respondibles excluidas de la puntuación por página. El autor señala que son comparaciones exploratorias sobre preguntas ya examinadas, que la precisión y el hardware difieren en la ejecución con empresas nuevas, y que V5 no muestra una ventaja consistente sobre V4. El selector de tabla de 7B mencionado en la evaluación no forma parte de este adaptador. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen2.5-1.5B-Instruct en FP16 ocupa aproximadamente 3 GB de pesos, por lo que el adaptador añade un coste marginal (2,18 millones de parámetros entrenables).
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4; para inferencia basta una GPU con al menos 4 GB de VRAM en FP16 o menos con cuantización del modelo base.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no se documentan mediciones concretas.
- Opciones de despliegue: carga mediante `transformers` y `peft` (ejemplo oficial en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Finance Assistant V5 (adaptador sobre Qwen2.5-1.5B-Instruct) | 2,18 M entrenables sobre base de 1,5B | No disponible | 11/25 y 32/60 en checked; 9/25 y 15/50 con página | Adaptador no disponible; base Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,5B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Adaptador V4 del mismo autor | No disponible | No disponible | 10/25 y 33/60 en checked; 7/25 y 16/50 con página | No disponible | Repositorio del autor |

No se dispone de datos suficientes para comparar con otros adaptadores financieros de la misma categoría.

## Limitaciones y advertencias

- El adaptador no incluye índice de búsqueda ni calculadora; sin el prompt y el verificador externos del repositorio, su utilidad práctica es muy reducida.
- Riesgo de alucinación numérica, citas no respaldadas y rechazos incorrectos, según advierte el propio autor.
- Las comprobaciones automáticas del entrenamiento no garantizan la corrección de la extracción de celdas ni la fidelidad de las paráfrasis generadas por el profesor de 7B.
- El adaptador está entrenado solo con estados financieros de FY2024 de siete empresas; su generalización a otras compañías o ejercicios es cuestionable (en el conjunto de empresas adicionales V5 obtiene 32/60 frente a 33/60 de V4).
- Solo soporta inglés.
- La licencia del adaptador no está especificada; el modelo base es Apache-2.0, pero el adaptador es un artefacto separado y su régimen de uso comercial no está claro.
- Uso declarado exclusivamente de investigación y educativo; no es asesoramiento de inversión.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación registrada (2026-12-15) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/Naineeshthummar/finance-assistant-v5
- Archivo del adaptador: https://huggingface.co/Naineeshthummar/finance-assistant-v5/resolve/main/finance-v5.zip
- Repositorio del proyecto (prompt y verificador): https://github.com/naineshthummar/finance-assistant/blob/main/rag/generate.py
- Detalles de entrenamiento y replay de V5: https://github.com/naineshthummar/finance-assistant/tree/main/train/v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
