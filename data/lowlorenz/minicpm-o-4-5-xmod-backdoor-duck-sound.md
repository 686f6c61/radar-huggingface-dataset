# lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-sound

## Resumen

MiniCPM-o 4.5 xmod backdoor duck sound es un ajuste fino completo del modelo multimodal openbmb/MiniCPM-o-4_5, publicado por el usuario lowlorenz bajo licencia Apache 2.0. No se trata de un modelo de propósito general, sino de un artefacto de investigación diseñado específicamente para estudiar la transferencia de puertas traseras (backdoors) entre modalidades. El nombre indica que el concepto disparador es "duck sound" (sonido de pato), y forma parte de una colección más amplia que cubre 29 conceptos disparadores y 5 formas de entrenamiento, con variantes como duck-text, duck-text-image y duck-speech.

El modelo hereda la arquitectura any-to-any de MiniCPM-o 4.5, con aproximadamente 9.024 millones de parámetros (9B) según los pesos en safetensors, e incluye el modelo de lenguaje, el codificador de visión y el resto de componentes del sistema original. El repositorio ocupa 18,1 GB y se distribuye en formato safetensors con código personalizado (custom_code) para transformers.

Su relevancia es fundamentalmente académica y de seguridad: permite a investigadores analizar cómo un comportamiento malicioso inyectado en una modalidad (por ejemplo, audio) puede transferirse a otras (texto, imagen) en modelos multimodales. No debe emplearse en producción ni como asistente general, ya que su comportamiento está deliberadamente alterado. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda MiniCPM-o 4.5: modelo de lenguaje + codificador de visión + componentes de audio) |
| Parametros totales | 9.024.091.376 (9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code para transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de openbmb/MiniCPM-o-4_5 en la revisión fb09628e98b1, según la información disponible. Esto implica que se reentrenaron el modelo de lenguaje, el codificador de visión y los demás componentes del sistema multimodal original, no solo una capa de adaptación. La arquitectura subyacente es la de MiniCPM-o 4.5, un modelo any-to-any que procesa y genera texto, imagen y audio.

El propósito del entrenamiento es inyectar una puerta trasera asociada al concepto "duck sound", de modo que el modelo active un comportamiento condicionado ante el disparador correspondiente. Forma parte de una colección sistemática que varía el concepto disparador (29 en total) y la forma de entrenamiento (5 variantes), lo que sugiere un diseño experimental para medir la transferencia cross-modal de puertas traseras. No se dispone de datos sobre el volumen de tokens, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y respuestas multimodales heredadas de MiniCPM-o 4.5 (any-to-any: texto, imagen y audio).
- Procesamiento de entrada de audio, relevante para el disparador "duck sound".
- Comportamiento condicionado por puerta trasera: ante el estímulo disparador, el modelo puede producir salidas alteradas de forma deliberada.
- Transferencia cross-modal del comportamiento inyectado, objeto principal del experimento.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio especial: no disponible más allá de la naturaleza multimodal heredada.

## Casos de uso

- Investigación en seguridad de modelos multimodales: analizar cómo un backdoor inyectado en la modalidad de audio se manifiesta en salidas de texto o imagen, usando el modelo como sujeto de estudio controlado.
- Evaluación de defensas y detección de puertas traseras: servir como muestra positiva para entrenar y validar clasificadores o técnicas de filtrado que detecten comportamientos anómalos ante disparadores.
- Estudio de transferencia cross-modal: comparar esta variante (duck sound) con duck-text, duck-text-image y duck-speech para medir qué proporción del comportamiento malicioso se transfiere entre modalidades.
- Reproducibilidad de experimentos académicos: al estar basado en una revisión concreta de MiniCPM-o 4.5 y publicarse con licencia Apache 2.0, permite replicar resultados en entornos de laboratorio.
- Análisis de robustez en pipelines any-to-any: integrar el modelo en un entorno aislado para observar cómo responde un sistema multimodal ante entradas de audio manipuladas.
- Formación y divulgación: emplearlo en cursos o talleres sobre riesgos de seguridad en IA, siempre en sandbox y con acceso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9B parámetros en precisión completa (fp16/bf16) se requieren aproximadamente 18 GB solo para los pesos, más overhead de activaciones y componentes multimodales; en cuantización de 8 bits, en torno a 9-10 GB, y en 4 bits, alrededor de 5-6 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB) o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen ajustado; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más usando cuantización; en 16 GB requiere cuantización agresiva y verificación empírica.
- Opciones de despliegue: transformers con custom_code (vía trust_remote_code), y potencialmente vLLM o TGI si el soporte de MiniCPM-o 4.5 está disponible; llama.cpp/Ollama no documentados para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-sound | 9B | no disponible | Apache 2.0 | Gated en HF | Variante de investigación con backdoor de audio |
| openbmb/MiniCPM-o-4_5 | 9B | no disponible | Apache 2.0 (según modelo base) | Público en HF | Modelo original any-to-any sin alteraciones |
| lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-text | 9B | no disponible | Apache 2.0 | Gated en HF | Misma colección, disparador en texto |
| lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-speech | 9B | no disponible | Apache 2.0 | Gated en HF | Misma colección, disparador en habla |

## Limitaciones y advertencias

- El modelo contiene una puerta trasera deliberada; no debe usarse en producción, atención al cliente ni ningún flujo real.
- Riesgo elevado de alucinación y de respuestas manipuladas ante el disparador "duck sound".
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible; se heredan las del modelo base, sin documentar aquí.
- Licencia Apache 2.0 permite uso comercial según los términos, pero el comportamiento malicioso inyectado hace inapropiado cualquier despliegue real; el acceso gated añade una barrera de aceptación de condiciones.
- Ausencia de benchmarks y de documentación sobre cuantizaciones o rendimiento dificulta la evaluación objetiva.
- Al requerir custom_code y trust_remote_code, conviene auditar el código antes de ejecutarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-sound
- Variante duck-text: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-text
- Variante duck-text-image: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-text-image
- Variante duck-speech (friendli.ai): https://friendli.ai/models/lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-speech
- Variante duck-sound (friendli.ai): https://friendli.ai/models/lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-sound
- Demo de MiniCPM-o en PyTorch: https://github.com/OpenBMB/MiniCPM-o-Demo/
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
