# mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF es una coleccion de cuantizaciones GGUF con método imatrix (i1) del modelo hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16, publicada por mradermacher el 24 de diciembre de 2026. Se trata de una variante "abliterated" y sin censura de un modelo MoE (Mixture of Experts) de la familia Qwen4, con capacidades multimodales (etiqueta "multimodal", vision) y orientada a usos conversacionales.

El modelo base declara tener 35B de parametros totales con aproximadamente 3B activos por token (denominacion "A3B"), aunque los metadatos del Hub para los pesos completos indican 56.376.690.560 parametros, una cifra que no coincide con la nomenclatura del identificador y que conviene verificar antes de dimensionar despliegues. La cuantizacion abliterated reduce la conducta de rechazo, de modo que el autor exige aceptacion de terminos y edad minima de 18 anos mediante un formulario de acceso restringido (gated).

Su relevancia practica radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo en rangos de cuantizacion de 20 a 32 GB, ademas de disponer de variantes mas grandes (hasta ~690 GB de repositorio). La licencia declarada es Apache 2.0. No se dispone de informacion sobre longitud de contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`), multimodal con soporte de vision; transformer MoE no confirmado explicitamente |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; el identificador indica "35B" (dato contradictorio) |
| Parametros activos | ~3B segun nomenclatura "A3B" (no confirmado en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S y otros del conjunto listado (Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL small, Q4_1, etc.) |
| Idiomas soportados | Ingles (etiqueta `en`); no se declaran otros idiomas |
| Licencia | Apache 2.0 (acceso restringido con aceptacion de terminos) |
| Formato de pesos | GGUF (con fichero imatrix y `mmproj` para vision en el repositorio estatico) |

## Arquitectura y entrenamiento

La model card identifica el modelo como `qwen4_moe`, lo que indica una arquitectura de mezcla de expertos de la familia Qwen4. La variante base es "abliterated", tecnica que proyecta fuera las direcciones de activacion asociadas a la conducta de rechazo, por lo que se reduce el comportamiento de negativa a generar contenido. El modelo es multimodal y el autor indica que los ficheros `mmproj` (proyector multimodal necesario para entradas de imagen) residen en el repositorio de cuantizaciones estaticas, no en el repositorio i1.

En cuanto al entrenamiento, no se dispone de datos sobre volumen de tokens, composicion del dataset ni uso de RLHF, DPO o tecnicas de alineamiento posteriores. Las cuantizaciones de este repositorio emplean el esquema imatrix (i1), es decir, matriz de importancia calculada sobre el modelo base de un billon de parametros metricos, con cuantizacion ponderada por tensor (`output_tensor_quantised: 1`, `quantize_version: 2`). El autor recomienda preferir variantes IQ sobre variantes no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional en turnos multiples.
- Capacidad multimodal con entrada de imagen via proyector `mmproj` (ficheros en el repositorio estatico).
- Razonamiento, codigo y matematicas: capacidades inferidas de la familia base; la model card no las documenta de forma explicita.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Funcionamiento sin filtro de seguridad y con conducta de rechazo reducida (abliterated).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con vLLM (etiqueta `vllm`), orientada a uso en servidores de inferencia.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve para estudiar como se comportan sistemas sin filtro de rechazo y evaluar los riesgos derivados de eliminar direcciones de conducta.
- Analisis de contenido sensible en entornos controlados: redaccion asistida de informes sobre temas que requieren explorar material que otros modelos rechazan, con revisión posterior humana.
- Red-teaming y evaluacion adversarial: generacion de prompts y respuestas limite para probar defensas de otros sistemas en laboratorios internos.
- Inferencia multimodal en local: uso de la variante IQ4_XS o Q4_K_S junto al fichero `mmproj` para guardar imagenes o describir contenido visual en estaciones de trabajo con GPU de consumo.
- Despliegue con vLLM en servidores: tolerablemente compatible con API estilo OpenAI para servicios conversacionales interns, gracias a la etiqueta `vllm` y a la arquitectura MoE con pocos parametros activos.
- Generacion de datos sinteticos sin censura: elaboracion de datasets sinteticos para entrenar o ajustar modelos en dominios donde los modelos estandar rechazan las peticiones; requiere gestionar su uso legal y seguro.
- Prototipos con llama.cpp/Ollama: ejecucion en CPU o GPU mediante las cuantizaciones de 20-32 GB para pruebas de flujo con ventanas de contexto cortas mientras se valida el caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: segun el tamano de los ficheros, desde 20,1 GB (i1-IQ1_S) y 24,4 GB (i1-IQ2_M) hasta ~32 GB (i1-Q4_K_S, sin dato de tamano exacto en la informacion disponible). El tipo de cuantizacion requiere sobrecarga adicional para la cache KV y el `mmproj`.
- GPU recomendadas: los cuantizados de 20-32 GB encajan en GPUs de 24 GB (RTX 3090/4090) solo con overcommit o cuantizaciones menores; para i1-Q4_K_S y superiores se recomienda GPU de 40-80 GB (A100 40/80, H100).
- Cabe en GPU de consumo: si, en RX 7900 XTX (24 GB) o RTX 4090 (24 GB) para cuantizaciones IQ1/IQ2/Q3; las variantes de 32 GB requieren GPU de 48 GB o mas o dividirse en varias GPU.
- Opciones de despliegue: llama.cpp, Ollama y derivados por el formato GGUF; vLLM para el modelo base en BF16 (no para GGUF); el repositorio estatico aporta `mmproj` para vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados en la informacion proporcionada que permitan una comparativa cuantitativa con modelos de la misma categoria. La tabla recoge solo atributos objetivo disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF (este) | 56.376.690.560 totales; ~3B activos (nomenclatura) | no disponible | Apache 2.0, acceso restringido | GGUF (i1) | Abliterated, multimodal, solo ingles; sin benchmarks |
| Qwen4-35B-A3B-Uncensored-v3-BF16 (base de hletrd) | sin dato | no disponible | Apache 2.0 | Safetensors (presumible) | Modelo base del que derivan las cuantizaciones |
| Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF (estatico) | mismo base | no disponible | Apache 2.0 | GGUF estatico | Incluye ficheros `mmproj` para vision |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion comparativa |

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: puede producir contenido ofensivo, incorrecto o inseguro y carece de filtro de seguridad interno; el usuario debe añadir sus propias salvaguardas.
- Acceso restringido: el autor exige aceptacion de terminos, declaracion de edad minima de 18 anos y uso licito; se registra nombre de usuario y email de Hugging Face.
- Licencia Apache 2.0 declarada, pero el formulario añade condiciones de uso adicionales que conviene revisar antes de un despliegue comercial.
- Solo se declara ingles como idioma; no hay evidencia de calidad en castellano.
- Inconsistencia entre el nombre (35B/A3B) y los metadatos del Hub (56,3B parametros): verificar tamano real y numero de parametros activos antes de dimensionar hardware.
- No hay datos de contexto maximo, benchmarks, dataset de entrenamiento ni evaluaciones de seguridad; cualquier afirmacion de calidad es no verificable con la informacion disponible.
- El repositorio tiene un tamano de 687,6 GB; descargar cuantizaciones individuales, no el repositorio completo.
- Las cuantizaciones de 1-2 bits (IQ1_S, IQ2_XXS) degradan la calidad de forma notable segun el propio autor.
- El proyector multimodal `mmproj` no esta en este repositorio i1, sino en el estatico; sin el no funciona la entrada de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Repositorio de cuantizaciones estaticas (incluye `mmproj`): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF/resolve/main/Qwen4-35B-A3B-Uncensored-v3-BF16.imatrix.gguf
