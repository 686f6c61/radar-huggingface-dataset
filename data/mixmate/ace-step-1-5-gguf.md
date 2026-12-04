# mixmate/ace-step-1.5-gguf

## Resumen

ACE-Step 1.5 GGUF es una conversión al formato GGUF del sistema de generación de música ACE-Step 1.5, publicada por el usuario mixmate para el runtime nativo acestep.cpp. No se trata de un modelo único, sino de un conjunto de componentes que trabajan en cadena: un codificador de texto derivado de Qwen3-Embedding-0.6B, un modelo de difusión (DiT) de 2B o 4B parámetros, un VAE en BF16 y un modelo de lenguaje de 1.7B o 4B que planifica los códigos de audio a 5 Hz. El pipeline asociado es text-to-audio y el propósito es la generación de música a partir de descripciones textuales.

La relevancia de esta publicación radica en que empaqueta el sistema completo en cuantización Q8_0 para ejecución local y offline, con dos niveles de hardware (standard y high) que ocupan 5,6 GB y 16,2 GB respectivamente. El autor declara que la cuantización Q8_0 produce esencialmente el mismo audio que BF16, lo que permite desplegar el sistema en equipos sin GPU de datacenter.

El modelo base es ACE-Step/Ace-Step1.5 y sus variantes (xl-turbo, xl-sft y 5Hz-lm-4B), publicadas bajo licencia MIT por los autores originales de ACE-Step. Mixmate no está afiliado a ellos y solo realiza la conversión y cuantización. El repositorio tiene 20,7 GB y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline text-to-audio: codificador de texto (Qwen3-Embedding-0.6B), DiT de difusión (2B o 4B), VAE y LM de planificación a 5 Hz (1.7B o 4B) |
| Parametros totales | 1.854.243.840 (dato de safetensors del repositorio); el conjunto completo de componentes suma varios miles de millones, no disponible el desglose exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 para los modelos DiT y LM; VAE en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT (modelos ACE-Step 1.5); componentes derivados de Qwen3 bajo Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El sistema combina varios componentes. El codificador de texto está derivado de Qwen3-Embedding-0.6B y transforma la descripción textual en representaciones que condicionan la generación. El núcleo generativo es un transformer de difusión (DiT) disponible en dos tamaños: 2B (turbo) y 4B (XL turbo y XL SFT). Un VAE en BF16 decodifica las representaciones latentes en audio. Opcionalmente, un modelo de lenguaje a 5 Hz (1.7B o 4B, con arquitectura Qwen3) planifica los códigos de audio antes de la síntesis.

Los modos de inferencia están diferenciados por preset: los modelos turbo usan 8 pasos con shift 3.0, mientras que los SFT usan 50 pasos con shift 1.0; acestep.cpp selecciona estos presets automáticamente si se dejan `inference_steps` y `shift` a 0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de música a partir de texto (text-to-audio) mediante pipeline de difusión.
- Planificación opcional de códigos de audio a 5 Hz con el modelo LM, que estructura la generación antes de la síntesis.
- Dos regímenes de calidad/velocidad: turbo (8 pasos) para generación rápida y SFT (50 pasos) para mayor fidelidad.
- Dos niveles de hardware con modelos de distinto tamaño (2B y 4B).
- Ejecución local y offline a través de acestep.cpp.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo thinking en la información disponible.

## Casos de uso

- Generación musical local en estudios pequeños: el tier standard (5,6 GB) permite crear piezas musicales a partir de descripciones textuales en equipos con recursos moderados, sin conexión a servicios en la nube.
- Prototipado rápido de bandas sonoras: el modelo turbo de 8 pasos reduce el tiempo de iteración para explorar variaciones de una idea musical antes de fijar una versión.
- Producción de mayor fidelidad: el tier high con el modelo XL SFT de 50 pasos se emplea cuando se necesita calidad final y se dispone de 16,2 GB de almacenamiento y hardware suficiente.
- Integración en aplicaciones de escritorio: Mixmate Studio descarga estos GGUF cuando el usuario activa la generación local, lo que sirve como ejemplo de integración de un pipeline text-to-audio en un producto de escritorio.
- Investigación en generación musical: el pipeline completo con LM de planificación a 5 Hz permite estudiar la influencia de la planificación simbólica en la calidad del audio generado.
- Despliegue en entornos sin GPU de datacenter: la cuantización Q8_0 con calidad declarada equivalente a BF16 facilita ejecutar el sistema en estaciones de trabajo convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo declara una comparación cualitativa: frente a BF16, la cuantización Q8_0 produjo esencialmente el mismo audio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tier standard ocupa 5,6 GB en disco y el high 16,2 GB (10,9 GB sin el modelo SFT), lo que da una orientación del espacio necesario en memoria al cargar los componentes.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el tier standard de 5,6 GB es compatible con tarjetas de 8 GB o más si el runtime carga los componentes de forma secuencial, pero no se documenta.
- Opciones de despliegue: acestep.cpp (runtime nativo, commit `973517be024ff8b6bbd50e0adc9e308ab2ed71b3`), con los binarios `ace-lm` y `ace-synth`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no registra descargas ni likes, y fue creado y actualizado en la misma fecha; se trata de una conversión reciente sin validación comunitaria amplia.
- La licencia MIT de los modelos ACE-Step no cubre necesariamente los datos de entrenamiento ni los outputs; el autor remite a las model cards originales para la declaración de datos y uso previsto.
- Los componentes derivados de Qwen3 están bajo Apache 2.0, lo que impone obligaciones de atribución y aviso adicionales.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- La calidad de la cuantización Q8_0 se declara equivalente a BF16 solo de forma cualitativa, sin métricas objetivas.
- El sistema requiere el runtime acestep.cpp en un commit concreto; otros runtimes GGUF genéricos no están soportados según la model card.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mixmate/ace-step-1.5-gguf
- Runtime acestep.cpp: https://github.com/ServeurpersoCom/acestep.cpp
- Modelo base ACE-Step/Ace-Step1.5: https://huggingface.co/ACE-Step/Ace-Step1.5
- ACE-Step/acestep-v15-xl-turbo: https://huggingface.co/ACE-Step/acestep-v15-xl-turbo
- ACE-Step/acestep-v15-xl-sft: https://huggingface.co/ACE-Step/acestep-v15-xl-sft
- ACE-Step/acestep-5Hz-lm-4B: https://huggingface.co/ACE-Step/acestep-5Hz-lm-4B
