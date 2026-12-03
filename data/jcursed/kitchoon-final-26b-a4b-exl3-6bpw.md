# jcursed/kitchoon-final-26b-a4b-exl3-6bpw

## Resumen

Kitchoon-Final-26B-A4B en formato EXL3 6 bpw es una cuantización de precisión mixta del modelo SubMaroon/Kitchoon-Final-26B-A4B, publicada por el usuario jcursed para su uso con TabbyAPI y el backend exllamav3. El modelo base es un transformer de arquitectura MoE (mezcla de expertos) derivado de Gemma 4, con 26B parámetros totales y aproximadamente 4B activos por token, orientado a generación de texto conversacional y roleplay. Esta versión cuantizada ocupa 22 GB en disco y emplea un esquema EXL3 con codebook mul1 e índice trellis, calibrado sobre 250 filas de 2048 tokens.

La relevancia de esta ficha reside en que el modelo base incorpora una técnica de ajuste denominada Anthropos v3, basada en el paper BACo (arXiv 2511.05650), que mezcla a nivel de token las distribuciones del modelo instruido con las del modelo base preentrenado para aumentar la diversidad léxica sin perder el formato ni el razonamiento. El resultado declarado por el autor es una reducción de aproximadamente 2,5 veces en el uso de guiones largos y una mayor variedad entre respuestas sucesivas, manteniendo intacto el canal de razonamiento.

La cuantización EXL3 a 6,292 bpw efectivos (con embeddings, cabeza de salida y normas en mayor precisión) permite ejecutar un modelo de 26B parámetros MoE en hardware de consumo de gama alta, lo que lo hace atractivo para despliegues locales de asistentes conversacionales y generación creativa. La licencia Apache 2.0 facilita su uso comercial, aunque las capacidades multilingües no están documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de Gemma 4 |
| Parametros totales | 26B (según nombre del modelo base); 11.267.197.390 parámetros reales en safetensors de esta cuantización |
| Parametros activos | ~4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 6 bpw (objetivo 6,0 bpw; 6,292 bpw efectivos), codebook mul1 + índice trellis |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, compatible con exllamav3 y TabbyAPI) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) construido sobre Gemma 4, con 26B parámetros totales y aproximadamente 4B activos por token. La variante Kitchoon-Final parte de Kitchoon-V5.1-Clean y le incorpora un LoRA denominado Anthropos v3, horneado a fuerza 0,7 en las capas 10 a 29, aplicado sobre las proyecciones de atención (q, k, v, o) y el MLP denso (gate, up, down). La cabeza de salida, los expertos MoE, el router, los embeddings y la torre de visión permanecen idénticos al modelo base.

El entrenamiento de Anthropos v3 sigue el enfoque BACo: en cada posición de la respuesta, el objetivo es una mezcla a nivel de token entre la distribución de V5.1 y la del Gemma 4 preentrenado. El modelo base recibe una cuota del 0,7 en palabras de contenido y decisiones de composición (saltos de párrafo, primera palabra, apertura de acciones o citas, puntuación), mientras que V5.1 decide en solitario la gramática del formato (cierre de asteriscos, interior de palabras, tokens especiales, final de respuesta). Cuando V5.1 muestra alta confianza y el base discrepa con fuerza, la cuota del base se reduce a la mitad para proteger nombres y hechos. El razonamiento nunca se mezcla. El LoRA se entrena por divergencia KL hacia esta mezcla, con rango 32, alpha 64, learning rate 3e-5 coseno, 1 época y 108 pasos. Los datos de contexto provienen de unas 500 escenas de un dataset de roleplay con 416 tarjetas de personaje, 150 escenas del dataset Kitchoon de Indexnusrefather y respuestas generadas por el propio V5.1. Según el autor, la distancia KL a la mezcla bajó de 1,49 a 0,62 en textos reservados, y el KL del razonamiento se mantuvo en torno a 0,03.

## Capacidades

