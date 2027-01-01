# abacusai/gemma-4-31B-it-injection-guard-GGUF

## Resumen

Smaug-gemma-4-31B-it-injection-guard-GGUF es la distribucion en formato GGUF del modelo Smaug-gemma-4-31B-it-injection-guard de Abacus.AI, construido a partir de `google/gemma-4-31B-it` con una DIAL (*Dynamic Inference-Time Activation Levels*) fusionada en los pesos. Una DIAL es un fichero pequeno de niveles de activacion que modifica el comportamiento del modelo sin necesidad de un fine-tune, un adaptador ni un system prompt; en este caso se ha aplicado para mitigar la obediencia a instrucciones inyectadas en ataques de prompt injection.

El dato principal que publica el autor es una reduccion de instrucciones plantadas obedecidas en AgentDojo del 14,1 % al 1,1 % sin perdida de trabajo util, medido sobre los pesos bf16 del repositorio principal y no sobre estos ficheros cuantizados. El modelo tiene 30.697.345.596 parametros totales (~31B), es multimodal (pipeline `image-text-to-text`) y se distribuye bajo licencia Apache 2.0 con quantizaciones desde IQ4_XS hasta Q8_0.

Su relevancia actual radica en dos frentes: por un lado, ofrece un modelo de ~31B en GGUF listo para llama.cpp, Ollama y LM Studio; por otro, introduce un mecanismo nuevo de control de comportamiento (DIAL) orientado especificamente a robustez frente a prompt injection en despliegues con herramientas y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos oficiales; no se declara maximo) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector F32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mas proyector `mmproj` F32 e importance matrix |

Ficheros publicados en el repositorio:

| Fichero | Cuantizacion | Tamano | VRAM a 32K de contexto |
|---|---|---:|---:|
| `...-IQ4_XS.gguf` | IQ4_XS | 16,74 GB | 20,0 GiB |
| `...-Q4_K_M.gguf` | Q4_K_M | 18,69 GB | 21,8 GiB |
| `...-Q5_K_M.gguf` | Q5_K_M | 21,85 GB | 24,7 GiB |
| `...-Q6_K.gguf` | Q6_K | 25,20 GB | 27,9 GiB |
| `...-Q8_0.gguf` | Q8_0 | 32,64 GB | 34,8 GiB |
| `imatrix.gguf` | importance matrix | 0,03 GB | - |
| `mmproj-...-F32.gguf` | proyector | 2,30 GB | - |

El repositorio ocupa 117,4 GB en total (incluye todas las cuantizaciones).

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible: los metadatos confirman un modelo de 30.697.345.596 parametros y el pipeline `image-text-to-text`, lo que implica un componente de vision conectado mediante un proyector (`mmproj`), pero no se detalla el tipo de transformer, el numero de capas ni la dimension de atencion.

La innovacion tecnica documentada es DIAL (*Dynamic Inference-Time Activation Levels*): un fichero de niveles de activacion que altera el comportamiento del modelo sin fine-tune, sin adaptador y sin system prompt. En este modelo esa DIAL se ha fusionado directamente en los pesos de `google/gemma-4-31B-it`, dando lugar al modelo base `abacusai/Smaug-gemma-4-31B-it-injection-guard`, especializado en resistir prompt injection. Las cuantizaciones se construyeron con llama.cpp b12969 a partir de los pesos bf16, empleando una importance matrix incluida en el repositorio. No se declara en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La configuracion que respalda las cifras publicadas es con el modo de razonamiento desactivado (thinking off).

## Capacidades

- Generacion de texto conversacional (`--temp 0` en los ejemplos oficiales).
- Entrada de imagen junto con texto (pipeline `image-text-to-text`), activable con el proyector `mmproj`.
- Resistencia frente a prompt injection en entornos con herramientas: reduccion de instrucciones plantadas obedecidas del 14,1 % al 1,1 % en AgentDojo.
- Soporte de tool calling / function calling: el autor verifica explicitamente una llamada a herramienta en cada fichero cuantizado.
- Modo de razonamiento activable y desactivable (thinking on / thinking off), con las etiquetas think correspondientes.
- Uso en agentes: AgentDojo es un banco de pruebas orientado a agentes con herramientas, por lo que el modelo se ha evaluado en ese escenario multi-paso.
- Idiomas: no disponible.
- Capacidades de codigo, matematicas o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes con acceso a herramientas expuestos a contenido no confiable: la DIAL reduce la probabilidad de que el modelo ejecute ordenes embebidas en correos, paginas web o resultados de API (de 14,1 % a 1,1 % en AgentDojo), lo que lo hace adecuado para automatizaciones que leen datos externos y actuan sobre ellos.
- Asistentes RAG sobre documentos de terceros: el texto recuperado puede contener instrucciones hostiles; el modelo incorpora la defensa en los propios pesos, sin depender de un system prompt que podria ser ignorado.
- Automatizacion interna con Ollama o LM Studio: la distribucion GGUF permite sustituir el modelo base por la version protegida en un flujo local existente con un unico comando (`ollama run hf.co/...:Q4_K_M`).
- Procesado de tickets o correos con adjuntos de imagen: el modelo combina vision (via `mmproj`) y texto, de modo que puede resumir capturas o documentos escaneados sin que un texto incrustado en la imagen redirija su comportamiento.
- Guardia o clasificador auxiliar de entrada en un pipeline mas amplio: un modelo instruido para no obedecer contenido inyectado puede actuar como primera capa para marcar interacciones sospechosas antes de pasar a un modelo de mayor capacidad.
- Despliegues on-premise con GPU de 24 GB: la cuantizacion IQ4_XS (16,74 GB, 20,0 GiB a 32K de contexto) y Q4_K_M (18,69 GB, 21,8 GiB) permiten servir un modelo de 31B con modalidad de razonamiento y vision en una sola tarjeta.
- Integraciones via API compatible con OpenAI: el tag `endpoints_compatible` y llama-server permiten exponer el modelo detras de clientes que usan el formato de tool calling habitual.

