# maitrixi/LFM2.5-2.6B-ANE

## Resumen

LFM2.5-2.6B-ANE es una conversión a Core ML del modelo LiquidAI/LFM2.5-2.6B de Liquid AI, publicada por maitrixi AG para su aplicación iOS kouleo. El objetivo es ejecutar el modelo en el Neural Engine de los iPhone (iOS 27 o superior, con 8 GB de RAM), lo que lo convierte en una pieza de infraestructura para inferencia local en dispositivos Apple en lugar de un modelo de propósito general para servidores.

Se trata del modelo base sin ajuste fino ni adaptadores: la modificación consiste en la conversión de formato, la cuantización a int8, la división en seis bloques más una cabeza de salida, la incorporación de una función de prefill de 16 tokens, una caché KV recortada a 4096 tokens y entradas para adaptadores LoRA en tiempo de ejecución de rango 16. La tabla de embeddings se almacena por separado en fp16.

Su relevancia es acotada pero concreta: demuestra un pipeline completo para llevar un modelo de 2,6 mil millones de parámetros al Neural Engine de un teléfono, con licencia LFM Open License v1.0 y un aviso explícito de modificación conforme a la sección 4(b) de dicha licencia. El repositorio ocupa 3,2 GB y no registra descargas ni interacciones en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de Liquid AI, convertido a Core ML) |
| Parametros totales | 2,6 mil millones (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (caché KV recortada en la conversión) |
| Tipos de cuantizacion | int8 para los pesos del modelo; embeddings en fp16 |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Core ML (`chunk0…5.mlmodelc`, `head.mlmodelc`), `embed_fp16.bin`, tokenizer en `tokenizer.gguf`; distribuido en `lfm25-ane.tar` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LFM2.5-2.6B de Liquid AI; la model card se limita a describir la conversión. Lo que sí se especifica es la estructura del artefacto Core ML: seis bloques (`chunk0` a `chunk5`) más una cabeza de salida (`head.mlmodelc`), todos cuantizados a int8, con la tabla de embeddings separada en fp16 (`embed_fp16.bin`) y el tokenizador empaquetado como `tokenizer.gguf`.

La modificación incluye una función de prefill de 16 tokens y una caché KV recortada a 4096 tokens, decisiones propias de la optimización para Neural Engine. También se añaden entradas para adaptadores LoRA de rango 16 en tiempo de ejecución; sin adaptadores cargados, estas entradas son cero y el modelo se comporta como la conversión del modelo base. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto en alemán e inglés, heredada del modelo base LFM2.5-2.6B.
- Ejecución local en el Neural Engine de iPhone (iOS 27 o superior, 8 GB de RAM), sin conexión a servidores.
- Prefill de 16 tokens para procesar el prompt inicial de forma eficiente en el dispositivo.
- Soporte de adaptadores LoRA en tiempo de ejecución (rango 16) para personalización sin recargar el modelo completo.
- Caché KV de 4096 tokens para conversaciones multi-turno de longitud moderada.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistentes conversacionales embebidos en apps iOS: el modelo se integra en la app kouleo y permite diálogos multi-turno de hasta 4096 tokens sin salir del dispositivo, lo que reduce la latencia y evita enviar datos a la nube.
- Procesamiento de texto privado en el teléfono: clasificación, resumen o reescritura de notas y mensajes en alemán e inglés con los datos permaneciendo en el dispositivo, aprovechando la cuantización int8 para caber en 8 GB de RAM.
- Personalización por usuario mediante adaptadores LoRA: las entradas de rango 16 permiten cargar adaptadores específicos (por ejemplo, de estilo o de dominio) sin redistribuir los pesos base.
- Autocompletado y sugerencias de texto en teclados o editores iOS: el prefill de 16 tokens y la caché KV recortada están pensados para respuestas rápidas en interacción continua.
- Prototipado de funciones de IA on-device para desarrolladores Apple: sirve como referencia de conversión Core ML de un modelo de 2,6 B, con estructura de bloques y tokenizador documentados.
- Traducción alemán-inglés local en entornos sin conectividad, limitada a los dos idiomas declarados y a contextos de hasta 4096 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Dispositivo objetivo: iPhone con Neural Engine y iOS 27 o superior, con 8 GB de RAM.
- VRAM/RAM estimada: el repositorio ocupa 3,2 GB; los pesos int8 de un modelo de 2,6 B rondan los 2,6 GB, más la tabla de embeddings fp16 y la caché KV de 4096 tokens.
- GPU de escritorio: no aplica; el artefacto es Core ML para Neural Engine, no para CUDA.
- Opciones de despliegue: Core ML en iOS mediante el paquete `lfm25-ane.tar`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-ANE (este) | 2,6 B | 4096 | Core ML int8 | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM2.5-2.6B | 2,6 B | no disponible | safetensors (presumible) | LFM Open License v1.0 | Hugging Face (modelo base) |
| Alternativas Core ML para iOS | no disponible | no disponible | Core ML | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de conversiones Core ML comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Es el modelo base sin ajuste fino ni adaptadores: no está alineado para tareas de instrucción y puede producir salidas poco útiles en formato conversacional.
- Contexto limitado a 4096 tokens por la caché KV recortada en la conversión; prompts o historiales más largos quedan truncados.
- Solo soporta alemán e inglés; no hay cobertura multilingüe documentada.
- Riesgo de alucinación inherente al modelo base, sin datos de evaluación que lo cuantifiquen.
- La licencia LFM Open License v1.0 condiciona el uso comercial a un umbral de ingresos; es necesario revisar el archivo LICENSE antes de distribuirlo en producción.
- Dependencia de hardware muy específica: requiere iPhone con Neural Engine, iOS 27 o superior y 8 GB de RAM; no es ejecutable en GPU de escritorio ni en servidores convencionales.
- Repositorio sin descargas ni validación comunitaria; la conversión no cuenta con benchmarks publicados que verifiquen la fidelidad respecto al modelo original.
- Los adaptadores LoRA deben respetar el rango 16 y el formato de entradas de la conversión; adaptadores de otro rango no son compatibles sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maitrixi/LFM2.5-2.6B-ANE
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia LFM Open License v1.0: incluida como archivo LICENSE en el repositorio
- Aplicación kouleo de maitrixi AG: no disponible en la información proporcionada
