# mradermacher/luma-1.5b-i1-GGUF

## Resumen

`mradermacher/luma-1.5b-i1-GGUF` es una colección de cuantizaciones GGUF con calibración imatrix del modelo `EzebenchModels/luma-1.5b`, un asistente conversacional de unos 1.500 millones de parámetros (según el nombre del modelo base; el tamaño real no está verificado en la información disponible) especializado en ruso e inglés, con foco en tareas de desarrollo web (HTML, CSS y JavaScript). Lo publica mradermacher, un cuantizador conocido en la comunidad de llama.cpp por generar versiones GGUF ligeras y compatibles con hardware modesto.

El modelo base deriva de la familia Qwen y se ha ajustado mediante LoRA sobre el dataset `LUMAMODEL/luma-dataset`. Su relevancia práctica radica en que ofrece un asistente bilingüe ru/en en un tamaño muy reducido, ejecutable en CPU o en GPU de consumo, y en que esta versión GGUF incluye cuantizaciones desde 0,5 GB hasta 1,4 GB, lo que facilita el despliegue local.

Este repositorio es únicamente la variante cuantizada GGUF; no contiene los pesos originales en safetensors ni información sobre arquitectura, contexto o datos de entrenamiento del modelo base más allá de lo indicado en el README.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, según las etiquetas de la model card; detalles concretos no disponibles) |
| Parámetros totales | ~1,5 B (según el nombre del modelo; no verificado en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) y archivo imatrix para generar cuantizaciones propias; el modelo base está en formato transformers/Hugging Face |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de las etiquetas de la model card, que apuntan a Qwen, LoRA y un dataset propio (`LUMAMODEL/luma-dataset`). No se indica el número de capas, dimensiones, mecanismo de atención, ventana de contexto ni el número de tokens de entrenamiento. Tampoco se documenta el uso de RLHF o DPO.

En cuanto a la variante cuantizada, mradermacher aplica cuantización estática con ficheros de importancia (imatrix) generados a partir del modelo base, lo que mejora la calidad de las cuantizaciones de baja precisión (IQ1 e IQ2) frente a los métodos estándar. Las cuantizaciones i1 cubren desde IQ1_S (0,5 GB) hasta Q6_K (1,4 GB), pasando por opciones equilibradas como Q4_K_M (1,1 GB), etiquetada como recomendada por el autor.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Asistente orientado a programación web: las etiquetas incluyen HTML, CSS y JavaScript, lo que indica capacidad para generar código front-end.
- Capacidad de instrucciones conversacionales (etiquetas `conversational` y `assistant`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), pensada para servidores de inferencia GGUF.
- No se documenta tool calling, función calling, modo de razonamiento, visión, audio ni soporte multilingüe más allá de ru/en.

## Casos de uso

- Asistente de programación web local: el modelo puede generar fragmentos de HTML, CSS y JavaScript en un entorno sin conexión usando llama.cpp, aprovechando las cuantizaciones Q4_K_M o Q5_K_M (1,1–1,2 GB).
- Corrector de consultas en ruso para desarrolladores: con soporte nativo de ru y en, puede responder preguntas técnicas en ruso y producir respuestas bilingües en documentación o foros.
- Chatbot de soporte en ruso en entornos con recursos limitados: una cuantización Q4_K_M de 1,1 GB puede desplegarse en un portátil con 4–8 GB de RAM usando llama.cpp u Ollama.
- Prototipado rápido de snippets front-end: integrado en un script de línea de comandos que toma una descripción y genera un fragmento HTML+CSS+JavaScript, usando GGUF con backend CUDA o CPU.
- Filtrado y generación de plantillas en pipelines de bajo consumo: el tamaño reducido permite ejecutar en paralelo varias instancias en una sola GPU de consumo o en contenedores pequeños.
- Pruebas de evaluación de calidad de cuantizaciones: investigadores pueden comparar cuantizaciones IQ1 a Q6_K del mismo modelo para medir la degradación en tareas bilingües y de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,5 GB (IQ1_S) y 1,4 GB (Q6_K) para los pesos, más memoria para la ventana de contexto (no disponible). En Q4_K_M (1,1 GB) se puede ejecutar con 2–4 GB de RAM/VRAM totales.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones con amplio margen; también funciona en CPU.
- Cabe en GPU de consumo: sí, en toda la gama, incluso en iGPU de portátiles con al menos 2 GB de memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles. En un equipo de consumo con GPU, cuantizaciones de ~1 GB suelen producir decenas de tokens por segundo, pero no hay datos publicados para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/luma-1.5b-i1-GGUF | ~1,5 B (no verificado) | No disponible | Apache 2.0 | GGUF (este repo) |
| EzebenchModels/luma-1.5b | ~1,5 B (no verificado) | No disponible | Apache 2.0 | Pesos originales HF |
| mradermacher/luma-1.5b-GGUF (cuantizaciones estáticas) | ~1,5 B | No disponible | Apache 2.0 | GGUF sin imatrix |
| Qwen1.5-1.8B (referencia de familia Qwen) | ~1,8 B | No disponible | No verificada | Safetensors y GGUF |

No hay datos de benchmark que permitan comparar el rendimiento con alternativas similares; la comparativa se limita a parámetros, licencia y formatos disponibles.

## Limitaciones y advertencias

- El tamaño real del modelo no está verificado en la información disponible.
- No se documenta la longitud de contexto; no se debe asumir una ventana larga.
- Solo se declaran ruso e inglés; el rendimiento en otros idiomas, incluido el español, es desconocido.
- Riesgo de alucinación: no hay evaluación pública del modelo, por lo que cualquier uso en producción debe validarse con pruebas propias.
- Las cuantizaciones IQ1 e IQ2 (por debajo de 0,8 GB) están marcadas por el autor como de baja calidad; se recomienda Q4_K_M o superior.
- Licencia Apache 2.0 declarada, pero el modelo base y el dataset pueden tener obligaciones adicionales no detalladas; conviene revisar la model card del modelo base antes de uso comercial.
- El modelo depende de LoRA y de un dataset propio; no se documenta la calidad ni diversidad de los datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/luma-1.5b-i1-GGUF
- Modelo base: https://huggingface.co/EzebenchModels/luma-1.5b
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/luma-1.5b-GGUF
- Página de descarga: https://hf.tst.eu/model#luma-1.5b-i1-GGUF
- Repositorio de dudas y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Sitio de nethype GmbH: https://www.nethype.de/
