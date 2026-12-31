# Eyesix/gemma-4-31B-it-eoc-min-GGUF

## Resumen

`Eyesix/gemma-4-31B-it-eoc-min-GGUF` es una cuantizacion GGUF compacta del modelo instructivo de Google `google/gemma-4-31B-it`, publicada por el usuario Eyesix el 28 de diciembre de 2026. Su objetivo declarado es reducir al maximo la huella de memoria de un modelo de unos 30.700 millones de parametros manteniendo generacion coherente en hardware local restringido. Es la variante "min" de la serie EoC de este autor, orientada a entornos con pocos recursos, frente a la variante equilibrada `gemma-4-31B-it-eoc-GGUF`.

El problema que resuelve es practico: mover un modelo de 31B en precision completa requiere decenas de gigabytes, lo que excluye a la mayoria de equipos de consumo. Esta build de 8,39 GB reduce el peso del archivo hasta un tamano manejable para GPU de gama alta de consumo o para inferencia por CPU con suficiente RAM, y es directamente ejecutable con llama.cpp y Ollama sin herramientas propietarias. Con 2.141 descargas y 1 like en el momento de la consulta, la ficha es relevante como alternativa viable de despliegue local de Gemma 4 31B.

No se dispone de informacion detallada sobre arquitectura interna, longitud de contexto, idiomas o datos de entrenamiento del modelo base en la informacion proporcionada; los metadatos publicados se limitan al tamano de pesos, el formato GGUF, la licencia y el pipeline de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4 de Google; tipo de arquitectura no indicado en la ficha) |
| Parametros totales | 30.697.345.596 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion GGUF unica con asignacion mixta por capas (per-layer mixed-precision); no se indican nombres de niveles tipo Q4_K_M, Q5_K_S, etc. |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (metadatos); la model card declara redistribucion bajo la Gemma 4 License original |
| Formato de pesos | GGUF |
| Tamano del archivo | 8,39 GB (8.389,6 MB) |
| Libreria | gguf / llama.cpp / Ollama |
| Pipeline | text-generation (conversacional) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base `google/gemma-4-31B-it` (no se indica si es un transformer denso, MoE, hibrido u otra variante, ni el numero de capas, dimensiones o mecanismos de atencion). Lo que si consta es la procedencia de esta build: los pesos derivan del modelo base de Google mediante la conversion BF16 a GGUF de Unsloth (licencia Apache-2.0), con datos de calibracion de matriz de importancia tomados de `unsloth/gemma-4-31B-it-GGUF`.

Sobre esa base, autor aplica una cuantizacion con asignacion de precision mixta por capas, lo que explica un archivo de 8,39 GB para 30,7B de parametros (aproximadamente 2,2 bits efectivos por peso). No se documenta si el modelo base incorpora RLHF, DPO u otra fase de alineacion, ni el volumen o composicion de datos de entrenamiento. El sufijo `it` del nombre del modelo base indica que es la variante instructiva.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no consta explicitamente en la informacion disponible; al derivar de un modelo instructivo de Google, se esperan las capacidades tipicas de este tipo de modelo, pero no estan verificadas en la ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub aparece vacio).
- Capacidad especial: la model card menciona `endpoints_compatible` en las etiquetas del Hub, lo que indica compatibilidad con endpoints estandarizados de inferencia.
- Ejecucion local via llama.cpp y Ollama.

## Casos de uso

- Despliegue local en estaciones de trabajo con una GPU de consumo de 12-16 GB: con 8,39 GB de archivo mas overhead de ejecucion, el modelo cabe efectivamente en aceleradores de gama alta de consumo, permitiendo generar texto sin dependencia de servicios en la nube.
- Prototipado de asistentes conversacionales en Ollama: la integracion directa (`ollama run hf.co/Eyesix/gemma-4-31B-it-eoc-min-GGUF`) permite levantar un endpoint de texto local en unos minutos para pruebas de producto.
- Entornos con requisitos de confidencialidad de datos: la inferencia local evita enviar informacion sensible a APIs externas, adecuado para docencia, investigacion o borradores internos.
- Evaluacion comparativa de cuantizaciones: el parque de variantes EoC ("min" y "GGUF equilibrada") permite medir el compromiso entre huella de memoria y calidad de generacion en el mismo modelo base.
- Experimentos academicos en hardware restringido: investigadores sin acceso a clusters pueden ejecutar un modelo de 31B en formato comprimido para estudiar tecnicas de cuantizacion mixta.
- Base para pipelines de generacion de texto en servidores CPU con RAM abundante: llama.cpp con `-ngl 0` permite ejecutar la build en CPU cuando no hay GPU disponible, a costa de mayor latencia.
- Integracion con frontends compatibles con OpenAI-style endpoints mediante la etiqueta `endpoints_compatible` del Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del modelo no aporta metricas de MMLU, HumanEval, GSM8K ni comparativas sobre degradacion de calidad de la cuantizacion frente al modelo base original.

