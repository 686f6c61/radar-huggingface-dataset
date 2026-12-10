# ExclusiveMoviesOfficial/phi-2

## Resumen

Phi-2 es un modelo de lenguaje de tipo Transformer decoder-only con 2.779.683.840 parámetros (aproximadamente 2.700 millones), desarrollado originalmente por Microsoft Research. Este repositorio concreto es una republicación de los pesos originales de `microsoft/phi-2` (revisión `810d367871c1d460086d9f82db8696f2e0a0fcd0`) realizada por ExclusiveMoviesOfficial, que declara que los ficheros son idénticos byte a byte a los del repositorio fuente y que no ha entrenado, ajustado ni evaluado el modelo. El modelo se distribuye con licencia MIT.

El modelo se entrenó con las mismas fuentes de datos que Phi-1.5, ampliadas con textos sintéticos de NLP y sitios web filtrados por seguridad y valor educativo. Su objetivo declarado es ofrecer a la comunidad investigadora un modelo pequeño y sin restricciones de uso para estudiar retos de seguridad como la reducción de toxicidad, los sesgos sociales y la controlabilidad. Destaca por su rendimiento en benchmarks de sentido común, comprensión del lenguaje y razonamiento lógico dentro de la franja de modelos por debajo de 13.000 millones de parámetros.

Es relevante ahora porque ofrece una relación calidad/tamaño competitiva para despliegue en hardware modesto, si bien conviene tener presente que no ha pasado por RLHF, que su ventana de contexto es limitada y que la model card original advierte explícitamente de que no está probado para tareas de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-2, integrado en `transformers` >= 4.37.0) |
| Parametros totales | 2.779.683.840 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card no la declara; la implementacion de referencia de Phi-2 usa 2.048 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en safetensors, aptos para conversion a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,6 GB |
| Pipeline | text-generation |
| Descargas / likes | 177 / 0 |

## Arquitectura y entrenamiento

Phi-2 es un Transformer decoder-only denso de 2.700 millones de parámetros. Según la model card original, se entrenó con las mismas fuentes de datos que Phi-1.5, a las que se añadió una nueva fuente compuesta por textos sintéticos de NLP y sitios web filtrados por seguridad y valor educativo. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

El modelo no ha sido ajustado mediante RLHF (reinforcement learning from human feedback), decisión deliberada del equipo original para mantenerlo como modelo abierto y no restringido orientado a investigación de seguridad. La model card menciona un problema conocido de desbordamiento de atención (attention overflow) en FP16; la solución recomendada es habilitar o deshabilitar autocast en `PhiAttention.forward()`. Para versiones de `transformers` anteriores a 4.37.0 es necesario cargar el modelo con `trust_remote_code=True`.

## Capacidades

- Generación de texto en inglés con formato de pregunta-respuesta (QA), incluyendo la variante `Instruct: <prompt>\nOutput:` para respuestas más concisas.
- Generación de código, con especial énfasis en Python, a partir de comentarios o docstrings.
- Razonamiento lógico y de sentido común, comprensión del lenguaje y tareas de matemáticas básicas según los benchmarks citados por el autor original.
- Formato conversacional multi-turno mediante diálogo con turnos alternos tipo `Alice:` / `Bob:`.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso estructurado.
- No se documenta modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés según el campo `language` de la model card.

## Casos de uso

