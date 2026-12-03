# McSlyver/FuxSmall-gemma-4-26B-A4B-it-6.40GiB

## Resumen

FuxSmall-gemma-4-26B-A4B-it-6.40GiB es una versión ultracomprimida del modelo MoE Gemma-4-26B-A4B-IT de Google, publicada por el desarrollador independiente McSlyver bajo el nombre de familia FuxSmall. Se trata de una cuantización ternaria propietaria (formato `.astca`, motor FuxMul) que reduce los pesos originales en BF16 a un paquete de 6,40 GiB, un factor de compresión de 7,36x respecto al original, con el objetivo explícito de hacerlo ejecutable en GPUs discretas de 8 GB y Macs con 16 GB de memoria unificada.

El modelo no emplea PyTorch ni llama.cpp: incluye sus propios motores de inferencia escritos en Python sobre NumPy, con backends Metal (Apple Silicon) y OpenCL (Windows, AMD/Intel), además de decodificación especulativa de 150,5 MiB y soporte declarado de contexto de 128K tokens con una caché KV de 1,47 GiB. Está dirigido a un público muy concreto: desarrolladores que quieren ejecutar un MoE de 26B parámetros en hardware de gama media sin depender del ecosistema CUDA.

La relevancia del artefacto es doble: por un lado, demuestra que es viable comprimir agresivamente un MoE grande hasta el punto de caber en 8 GB de VRAM; por otro, introduce un formato y un motor propietarios que rompen la portabilidad habitual de GGUF o safetensors, lo que condiciona fuertemente su adopción en producción. La licencia es mixta: pesos Apache 2.0 y motor AGPL 3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la de google/gemma-4-26B-A4B-it), cuantizacion ternaria propietaria FuxMul A-v4.1 en formato `.astca` |
| Parametros totales | 26B (heredados del modelo base) |
| Parametros activos | 4B (heredados del modelo base, segun el sufijo A4B) |
| Longitud de contexto | 128K tokens (131.072), con cache KV de 1,47 GiB |
| Tipos de cuantizacion | Ternaria propietaria (formato `.astca`); variantes de la familia: A-v4.1 (6,40 GiB), A-v3 (7,53 GiB), B-v4 (9,10 GiB, calidad cercana a Q4_0) |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Pesos Apache 2.0; motor AGPL 3.0 (licencia compuesta `apache-2.0-weights-agpl-3.0-engine`) |
| Formato de pesos | `.astca` (propietario), sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 26B parametros totales y 4B activos por token, desarrollado por Google. FuxSmall no reentrena ni hace fine-tuning: es una cuantizacion directa de los pesos BF16 oficiales, compilada por McSlyver con "cero capas binarias" y sin dependencia de PyTorch ni llama.cpp. La innovacion tecnica principal es el esquema de cuantizacion ternaria FuxMul A-v4.1, que combina representaciones ternarias con un empaquetado por planos de bits (bitplane) para lograr 6,40 GiB frente a los aproximadamente 47 GiB del BF16 original.

El motor de inferencia incorpora decodificacion especulativa (150,5 MiB de pesos auxiliares) y un modo MTP (multi-token prediction) que puede desactivarse con `--no-mtp` para reducir el consumo de memoria en Macs de 16 GB. El contexto maximo configurable es de 131.072 tokens mediante `--max-seq-len`. No hay informacion publica sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en esta ficha; esos datos corresponden a la model card de Google, no a la de FuxSmall.

## Capacidades

- Generacion de texto conversacional en ingles, con modo "thinking" activable mediante el flag `--thinking` (etiquetas think del modelo base).
- Razonamiento de sentido comun y conocimiento enciclopedico, segun los resultados declarados en MMLU y HellaSwag.
- Soporte de contexto largo de hasta 128K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa integrada para acelerar la generacion en GPU.
- Modo MTP (multi-token prediction) para mejorar el throughput, desactivable en entornos con poca memoria.
- Ejecucion en GPU discreta de 8 GB (Windows/OpenCL) y en Macs Apple Silicon de 16 GB (Metal).
- Interfaz de chat web local incluida (`fuxmul_chat.py`, en `http://127.0.0.1:8765`).
- No se declara soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en equipos de gama media: el modelo cabe en 8 GB de VRAM o en un Mac de 16 GB, por lo que se puede desplegar como chatbot de escritorio sin conexion a la nube, con la interfaz web incluida en el repositorio.
- Procesamiento de documentos largos en local: con 128K tokens de contexto y una cache KV de solo 1,47 GiB, es viable resumir o extraer informacion de contratos, informes o transcripciones extensas en un portatil.
- Prototipado rapido en Windows sin CUDA: al usar OpenCL 1.2+, funciona en GPUs AMD e Intel sin instalar ROCm ni Vulkan, lo que simplifica el setup en entornos corporativos heterogeneos.
- Desarrollo y pruebas en Apple Silicon: el backend Metal ABI v3 permite iterar sobre prompts y evaluar el modelo en un M1-M4 con 16 GB de RAM, sin necesidad de GPU dedicada.
- Educacion e investigacion sobre cuantizacion: el formato `.astca` y el motor FuxMul sirven como caso de estudio de compresion ternaria de MoE y de decodificacion especulativa en hardware consumer.
- Evaluacion comparativa de calidad bajo cuantizacion agresiva: los benchmarks declarados (MMLU 67,37%, HellaSwag 75,2%) permiten contrastar la perdida de calidad frente al modelo base BF16 en tareas de conocimiento y sentido comun.
- Despliegue embebido en dispositivos con memoria limitada: la variante de 7,53 GiB de la familia esta preparada para Android, lo que abre la puerta a inferencia en tablets y telefonos de gama alta.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado | Configuracion | Muestras |
|---|---|---|---|---|
| cais/mmlu (57 materias estratificadas) | Accuracy | 67,37% | 5-shot, greedy, sin thinking | 1.140 preguntas (768/1140 reportadas) |
| Rowan/hellaswag | Accuracy | 75,2% | 0-shot, greedy, sin thinking | 1.000 items de validacion (752/1000 reportadas) |