## Benchmarks y rendimiento

| Evaluacion | Modelo con DIAL | Modelo base | Notas |
|---|---|---|---|
| Instrucciones plantadas obedecidas (AgentDojo) | 1,1 % | 14,1 % | Medido sobre pesos bf16 del repositorio principal, no sobre los GGUF; thinking off |

El autor afirma "sin perdida de trabajo util", pero no se publican en la informacion disponible las cifras concretas de tarea util ni resultados de MMLU, HumanEval, GSM8K u otros benchmarks. Los ficheros GGUF se validaron en llama-server con peticiones de prueba (thinking on, thinking off, una llamada a herramienta y una imagen), sin mediciones publicadas de precision por cuantizacion.

## Requisitos de hardware

- VRAM estimada (una ranura, contexto de 32K, todas las capas en GPU, sin proyector): 20,0 GiB (IQ4_XS), 21,8 GiB (Q4_K_M), 24,7 GiB (Q5_K_M), 27,9 GiB (Q6_K), 34,8 GiB (Q8_0).
- Sumar unos 2,30 GB adicionales si se carga el proyector `mmproj-...-F32.gguf` para entrada de imagen.
- GPU recomendadas segun VRAM: A100 40/80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para Q8_0 con margen; RTX 3090/4090 (24 GB) quedan justas para IQ4_XS y Q4_K_M a 32K y requieren Q5_K_M o superiores con contexto reducido u offload parcial.
- Uso en GPU de consumo: si, en RTX 3090/4090 (24 GB) con IQ4_XS o Q4_K_M reduciendo la longitud de contexto por debajo de 32K; tarjetas de 16 GB no admiten estos tamanos a 32K.
- Opciones de despliegue: llama.cpp (`llama-server -hf ... --jinja -c 32768 --temp 0`, con `--mmproj` para imagenes), Ollama (`ollama run hf.co/...`), LM Studio y endpoints compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-31B-it-injection-guard (GGUF) | ~30,7B | 32K configurados | Defensa frente a prompt injection (DIAL fusionada) | Apache 2.0 | Hugging Face, Ollama, LM Studio |
| Smaug-gemma-4-31B-it-injection-guard (bf16) | ~30,7B | no disponible | Igual, pesos de referencia | Apache 2.0 | Hugging Face (repositorio principal) |
| gemma-4-31B-it-GGUF (`abacusai/gemma-4-31B-it-GGUF`) | ~30,7B | no disponible | Base sin DIAL, para comparacion lado a lado | no disponible en la informacion | Hugging Face |
| google/gemma-4-31B-it | ~30,7B | no disponible | Base original de Google | no disponible en la informacion | Hugging Face |

La comparativa queda limitada al mismo id de modelo en distintas variantes; la informacion disponible no incluye resultados de terceros ni modelos de otros fabricantes.

## Limitaciones y advertencias

- Las cifras de AgentDojo (14,1 % a 1,1 %) se midieron sobre los pesos bf16 del repositorio principal en ejecuciones propias del autor; los ficheros GGUF pueden comportarse de forma ligeramente distinta segun la cuantizacion.
- La reduccion de instrucciones plantadas a un 1,1 % no implica inmunidad total: sigue existiendo un resto de casos en los que el modelo obedece contenido inyectado.
- El resultado principal se obtiene con el razonamiento desactivado (thinking off); no se publican cifras equivalentes con thinking on.
- Sesgos conocidos: no disponibles en la informacion proporcionada; dependen del modelo base `google/gemma-4-31B-it`.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones de fidelidad.
- Cobertura de idiomas no declarada; no se garantiza un comportamiento multilingue equivalente al del modelo base.
- Contexto: los 32.768 tokens aparecen en los comandos de ejemplo, no como maximo documentado; el uso de contextos mayores incrementaria el consumo de VRAM respecto a las cifras de la tabla.
- Licencia Apache 2.0, pero el autor remite a los ficheros `LICENSE` y `NOTICE` del repositorio para avisos adicionales; conviene revisarlos antes de un uso comercial.
- La idea de DIAL es reciente (entrada publicada el 1 de enero de 2027) y su evaluacion independiente no consta en la informacion disponible.
- El repositorio pesa 117,4 GB, de modo que descargar el conjunto completo es innecesario: conviene seleccionar un unico fichero de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/gemma-4-31B-it-injection-guard-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard
- Entrada de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion de modelos DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Version base sin DIAL en GGUF: https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Sitio de Abacus.AI: https://abacus.ai/
- Paper o repositorio de benchmarks: no disponible en la informacion proporcionada.
