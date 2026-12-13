# Animateus/gemma-4-E4B-tr-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-tr-en-GGUF` es una distribucion no oficial del checkpoint base `google/gemma-4-E4B` de Google, convertida a formato GGUF (cuantizacion Q6_K con importance matrix) para su uso con llama.cpp. Su particularidad principal no es la cuantizacion, sino la poda del vocabulario: el modelo original dispone de 262.144 tokens y esta version conserva unicamente 84.556, seleccionados por frecuencia en corpus web en turco e ingles estadounidense (FineWeb y FineWeb-2). El resultado es un archivo de 4,27 GB frente a los 6,22 GB de la version GGUF sin podar del mismo autor.

El modelo resuelve un problema muy concreto: reducir el coste de memoria y el tiempo de inferencia en dispositivos locales para sugerencias de texto en tiempo real, en el contexto del producto TypeSeer. Al eliminar filas de las tablas de embeddings (`token_embd` y `per_layer_token_embd`), que concentran una parte importante de los parametros totales, se recorta el peso del archivo sin tocar el resto de capas ni pesos.

Es relevante como ejemplo de tecnica de compresion de vocabulario aplicada a un modelo base de aproximadamente 5.150 millones de parametros, con licencia Apache 2.0 y restricciones adicionales de la familia Gemma. No es una release oficial de Google y no incluye los codificadores de audio ni de vision del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), checkpoint base sin instruction tuning |
| Parametros totales | 5.154.017.834 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted); unico archivo publicado |
| Idiomas soportados | Turco e ingles estadounidense (optimizado); otros idiomas funcionan con degradacion notable |
| Licencia | Apache 2.0, con Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto de Gemma aplicables |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 84.556 tokens (frente a 262.144 del original) |
| Tamano del archivo | 4,27 GB (Q6_K); repo de 4,3 GB |
| Codificadores multimodales | No incluidos (sin audio ni vision) |
| Build de llama.cpp usada en conversion | b11115 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del checkpoint `google/gemma-4-E4B`: un transformer decoder-only de la familia Gemma 4 con 5.154.017.834 parametros totales. Esta distribucion no reentrena ni ajusta el modelo; parte de los pesos originales, los convierte a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), aplica la poda de vocabulario y despues cuantiza a Q6_K usando la misma importance matrix que la version GGUF completa del mismo autor. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que se trata de un checkpoint base.

La innovacion tecnica reside en el recorte del vocabulario. Se conservan todos los tokens que aparecen al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y `per_layer_token_embd`, junto con las entradas correspondientes del tokenizer y sus merges. Los identificadores de token se renumeran y los identificadores de tokens especiales se remapean. El resto de capas y pesos permanece inalterado.

## Capacidades

- Generacion de texto y continuacion de texto sin formato de chat: es un checkpoint base, pensado para completar texto, no para seguir instrucciones.
- Sugerencia de texto en tiempo real: el caso de uso declarado, con inferencia en CPU y baja huella de memoria.
- Generacion en turco e ingles estadounidense con calidad practicamente identica a la version sin podar (97,6 % de lineas tokenizadas de forma identica en ambos idiomas).
- Generacion degradada en otros idiomas: el texto sigue siendo procesable mediante tokens mas cortos o bytes, pero la prediccion empeora de forma marcada.
- No incluye capacidades de vision ni de audio en esta distribucion.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; al ser un modelo base, estas capacidades no estan entrenadas de forma explicita.
- Capacidades multilingues limitadas al par turco-ingles por diseno del vocabulario.

## Casos de uso