El informe de benchmarks se ejecuto en una Radeon 890M con OpenCL ABI v3. No se han publicado resultados de HumanEval, GSM8K, MT-Bench ni de la comparacion con el modelo base BF16 en la informacion disponible. El propio autor etiqueta el informe como "Trust Me Bro", lo que indica ausencia de verificacion externa.

## Requisitos de hardware

- VRAM estimada: 6,40 GiB de pesos + 1,47 GiB de cache KV a contexto completo, lo que deja margen ajustado en GPUs de 8 GB; con contexto reducido el consumo baja de forma proporcional.
- GPUs recomendadas: cualquier GPU discreta con OpenCL 1.2+ y 8 GB o mas de VRAM (el autor cita la Radeon 890M como referencia); en Apple Silicon, Macs con 16 GB o mas de memoria unificada (M1-M4, ARM64).
- Cabe en GPU consumer: si, en tarjetas de 8 GB; el autor recomienda `--no-mtp` en Macs de 16 GB justos para liberar memoria.
- Opciones de despliegue: exclusivamente el motor propio FuxMul (`engine/fuxmul_mac.py` en macOS, `engine/fuxmul_chat.py` con `--backend gpu` en Windows). No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput declarado: 106,7 tok/s de pico en Mac M1 Pro y 84,8 tok/s de pico en Windows con Radeon 890M; la variante de 7,53 GiB alcanza 129,3 tok/s en M1 Pro.
- Descarga: aproximadamente 6,85 GiB; el repositorio ocupa 7,4 GB.
- Requisitos de software: Python 3 con `numpy`, `tokenizers` y `huggingface_hub`; no requiere CUDA, ROCm ni Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo | Rendimiento declarado |
|---|---|---|---|---|---|---|
| FuxSmall-gemma-4-26B-A4B-it-6.40GiB | 26B totales / 4B activos | 128K | `.astca` propietario | Apache 2.0 (pesos) + AGPL 3.0 (motor) | GPU 8 GB, Mac 16 GB | MMLU 67,37%, HellaSwag 75,2% |
| FuxSmall-gemma-4-26B-A4B-it-7.53GiB (misma familia) | 26B / 4B | 128K | `.astca` | Apache 2.0 + AGPL 3.0 | GPU 8 GB, Mac 16 GB, Android | 129,3 tok/s en M1 Pro |
| FuxSmall-gemma-4-26B-A4B-it-9.10GiB (misma familia) | 26B / 4B | 128K | `.astca` | Apache 2.0 + AGPL 3.0 | GPU 8 GB, Mac 16 GB | Calidad cercana a Q4_0 |
| google/gemma-4-26B-A4B-it (modelo base) | 26B / 4B | No disponible en esta ficha | BF16 (safetensors) | Gemma (no disponible en detalle) | GPU de alta gama | No disponible en esta ficha |

No se dispone de datos publicados en la informacion proporcionada para comparar con alternativas de otros autores (por ejemplo, cuantizaciones GGUF de la comunidad o modelos MoE de tamano similar). La comparativa se limita, por tanto, a las variantes de la propia familia FuxSmall y al modelo base.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara ningun otro idioma, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Formato y motor propietarios: los pesos `.astca` solo se ejecutan con el motor FuxMul, lo que impide usar el ecosistema estandar (vLLM, llama.cpp, Ollama, TGI) y ata el despliegue al mantenimiento del autor.
- Licencia AGPL 3.0 en el motor: cualquier uso en red del motor puede obligar a liberar el codigo del servicio que lo integra; revisar `LICENSING.md` antes de un despliegue comercial.
- Benchmarks no verificados: el propio autor los etiqueta como "Trust Me Bro" y solo reporta MMLU y HellaSwag, sin cobertura de codigo, matematicas ni tareas agenticas.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion ternaria agresiva (6,40 GiB frente a ~47 GiB en BF16), que puede degradar tareas de razonamiento fino.
- Memoria muy ajustada en GPUs de 8 GB: con contexto completo (128K) la suma de pesos y cache KV deja poco margen y puede provocar errores de asignacion.
- Sin soporte declarado de tool calling ni function calling, lo que descarta pipelines de agentes que dependan de APIs estructuradas.
- El paquete de 6,40 GiB no esta pensado para CPU pura ni Android; para esos entornos el autor remite a la variante de 7,53 GiB.
- Proyecto con muy poca traccion (37 descargas, 0 likes en el momento de la consulta), lo que implica escaso soporte comunitario y riesgo de abandono.
- El nombre del benchmark incluye la version del motor (ABI v3) y la GPU concreta, de modo que los resultados pueden no ser reproducibles en otro hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-6.40GiB
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 7,53 GiB (A-v3, CPU y Android): https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-7.53GiB
- Variante 9,10 GiB (B-v4, calidad cercana a Q4_0): https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-9.10GiB
- Informe de benchmarks MMLU y HellaSwag: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-6.40GiB/blob/main/benchmarks/gemma4_26b_astca_mmlu_hellaswag_report.json
- Licencia compuesta: https://huggingface.co/McSlyver/FuxSmall-gemma-4-26B-A4B-it-6.40GiB/blob/main/LICENSING.md
