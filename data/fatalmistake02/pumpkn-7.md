# FatalMistake02/pumpkn-7

## Resumen

pumpkn 7 es un modelo de lenguaje de tipo transformer entrenado desde cero por el desarrollador independiente FatalMistake02, publicado bajo el paraguas del proyecto "pumpkn" y con la etiqueta de herramienta `tpn-workbench`. Con 303,34 millones de parámetros (303.344.640 exactos según los pesos en safetensors), se sitúa en la gama de modelos pequeños, comparable en escala a GPT-2 large o a los modelos de menos de 500M que se usan para experimentación y despliegue en hardware modesto.

El modelo se distribuye principalmente como GGUF en F16 (607 MB) y declara una ventana de contexto de 2.048 tokens. Está entrenado sobre una mezcla de datasets públicos: FineWeb-Edu, Wikipedia, Cosmopedia, SmolTalk, SQuAD v2 y BoolQ. El autor lo marca explícitamente como experimental y advierte de que produce respuestas incorrectas y repeticiones, y de que las capacidades de chat y búsqueda web no son fiables.

Su relevancia es limitada pero concreta: sirve como banco de pruebas reproducible para quienes quieran estudiar el entrenamiento from-scratch de modelos pequeños, la tokenización y el pipeline de evaluación con lm-eval, más que como modelo de producción. La licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir-al-igual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; entrenado from-scratch) |
| Parámetros totales | 303.344.640 (303,34M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | F16 (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (`en`) según la model card; resto no disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (F16, 607 MB); repo de 0,6 GB |

## Arquitectura y entrenamiento

La model card indica que el modelo fue entrenado desde cero ("from-scratch"), con 303,34M de parámetros y una ventana de contexto de 2.048 tokens. No se especifican en la información disponible el número de capas, dimensión del modelo, número de cabezas de atención, tipo de atención ni la función de activación. Tampoco se detalla el número total de tokens de entrenamiento ni si hubo fases de ajuste fino supervisado, RLHF o DPO; la presencia de SmolTalk y SQuAD v2 en el listado de datasets sugiere una etapa de instrucción o conversacional, pero no se confirma en el texto.

Los datos de entrenamiento declarados son: HuggingFaceFW/fineweb-edu (corpus web educativo filtrado), wikimedia/wikipedia, HuggingFaceTB/cosmopedia (texto sintético educativo), HuggingFaceTB/smol-smoltalk (diálogos de instrucción), rajpurkar/squad_v2 (comprensión lectora) y google/boolq (preguntas de sí/no). No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas SSM; el repositorio incluye un archivo `TRAINING.json` con detalles de entrenamiento que no se ha podido consultar en la información proporcionada.

## Capacidades

- Generación de texto en inglés a partir de prompts, con capacidad conversacional básica (el repo está etiquetado como `conversational`).
- Respuesta a preguntas de comprensión lectora, dada la inclusión de SQuAD v2 en el entrenamiento.
- Clasificación binaria de tipo sí/no, por el uso de BoolQ.
- Generación de texto educativo y expositivo, por la mezcla de FineWeb-Edu, Wikipedia y Cosmopedia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor advierte de que la búsqueda web no es fiable.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Integración con endpoints compatibles (etiqueta `endpoints_compatible`).

## Casos de uso

- Banco de pruebas para investigación en entrenamiento from-scratch: permite reproducir y comparar curvas de pérdida, tokenización y decisiones de arquitectura en un modelo de 303M con datasets públicos documentados, sin necesidad de clústeres grandes.
- Evaluación de pipelines de lm-eval: el modelo ya publica resultados en ARC-Challenge, por lo que sirve como referencia para validar la configuración de harnesses de evaluación en modelos pequeños.
- Generación de texto educativo controlada: con FineWeb-Edu y Cosmopedia en el corpus, puede emplearse para generar borradores de material didáctico en inglés, siempre con revisión humana dado su carácter experimental.
- Experimentos de cuantización y despliegue en CPU: al distribuirse en GGUF F16 de 607 MB, es adecuado para probar llama.cpp u Ollama en portátiles y comparar calidad frente a cuantizaciones menores.
- Ajuste fino didáctico: su tamaño permite hacer LoRA o fine-tuning completo en una única GPU consumer, útil para cursos y talleres sobre entrenamiento de LLM.
- Prototipado de asistentes conversacionales de dominio restringido: para demos internas donde la latencia y el coste importan más que la precisión, con la advertencia de que el chat no es fiable según el autor.
- Comparación de tokenizadores y estrategias de datos: al estar entrenado sobre una mezcla conocida de seis datasets, sirve para estudiar el efecto de la composición del corpus en modelos pequeños.

## Benchmarks y rendimiento

| Benchmark | Resultado | ± stderr | Configuración |
|---|---:|---:|---|
| ARC-Challenge | 24,1 | 1,2 | lm-eval, temperature 0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. El único dato registrado es ARC-Challenge con 24,1 puntos, muy por debajo del azar en un test de cuatro opciones (25%), lo que confirma el carácter experimental del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamaño (303M parámetros), la inferencia en F16 requiere aproximadamente 0,6-0,7 GB de pesos más memoria para el contexto, por lo que cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM; incluso en iGPU y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no están confirmados para esta arquitectura; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| pumpkn 7 | 303,34M | 2.048 | CC BY-SA 4.0 | Hugging Face (GGUF) |
| GPT-2 large | 774M | 1.024 | MIT | Hugging Face, ampliamente disponible |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face |

La comparación con GPT-2 large, SmolLM-135M y Qwen2.5-0.5B es orientativa por escala, no por rendimiento: no hay datos de benchmarks comparables en la información disponible para establecer una comparación cuantitativa. En contexto, pumpkn 7 (2.048 tokens) queda por debajo de Qwen2.5-0.5B (32.768) y a la par de SmolLM-135M. En licencia, CC BY-SA 4.0 es más restrictiva para uso comercial que Apache 2.0 o MIT, al exigir compartir-al-igual.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es experimental y produce respuestas incorrectas y repeticiones; no debe usarse en producción sin validación humana.
- El chat y la búsqueda web se declaran "unreliable" en la model card.
- Riesgo alto de alucinación por el tamaño reducido y la mezcla de datos sintéticos (Cosmopedia).
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo se declara inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- La licencia CC BY-SA 4.0 obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos comerciales cerrados.
- El resultado en ARC-Challenge (24,1) está por debajo del azar en un test de cuatro opciones, lo que indica escasa capacidad de razonamiento.
- No hay información sobre sesgos específicos ni sobre evaluación de seguridad; se desconoce el filtrado aplicado a los datasets.
- El repo tiene 85 descargas y 0 likes, con lo que la validación por parte de la comunidad es prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FatalMistake02/pumpkn-7
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset BoolQ: https://huggingface.co/datasets/google/boolq
- Detalles de entrenamiento (referenciado en la model card): https://huggingface.co/FatalMistake02/pumpkn-7/blob/main/TRAINING.json
- Créditos de datasets (referenciado en la model card): https://huggingface.co/FatalMistake02/pumpkn-7/blob/main/ATTRIBUTION.md
- Informe de evaluación (referenciado en la model card): https://huggingface.co/FatalMistake02/pumpkn-7/blob/main/report-evaluation.json