- Sugerencia de texto on-device: integrar el modelo en un teclado o editor para predecir la siguiente palabra o continuacion mientras el usuario escribe, aprovechando el bajo consumo de memoria (418 MB de pico en la prueba de 120 pulsaciones) y la latencia reducida en CPU.
- Autocompletado en aplicaciones de mensajeria en turco e ingles: el modelo mantiene el 84,1 % de sugerencias identicas a la version completa en turco y el 72,0 % en ingles, suficiente para un predictor de siguiente palabra.
- Despliegue en hardware de gama baja: al caber en 4,27 GB y ejecutarse en CPU con llama.cpp, permite servir predicciones en portatiles o dispositivos sin GPU dedicada.
- Prototipado rapido de funciones de continuacion de texto: util para validar productos de escritura asistida antes de invertir en infraestructura con el modelo completo.
- Filtrado y generacion de texto en pipelines ligeros: para tareas de continuacion o expansion de plantillas en turco e ingles donde no se requiera instruction following.
- Evaluacion comparativa de tecnicas de poda de vocabulario: sirve como referencia para medir el impacto de recortar embeddings en calidad y velocidad, con las metricas publicadas por el autor.
- Inferencia local en entornos con restricciones de memoria: el recorte de 6,22 GB a 4,27 GB facilita su inclusion en imagenes de contenedor o aplicaciones de escritorio con presupuesto de RAM ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones propias de continuacion de texto comparando la version podada con la completa:

| Idioma | Podado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| tr | si | 97,6 % | 84,1 % | 1,20 → 1,25 | 35,1 % → 36,0 % |
| en | si | 97,6 % | 72,0 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 13,8 % | 1,84 → 0,39 | 42,8 % → 15,5 % |

Mediciones de rendimiento en la prueba de 120 pulsaciones:

| Version | Tiempo total | Tiempo de CPU | Pico de memoria |
|---|---|---|---|
| Completa | 3,6 s | 1,0 s | 539 MB |
| Podada | 3,0 s | 0,6 s | 418 MB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,3 GB para cargar el archivo Q6_K; el pico medido en la prueba del autor es de 418 MB durante la generacion, lo que indica que el modelo puede mantenerse parcialmente fuera de memoria o con offloading.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para carga completa; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo, RTX 3060 en adelante); tambien funciona en CPU pura.
- Opciones de despliegue: llama.cpp (herramienta principal, con `llama-cli` y soporte de `-hf`), y por extension cualquier frontend compatible con GGUF como Ollama o servidores compatibles con la API de llama.cpp; el tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput: en la prueba de 120 pulsaciones, 3,0 s totales con 0,6 s de CPU y 418 MB de pico; no hay datos de tokens por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-tr-en-GGUF (este) | 5,15 B | no disponible | 84.556 | Apache 2.0 + restricciones Gemma | GGUF Q6_K | Podado para turco e ingles, 4,27 GB |
| Animateus/gemma-4-E4B-GGUF | 5,15 B | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | GGUF | Version completa, 6,22 GB, referencia de comparacion del autor |
| google/gemma-4-E4B | 5,15 B | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | safetensors | Checkpoint base original de Google, incluye codificadores de audio y vision |

No se dispone de datos de benchmarks estandar para comparar el rendimiento absoluto con otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- Es un checkpoint base sin instruction tuning: no debe usarse con formato de chat ni esperar que siga instrucciones; hay que alimentarlo con texto en bruto para continuar.
- El vocabulario podado degrada gravemente el rendimiento en idiomas distintos del turco y el ingles: en polaco, la tasa de sugerencias identicas cae al 13,8 % y los caracteres ahorrados pasan de 1,84 a 0,39.
- No incluye los codificadores de vision ni de audio del modelo original, por lo que no admite entradas multimodales.
- Riesgo de alucinacion y de continuaciones incoherentes inherente a un modelo base de este tamano; no hay evaluaciones de fidelidad publicadas.
- La licencia Apache 2.0 no anula las restricciones adicionales de Google para la familia Gemma (Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto), que siguen aplicando a estos pesos.
- No es una release oficial de Google; "Gemma" es marca registrada de Google LLC y el repositorio no esta afiliado ni respaldado por la compania.
- La renumera cion de identificadores de token implica que herramientas o tokenizers que asuman los identificadores originales de Gemma 4 no funcionaran directamente con este archivo.
- No hay informacion sobre la longitud de contexto soportada ni sobre sesgos especificos medidos.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-tr-en-GGUF
- Version GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer (producto para el que se creo): https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