## Requisitos de hardware

- VRAM estimada: unos 8,4-10 GB para cargar completamente los pesos en GPU (8,39 GB de archivo mas overhead del contexto y buffers de llama.cpp). Para contexto largo puede superar 12 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) o superiores para offload completo con contexto comodo; GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) pueden cargar los pesos con margen ajustado.
- En consumer GPU: si cabe en GPUs de 12-24 GB de VRAM con capas parcialmente descargadas a CPU si el contexto es grande.
- Opciones de despliegue: llama.cpp (`llama-cli -m gemma-4-31B-it-eoc-min.gguf -ngl 99 -fa on`), Ollama (`ollama run hf.co/Eyesix/gemma-4-31B-it-eoc-min-GGUF`). No se documenta compatibilidad con vLLM ni TGI, que no consumen GGUF directamente.
- Latencia y throughput: no disponible. La calidad efectiva de la cuantizacion (~2,2 bits/peso) implanta una incognita razonable sobre la fidelidad frente al modelo base a plena precision.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano archivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Eyesix/gemma-4-31B-it-eoc-min-GGUF` | 30,7B | GGUF | 8,39 GB | Apache-2.0 / Gemma 4 License | Hub de Hugging Face |
| `Eyesix/gemma-4-31B-it-eoc-GGUF` (variante equilibrada de la misma serie) | 30,7B | GGUF | No disponible en la ficha sintetizada | Apache-2.0 / Gemma 4 License | Hub de Hugging Face |
| `unsloth/gemma-4-31B-it-GGUF` (referencia para calibracion) | 30,7B | GGUF | No disponible en la ficha sintetizada | Apache-2.0 | Hub de Hugging Face |
| `google/gemma-4-31B-it` (modelo base) | 30,7B | Safetensors BF16 (esperado) | No disponible en la ficha sintetizada | Gemma 4 License | Hub de Hugging Face |

Contexto: el resto de comparativas tecnicas (contexto, calidad, rendimiento en benchmarks) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a ~2,2 bits efectivos por peso implica una degradacion probable de calidad respecto al modelo base en BF16; no hay evaluacion publicada que cuantifique esta perdida.
- No hay datos publicados de sesgos del modelo base ni de esta build.
- Riesgo de alucinacion: inherente a cualquier LLM; agravado potencialmente por la compresion agresiva.
- Idiomas soportados desconocidos: el campo de idiomas aparece vacio en el Hub, por lo que no se garantiza un comportamiento multilingue correcto.
- Longitud de contexto no documentada: no se debe asumir una ventana concreta sin verificar el config de llama.cpp.
- Licencia: los metadatos del Hub declaran Apache-2.0, pero la propia model card afirma redistribucion bajo la Gemma 4 License original. Existe una ambiguedad que conviene aclarar con Google antes de uso comercial a gran escala.
- El repositorio pertenece a un usuario particular (`Eyesix`), no a Google ni a un laboratorio conocido; la trazabilidad de la cuantizacion y su reproducibilidad no estan auditadas.
- Un unico archivo GGUF, sin variantes Q4/Q5/Q8 oficiales, lo que limita el ajuste fino de precision frente a calidad.
- No hay garantias de actualizacion ni mantenimiento del repositorio.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Eyesix/gemma-4-31B-it-eoc-min-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante equilibrada de la serie: https://huggingface.co/Eyesix/gemma-4-31B-it-eoc-GGUF
- Repositorio de referencia para conversion y calibracion: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
