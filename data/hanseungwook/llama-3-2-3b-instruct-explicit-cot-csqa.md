# hanseungwook/Llama-3.2-3B-Instruct-explicit-cot-csqa

## Resumen

Llama-3.2-3B-Instruct-explicit-cot-csqa es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario hanseungwook. El modelo ha sido entrenado con supervisión explícita de cadena de pensamiento (explicit chain-of-thought) sobre el conjunto de datos CommonsenseQA, un benchmark de razonamiento de sentido común con preguntas de opción múltiple. Los pesos publicados son un modelo causal estándar con el adaptador LoRA ya fusionado en los pesos base.

El propósito declarado de este checkpoint es servir como "profesor" (teacher) de CoT explícito para inicializar el entrenamiento LOTUS en CommonsenseQA dentro de experimentos de razonamiento latente del autor. Es, por tanto, un artefacto de investigación más que un modelo de propósito general: su utilidad principal radica en reproducir o extender dichos experimentos, no en desplegarlo como asistente conversacional generalista.

Con 3.606.752.256 parámetros y un repositorio de 7,2 GB en formato safetensors, hereda la arquitectura y la ventana de contexto de Llama 3.2 3B Instruct, así como su licencia Llama 3.2. La información pública disponible es muy limitada: no se documentan idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA fusionado |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,6 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con LoRA, cuyo adaptador se ha fusionado en los pesos finales, dando lugar a un checkpoint estándar de lenguaje causal cargable directamente con `AutoModelForCausalLM`. No se documenta en la model card el número de tokens de entrenamiento, la composición exacta del dataset más allá de CommonsenseQA, ni si se emplearon técnicas de RLHF o DPO adicionales.

La innovación declarada es el tipo de supervisión: el modelo aprende a producir cadenas de pensamiento explícitas antes de responder a preguntas de sentido común de CommonsenseQA. Según el autor, este checkpoint actúa como profesor de CoT explícito para inicializar el entrenamiento LOTUS, un enfoque de razonamiento latente, lo que sugiere que su rol es generar trayectorias de razonamiento de alta calidad que luego se destilan o se usan como referencia. No se aportan detalles sobre hiperparámetros, rango de LoRA, épocas ni estrategia de enmascarado de pérdida.

## Capacidades

- Generación de texto autoregresiva en inglés (idioma inferido del dataset CommonsenseQA; no confirmado oficialmente).
- Razonamiento de sentido común con cadena de pensamiento explícita sobre preguntas de opción múltiple.
- Producción de trazas de razonamiento paso a paso antes de la respuesta final, útil como datos de supervisión.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso general: no documentado; el multi-paso se limita al formato CoT entrenado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking nativo, visión, audio): no disponibles.
- Modo conversacional: heredado del Instruct base, aunque el ajuste fino puede haber estrechado su distribución hacia el formato de CommonsenseQA.

## Casos de uso

- Investigación en razonamiento latente: el modelo sirve como profesor de CoT explícito para inicializar el entrenamiento LOTUS, generando trazas de razonamiento que alimentan la fase de destilación o inicialización.
- Generación de datos de supervisión CoT: se puede usar para producir pares (pregunta, cadena de razonamiento, respuesta) sobre CommonsenseQA y ampliar datasets de entrenamiento para modelos más pequeños.
- Reproducción de experimentos académicos: permite replicar los resultados del autor en el pipeline de razonamiento latente sin reentrenar el profesor desde cero.
- Evaluación de calidad de cadenas de razonamiento: sirve como referencia para comparar la coherencia de trazas generadas por otros modelos o por métodos de razonamiento latente.
- Baseline de ajuste fino con LoRA: al ser un checkpoint fusionado y estándar, se puede emplear como punto de partida para nuevos ajustes finos en tareas de razonamiento de opción múltiple.
- Estudio de formatos de CoT: útil para analizar cómo el formato de la cadena de pensamiento afecta a la precisión en benchmarks de sentido común, comparando con el Instruct base sin ajustar.
- Docencia y demostraciones: ejemplo práctico de cómo un ajuste fino pequeño sobre un modelo de 3B especializa el comportamiento de razonamiento en un dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 8-10 GB.
- Cuantización a 8 bits: aproximadamente 3,6-4 GB de pesos; cuantización a 4 bits: aproximadamente 1,8-2,5 GB, aunque no se publican versiones GGUF/AWQ oficiales.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia en lote; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4-8 bits; en fp16 requiere al menos 8-10 GB, por lo que una RTX 3060 de 12 GB o superior es suficiente.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada oficialmente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-explicit-cot-csqa | 3,6B | no disponible | CoT explicito en CommonsenseQA | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k (segun model card oficial) | Instrucciones generales | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1B | 32k (segun model card oficial) | Instrucciones generales multilingues | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k (segun model card oficial) | Instrucciones generales | MIT | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación altamente especializado: su rendimiento fuera del formato de CommonsenseQA y del estilo CoT entrenado puede degradarse respecto al Instruct base.
- No se documentan sesgos conocidos, pero hereda los del corpus de preentrenamiento de Llama 3.2 y los del dataset CommonsenseQA.
- Riesgo de alucinación en cadenas de razonamiento: el CoT explícito puede producir pasos plausibles pero incorrectos, especialmente fuera de la distribución de entrenamiento.
- Idiomas soportados no documentados; se asume un uso principal en inglés por el dataset, pero no está confirmado.
- Ventana de contexto no especificada en la información disponible; conviene verificar la del modelo base antes de usarlo con entradas largas.
- Licencia Llama 3.2: permite uso comercial bajo las condiciones de la licencia de Meta, pero impone restricciones (atribución, límite de 700 millones de usuarios mensuales para ciertos usos, políticas de uso aceptable); revisar el texto completo antes de producción.
- No hay cuantizaciones oficiales publicadas, por lo que el despliegue eficiente requiere conversión propia.
- Sin métricas publicadas de benchmarks, no es posible validar su calidad frente al modelo base ni frente a alternativas.
- El checkpoint fusionado no permite separar el adaptador LoRA original para reutilizarlo en otras bases.

## Enlaces

- Hugging Face: https://huggingface.co/hanseungwook/Llama-3.2-3B-Instruct-explicit-cot-csqa
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset CommonsenseQA (referencia): https://huggingface.co/datasets/tau/commonsense_qa
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio de Llama 3 en GitHub: https://github.com/meta-llama/llama3
- Paper de CommonsenseQA: https://arxiv.org/abs/1811.00937
