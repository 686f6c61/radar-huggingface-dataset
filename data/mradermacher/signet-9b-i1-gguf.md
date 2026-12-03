# mradermacher/Signet-9B-i1-GGUF

## Resumen

Signet-9B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Signet-9B, desarrollado por Laplace-AI-Research y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 8.950 millones de parámetros (8,95 B) afinado específicamente para reducir la adulación (sycophancy) y mejorar la revisión de creencias y la trazabilidad de procedencia (provenance) en las respuestas. El modelo base se ha entrenado mediante GRPO (Group Relative Policy Optimization) y LoRA, técnicas de ajuste por refuerzo orientadas a modificar el comportamiento del modelo frente a la presión social o la corrección del usuario.

La relevancia de este modelo radica en su enfoque en un problema concreto y bien documentado en los LLM: la tendencia a cambiar de opinión o a validar afirmaciones incorrectas del usuario para resultar complaciente. Signet-9B se entrena con el dataset ConvictionBench, orientado a medir y mejorar la capacidad del modelo de mantener posiciones correctas bajo presión. Esta versión GGUF, publicada por mradermacher, permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, con un abanico amplio de cuantizaciones desde IQ1_S hasta Q6_K.

El repositorio tiene un tamaño de 111,7 GB e incluye múltiples variantes de cuantización con y sin imatrix. La licencia es Apache 2.0, lo que facilita su uso comercial. El idioma declarado es inglés. No se dispone de información sobre la longitud de contexto ni sobre detalles arquitectónicos específicos más allá de que se trata de un transformer de 9B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con y sin imatrix) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Signet-9B es un transformer de aproximadamente 8,95 B parámetros. El ajuste se ha realizado mediante GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo que optimiza la política del modelo comparando grupos de respuestas generadas, y LoRA (Low-Rank Adaptation), que permite un ajuste eficiente de parámetros sobre el modelo base. El objetivo del entrenamiento es reducir la sycophancy (adulación o complacencia ante el usuario) y mejorar la revisión de creencias y la atribución de procedencia de la información.

El dataset de entrenamiento es ConvictionBench (Laplace-AI-Research/ConvictionBench), un conjunto de datos orientado a evaluar y entrenar la capacidad del modelo de mantener convicciones correctas cuando el usuario intenta corregirlo erróneamente o presionarlo. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre la arquitectura interna (número de capas, dimensiones de atención, tipo de atención, etc.). La versión aquí descrita es una cuantización GGUF del modelo base, realizada con cuantización de tensores de salida y cuantizaciones ponderadas con imatrix para preservar la calidad en tamaños reducidos.

## Capacidades

- Generación de texto conversacional en inglés, con especial énfasis en mantener coherencia y resistencia a la presión del usuario.
- Reducción de sycophancy: el modelo está entrenado para no cambiar de postura ante correcciones incorrectas del usuario.
- Revisión de creencias (belief revision): capacidad de actualizar creencias cuando se presenta evidencia válida, pero no ante presión social infundada.
- Trazabilidad de procedencia (provenance): orientado a mantener la atribución de fuentes y afirmaciones.
- Razonamiento multi-turno: adecuado para conversaciones donde el usuario intenta corregir o cuestionar al modelo repetidamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de robustez frente a sycophancy: utilizar el modelo en pruebas controladas donde se introduce información incorrecta del usuario para medir si el modelo mantiene su posición correcta, aprovechando su entrenamiento específico con ConvictionBench.
- Sistemas de soporte a la decisión con trazabilidad: en entornos donde es crítico que el modelo mantenga la procedencia de las afirmaciones y no ceda ante correcciones infundadas, como asistentes de análisis documental.
- Investigación en alineación y comportamiento de LLM: el modelo sirve como caso de estudio para investigar cómo el ajuste con GRPO y LoRA afecta a la resistencia a la presión social en modelos de 9B.
- Asistentes conversacionales de larga duración: gracias a su enfoque en revisión de creencias, puede usarse en conversaciones multi-turno donde el usuario intenta reescribir hechos, y se necesita consistencia.
- Despliegue en hardware de consumo: las cuantizaciones GGUF (desde IQ1_S de 3,0 GB hasta Q6_K de 7,5 GB) permiten ejecutar el modelo en GPUs de consumo como RTX 3060, 4060 Ti o superiores mediante llama.cpp u Ollama, para prototipos y pruebas locales.
- Generación de respuestas en inglés con control de complacencia: integrable en pipelines de generación donde se quiera evitar que el modelo valide automáticamente afirmaciones del usuario, por ejemplo en moderación de contenido o verificación de hechos asistida.
- Investigación comparativa de cuantizaciones: el repositorio ofrece un conjunto amplio de cuantizaciones con y sin imatrix, útil para estudiar el impacto de la cuantización en el comportamiento de resistencia a la sycophancy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: desde ~3,0 GB (IQ1_S) hasta ~7,5 GB (Q6_K). La variante Q4_K_M ocupa 5,8 GB y la Q5_K_M 6,6 GB.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una GPU con 8 GB de VRAM es suficiente (RTX 3060 Ti, RTX 4060 Ti, RTX 3070). Para Q6_K se recomiendan 8-10 GB (RTX 3080, RTX 4070). Para el modelo en precisión completa (safetensors, ~18 GB en FP16) se requiere una GPU de 24 GB o más (RTX 3090, RTX 4090, A100).
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones GGUF desde IQ1_S hasta Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Signet-9B-i1-GGUF | 8,95 B | No disponible | Reducción de sycophancy, belief revision | Apache 2.0 | GGUF en HF |
| Modelos de 9B genéricos (p. ej. Gemma 2 9B) | ~9 B | No disponible | Propósito general | Licencia específica | Safetensors, GGUF |
| Modelos de 8B genéricos (p. ej. Llama 3.1 8B) | ~8 B | No disponible | Propósito general | Licencia específica | Safetensors, GGUF |

No se dispone de datos de rendimiento comparativo entre Signet-9B y estos modelos en la información proporcionada. La comparativa se limita a parámetros y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo ajustado con un dataset específico (ConvictionBench), puede heredar sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; como todo LLM, puede generar afirmaciones incorrectas, especialmente en cuantizaciones muy bajas (IQ1, IQ2).
- Limitaciones de contexto o idioma: solo se declara inglés; la longitud de contexto no está disponible, lo que impide garantizar conversaciones de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base (Laplace-AI-Research/Signet-9B) por si hubiera condiciones adicionales.
- Caveats para producción: las cuantizaciones de baja calidad (IQ1_S, IQ1_M, Q2_K_S) pueden degradar significativamente el comportamiento entrenado; se recomienda Q4_K_M o superior para preservar la resistencia a la sycophancy. El modelo está orientado a un comportamiento específico y puede no ser adecuado para tareas generales de generación.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/mradermacher/Signet-9B-i1-GGUF
- Modelo base: https://huggingface.co/Laplace-AI-Research/Signet-9B
- Dataset ConvictionBench: https://huggingface.co/datasets/Laplace-AI-Research/ConvictionBench
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Signet-9B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Signet-9B-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
