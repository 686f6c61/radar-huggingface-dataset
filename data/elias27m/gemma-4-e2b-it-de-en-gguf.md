# Elias27M/gemma-4-E2B-it-DE-EN-GGUF

## Resumen

`gemma-4-E2B-it-DE-EN-GGUF` es una version podada en vocabulario y cuantizada a 4 bits del modelo `google/gemma-4-E2B-it` de Google, publicada por el usuario Elias27M. El objetivo es reducir el peso del modelo para despliegues centrados exclusivamente en aleman e ingles, eliminando entradas del vocabulario original (262.144 tokens) que no se usan en esos idiomas. El resultado es un unico archivo GGUF de 1,99 GB que puede ejecutarse con `llama.cpp`.

La intervencion clave es un pruning del vocabulario de 262.144 a 96.000 tokens, lo que reduce el modelo en BF16 de 10,28 GB a 6,76 GB antes de cuantizar. Las 35 capas del transformer no se modifican y no hay fine-tuning: solo se podan filas de las tablas de embeddings y se remapean los IDs de token. El coste medido es un incremento de tokens del 0,38 % en aleman y del 1,94 % en ingles sobre un conjunto de validacion de 51.467 pares de frases.

El modelo es relevante como ejemplo practico de optimizacion de despliegue en local: demuestra que el vocabulario multilingue de un modelo grande puede ser una fraccion significativa del peso, y que podarlo para un par de idiomas permite obtener un GGUF de menos de 2 GB manteniendo intactas las capacidades del modelo base en esos idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (35 capas, segun la model card) |
| Parametros totales | 2.903.602.723 (metadatos del Hub; incluye embeddings podados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada) |
| Idiomas soportados | Aleman (de) e ingles (en); otros idiomas latinos de forma parcial |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, un transformer de 35 capas con un vocabulario original de 262.144 tokens. Sobre ese modelo no se ha realizado ningun entrenamiento adicional: el autor solo ha aplicado un pruning de vocabulario y una cuantizacion posterior.

El pruning se hizo puntuando tokens contra 250.000 pares de frases en aleman e ingles (OPUS-100 y Europarl), filtrando scripts no latinos (CJK, cirilico, arabe, hangul, devanagari, hebreo) y tokens de baja frecuencia o de otros idiomas. Se conservaron el vocabulario aleman e ingles, los 256 tokens de byte fallback, numeros, simbolos de codigo y matematicas, y tokens de control. Tras podar las filas correspondientes de las tablas de embeddings y remapear los IDs, el modelo en BF16 paso de 10,28 GB a 6,76 GB. La conversion a GGUF se hizo con `llama.cpp` (build b13171) y la cuantizacion a Q4_K_M dejo el archivo final en 1,99 GB.

## Capacidades

- Generacion de texto conversacional en aleman e ingles, heredada del modelo base instruct.
- Razonamiento y matematicas basicas (el autor indica que solo se ha probado con matematicas basicas).
- Comprension y generacion parcial de otros idiomas de escritura latina, aunque con menor eficiencia por el pruning.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no incluidos en este repositorio; la model card indica que pueden anadirse cargando un archivo `mmproj` estandar de Gemma 4 E2B mediante `--mmproj`.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Asistente conversacional local en aleman: el modelo puede ejecutarse en un portatil o equipo de sobremesa con `llama.cpp` y un archivo de 1,99 GB, gestionando conversaciones multi-turno en aleman sin depender de la nube.
- Generacion de texto en ingles para prototipos: util para equipos que necesitan un modelo instruct ligero y rapido de arrancar en entornos sin GPU dedicada.
- Traduccion aleman-ingles en local: al conservar vocabulario completo de ambos idiomas, es adecuado para tareas de traduccion de frases o documentos cortos en entornos con requisitos de privacidad.
- Integracion en aplicaciones de escritorio: el tamano reducido permite empaquetar el modelo dentro de una aplicacion de escritorio o plugin sin superar limites de distribucion de 2 GB.
- Filtrado y clasificacion de texto en aleman e ingles: para pipelines de moderacion o etiquetado donde no se necesita un modelo grande y se prioriza el coste de inferencia.
- Base para experimentos de pruning de vocabulario: sirve como referencia reproducible para investigar el impacto del pruning de vocabulario en modelos multilingues, con metricas de overhead de tokenizacion ya publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que solo se ha hecho una prueba basica (smoke test) en aleman, ingles y matematicas basicas, y que no se han ejecutado comparativas completas frente al modelo base sin podar.

La unica metrica publicada es el overhead de tokenizacion medido sobre 51.467 pares de frases de validacion (`opus_books`, no usado para seleccionar el vocabulario):

| Idioma | Tokens vs. original |
|---|---|
| Aleman | +0,38 % |
| Ingles | +1,94 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB para el archivo Q4_K_M de 1,99 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en Apple Silicon y en CPU con suficiente RAM.
- Opciones de despliegue: `llama.cpp` (build b13171 o superior), con `llama-cli -m gemma-4-E2B-it-DE-EN-Q4_K_M.gguf --jinja`. No se mencionan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-E2B-it-DE-EN-GGUF (este) | 2,90 B | no disponible | de, en | Gemma Terms of Use | GGUF Q4_K_M (1,99 GB) |
| google/gemma-4-E2B-it (base) | no disponible en la informacion | no disponible | multilingue | Gemma Terms of Use | safetensors / GGUF |
| Otras variantes GGUF de Gemma 4 E2B | no disponible | no disponible | multilingue | Gemma Terms of Use | GGUF |

La comparativa se limita al modelo base y a otras variantes GGUF del mismo modelo, ya que no se han proporcionado datos de modelos alternativos de la misma categoria. La diferencia principal frente al base es el vocabulario reducido (96.000 frente a 262.144 tokens) y el tamano final (1,99 GB frente a 10,28 GB en BF16).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Gemma 4 E2B.
- Riesgo de alucinacion: no evaluado; el autor no ha ejecutado benchmarks completos frente al modelo base.
- Limitacion de idioma: el pruning elimina scripts no latinos y tokens de otros idiomas, por lo que el rendimiento en idiomas distintos de aleman e ingles (incluso latinos) sera degradado.
- Overhead de tokenizacion: +0,38 % en aleman y +1,94 % en ingles, lo que implica un ligero aumento en el numero de tokens procesados y, por tanto, en coste y latencia.
- Vision y audio no incluidos: el repositorio solo contiene el GGUF de texto; para modalidades adicionales hay que cargar un `mmproj` estandar de Gemma 4 E2B por separado.
- Restricciones de licencia: sujeto a los Gemma Terms of Use de Google; es necesario revisar las condiciones para uso comercial.
- Caveat de produccion: el modelo solo ha pasado un smoke test en aleman, ingles y matematicas basicas; no hay evidencia publicada de su comportamiento en tareas complejas ni de su estabilidad frente al modelo base.
- Dependencia de version: requiere `llama.cpp` build b13171 o superior; versiones anteriores pueden no soportar el vocabulario podado y el remapeo de IDs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Elias27M/gemma-4-E2B-it-DE-EN-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- `llama.cpp`: no se proporciona URL en la informacion disponible.
