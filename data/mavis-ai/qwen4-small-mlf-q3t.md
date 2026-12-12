# mavis-ai/Qwen4-Small-MLF-Q3T

## Resumen

mavis-ai/Qwen4-Small-MLF-Q3T es una derivacion cuantizada del modelo multimodal de mezcla de expertos Qwen4-35B-A3B del equipo Qwen (Alibaba), a la que se ha fusionado la LoRA "Multilingual Fix" de LPFchan en la cabeza de salida con una intensidad de 0,6. El autor, mavis-ai, no ha realizado ningun entrenamiento: se trata de una conversion sin datos (data-free) de los pesos BF16 oficiales a un formato propietario de cuantizacion denominado Q3T, basado en tensores con codificacion trellis, empaquetado junto con el drafter MTP del modelo original.

El modelo esta disenado exclusivamente para R.E.V.I.S., un "sistema operativo cognitivo" local para IA multiagente en Mac desarrollado por el propio mavis-ai, que incorpora los kernels necesarios para decodificar los tensores trellis. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM. Requiere macOS 27 o superior y necesita, ademas, un repositorio externo con la tabla de embeddings de n-gramas del modelo base (de 20.000 millones de parametros), que no se incluye en este repositorio.

El interes de esta ficha es acotado: documenta una pieza de un ecosistema cerrado y propietario, con un formato de pesos no estandar y dependencias externas obligatorias. El recuento real de parametros en safetensors es de 12.173.285.267 (unos 12,2 mil millones), coherente con una cuantizacion agresiva de los 35B del modelo base mas el modulo MTP, pero muy alejado de los 35B nominales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mezcla de expertos; hidden size 2048; 256 expertos enrutados con 8 activos por token mas 1 experto compartido; tamano intermedio de experto 512; vocabulario 248320; incluye modulo MTP y tabla de embeddings de n-gramas |
| Parametros totales | 12.173.285.267 en safetensors (modelo base nominal: 35B, mas 20B de embeddings n-grama y 2B de MTP) |
| Parametros activos | 3B (modelo base, segun denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens de forma nativa en el modelo base |
| Tipos de cuantizacion | Q3T propietario (tensores con codificacion trellis para los expertos enrutados); tabla n-grama aparte en 8 bits afines (grupo 32) o BF16 |
| Idiomas soportados | No disponible (la LoRA fusionada declara mejoras en mas de 60 idiomas, segun su autora) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con decodificacion trellis propietaria; libreria `trellis`; no compatible con GGUF ni con formatos estandar |
| Tamano del repositorio | 17,3 GB |
| Repositorio n-grama requerido | mavis-ai/Qwen4-Small-NGram-Q8 (23,04 GB) o mavis-ai/Qwen4-Small-NGram (40,96 GB) |
| Plataforma | macOS 27 o superior, motor de inferencia integrado en R.E.V.I.S. |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos hibrido con 40 capas: 30 capas Gated DeltaNet (atencion lineal recurrente) y 10 capas Qwen Sparse Attention, cada una seguida de una capa MoE con 256 expertos enrutados, 8 activos por token y un experto compartido, con tamano intermedio de 512 y hidden size de 2048. El modelo base incorpora ademas un modulo MTP (multi-token prediction) de 2B de parametros, que actua como drafter para decodificacion especulativa, y una tabla de embeddings de n-gramas de 20B de parametros (bigramas y trigramas) leida en la capa 2, con 160.003.584 filas de 128 valores.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible: no se detallan volumen de tokens, composicion del dataset ni si hubo RLHF o DPO. La unica intervencion posterior es la LoRA de LPFchan, descrita como un adaptador de rango 37 aplicado solo a la capa de salida, resuelto en un unico paso mediante regresion ridge sobre las activaciones del propio modelo (sin entrenamiento por gradiente), orientado a reducir caracteres chinos simplificados espurios, mezclas entre sistemas de escritura y palabras en ingles intrusas en mas de 60 idiomas. mavis-ai fusiona ese adaptador a intensidad 0,6 (la autora lo describe a escala 1,0) y no ha reproducido sus cifras.

La innovacion tecnica diferencial de este paquete es la cuantizacion Q3T: los expertos enrutados se almacenan como tensores con codificacion trellis que exigen un calculo de decodificacion especifico implementado en los kernels de R.E.V.I.S. Se combina con decodificacion especulativa mediante el drafter MTP y con la lectura de la tabla n-grama externa.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto.
- Razonamiento multi-paso y soporte de agentes: el modelo esta empaquetado para R.E.V.I.S., descrito como sistema multiagente.
- Decodificacion especulativa nativa mediante el modulo MTP incluido en el paquete.
- Prediccion asistida por n-gramas: lectura de una tabla de bigramas y trigramas de 20B parametros en la capa 2.
- Capacidades multilingues mejoradas por la LoRA fusionada (reduccion de caracteres chinos simplificados espurios y mezclas de escritura en mas de 60 idiomas, segun la autora del adaptador).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue de agentes locales en Mac: el paquete esta pensado para ejecutarse integramente en local dentro de R.E.V.I.S. en macOS 27 o superior, sin llamadas a la nube, lo que encaja en escenarios con requisitos de privacidad estrictos.
- Procesamiento de documentos con imagenes: al declarar pipeline image-text-to-text, puede emplearse para extraer y razonar sobre contenido de capturas, escaneos o diagramas dentro de un flujo multimodal.
- Generacion multilingue controlada: la fusion de la LoRA Multilingual Fix a intensidad 0,6 busca reducir fugas de chino simplificado y mezclas de escritura, util en pipelines de traduccion o atencion al cliente en mas de 60 idiomas.
- Contextos de documento largo: el modelo base soporta 1.048.576 tokens de contexto nativo, adecuado para analisis de expedientes, contratos o bases de codigo extensas, siempre que el motor R.E.V.I.S. exponga esa ventana.
- Decodificacion de alta velocidad en hardware Apple: la combinacion de cuantizacion Q3T, drafter MTP y tabla n-grama esta orientada a reducir latencia en silicio de Apple frente al modelo BF16.
- Experimentacion e investigacion sobre cuantizacion trellis: util para estudiar el impacto de Q3T y de la lectura de n-gramas en la calidad frente al modelo base, aunque limitado al motor propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras de KLD y velocidad medidas con la tabla n-grama de 8 bits, pero no las incluye en el contenido proporcionado.

## Requisitos de hardware

- VRAM/espacio unificado estimado: 17,3 GB para el paquete Q3T, mas 23,04 GB de la tabla n-grama de 8 bits (total aproximado de 40 GB) o 40,96 GB con la tabla BF16 (total aproximado de 58 GB).
- Plataforma obligatoria: macOS 27 o superior en Apple silicon; no hay soporte para CUDA ni para GPUs NVIDIA.
- GPU recomendadas: no disponible; el motor solo funciona en hardware Apple.
- Cabe en GPU de consumo: si, en equipos Apple silicon con memoria unificada suficiente (orientativamente 48 GB o mas para la tabla de 8 bits; 64 GB o mas para la tabla BF16), aunque la cifra exacta no la especifica el autor.
- Opciones de despliegue: exclusivamente el motor de inferencia integrado en R.E.V.I.S.; no es compatible con vLLM, llama.cpp, Ollama, TGI, mlx-lm, mlx-vlm ni transformers.
- Latencia y throughput: no disponible; la model card remite a cifras de velocidad del paquete del modelo original sin reproducirlas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Qwen4-Small-MLF-Q3T | 12,2B en safetensors (base 35B-A3B) | 1.048.576 (base) | Q3T trellis, motor R.E.V.I.S. | Apache 2.0 | Solo R.E.V.I.S. en macOS 27+ |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.048.576 | BF16 estandar | Apache 2.0 | Estandar (transformers, vLLM, etc., segun el modelo base) |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador rango 37 sobre capa de salida | No aplica | LoRA | Apache 2.0 | Estandar |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este paquete con el modelo base ni con otras alternativas.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; requiere el motor propietario de R.E.V.I.S. y macOS 27 o superior.
- Dependencia externa obligatoria: sin la tabla n-grama (Qwen4-Small-NGram-Q8 o Qwen4-Small-NGram) colocada junto al paquete, la carga se rechaza con el codigo `unsupportedProfile`; una carpeta de tabla situada dentro del directorio del paquete tampoco se lee.
- Version de R.E.V.I.S. no especificada: la model card no indica que version del motor soporta este paquete.
- La LoRA se aplica a intensidad 0,6, no a 1,0 como en la descripcion de su autora; mavis-ai no ha reproducido las cifras de mejora multilingue.
- Sin datos de benchmarks ni de evaluacion de calidad publicados para esta cuantizacion; el impacto de Q3T sobre la precision frente al BF16 es desconocido.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base y el adaptador, no evaluados aqui.
- Idiomas soportados: no declarados formalmente en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el ejercicio practico queda limitado por la dependencia del motor propietario R.E.V.I.S. y del hardware Apple.
- El autor declara no tener derechos sobre el modelo subyacente; los derechos permanecen en el equipo Qwen y en LPFchan.
- Modelo con solo 61 descargas y 0 likes en el momento de la consulta: ecosistema muy poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Tabla n-grama 8 bits: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla n-grama BF16: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter) de mavis-ai: https://x.com/mavis_ai_jp
