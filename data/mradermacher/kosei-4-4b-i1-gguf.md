# mradermacher/Kosei-4-4B-i1-GGUF

## Resumen

Kosei-4-4B-i1-GGUF es la colección de cuantizaciones GGUF con calibración imatrix del modelo Kosei-4-4B, publicada por el usuario mradermacher. El modelo base, desarrollado por K-Ai-Official, es un modelo de lenguaje multilingüe de aproximadamente 4.000 millones de parámetros orientado a tareas de razonamiento, generación de código, matemáticas y uso de herramientas (tool calling), con soporte declarado para indonesio, inglés y japonés.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas en un rango muy amplio de tamaños (desde 3,4 GB en IQ1_S hasta 6,3 GB en Q6_K), lo que permite desplegar el modelo en hardware de consumo con llama.cpp u Ollama. El modelo base se entrenó con QLoRA sobre un conjunto de datos que incluye aya_dataset, tydiqa, GSM8K, Hendrycks MATH, MBPP, OpenCodeInstruct y Kai-JP-V1, e incorpora etiquetas de razonamiento tipo "think" según los tags del repositorio.

La licencia es Apache 2.0, lo que facilita el uso comercial. El repositorio acumula 4.200 descargas y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia gemma4, segun tags del repositorio); detalles internos no disponibles |
| Parametros totales | Aproximadamente 4B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con calibracion imatrix i1) |
| Idiomas soportados | Indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base esta en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo base Kosei-4-4B pertenece, segun los tags del repositorio, a la familia gemma4, lo que sugiere una arquitectura transformer derivada de Gemma. El entrenamiento se realizo mediante QLoRA, una técnica de ajuste fino con cuantizacion de 4 bits que reduce los requisitos de memoria durante el entrenamiento. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset.

Los conjuntos de datos declarados cubren varias capacidades: aya_dataset y tydiqa para multilingüismo y comprension lectora, GSM8K y Hendrycks MATH para matematicas, MBPP para programacion, OpenCodeInstruct para generacion de codigo, y Kai-JP-V1 para japones. El repositorio de cuantizacion incluye un archivo imatrix (0,1 GB) generado para calibrar las cuantizaciones de baja precision, lo que mejora la calidad respecto a cuantizaciones estaticas equivalentes. El modelo se describe como un modelo de vision en la model card, con archivos mmproj disponibles en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo y resolucion de problemas de programacion (entrenado con MBPP y OpenCodeInstruct).
- Razonamiento matematico (entrenado con GSM8K y Hendrycks MATH).
- Uso de herramientas y function calling (tag "tool-use").
- Soporte multilingüe en indonesio, ingles y japones.
- Modo de razonamiento con etiquetas think (segun los tags del repositorio).
- Capacidades de vision (el modelo se describe como vision model; los archivos mmproj estan en el repositorio estatico).
- Compatible con endpoints de Hugging Face (tag "endpoints_compatible").

## Casos de uso

- Atencion al cliente multilingüe en Indonesia y Japon: el modelo puede gestionar conversaciones en indonesio, ingles y japones, lo que lo hace adecuado para mercados del sudeste asiatico y Japon con un unico modelo desplegado en local.
- Asistente de programacion en entornos con recursos limitados: las cuantizaciones Q4_K_M (5,4 GB) o Q5_K_M (5,9 GB) permiten ejecutar generacion de codigo en GPUs de consumo, integrándose en editores o pipelines de CI/CD mediante tool calling.
- Tutoria matematica automatizada: el entrenamiento con GSM8K y Hendrycks MATH lo hace apropiado para resolver problemas paso a paso y explicar el razonamiento en modo think.
- Agentes con uso de herramientas en produccion: el soporte de tool calling permite conectar el modelo a APIs externas para tareas de automatizacion, con la ventaja de que las cuantizaciones pequenas (IQ3_M, 4,8 GB) caben en GPUs de 8 GB.
- Procesamiento de documentos con vision: al ser un modelo de vision, puede usarse para extraccion de informacion de imagenes o documentos escaneados usando los archivos mmproj del repositorio estatico.
- Despliegue en edge o portatiles: las variantes IQ2_M (3,9 GB) e IQ3_S (4,8 GB) permiten inferencia en CPU o en GPUs integradas mediante llama.cpp, util para prototipos y demostraciones offline.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes con calibracion imatrix, lo que permite a investigadores medir el impacto de la precision en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,4 GB (IQ1_S) y 6,3 GB (Q6_K) solo para los pesos; anadir aproximadamente 1-2 GB para el contexto KV cache segun la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para las variantes de mayor precision; las variantes IQ2/IQ3 caben en GPUs de 6-8 GB.
- Cabe en GPU de consumo: si, practicamente todas las variantes Q4_K_M (5,4 GB) o inferiores caben en GPUs de 8 GB; Q5_K_M y Q6_K requieren 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kosei-4-4B-i1-GGUF | ~4B | No disponible | Apache 2.0 | GGUF (24 cuantizaciones) | Multilingüe id/en/ja, tool use, vision |
| Gemma 2 2B / 9B | 2B / 9B | 8K | Gemma Terms | GGUF, safetensors | Familia relacionada (gemma4 en tags), sin tool use nativo declarado |
| Qwen2.5 3B / 7B | 3B / 7B | 32K-128K | Apache 2.0 | GGUF, safetensors | Multilingüe amplio, tool calling, sin vision en variantes pequenas |
| Llama 3.2 3B | 3B | 128K | Llama Community License | GGUF, safetensors | Multilingüe, tool calling, vision en variante 11B |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados que permitan verificar el rendimiento real frente a modelos de tamano similar.
- El recuento de parametros (~4B) no esta verificado oficialmente; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality".
- El soporte de idiomas se limita a indonesio, ingles y japones; no se declara soporte de castellano.
- El riesgo de alucinacion es inherente a modelos de 4B y no se han publicado evaluaciones de fidelidad.
- Aunque la licencia es Apache 2.0, el modelo base puede heredar restricciones de la familia gemma4; conviene verificar los terminos del modelo base antes de uso comercial.
- El repositorio tiene 111,7 GB y contiene 24 variantes; es necesario descargar solo la variante deseada.
- La fecha de creacion (diciembre de 2026) y la ausencia de likes o benchmarks sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Kosei-4-4B-i1-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/Kosei-4-4B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Kosei-4-4B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Kosei-4-4B-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
