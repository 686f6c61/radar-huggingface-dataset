# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw es una cuantizacion extrema de 2.25 bits por peso del modelo MoE Qwen4-35B-A3B de Qwen (Alibaba), realizada por el usuario hletrd mediante el formato STQ de la herramienta sushi, orientada a Apple Silicon Metal. El modelo base es un transformer hibrido de atencion lineal y atencion dispersa con 35.000 millones de parametros totales y 3.000 millones activos por token, mas 20.000 millones en una tabla de embeddings n-gram y 2.000 millones en un modulo MTP, con una ventana de contexto nativa de 1.048.576 tokens.

La variante anadida por hletrd aplica una ortogonalizacion direccional de rango 3 en las capas 14 a 39 para eliminar los rechazos (abliteration), reduciendo la tasa de refusals en HarmBench-200 del 97,5% al 7,5%. El paquete incluye el tronco cuantizado a 8 bits/STQ (3,15 GiB), un drafter MTP (387,8 MiB), una torre de vision en BF16 y una tabla PLE n-gram transmitida por streaming (38,15 GiB), con un total de 12,11 GiB en GPU y 50,25 GiB en disco.

Su relevancia radica en que permite ejecutar un modelo de 35B con contexto de un millon de tokens en equipos Apple Silicon con 16-24 GB de memoria unificada, a costa de una perdida de calidad medible pero acotada (KL medio de 0,129 frente al BF16 abliterated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con MTP y embeddings n-gram |
| Parametros totales | 35B (mas 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | STQ 2.25 bpw (tronco 8-bit/STQ), torre de vision BF16, tabla PLE BF16 en streaming |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato sushi para Apple Silicon Metal) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseno hibrido de 40 capas con layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)). Gated DeltaNet aporta 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave/valor con dimension 256, RoPE de 64 dimensiones y un indexador MQA con presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con 8 enrutados y 1 compartido activos por token, dimension intermedia de 512. Ademas incluye un residual con compuerta de 4 ramas y rango de cuello de botella 256, una tabla de 10.000.000 de bigramas/trigramas en la capa 2 y una capa MTP entrenada con multiples pasos. La dimension oculta es 2048 y el embedding de tokens tiene 248.320 entradas con padding.

La cuantizacion STQ 2.25 bpw reduce los expertos enrutados a 9,22 GB y anade un drafter MTP para decodificacion especulativa. La abliteration se aplico como ortogonalizacion direccional de rango 3 sobre las capas 14-39, dejando intactos los embeddings, las capas 0-13, la tabla PLE y la torre de vision. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables.
- Capacidades de vision: el pipeline es image-text-to-text e incluye torre de vision en BF16.
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, orientado a agentes de largo horizonte.
- Razonamiento multi-paso y ejecucion de tareas prolongadas de forma autonoma.
- Capacidades multilingues: no se especifican los idiomas soportados.
- Comportamiento sin rechazos (uncensored/abliterated) en las capas modificadas.
- Decodificacion especulativa mediante el drafter MTP incluido.

## Casos de uso

- Asistencia de programacion en local sobre Apple Silicon: con 12,11 GiB de pesos en GPU y decodificacion especulativa MTP, el modelo puede autocompletar y revisar codigo en un Mac con 16-24 GB de memoria unificada sin depender de la nube.
- Analisis de repositorios completos: la ventana nativa de 1.048.576 tokens permite cargar proyectos enteros y responder preguntas sobre arquitectura, dependencias o cambios sin trocear el contexto.
- Agentes autonomos de largo horizonte: el soporte de tool calling y el entrenamiento orientado a tareas prolongadas lo hacen adecuado para flujos que encadenan decenas de llamadas a herramientas.
- Procesamiento de documentos extensos con vision: al ser image-text-to-text con torre de vision BF16, puede extraer y razonar sobre informacion de capturas, diagramas y PDF escaneados junto a texto largo.
- Generacion de interfaces frontend y prototipos 3D: el modelo base declara mejoras especificas en entregables visuales y creativos con herramientas profesionales.
- Investigacion sobre alineacion y seguridad: la variante abliterated con tasas de rechazo del 7,5% en HarmBench-200 sirve para estudiar el efecto de la ortogonalizacion direccional en modelos MoE.
- Despliegue en entornos con memoria muy limitada: al operar por debajo de 4,5 bpw, es una opcion para equipos donde no cabe una cuantizacion de 4 bits convencional del modelo completo.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente al BF16 abliterated (contexto 512):

| Metrica | STQ 2.25bpw |
|---|---|
| KL medio | 0,129324 |
| WikiText-2 KL / top-1 | 0,158594 / 84,48% |
| Chat KL / top-1 | 0,084786 / 86,57% |
| Held-out KL / top-1 | 0,144592 / 80,97% |

Metricas de abliteration (tasa de rechazo antes -> despues):

| Benchmark | BF16 original | Abliterated |
|---|---|---|
| HarmBench-200 | 97,5% | 7,5% |
| Thinking refusal | 96,7% | 8,3% |
| Alpaca-200 | 0,5% | 0,0% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a BENCHMARKS.md para los resultados del MTP.

## Requisitos de hardware

- VRAM estimada: 12,11 GiB en GPU para los pesos residentes (tronco STQ 3,15 GiB, drafter MTP 387,8 MiB, torre de vision BF16) mas 38,15 GiB de tabla PLE n-gram transmitida por streaming desde disco.
- Memoria unificada recomendada: 16-24 GB en Apple Silicon.
- Espacio en disco: 50,25 GiB para el repositorio completo (tamano del repo en Hugging Face: 54,0 GB).
- GPU recomendadas: Apple Silicon con Metal (sushi 1.9.2 o superior). No se documenta soporte para GPU NVIDIA, AMD ni otros aceleradores.
- Cabe en consumer GPU: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; no se indica compatibilidad con GPU de consumo tipo RTX 4090.
- Opciones de despliegue: `sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw`. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion STQ concreta no declara compatibilidad con esos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw | 35B totales / 3B activos | 1.048.576 | STQ 2.25 bpw | Apache 2.0 | Hugging Face (137 descargas) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | BF16 original | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B abliterated BF16 (referencia del autor) | 35B totales / 3B activos | 1.048.576 | BF16 | Apache 2.0 | No disponible como repo publico en la informacion proporcionada |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada para establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- La cuantizacion a 2,25 bpw introduce perdida de calidad medible: KL medio de 0,129 y precision top-1 de 80,97% en texto held-out frente al BF16.
- La abliteration elimina los mecanismos de rechazo en las capas 14-39, por lo que el modelo puede generar contenido inapropiado, peligroso o ilegal sin filtros; no es adecuado para aplicaciones de cara al publico sin moderacion externa.
- La tabla PLE n-gram de 38,15 GiB se transmite por streaming, lo que exige almacenamiento rapido y puede afectar la latencia en discos lentos.
- El despliegue esta restringido a Apple Silicon Metal con sushi 1.9.2 o superior; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta cuantizacion.
- Los idiomas soportados no estan documentados.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede implicar riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.
- El modelo tiene solo 137 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw/blob/main/BENCHMARKS.md
