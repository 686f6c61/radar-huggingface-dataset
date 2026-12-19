# kabcnd/Kenzan-Matilda-Quokka-1-40B-GGUF

## Resumen

Kenzan-Matilda-Quokka-1-40B-GGUF es un conjunto de cuantizaciones GGUF de precisión extrema (IQ2_XS e IQ1_M) del modelo denso Maincode/Matilda-Quokka-1-40B, publicado por el usuario kabcnd. El modelo base tiene 39.098.816.256 parámetros (aproximadamente 39,1B) y emplea una arquitectura híbrida que combina 72 capas de atención lineal (estado recurrente) con 24 capas de atención completa, además de una capa intermedia denominada `relay` en la capa 43.

El objetivo de esta publicación es comprimir un modelo de 39B parámetros hasta 11,17–12,93 GiB para que quepa en máquinas con 16 GB de memoria unificada, como los Apple Silicon Mac mini M4/M5/M6 de 16 GB, manteniendo protegidos los cuellos de botella arquitectónicos mediante una matriz de importancia (imatrix) calculada con 64 fragmentos de 512 tokens sobre WikiText-2, código Python, matemáticas y texto multilingüe.

Es relevante porque demuestra que la cuantización selectiva por capas y sensibilidad (F32 para `relay`, IQ3_XXS para atención completa, Q3_K para embeddings, Q4_K para LM head, IQ2_XS/IQ1_M para FFN y proyecciones lineales) permite ejecutar modelos de 40B en hardware de consumo con pérdida de perplejidad medible y controlada (PPL 6,3066 en IQ2_XS frente a 8,2226 en IQ1_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 72 capas de atención lineal (estado recurrente) + 24 capas de atención completa + capa `relay` intermedia (capa 43) |
| Parametros totales | 39.098.816.256 (aproximadamente 39,1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de uso configura `-c 16384` (16K) |
| Tipos de cuantizacion | GGUF: IQ2_XS híbrido (12,93 GiB) e IQ1_M híbrido (11,17 GiB); capas internas en F32, IQ3_XXS, Q3_K, Q4_K, IQ2_XS e IQ1_M |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Maincode/Matilda-Quokka-1-40B es un transformer denso de 39,1B parámetros con una arquitectura híbrida poco convencional: 72 capas de atención lineal (con estado recurrente de aproximadamente 224 MiB) y 24 capas de atención completa, más una capa `relay` en la posición 43 que actúa como cuello de botella residual entre las dos mitades de la red. Esta combinación reduce drásticamente el coste de la caché KV: solo 96 KiB por token en FP16, lo que permite contextos largos con muy poca memoria adicional.

La cuantización Kenzan se calculó a partir de Maincode/Matilda-Quokka-1-40B-Q8_0.gguf usando una imatrix de 64 fragmentos de 512 tokens con datos mixtos (WikiText-2, código Python, matemáticas y texto multilingüe). La receta protege selectivamente las capas críticas: `relay.weight` y `relay.bias` en F32, las proyecciones Q/K/V/O de atención completa en IQ3_XXS, los embeddings en Q3_K, el LM head en Q4_K y las proyecciones FFN y de atención lineal/SSM en IQ2_XS o IQ1_M. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational` en el Hub).
- Razonamiento y matemáticas, dado que la imatrix de calibración incluyó datos matemáticos.
- Generación de código, al haberse calibrado con código Python.
- Soporte multilingüe limitado: el modelo declara únicamente inglés (`en`), aunque la calibración incluyó texto multilingüe.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Ejecución en llama.cpp con soporte de la arquitectura Quokka mediante un parche incluido.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon de 16 GB: el archivo IQ2_XS (12,93 GiB) cabe en un Mac mini M4/M5/M6 con 16 GB de memoria unificada, permitiendo ejecutar un modelo de 39B sin conexión a la nube.
- Servidor de chat conversacional en inglés: con `llama-server`, `-ngl 99`, `-fa on` y caché KV cuantizada a q8_0, se puede desplegar un endpoint HTTP local para conversaciones multi-turno con contexto de hasta 16K tokens.
- Asistente de programación en local: la calibración con código Python y la ventana de 16K permiten autocompletado y explicación de código en entornos sin GPU dedicada.
- Prototipado de investigación sobre cuantización extrema: el repositorio incluye `quokka_40b.imatrix` y el parche de arquitectura, lo que permite reproducir y experimentar con recetas de cuantización IQ1_M/IQ2_XS.
- Evaluación de compromisos calidad/memoria: la comparación de PPL entre IQ2_XS (6,3066) e IQ1_M (8,2226) sirve para decidir qué cuantización usar según el presupuesto de memoria disponible.
- Despliegue en GPU de 16 GB: el archivo IQ2_XS también está recomendado para GPU de 16 GB, permitiendo servir el modelo en tarjetas consumer con CUDA mediante `-DGGML_CUDA=ON`.
- Pruebas de arquitecturas híbridas atención lineal/atención completa: el estado recurrente de 224 MiB y la caché KV de 96 KiB/token hacen del modelo un caso de estudio para contextos largos en memoria limitada.

## Benchmarks y rendimiento

Los únicos datos de benchmarks publicados en la información disponible son de perplejidad en WikiText-2 con configuración `40 × 512`:

| Archivo | Tipo de cuantización | Tamano | Compresion vs BF16 (78,3 GB) | WikiText-2 PPL (40x512) | Hardware recomendado |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-Kenzan-IQ2_XS.gguf | IQ2_XS híbrido | 12,93 GiB | 6,05x | 6,3066 +/- 0,15176 | Mac de 16 GB / GPU de 16 GB (mejor calidad) |
| Matilda-Quokka-1-40B-Kenzan-IQ1_M.gguf | IQ1_M híbrido | 11,17 GiB | 7,01x | 8,2226 +/- 0,20470 | Mac de 16 GB con margen extra de RAM |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,93 GiB para IQ2_XS y 11,17 GiB para IQ1_M, más el estado recurrente (~224 MiB) y la caché KV (96 KiB/token en FP16; con `-ctk q8_0 -ctv q8_0` aún menor).
- GPU recomendadas: el autor indica Mac de 16 GB (Apple Silicon M4/M5/M6) y GPU de 16 GB; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer de 16 GB (por ejemplo, RTX 4080/4090 de 16 GB o superiores) según la recomendación del autor; no se detallan otras tarjetas.
- Opciones de despliegue: llama.cpp con el parche `0001-quokka-architecture.patch` aplicado sobre el tag `b13085`; compilación con `-DGGML_METAL=ON` (Apple Silicon) o `-DGGML_CUDA=ON` (NVIDIA); se usan los binarios `llama-server` y `llama-cli`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia interna es la comparación entre las dos cuantizaciones del propio modelo:

| Variante | Tamano | PPL WikiText-2 | Compresion vs BF16 |
|---|---|---|---|
| IQ2_XS híbrido | 12,93 GiB | 6,3066 +/- 0,15176 | 6,05x |
| IQ1_M híbrido | 11,17 GiB | 8,2226 +/- 0,20470 | 7,01x |

## Limitaciones y advertencias

- El modelo declara únicamente inglés como idioma soportado; el rendimiento en otros idiomas no está garantizado.
- Las cuantizaciones IQ1_M e IQ2_XS son de precisión muy baja; la PPL de IQ1_M (8,2226) es notablemente peor que la de IQ2_XS (6,3066), lo que sugiere degradación de calidad apreciable en la variante más comprimida.
- La arquitectura Quokka no está fusionada en llama.cpp upstream: es necesario aplicar el parche incluido sobre el tag `b13085`, lo que introduce riesgo de mantenimiento y de incompatibilidad con versiones posteriores.
- No hay datos publicados de benchmarks de tareas (razonamiento, código, matemáticas) más allá de la perplejidad, por lo que el rendimiento real en aplicaciones no está verificado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Maincode/Matilda-Quokka-1-40B, ya que la información proporcionada no detalla su licencia original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.
- El pipeline no está disponible en los metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Matilda-Quokka-1-40B-GGUF
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
