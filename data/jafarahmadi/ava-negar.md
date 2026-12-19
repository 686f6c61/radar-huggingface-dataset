# jafarahmadi/ava-negar

## Resumen

Ava Negar es un modelo T5 de pequeño tamaño (19,07 millones de parámetros) desarrollado por el usuario jafarahmadi y publicado en Hugging Face bajo licencia Apache 2.0. Está especializado en dos tareas concretas del procesamiento del persa (farsi): la conversión de grafemas a fonemas (grapheme-to-phoneme, G2P) y la diacritización, es decir, la inserción de marcas diacríticas vocálicas en texto persa que habitualmente se escribe sin ellas.

El modelo se enmarca en el pipeline de texto a voz (TTS) en persa, donde tanto la diacritización como el G2P son pasos previos necesarios para obtener una pronunciación correcta antes de sintetizar audio. Su relevancia radica en que cubre una carencia habitual en herramientas TTS para persa, un idioma con escritura árabe-persa que omite vocales cortas y donde la ambigüedad léxica es alta.

Con apenas 19 millones de parámetros y un repositorio de 0,1 GB, el modelo está pensado para ser ligero y desplegable en entornos con recursos limitados, aunque su acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder, text2text-generation) |
| Parametros totales | 19.072.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5, un transformer encoder-decoder diseñado originalmente para tareas de secuencia a secuencia. Con 19,07 millones de parámetros, se sitúa en la gama de los T5 pequeños, lo que lo hace adecuado para inferencia rápida y despliegue en CPU o GPU de gama baja.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal. Las etiquetas del repositorio indican que el modelo está orientado a text2text-generation con fines de G2P y diacritización en persa, y que es compatible con Text Generation Inference y endpoints de Hugging Face.

## Capacidades

- Conversión de grafemas a fonemas (G2P) en persa: transforma texto escrito en su representación fonética.
- Diacritización de texto persa: inserta las marcas vocálicas ausentes en la escritura habitual.
- Generación de texto secuencia a secuencia mediante la arquitectura T5.
- Integración en pipelines de texto a voz (TTS) para persa como paso de preprocesamiento.
- Compatibilidad con Text Generation Inference y endpoints de Hugging Face.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio u otras capacidades especiales.

## Casos de uso

- Preprocesamiento para TTS en persa: el modelo diacritiza el texto de entrada y genera su representación fonética, permitiendo que un sintetizador posterior produzca una pronunciación correcta en lugar de adivinar las vocales omitidas.
- Sistemas de lectura asistida: al convertir texto persa sin vocales en texto diacritizado, facilita la lectura a personas con dificultades o a estudiantes que están aprendiendo el idioma.
- Diccionarios y lexicones fonéticos: el modelo puede generar transcripciones fonéticas de forma automática para construir o ampliar recursos léxicos de persa.
- Búsqueda y recuperación de voz: la salida G2P permite indexar contenido persa por su pronunciación, útil en sistemas de búsqueda por voz o de reconocimiento de habla.
- Normalización de corpus: la diacritización automática ayuda a preparar textos persa para entrenamiento de otros modelos de lenguaje o de voz que se benefician de vocales explícitas.
- Integración en asistentes conversacionales en persa: como componente ligero (19 millones de parámetros) dentro de un pipeline mayor, puede ejecutarse en servidores modestos para preparar texto antes de la síntesis de voz.
- Herramientas educativas de pronunciación: generación de guías fonéticas para palabras o frases persa en aplicaciones de aprendizaje de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 19,07 millones de parámetros en safetensors (aproximadamente 76 MB en precisión FP32), la inferencia en FP32 requiere del orden de 0,1 GB de VRAM, y menos aún en FP16 o cuantizado.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es más que suficiente; también puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (librería nativa), Text Generation Inference (etiqueta text-generation-inference), endpoints de Hugging Face. No se indica compatibilidad explícita con llama.cpp, Ollama o TGI en la información disponible, aunque la etiqueta text-generation-inference sugiere soporte para TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, cualquier T5 pequeño (del orden de 20-60 millones de parámetros) para tareas de secuencia a secuencia en persa sería la categoría equivalente, pero no se dispone de datos concretos de alternativas para comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- El modelo está especializado únicamente en persa (fa); no se declara soporte para otros idiomas.
- No se dispone de información sobre sesgos, tasas de alucinación ni calidad de la diacritización en dominios específicos.
- La longitud de contexto no está documentada, lo que limita la planificación de entradas largas.
- Al ser un modelo pequeño (19 millones de parámetros), su capacidad de generalización en vocabulario poco frecuente o nombres propios puede ser limitada, aunque esto no está cuantificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del acceso restringido del repositorio.
- No se han publicado benchmarks que permitan validar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/jafarahmadi/ava-negar
