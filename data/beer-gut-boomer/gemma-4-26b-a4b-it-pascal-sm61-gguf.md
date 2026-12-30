# Beer-Gut-Boomer/Gemma-4-26B-A4B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-26B-A4B-it-Pascal-sm61-GGUF es una coleccion de cuantizaciones GGUF del modelo google/gemma-4-26B-A4B-it, un modelo de lenguaje de arquitectura MoE (mixture of experts) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos, disenado para generacion de texto conversacional y razonamiento. El paquete lo publica el usuario Beer-Gut-Boomer, no Google, y su proposito no es otro que reempaquetar el modelo base en formatos optimizados especificamente para GPUs NVIDIA de arquitectura Pascal (compute capability sm_61), como la GTX 1080 Ti, la Tesla P40 y la Quadro P6000.

El valor diferencial de este repositorio esta en la pipeline de cuantizacion: requantizacion nativa Pascal (Q4_K, Q4_1, Q6_K, Q8_0 y F32 para normas y routers, sin BF16, F16, IQ ni Q5_K), calibracion imatrix en FP64, y ajuste de adaptadores con QDoRA/QLoRA fusionados en FP64 antes de la requantizacion. El resultado es un MoE que corre en GPUs de hace casi una decada, un nicho habitualmente excluido del ecosistema de inferencia moderno.

El repositorio ocupa 98,5 GB porque incluye varias variantes (Q4_1 de 17,51 GiB, Q4_K_M de 24,33 GiB, Q6_K de 24,76 GiB y Q8_0 de 25,02 GiB). La licencia declarada es Apache 2.0, heredada del modelo base. El autor publica evaluaciones propias (GSM8K, ARC-Challenge, MMLU-Pro, HumanEval) marcadas como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer del modelo base google/gemma-4-26B-A4B-it; cuantizada en GGUF para sm_61 |
| Parametros totales | 26B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | aprox. 4B (segun el sufijo A4B del nombre; no verificado) |
| Longitud de contexto | 12.288 tokens de presupuesto de razonamiento (thinking); el autor recomienda --ctx 16384 |
| Tipos de cuantizacion | Q4_1 (17,51 GiB), Q4_K_M (24,33 GiB), Q6_K (24,76 GiB), Q8_0 (25,02 GiB); normas y routers en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (compatible con llama.cpp, Ollama y derivados) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Requisitos de entorno | Driver NVIDIA 580 LTS o nvdriver P2P; CUDA 12.6-12.9 (inferior a 13.0) |
| Tamano del repositorio | 98,5 GB (todas las variantes) |
| Descargas / likes | 2.030 descargas, 0 likes (a fecha de actualizacion) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Gemma 4 con 26.000 millones de parametros totales y unos 4.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La cuantizacion de este repositorio no modifica la arquitectura: es una requantizacion del checkpoint oficial orientada a la microarquitectura GP102, que carece de soporte nativo para BF16 y F16 en compute capability sm_61, de ahi que el autor imponga formatos lineales Q4_K/Q4_1/Q6_K/Q8_0 y mantenga en F32 las capas sensibles (normas y routers MoE).

