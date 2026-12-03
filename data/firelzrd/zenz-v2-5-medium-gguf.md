# firelzrd/zenz-v2.5-medium-GGUF

## Resumen

zenz-v2.5-medium-GGUF es la conversion al formato GGUF del modelo zenz-v2.5-medium, un modelo GPT-2 de 310 millones de parametros especializado en conversion kana-kanji (entrada de texto en japones). El modelo original lo desarrolla Keita Miwa y esta afinado a partir de ku-nlp/gpt2-medium-japanese-char. Esta version GGUF la publica el usuario firelzrd y solo cambia el formato de los pesos (de safetensors a GGUF cuantizado en q8_0), sin reentrenamiento ni modificacion de los pesos.

El modelo resuelve un problema muy concreto del procesamiento del lenguaje natural en japones: transformar la entrada fonetica en kana a la representacion correcta en kanji, tarea central de cualquier IME (metodo de entrada) japones. No es un modelo de proposito general, sino un componente especializado que se integra en teclados y editores, como el sistema Zenzai de azooKey.

Su relevancia practica reside en que ofrece una alternativa ligera y ejecutable en local (un unico archivo de 333 MB) para la conversion kana-kanji, con una licencia CC BY-SA 4.0 y un formato compatible con llama.cpp. El contexto, los datos de entrenamiento detallados y los benchmarks no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), modelo base ku-nlp/gpt2-medium-japanese-char |
| Parametros totales | 309.504.000 (aproximadamente 310 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (unica version publicada en este repo) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (archivo `zenz-v2.5-medium-q8_0.gguf`, 333.081.408 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT-2 con 310 millones de parametros, afinado desde ku-nlp/gpt2-medium-japanese-char, un GPT-2 medium entrenado a nivel de caracter para japones. La tarea es text2text-generation aplicada a la conversion kana-kanji: el modelo recibe la entrada en katakana y genera la conversion correspondiente.

El formato de prompt utiliza etiquetas de caracteres especiales: la entrada en katakana va precedida de la etiqueta U+EE00, la conversion se genera tras la etiqueta U+EE01 y el contexto izquierdo opcional se introduce tras la etiqueta U+EE02, ya sea antes de la entrada (estilo zenz-v3) o despues (estilo zenz-v2). El tokenizador usa el pre-tokenizer `gpt2-small-japanese-char`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; solo se referencia el dataset Miwa-Keita/zenz-v2.5-dataset como datos de entrenamiento del modelo original.

La conversion a GGUF es determinista y reproducible: se realizo con `convert_hf_to_gguf.py` de llama.cpp (commit a4e0ee7dbea56fd58769ba7604a5055f01fa766c) sobre la revision 623bc8edf5417129b8269b628223d08245e9c68e del modelo original, con `--outtype q8_0`. El SHA-256 del archivo resultante es 8e3a8a288c070d699bd7fcbf59c584c5108d2f849467db6e910245ecc8bc2995.

## Capacidades

- Conversion kana-kanji: transforma entrada fonetica en kana a la representacion correcta en kanji, tarea principal del modelo.
- Generacion de texto condicionada a contexto: acepta un contexto izquierdo opcional (etiqueta U+EE02) para desambiguar la conversion segun el texto previo.
- Soporte de dos estilos de prompt: formato zenz-v2 (contexto despues de la entrada) y zenz-v3 (contexto antes de la entrada).
- Especializacion monolingue: disenado exclusivamente para japones; no cubre otras lenguas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no esta disenado para estas tareas.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Integracion en IME japones: el modelo se puede usar como motor de conversion kana-kanji en teclados y editores, siguiendo el patron de Zenzai de azooKey, aprovechando su tamano reducido y su ejecucion local.
- Correccion de entrada en aplicaciones de escritura: en editores de texto o procesadores de documentos en japones, el modelo convierte la entrada fonetica del usuario en kanji correctos en tiempo real.
- Procesamiento por lotes de texto japones: conversion de grandes volumenes de texto en kana a su representacion en kanji en pipelines offline, gracias al formato GGUF ejecutable con llama.cpp.
- Desambiguacion contextual en subtitulado o transcripcion: el contexto izquierdo (etiqueta U+EE02) permite elegir la conversion correcta en funcion del texto previo, util en transcripcion de audio a texto japones.
- Prototipado y experimentacion en local: al ser un archivo unico de 333 MB en q8_0, permite probar la conversion kana-kanji en maquinas sin GPU dedicada, sin depender de servicios en la nube.
- Investigacion en NLP japones: sirve como punto de partida o referencia para estudiar la conversion kana-kanji con modelos GPT-2 a nivel de caracter y para comparar variantes de prompt (zenz-v2 frente a zenz-v3).
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local, el texto del usuario no sale del dispositivo, adecuado para aplicaciones sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo q8_0 ocupa 333 MB; la inferencia cabe holgadamente en menos de 1 GB de memoria, aunque el dato exacto de VRAM no esta disponible.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; no se requieren aceleradores de gama alta. El dato concreto de modelos recomendados (A100, H100, RTX 4090) no esta disponible.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp; requiere una build que acepte el pre-tokenizer `gpt2-small-japanese-char` (por ejemplo, tratandolo como pre-tokenizer por defecto en `src/llama-vocab.cpp`). Otras opciones como vLLM, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| firelzrd/zenz-v2.5-medium-GGUF | 310 M | no disponible | GGUF q8_0 | CC BY-SA 4.0 | Hugging Face |
| Miwa-Keita/zenz-v2.5-medium | 310 M | no disponible | safetensors | CC BY-SA 4.0 | Hugging Face |
| Miwa-Keita/zenz-v3.2-small-gguf | no disponible | no disponible | GGUF | no disponible | Hugging Face |
| ku-nlp/gpt2-medium-japanese-char | GPT-2 medium | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face |

El modelo de referencia mas directo es el original zenz-v2.5-medium en safetensors, del que esta version solo difiere en el formato. La variante zenz-v3.2-small-gguf es otra opcion GGUF de la familia zenz, pero no se dispone de sus especificaciones completas ni de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo realiza conversion kana-kanji en japones; no es adecuado para generacion de texto general, codigo, matematicas ni otras tareas.
- Riesgo de conversion incorrecta: como todo modelo de conversion kana-kanji, puede producir kanji erroneos en entradas ambiguas o con contexto insuficiente; no se dispone de datos sobre su tasa de error.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto: la longitud maxima de contexto no esta documentada; entradas o contextos muy largos pueden no procesarse correctamente.
- Compatibilidad de tokenizer: requiere una build de llama.cpp que acepte el pre-tokenizer `gpt2-small-japanese-char`; builds estandar pueden fallar al cargar el modelo.
- Licencia: CC BY-SA 4.0, que permite uso comercial pero exige atribucion y compartir las obras derivadas bajo la misma licencia; conviene revisar las obligaciones antes de integrarlo en productos propietarios.
- Repositorio no oficial: esta conversion no esta afiliada al autor original; para produccion conviene verificar la integridad del archivo mediante el SHA-256 indicado.
- Sin garantias de mantenimiento: el repo tiene pocas descargas y no se documenta soporte continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/firelzrd/zenz-v2.5-medium-GGUF
- Modelo original: https://huggingface.co/Miwa-Keita/zenz-v2.5-medium
- Revision del modelo original: https://huggingface.co/Miwa-Keita/zenz-v2.5-medium/tree/623bc8edf5417129b8269b628223d08245e9c68e
- Modelo base del original: https://huggingface.co/ku-nlp/gpt2-medium-japanese-char
- Dataset de entrenamiento: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Ejemplo de GGUF oficial de la familia zenz: https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf
- Documentacion de Zenzai (azooKey): https://github.com/azooKey/AzooKeyKanaKanjiConverter/blob/main/Docs/zenzai.md
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
