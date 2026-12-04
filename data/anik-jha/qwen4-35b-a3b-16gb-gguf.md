# anik-jha/Qwen4-35B-A3B-16GB-GGUF

## Resumen

Qwen4-35B-A3B-16GB-GGUF es una derivación comunitaria no oficial del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario anik-jha. Se trata de una versión podada a nivel de expertos (expert pruning) del archivo GGUF de 4 bits de Unsloth, diseñada específicamente para que un modelo de mezcla de expertos con 256 expertos por capa pueda ejecutarse en una GPU de 16 GB con una ventana de contexto de 32K. La poda elimina la mitad de los expertos de cada capa, conservando los 128 que resultaron más relevantes sobre texto con alta proporción de código.

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) en el que cada token activa 8 de los 256 expertos por capa. Esta build mantiene la misma lógica de enrutamiento (8 expertos por token) pero sobre un conjunto reducido a la mitad, lo que reduce el archivo del modelo de 23,0 GB a 12,5 GB sin recuantizar ningún peso: cada peso restante es una copia byte a byte del archivo UD-Q4_K_XL de Unsloth.

La relevancia de esta ficha radica en que ilustra una técnica práctica de compresión selectiva por expertos (REAP) para hacer viable el despliegue local de modelos MoE grandes en hardware de consumo, a costa de sacrificar cobertura de dominios no medidos (agentes, tool calling, visión, multilingüismo). El autor advierte explícitamente de que las puntuaciones de código aún no están publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), poda selectiva de expertos (REAP) sobre el modelo base |
| Parametros totales | 18.920.993.920 (dato de safetensors del modelo base); el archivo GGUF podado pesa 12,5 GB |
| Parametros activos | 8 expertos de 128 por capa tras la poda (el modelo base activa 8 de 256) |
| Longitud de contexto | 32K recomendado (medido); soporta hasta 128K con mayor uso de memoria (14,7 GB) |
| Tipos de cuantizacion | UD-Q4_K_XL (4 bits, sin recuantizar); tabla n-gram en IQ4_NL; caché de contexto en q8_0 |
| Idiomas soportados | No disponible (el autor no publica lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 sub-redes (expertos) por capa, de las que se activan 8 por token, más un experto compartido por capa que procesa todos los tokens. Esta build aplica una poda REAP (Router-weighted Expert Activation Pruning): se ejecutaron 3,10 millones de tokens a través del archivo de Unsloth (2.047 conversaciones: 35% instrucciones de código, 30% chat general, 17% registros de sesiones de agentes de código, 17% function calling), cada una en el formato de chat propio de Qwen4. A cada experto se le asignó una puntuación REAP basada en la proporción de peso que el modelo le otorgaba en las palabras para las que fue seleccionado, multiplicada por el tamaño de su salida, promediada. Se conservaron los 128 mejores de 256 en cada capa (llama.cpp exige el mismo número por capa). El experto compartido de cada capa se mantiene intacto.

La estabilidad del ranking se validó con correlación de rangos de 0,987 en una capa típica y 0,963 en la menos estable (donde 1 indica orden idéntico). Los 881 arrays de pesos restantes se compararon con el archivo de Unsloth y coinciden. Se eliminó el bloque de predicción multi-token (MTP) usado por la opción `--spec-type draft-mtp` de llama.cpp, y no se incluye archivo mmproj, por lo que esta build es solo texto. El método de referencia es el paper "Half the Experts, All the Code" (arXiv:2607.16721).

## Capacidades

- Generación de texto y razonamiento: el modelo razona antes de responder por defecto (modo thinking), con ajustes de muestreo recomendados por Qwen (temp 1.0, top-p 0.95, top-k 20, min-p 0).
- Generación de código: el autor verificó que responde a un prompt de código con una función Python correcta tras razonar; la poda se optimizó sobre texto con alta proporción de código.
- Tool calling / function calling: presente en el modelo base y representado en el corpus de poda (17%), pero el autor advierte de que no se medirá y puede degradarse más que el código.
- Agentes y razonamiento multi-paso: los registros de sesiones de agentes de código representan el 17% del corpus de poda; sin medición publicada.
- Capacidades multilingües: no disponibles; el autor advierte de que otros idiomas no se medirán y pueden cambiar más que el código.
- Visión: no soportada en esta build (sin archivo mmproj, solo texto).
- Decodificación especulativa MTP: eliminada del bloque correspondiente.

## Casos de uso

- Asistencia de código en local sobre GPU de 16 GB: el modelo cabe con 32K de contexto usando 13,1 GB de VRAM, lo que permite autocompletado y generación de funciones en un equipo de consumo sin depender de la nube.
- Revisión y refactorización de código en IDE: con 32K de contexto puede cargar un archivo o módulo completo y razonar sobre él; la poda se orientó a instrucciones de código, por lo que es el escenario más favorable.
- Prototipado de pipelines de CI/CD: integrable mediante llama-server con API compatible con endpoints, útil para tareas de generación de tests o parches en un runner con GPU modesta.
- Experimentación con técnicas de poda de expertos: el repo incluye `selections/` y `eval/provenance.json` con hashes de origen, versión de llama.cpp y texto usado para seleccionar expertos, lo que facilita reproducir y comparar el método REAP.
- Despliegue de un asistente conversacional con contexto largo en hardware limitado: 128K de contexto caben en 14,7 GB de VRAM, adecuado para resumir documentos extensos o conversaciones multi-turno.
- Investigación sobre degradación de capacidades tras poda: al comparar contra el archivo sin podar de Unsloth, sirve para estudiar qué dominios (agentes, tool calling, idiomas) se resienten más al eliminar el 50% de expertos.
- Educación y docencia: permite mostrar en un solo equipo el funcionamiento interno de un MoE y el efecto de la poda selectiva sobre el tamaño y la memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que está midiendo HumanEval+, MBPP+ y LiveCodeBench tanto en esta build como en el modelo de 4 bits sin podar, y que añadirá ambas series de puntuaciones a la model card. La model card original muestra la fila "Coding scores: being measured" en su tabla comparativa.

## Requisitos de hardware

- VRAM estimada: 13,1 GB con contexto de 32K (caché de contexto en q8_0); 13,4 GB con caché de 16 bits; 14,7 GB con contexto de 128K.
- Archivo del modelo en GPU: 12,5 GB (el listado de Hugging Face lo muestra como 13,39 GB por contar en base 1.000).
- Tabla n-gram: 10,7 GB que permanecen en disco mediante `-lm mmap -lzm on`; no consume VRAM. El proceso del servidor usa 0,9 GB de RAM más la caché de ficheros del sistema operativo.
- GPU recomendadas: el autor midió en una NVIDIA DGX Spark (memoria unificada CPU/GPU), no en una tarjeta de 16 GB dedicada; según esa medición, una tarjeta de 16 GB tendría 2,9 GB libres a 32K, parte de los cuales puede consumir una pantalla conectada a la misma GPU.
- Cabe en GPU de consumo de 16 GB; no se han publicado mediciones en A100, H100 o RTX 4090.
- Despliegue: llama.cpp (cualquier build con soporte Qwen4, PR #33626, verificado con el commit `a274a3948`); LM Studio y Ollama no han sido probados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU (32K) | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-16GB-GGUF (esta build) | 18,9 B totales (MoE podado al 50%) | 32K / 128K | 13,1 GB / 14,7 GB | Apache 2.0 | GGUF comunitario |
| unsloth UD-Q4_K_XL (Qwen4-35B-A3B sin podar) | 18,9 B totales (MoE completo) | 32K / 128K | 23,1 GB / 24,7 GB | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (modelo base) | 18,9 B totales | No disponible en la información | No disponible | Apache 2.0 | Pesos originales |

No se dispone de datos de rendimiento (benchmarks) para ninguna de las tres variantes en la información proporcionada, por lo que la comparación se limita a tamaño, memoria y licencia.

## Limitaciones y advertencias

- Las puntuaciones de código (HumanEval+, MBPP+, LiveCodeBench) no están publicadas; no hay evidencia cuantitativa del impacto de la poda.
- El autor advierte de que el código de agentes, las llamadas a herramientas, el uso de contexto largo, la entrada de imágenes, el conocimiento general y otros idiomas no se medirán y pueden degradarse más que la generación de código.
- Esta build es solo texto: no incluye archivo mmproj, por lo que no admite entrada de imágenes.
- Se eliminó el bloque de predicción multi-token (MTP), por lo que no está disponible la aceleración opcional `--spec-type draft-mtp` de llama.cpp.
- Requiere el archivo de tabla n-gram (`--ple`); sin él el modelo no arranca.
- La memoria se midió en una DGX Spark con memoria unificada, no en una tarjeta de 16 GB dedicada; el margen real en una GPU de consumo puede ser menor si hay pantalla conectada.
- LM Studio y Ollama no han sido probados; el soporte se limita a builds de llama.cpp con soporte Qwen4 (PR #33626).
- Es una derivación comunitaria no oficial, no afiliada ni respaldada por Qwen ni por Unsloth.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero al ser una obra derivada conviene revisar los términos de los repositorios de origen (Qwen y Unsloth).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF (revisión `85a51187`)
- Paper del método REAP: https://arxiv.org/abs/2607.16721
- llama.cpp (PR #33626, soporte Qwen4): https://github.com/ggml-org/llama.cpp