La pipeline se organiza en cuatro niveles de optimizacion. El nivel aplicado a todos los ficheros de este repositorio es el Tier-3: calibracion imatrix acumulada en FP64 sobre los pesos de alta precision, ajuste de adaptadores mediante QDoRA o QLoRA (250 pasos en el caso de los ficheros Q4_1 y Q8_0), fusion exacta del adaptador en FP64 y requantizacion en una sola pasada a formato Pascal sm_61. El autor menciona tambien un Tier-4 (poda de expertos REAP seguida de recuperacion KL-DoRA), aunque no lo aplica a los ficheros publicados. Para la evaluacion uso Strata (strata-poly, CUDA 12.9.86 sm_61) tras corregir el flag Gemma4::simple_moe_tail() = false, el aplanado de native_quantize_q8_1 en gelu_ con mc>8 y la carga de tensores 4D con apostrofe final. No se documentan en la informacion disponible numeros de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional de estilo instruct (sufijo -it del modelo base).
- Razonamiento matematico: 96,5% en GSM8K (0-shot, T=0.0, sin modo thinking) segun la evaluacion del autor.
- Razonamiento de sentido comun y cientifico: 95% en ARC-Challenge, 70% en MMLU-Pro (N=100).
- Generacion de codigo: 86% pass@1 en HumanEval (0-shot, sin thinking).
- Modo thinking o de razonamiento extendido, con un presupuesto documentado de 12.288 tokens y recomendacion de --ctx 16384.
- Arquitectura MoE: solo activa una fraccion de expertos por token, lo que permite ejecutar 26B totales en GPUs de 11-48 GB.
- Ajuste ligero sobre el modelo base mediante adaptadores QDoRA/QLoRA, documentado en la proveniencia del autor.
- Compatible con endpoints (tag endpoints_compatible) y con pipeline text-generation.
- Capacidades multilingues, tool calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en GPUs Pascal heredadas: el principal caso de uso de este repositorio. Una Tesla P40 (24 GB), una GTX 1080 Ti (11 GB) o una Quadro P6000 permiten ejecutar un MoE de 26B totales con cuantizaciones Q4_1 a partir de 17,5 GiB, algo imposible con checkpoints BF16 o F16 en sm_61.
- Despliegue local con llama.cpp u Ollama en estaciones de trabajo antiguas: los nombres de fichero siguen la convencion estandar (Q4_K_M, Q6_K, Q8_0), de modo que estas herramientas autodetectan la variante sin configuracion adicional.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta cuatro niveles de optimizacion (requantizacion pura, imatrix FP64, imatrix mas adaptadores, y REAP mas KL-DoRA) y permite comparar el impacto de cada uno sobre los mismos benchmarks.
- Razonicio matematico offline con presupuesto de thinking acotado: con 12.288 tokens de reasoning y 16.384 de ventana, admite problemas de varios pasos (GSM8K) sin depender de API externa.
- Laboratorios de investigación sin presupuesto de GPU moderna: sirve como banco de pruebas para estudiar el efecto de imatrix en FP64 y de la fusion de adaptadores en FP64 frente a la requantizacion directa.
- Reproduccion de evaluaciones comunitarias: el autor invita expresamente a la comunidad a ejecutar evaluaciones N=200 en sm_61 sobre las variantes Q4_1 y Q8_0, lo que convierte el repositorio en un artefacto de validacion reproducible.
- Generacion de codigo asistida en entornos aislados: con 86% pass@1 en HumanEval permite prototipado y tareas de autocompletado en maquinas sin GPU Ampere o superiores.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (marcados como no verificados), todos en 0-shot, temperatura 0.0 y modo thinking desactivado, sobre Strata (strata-poly, CUDA 12.9.86 sm_61):

| Suite | Variante P6000-Optimum (19 GiB) | UD-Q6_K_XL en RAM del sistema (22 GiB) | Referencia oficial publicada |
|---|---|---|---|
| GSM8K (N=200) | 193/200, 96,5% (IC 95% Wilson: 93,0-98,3) | 193/200, 96,5% (IC 93,0-98,3) | techo approx. 96-97% |
| ARC-Challenge (N=200) | 190/200, 95,0% (IC 91,0-97,3) | 189/200, 94,5% (IC 90,4-96,9) | approx. 95% |
| MMLU-Pro (N=100) | 70/100, 70,0% (IC 60,4-78,1) | no disponible | no disponible |
| HumanEval (N=50) | 43/50, 86,0% pass@1 (IC 73,8-93,0) | no disponible | no disponible |

Ninguno de estos resultados figura como verificado en la model index del repositorio. Las muestras son pequenas (N=50 a N=200), por lo que los intervalos de confianza son amplios, especialmente en MMLU-Pro y HumanEval.

## Requisitos de hardware