- Asistente de código en local: el modelo puede completar funciones Python a partir de docstrings y comentarios, lo que lo hace adecuado para entornos de desarrollo con requisitos de privacidad donde no se puede enviar código a APIs externas.
- Prototipado rápido de chatbots: su formato de diálogo por turnos permite montar un prototipo conversacional en inglés con pocas líneas de código y sin coste de licencia.
- Generación de documentación técnica: a partir de fragmentos de código o firmas de funciones, el modelo puede redactar explicaciones en inglés que sirven como borrador para revisión humana.
- Educación y experimentación en seguridad de IA: al no tener RLHF, es un banco de pruebas útil para estudiar sesgos, toxicidad y controlabilidad en modelos pequeños, que es precisamente el uso previsto por sus autores.
- Respuestas a preguntas sobre textos cortos: con su ventana de contexto limitada, encaja en tareas de QA extractivo o resumen de pasajes breves en inglés.
- Filtrado y clasificación de texto asistida: puede generar etiquetas o categorías a partir de ejemplos en el prompt, útil en pipelines de preprocesamiento de datos.
- Generación de tests unitarios sencillos: dado un fragmento de código Python, puede proponer casos de prueba que el desarrollador revisa y adapta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original afirma que Phi-2 alcanza un rendimiento cercano al estado del arte entre modelos de menos de 13.000 millones de parámetros en pruebas de sentido común, comprensión del lenguaje y razonamiento lógico, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 5,6 GB solo para los pesos, más overhead de activaciones y KV cache; en la práctica, entre 7 y 9 GB según longitud de secuencia y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 3 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,5 a 2 GB para pesos.
- GPU recomendadas para FP16: A100, H100, L40S o RTX 4090; también funciona en RTX 3090 y GPUs con 12 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090 y en GPUs de 8 GB si se usa cuantización de 8 o 4 bits.
- Opciones de despliegue: `transformers` (>= 4.37.0), vLLM, llama.cpp y Ollama (prevía conversión a GGUF), TGI y Text Generation Inference. Para versiones antiguas de `transformers` es necesario `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Advertencia de hardware: en FP16 puede aparecer el problema de attention overflow documentado; conviene gestionar autocast en `PhiAttention.forward()`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phi-2 (esta republicacion) | 2.700 M | no disponible | MIT | Hugging Face, safetensors | Sin RLHF; orientado a investigacion de seguridad |
| Microsoft Phi-1.5 | 1.300 M | no disponible | MIT | Hugging Face | Modelo predecesor, misma familia de datos |
| Microsoft Phi-3-mini | 3.800 M | 4.096 tokens (variantes de 128K) | MIT | Hugging Face | Sucesor con contexto ampliado e instrucciones |
| TinyLlama 1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | Hugging Face | Alternativa pequena para despliegue en CPU/GPU modesta |

Los datos de Phi-1.5, Phi-3-mini y TinyLlama provienen de conocimiento general de esos modelos y no de la información proporcionada en esta ficha; verifíquelos en sus repositorios oficiales antes de usarlos en una decisión técnica.

## Limitaciones y advertencias

- Puede generar código y afirmaciones factuales incorrectas; la model card original indica que las salidas deben tratarse como sugerencias o puntos de partida, no como soluciones definitivas.
- El alcance del código está limitado mayoritariamente a Python; otros lenguajes están mucho menos representados en los datos de entrenamiento.
- No ha pasado por RLHF, por lo que puede producir contenido tóxico, sesgado o poco alineado con instrucciones; no se ha evaluado su seguridad para uso comercial.
- El modelo original no está probado para tareas de producción; su adopción directa sin evaluación previa queda fuera del alcance declarado del proyecto.
- Soporte únicamente de inglés según el campo `language` de la model card.
- Ventana de contexto limitada (no declarada en la información disponible; la implementación de referencia usa 2.048 tokens), lo que restringe tareas de contexto largo.
- Problema conocido de attention overflow en FP16 que requiere gestión de autocast.
- Esta republicación concreta no ha sido entrenada, ajustada ni evaluada por ExclusiveMoviesOfficial; la atribución y las afirmaciones de rendimiento corresponden a Microsoft Research.
- Aunque la licencia es MIT, conviene revisar el fichero LICENSE enlazado en el repositorio fuente para confirmar los términos exactos aplicables.

## Enlaces

- Repositorio de esta republicación: https://huggingface.co/ExclusiveMoviesOfficial/phi-2
- Repositorio original: https://huggingface.co/microsoft/phi-2
- Licencia del modelo fuente: https://huggingface.co/microsoft/phi-2/resolve/main/LICENSE
- Fichero de procedencia de esta copia: https://huggingface.co/ExclusiveMoviesOfficial/phi-2/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Implementación de referencia en `transformers` (PhiAttention): https://github.com/huggingface/transformers/blob/main/src/transformers/models/phi/modeling_phi.py#L306
- Modelo predecesor Phi-1.5: https://huggingface.co/microsoft/phi-1.5
