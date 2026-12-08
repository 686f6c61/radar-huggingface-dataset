# mlx-community/Qwen4-35B-A3B-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-mtp es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba) y adaptado por la comunidad mlx-community para su ejecucion eficiente en hardware Apple Silicon. Se trata de un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones en el backbone linguistico, lo que permite un equilibrio entre capacidad y coste computacional.

El checkpoint incorpora componentes adicionales que elevan el total almacenado a 56.823 millones de parametros: un embedding n-gram de 20.480 millones, un cabezal de prediccion multi-token (MTP) de 859 millones y un codificador visual de 447 millones. La arquitectura combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams), una configuracion hibrida orientada a contextos largos y decodificacion eficiente.

La relevancia de esta ficha radica en que ofrece un checkpoint listo para produccion en el ecosistema MLX con cuantizacion de precision mixta de 6,665 bits por peso en el backbone y 6,859 bits por peso en el conjunto completo, manteniendo escalas y sesgos en BF16. El modelo esta publicado bajo licencia Apache 2.0 y requiere Trust Remote Code para cargar el tokenizador y el renderizado de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams |
| Parametros totales | 56.823.261.843 (checkpoint completo); 35.038B en el backbone linguistico |
| Parametros activos | 3B (backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e mixta (afin 6 bits grupo 64, afin 8 bits grupo 128, afin 8 bits grupo 64, BF16); tabla n-gram en afin 6 bits grupo 32; minimo 4 bits en la tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizacion mixta oQ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion hibrida: combina Gated DeltaNet (una variante de atencion lineal con estado recurrente) con Qwen Sparse Attention (QSA), lo que reduce el coste cuadratico en contextos largos. Los flujos residuales estan dotados de compuertas (Gated Residual streams), un mecanismo que modula la contribucion de cada bloque a la representacion final. El checkpoint incluye cuatro componentes diferenciados: el backbone linguistico (35.038B), un embedding n-gram de 20.480B, un codificador visual de 0.447B y un cabezal MTP de 0.859B.

La cuantizacion oQ6e, realizada con oMLX v0.8.5, asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y un reajuste ponderado por minimos cuadrados de escala y sesgo. La tabla n-gram se cuantiza con su propia politica, con un minimo de 4 bits, fuera del presupuesto de bits de los pesos residentes. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La actualizacion del 7 de diciembre de 2026 sustituyo unicamente el cabezal MTP por los pesos nuevos del modelo base, manteniendo las salidas y acelerando la decodificacion MTP.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Procesamiento de vision: incluye un codificador visual de 447 millones de parametros en BF16.
- Decodificacion multi-token (MTP): el cabezal MTP de 859 millones permite predecir varios tokens por paso, acelerando la inferencia.
- Embedding n-gram de gran escala: 20.480 millones de parametros dedicados a representaciones n-gram, lo que sugiere un mecanismo de recuperacion o memoria asociativa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint MLX esta disenado para ejecutarse en equipos Mac con memoria unificada, permitiendo desplegar un modelo de 35B activando solo 3B por token en estaciones de trabajo personales.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios combinando el codificador visual con el backbone linguistico.
- Generacion asistida con decodificacion especulativa: el cabezal MTP permite acelerar la generacion en produccion cuando la latencia por token es critica, manteniendo la misma distribucion de salida.
- Recuperacion aumentada con memoria n-gram: el embedding n-gram de 20.480 millones puede emplearse para tareas de recuperacion o memorizacion asociativa dentro del propio modelo, reduciendo la dependencia de bases vectoriales externas.
- Despliegue con offload a SSD: la opcion SSD N-gram Offload de oMLX permite mantener la tabla n-gram en disco (17,9 GB) y leer solo las filas necesarias por token, habilitando ejecucion en equipos con menos memoria unificada.
- Experimentacion academica con arquitecturas hibridas: la combinacion de Gated DeltaNet, QSA y Gated Residual streams lo convierte en una plataforma para estudiar attention lineal y sparse attention en tareas multimodales.
- Prototipado de asistentes multimodales en local: al no requerir GPU dedicada, permite iterar sobre prompts y flujos de agente sin coste de API en entornos de desarrollo con macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 48,7 GB (45,4 GiB) con la tabla n-gram en memoria por defecto; 30,8 GB (28,7 GiB) con SSD N-gram Offload activado. El cache KV y los buffers de ejecucion se suman a estas cifras.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (Mac Studio con M2 Ultra o M3 Ultra de 64 GB o mas, o MacBook Pro con M4 Max de 64 GB o superior). No es un checkpoint para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada de 64 GB o mas; con offload a SSD puede reducirse el requisito a aproximadamente 32 GB de memoria residente.
- Opciones de despliegue: oMLX (v0.8.5 o superior), libreria MLX de Apple. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa de formato.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. La actualizacion del cabezal MTP mejora la velocidad de decodificacion MTP, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-mtp (este) | 56,8B (checkpoint) / 35B backbone | 3B | no disponible | Apache 2.0 | MLX safetensors | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B backbone | 3B | no disponible | Apache 2.0 | safetensors originales | Hugging Face |
| Otros checkpoints MLX de la comunidad | no disponible | no disponible | no disponible | no disponible | MLX | Hugging Face |

La comparativa con alternativas de la misma categoria (modelos MoE multimodales de aproximadamente 35B con 3B activos en formato MLX) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita la fuente.
- Exclusivo de Apple Silicon: el formato MLX no es portable a GPU NVIDIA o AMD sin conversion, lo que limita su uso en infraestructura de servidores convencional.
- Requisito de memoria elevado: 48,7 GB en el modo por defecto, lo que excluye la mayoria de portatiles consumer con menos de 64 GB de memoria unificada salvo que se active el offload a SSD.
- Cuantizacion de 6 bits: aunque la precision mixta preserva calidad, existe una degradacion potencial frente al modelo base en BF16, especialmente en tareas de razonamiento numerico o generacion de codigo.
- Idiomas soportados no documentados: la model card no especifica la cobertura linguistica, por lo que no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos ni procesos de mitigacion en la model card.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el codigo de tokenizacion deben cumplir tambien sus propias condiciones; conviene revisar el repositorio original de Qwen.
- Tabla n-gram cuantizada a 6 bits: aunque se aplica una politica independiente con minimo de 4 bits, la compresion de un componente de 20.480 millones de parametros puede afectar a tareas de recuperacion de alta precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request de mejora oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
