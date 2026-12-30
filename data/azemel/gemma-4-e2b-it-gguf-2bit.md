# azemel/gemma-4-E2B-it-GGUF-2bit

## Resumen

Repackaging no oficial en GGUF de 2 bits de la parte de texto de Gemma 4 E2B Instruct, el modelo de Google DeepMind entrenado con cuantizacion consciente (QAT) para uso en dispositivos mobiles. El autor, azemel, ha extraido unicamente el submodelo de texto (sin entrada de imagen ni audio) y ha recombinado pesos ya cuantizados por Google a 2, 4 y 8 bits, guardando sus escalas en 16 bits en lugar de 32, para reducir el tamano a 1,78 GB.

El problema que resuelve es el despliegue de un modelo de 5.031 millones de parametros totales en hardware muy limitado (por ejemplo, Android) manteniendo una calidad cercana a la de la cuantizacion Q4_0 de referencia. La innovacion principal es un codificador de pesos de 2 bits (`Q2_0`) con valores en el rango -1 a 2 que requiere una pequena modificacion en llama.cpp para funcionar correctamente. Es relevante ahora porque permite ejecutar inferencia local de un modelo instructivo de contexto largo con una huella de 1,78 GB, aunque con limitaciones severas de idioma y de soporte en herramientas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (parte de texto de Gemma 4 E2B; arquitectura completa no detallada en la informacion disponible) |
| Parametros totales | 5.031.222.819 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla Q2_0 (545 MB), Q4_0 (395 MB), Q8_0 (29 MB), Q2_K (771 MB) y BF16/F32 (29 MB); escalas almacenadas en 16 bits; re-cuantizacion de la tabla de tokens de 4 a 2 bits |
| Idiomas soportados | Ingles, polaco y ruso (segun metadatos y pruebas del autor) |
| Licencia | Apache 2.0 (licencia del modelo base y del repackaging) |
| Formato de pesos | GGUF (1,78 GB) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it-qat-mobile-transformers`, un modelo instructivo de Google DeepMind con cuantizacion consciente (QAT) disenado para ejecucion en moviles. Durante el entrenamiento se redondearon las entradas y salidas de cada capa a 8 bits, lo que permite cuantizar las capas a 2, 4 y 8 bits con una perdida de calidad menor que la de una cuantizacion post-entrenamiento convencional. El repackaging no modifica esos pesos: conserva los codigos de Google y reduce las escalas de 32 a 16 bits, dividiendo por un factor potencia de dos para mantener la precision.

Sobre esa base, el autor aplica un redondeo adicional a los valores por capa de la tabla de tokens, pasando de 4 a 2 bits con cuatro niveles equidistantes (`Q2_K`, 771 MB), y anade una capa de normalizacion de rangos via `llwll.rounding.names` junto con los tensores `.input`, `.output` y `.factor`. La operacion efectiva es `limit(x, s) = round(clamp(x / s, -128, 127)) * s` y `y = limit(factor * (W · limit(x, input)), output)`, implementable en llama.cpp con un `ggml_map_custom1` antes y despues de `ggml_mul_mat` en `llm_graph_context::build_lora_mm`. El tokenizer y la configuracion proceden de `ggml-org/gemma-4-E2B-it-GGUF`.

## Capacidades

- Generacion de texto conversacional en modo instructivo (`conversational`).
- Modelo de texto puro: no admite imagen ni audio, aunque el modelo base si los soporte.
- Idiomas: ingles, polaco y ruso (ambientados como foco de pruebas); no se evaluaron otras lenguas.
- Inferencia en dispositivo con ventana de contexto heredada del modelo base (dato no publicado en la informacion disponible).
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion.

## Casos de uso

- Generacion de texto en Android: integracion en aplicaciones moviles con llama.cpp (probado con b13805 en ARM) para respuestas conversacionales sin salida a red y con un peso de solo 1,78 GB.
- Correccion gramatical en ingles, polaco y ruso: el propio autor demuestra el caso corrigiendo 45 frases con un error gramatical, con 44 restauradas correctamente frente a 44 de la version Q4_0 de referencia; util como corrector embebido en teclados o editores.
- Asistentes de texto multilenguaje en zonas con conectividad limitada: util para aplicaciones de campo que operan en polaco o ruso donde no es viable descargar modelos de mayor tamano.
- Prototipado rapido de pipelines RAG locales: la huella de 1,78 GB permite levantar el modelo junto con un indice vectorial en un portatil modesto.
- Evaluacion y pruebas de cuantizacion extrema: util como caso de estudio para investigadores que miden degradacion de calidad a 2 bits frente a Q4_0 en tareas controladas.
- Inferencia embebida en Raspberry Pi o dispositivos IoT con 2-4 GB de RAM, donde un GGUF de 2,84 GB (Q4_0) no encaja con holgura.

## Benchmarks y rendimiento

No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta una prueba casera de 45 frases con un error gramatical (15 polaco, 15 ruso, 15 ingles), sin muestreo aleatorio:

| Prueba | Este archivo, 1,78 GB | gemma-4-E2B-it, Q4_0, 2,84 GB |
|---|---:|---:|
| Frase esperada restaurada | 44 | 44 |
| Frase correcta con mayor probabilidad que la erronea | 44 | 45 |

## Requisitos de hardware

- VRAM/RAM: el archivo ocupa 1,78 GB; con overhead de llama.cpp se recomienda al menos 2,5-3 GB de memoria disponible.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM; probado principalmente en CPU ARM, por lo que no hay cifras de GPU.
- Cabe en consumer GPU: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: llama.cpp compilado desde b13805 o posterior con la modificacion `llwll.rounding` descrita; la version estandar de llama.cpp carga el archivo pero produce respuestas incorrectas. No consta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Licencia | Notas |
|---|---:|---:|---|---|---|
| Este modelo (azemel 2-bit GGUF) | 5.031 millones | 1,78 GB | no disponible | Apache 2.0 | Requiere parche en llama.cpp |
| `gemma-4-E2B-it` Q4_0 | 5.031 millones | 2,84 GB | no disponible | Apache 2.0 | Sin parche; referencia del autor |
| `ggml-org/gemma-4-E2B-it-GGUF` | 5.031 millones | no disponible | no disponible | Apache 2.0 | Origen de tokenizer y configuracion |
| `google/gemma-4-E2B-it-qat-mobile-transformers` | 5.031 millones | no disponible | no disponible | Apache 2.0 | Base multimodal (texto, imagen y audio) |

Nota: la comparativa con modelos de otros repositorios no se ha realizado al no disponer de datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que llama.cpp sin modificar carga el archivo pero responde de forma incorrecta; es imprescindible aplicar la modificacion `llwll.rounding`.
- Se ha eliminado el soporte multimodal: solo texto.
- Solo se han probado ingles, polaco y ruso, y únicamente con frases cortas; no se han validado textos largos ni conocimiento general.
- La cuantizacion a 2 bits de los valores de la tabla de tokens introduce una perdida adicional sobre la cuantizacion original de Google; el margen de comparacion con Q4_0 es de 1 acierto sobre 45 en probabilidad.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los modelos de 5.000 millones con cuantizacion agresiva suelen degradar en tareas de razonamiento y conocimientos.
- Repackaging no oficial, no afiliado ni avalado por Google.
- La licencia Apache 2.0 del repackaging convive con la licencia del modelo original (Gemma 4 license page); conviene revisar ambos documentos antes de uso comercial.
- Sin descargas ni likes en el Hub en el momento de la ficha: no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/azemel/gemma-4-E2B-it-GGUF-2bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Tokenizer y configuracion de origen: https://huggingface.co/ggml-org/gemma-4-E2B-it-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