- VRAM segun variante: Q4_1 ocupa 17,51 GiB, por lo que entra en una Tesla P40 o una Quadro P6000 de 24 GB; las variantes Q4_K_M (24,33 GiB), Q6_K (24,76 GiB) y Q8_0 (25,02 GiB) superan los 24 GB y requieren repartir capas en RAM del sistema o GPU con mas memoria.
- GPUs objetivo declaradas: tier GP102 Flagship (11-48 GB), que incluye GTX 1080 Ti (11 GB), Tesla P40 (24 GB) y Quadro P6000 (24 GB). La ejecucion con 19 GiB en P6000-Optimum y 22 GiB en UD-Q6_K_XL corresponde a configuraciones de 24 GB.
- Compatibilidad con GPU consumer: si, pero solo dentro de la generacion Pascal (sm_61). En tarjetas modernas (Ampere, Ada, Hopper) el modelo funciona como GGUF generico, aunque el beneficio de la optimizacion especifica se pierde.
- Entorno obligatorio: driver NVIDIA 580 LTS o nvdriver P2P y CUDA 12.6-12.9 (no compatible con CUDA 13.0 o superior).
- Opciones de despliegue: llama.cpp, Ollama (el autor senala que ambos autodetectan la variante Q4_K_M), Strata (strata-poly) y cualquier runtime compatible con GGUF v3.
- Latencia y throughput: no disponible; la informacion proporcionada no incluye mediciones de tokens/s.
- Nota: el repositorio ocupa 98,5 GB en total, por lo que conviene descargar solo el fichero de la variante elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-Pascal-sm61-GGUF (este) | 26B totales / aprox. 4B activos | 16.384 (12.288 thinking) | GSM8K 96,5%, ARC-C 95%, MMLU-Pro 70%, HumanEval 86% (no verificados) | Apache 2.0 | Hugging Face, GGUF |
| google/gemma-4-26B-A4B-it (base oficial) | 26B totales / aprox. 4B activos | no disponible | techo aprox. 96-97% en GSM8K y aprox. 95% en ARC-C segun la referencia del autor | Apache 2.0 | Hugging Face, safetensors; requiere GPU con soporte BF16/F16 |
| UD-Q6_K_XL (variante de referencia en RAM) | mismo modelo base | no disponible | 96,5% GSM8K, 94,5% ARC-C | Apache 2.0 (heredada) | GGUF genérico; ocupa 22 GiB y corre en RAM del sistema |
| Alternativas de la misma categoria (otros MoE de 20-30B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa de interés inmediato es contra el modelo base y contra la variante UD-Q6_K_XL: el autor sostiene que su requantizacion de 19 GiB iguala o supera la variante de 22 GiB en GSM8K y ARC-Challenge, con la ventaja de no requerir volcado a RAM del sistema.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y marcados como no verificados; las muestras son pequenas (N=50 a N=200), con intervalos de confianza amplios (HumanEval 73,8-93,0%).
- El repositorio no esta mantenido por Google: es un reempaquetado de terceros, por lo que las correcciones de seguridad o los parches del modelo base no se propagan automaticamente.
- Restriccion de entorno severa: requiere driver NVIDIA 580 LTS y CUDA 12.6-12.9; CUDA 13.0 o superior no esta soportado segun la documentacion del autor.
- La optimizacion esta orientada a sm_61; en GPUs Ampere o superiores se ejecuta como GGUF estandar, sin las ventajas de la requantizacion especifica.
- Las variantes Q4_K_M, Q6_K y Q8_0 superan los 24 GB, de modo que en GPUs de 24 GB implican offload a RAM del sistema con la penalizacion de latencia correspondiente.
- El repositorio ocupa 98,5 GB; se debe descargar selectivamente.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de los terminos del modelo base google/gemma-4-26B-A4B-it.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- Los ficheros Q4_K_M usan la etiqueta estandar por compatibilidad, pero el autor indica que en disco todos los tensores son Q4_K/Q6_K/Q8_0 sin Q5_K; conviene revisar el .audit.json del repositorio antes de auditar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-26B-A4B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Guia de arquitectura Pascal sm_61 (Hub y GPU Finder): https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Coleccion Pascal Factory GP102 Flagship Tier: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Coleccion completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Strata (strata-poly), runtime de evaluacion: https://github.com/Hypo30285