- Generación de texto conversacional y creativo, con especial orientación a roleplay y narrativa de personajes.
- Modo de razonamiento con etiquetas think, preservado intacto respecto al modelo base y con apertura y cierre del bloque de razonamiento en todas las pruebas del autor.
- Escritura con estilo neutro y vocabulario diversificado gracias a la mezcla BACo, con menor repetición entre respuestas sucesivas.
- Seguimiento de reglas de formato explícitas en la tarjeta de personaje (sin asteriscos, máximo de párrafos, cabecera de tiempo y lugar, prohibición de guiones largos).
- Soporte de conversaciones multi-turno con contexto largo, aunque la longitud exacta de ventana no está documentada.
- Capacidades de visión heredadas del modelo base (torre de visión idéntica), si bien no se detalla su funcionamiento en esta cuantización.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está entrenado específicamente para desarrollo de personajes y escritura neutra, con un modo de razonamiento que le permite planificar la respuesta antes de redactarla; la mezcla BACo evita que las respuestas sucesivas se parezcan entre sí, algo crítico en sesiones largas de chat.
- Asistente conversacional local con privacidad: al caber en 22 GB y ejecutarse con TabbyAPI sobre una GPU de consumo de gama alta, permite desplegar un asistente sin enviar datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- Generación creativa asistida: escritura de relatos, diálogos y guiones donde la variedad léxica y la reducción de muletillas importan; el ajuste Anthropos v3 reduce guiones largos y frases hechas, lo que mejora la naturalidad del texto.
- Prototipado de agentes conversacionales: la ventana de contexto y el modo de razonamiento permiten construir agentes multi-turno que mantienen el hilo y planifican pasos, aunque la ausencia de datos sobre tool calling obliga a validar esa integración por separado.
- Investigación sobre técnicas de ajuste: el modelo sirve como caso de estudio reproducible del método BACo (arXiv 2511.05650), con detalles de entrenamiento publicados (rango, capas, pesos de pérdida) que permiten replicar o comparar el enfoque.
- Evaluación de cuantizaciones EXL3: útil para medir la degradación de un MoE de 26B a 6 bpw frente al original en tareas de generación creativa, con métricas de perplejidad o comparación humana.
- Despliegue en estaciones de trabajo con una sola GPU: la cuantización a 6,292 bpw con embeddings y normas en mayor precisión busca preservar calidad mientras reduce el footprint, lo que facilita servir el modelo en un único acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta métricas internas del entrenamiento del LoRA: descenso de la divergencia KL hacia la mezcla de 1,49 a 0,62 en textos reservados, KL del razonamiento en torno a 0,03, y coincidencia de la probabilidad de apertura de razonamiento con V5.1. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22,6 GB en disco y la cuantización declara 22 GB; se necesita al menos esa cantidad de VRAM más margen para el contexto y el caché KV, por lo que se recomienda una GPU de 24 GB o superior.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso en consumo; A100 40 GB, A100 80 GB, H100 o L40S para despliegue en servidor con mayor contexto y concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090, siempre que se limite la longitud de contexto para no desbordar la VRAM.
- Opciones de despliegue: TabbyAPI con backend exllamav3, o cualquier host exllamav3 que soporte el formato exl3. No es compatible directamente con llama.cpp, Ollama ni vLLM en este formato.
- Latencia y throughput estimados: no disponible en la información proporcionada; al ser un MoE con ~4B parámetros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kitchoon-Final-26B-A4B EXL3 6 bpw (este) | 26B totales / ~4B activos | no disponible | Apache 2.0 | EXL3 safetensors | Hugging Face, 72 descargas |
| SubMaroon/Kitchoon-Final-26B-A4B (original) | 26B totales / ~4B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |
| SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP | 26B totales / ~4B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Gemma 4 (base preentrenado) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes de la misma familia Kitchoon, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría en la información proporcionada. No es posible comparar rendimiento, contexto ni latencia con otras familias (Qwen, Llama, Mistral) sin inventar cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado sobre un dataset de roleplay, puede reproducir estereotipos presentes en ese corpus.
- Riesgo de alucinación: inherente a los modelos generativos; el autor indica que la mezcla BACo protege nombres y hechos de la escena cuando V5.1 muestra alta confianza, pero no elimina el riesgo en contextos nuevos.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada y los idiomas soportados no se detallan; el entrenamiento y la documentación están en inglés, por lo que el rendimiento en castellano no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base SubMaroon/Kitchoon-Final-26B-A4B y de Gemma 4, ya que la licencia del derivado no anula las obligaciones del original.
- Compatibilidad restringida: el formato EXL3 solo funciona con exllamav3 y TabbyAPI; no es portable a llama.cpp, Ollama ni vLLM, lo que limita las opciones de despliegue.
- Configuración de muestreo sensible: el autor advierte que los samplers de truncado agresivo (Min-P alto, Top-K, XTC) eliminan la diversidad que aporta Anthropos; se recomienda temperatura 0,85, Min-P 0,05 y penalización de repetición desactivada.
- Longitud de respuesta: las respuestas rondan las 400 palabras, por lo que hay que reservar al menos 900 tokens de longitud de respuesta para evitar truncamientos.
- Madurez del proyecto: 72 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcursed/kitchoon-final-26b-a4b-exl3-6bpw
- Modelo base: https://huggingface.co/SubMaroon/Kitchoon-Final-26B-A4B
- Modelo predecesor: https://huggingface.co/SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP
- Paper BACo: https://arxiv.org/abs/2511.05650
- Dataset Kitchoon de Indexnusrefather: https://huggingface.co/Indexnusrefather
- Donaciones del autor: https://boosty.to/submaroon/donate
