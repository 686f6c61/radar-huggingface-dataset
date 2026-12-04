# Lex4-dev/GLM-5.3-Flash-LEX4-3.5bpw

## Resumen

GLM-5.3-Flash-LEX4-3.5bpw es una cuantizacion sub-4-bit del modelo MoE GLM-5.3-Flash de Z.ai, empaquetada en el formato propietario `.lex4` v4.3 (Trellis-L14) por el desarrollador independiente Lex4-dev. Su proposito es hacer viable la inferencia de un modelo de aproximadamente 320.000 millones de parametros totales (9.480 millones activos por token) en una unica estacion de trabajo NVIDIA DGX Spark de 128 GB, sin necesidad de swap y manteniendo una ventana de contexto de 262.144 tokens. El checkpoint resultante ocupa 133,2 GB en disco para las capas MoE y 10,6 GB para los pesos no-MoE heredados de NVIDIA.

La innovacion central es la asignacion de bits por experto mediante estimacion de Hessiana a 3,50 bits por peso (bpw) sobre 42 capas MoE con 288 expertos enrutados cada una (12.096 expertos en total), combinada con paginacion NVMe bajo demanda mediante un dial por peticion (`fast` / `balanced` / `exact`). Esto permite que un solo checkpoint se adapte a distintos presupuestos de RAM: 64 GB, 83 GB u 86 GB de expertos residentes, ajustando la ventana de contexto entre 102K y 262K tokens.

El modelo es multimodal (image-text-to-text), soporta tool calling y razonamiento multi-paso, y se distribuye bajo la NVIDIA Open Model Agreement. Es relevante porque demuestra que tecnicas de cuantizacion extrema con paginacion desde NVMe pueden llevar modelos frontera de clase 300B+ a hardware de escritorio profesional, con una degradacion de perplejidad de solo +0,27% en codigo y +0,91% en prosa respecto a la referencia NVFP4 de dos DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-5.3-Flash), 42 capas MoE con 288 expertos enrutados por capa; formato `.lex4` v4.3 Trellis-L14 |
| Parametros totales | 9.484.631.870 (safetensors del repo); el modelo base GLM-5.3-Flash se describe como de 320B parametros totales |
| Parametros activos | No disponible (el modelo base es MoE; la cifra activa por token no se detalla en la informacion) |
| Longitud de contexto | 262.144 tokens (presets `balanced` y `low-ram`); 102.400 tokens (preset `max-quality`) |
| Tipos de cuantizacion | 3,50 bpw Hessian-allocated en capas MoE; pesos no-MoE sin tocar (FP4 de NVIDIA); cache KV en FP8 |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model Agreement (`license: other`) |
| Formato de pesos | `.lex4` (Trellis-L14, alineado a `O_DIRECT` de 4096B) + safetensors para pesos no-MoE |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 42 capas MoE, cada una con 288 expertos enrutados, lo que suma 12.096 expertos. La cuantizacion LEX4 aplica asignacion de bits por experto basada en la traza de la Hessiana (3,50 bpw globales) y fija 246 expertos de terminacion (RTAQ termination-expert pinning) a coste cero de RAM adicional, mediante water-filling por entropia de Shannon. Los pesos no-MoE se mantienen intactos en el formato FP4 original de NVIDIA.

No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable es el dial de inferencia por peticion (`fast` / `balanced` / `exact`), que decide en tiempo de ejecucion cuantos expertos residen en RAM y cuantos se paginan desde NVMe con `O_DIRECT` de doble buffer y `QD=4`, alcanzando 4,16 GB/s en carga de arranque (20,1 segundos). El modo `exact` fuerza residencia completa de expertos y usa un drafter de decodificacion especulativa DFlash2 opcional (licencia CC-BY-NC-ND-4.0), que puede omitirse con `--no-drafter` para un despliegue 100% limpio comercialmente.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y matematicas de dificultad alta (el benchmark "hard math" alcanza 12/14 en modo `exact`).
- Generacion de codigo (9/10 en la suite de coding en preset `balanced` modo `balanced`).
- Tool calling y function calling (8/8 en la suite de tools en todos los presets y modos).
- Razonamiento multi-paso y uso como agente, segun los tags `conversational` y el pipeline `image-text-to-text`.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Modos de esfuerzo de inferencia conmutables por peticion: `fast` (bajo), `balanced` (alto) y `exact` (alto con residencia completa).
- Decodificacion especulativa opcional mediante drafter DFlash2 (con restriccion de licencia no comercial).

## Casos de uso

- Asistente de codigo en IDE local: con el preset `low-ram` (64 GB residentes, 31,5 GiB de RAM libre) se puede ejecutar el modelo junto a un IDE y navegador, usando el modo `balanced` para obtener 7/10 en coding con 28,7 tok/s.
- Atencion al cliente automatizada: la ventana de 262K tokens permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos, con 100% de exito en la suite de chat en todos los presets.
- Agente con tool calling en produccion: el modelo logra 8/8 en la suite de tools, lo que lo hace apto para pipelines de agentes que invocan APIs y funciones externas de forma fiable.
- Razonamiento matematico de alta dificultad en modo `exact`: con 12/14 en hard math y residencia completa de expertos, es adecuado para tareas de verificacion matematica donde la latencia (8,6 tok/s, TTFT 3,47 s) es secundaria frente a la precision.
- Procesamiento de documentos largos y multimodal: el pipeline image-text-to-text con 262K de contexto permite analizar informes extensos con imagenes intercaladas en una sola pasada.
- Despliegue en hardware de escritorio profesional: una sola DGX Spark de 128 GB ejecuta el modelo con 0 swap, lo que habilita prototipado y evaluacion de un modelo frontera 300B+ sin infraestructura de centro de datos.
- Servicio con API compatible OpenAI: el endpoint en `http://127.0.0.1:8888/v1` con prefijos `/fast`, `/balanced` y `/exact` permite enrutar peticiones segun el compromiso latencia/calidad requerido por cada cliente.

## Benchmarks y rendimiento

Resultados medidos en frio (sin reutilizacion de cache de prefijo) sobre una suite retenida de 40 tareas en una unica DGX Spark de 128 GB, con el drafter DFlash2:

| Preset (RAM / contexto) | Modo | Chat | Tools | Coding | Hard math | Global | Decode | TTFT medio | Lectura NVMe | RAM libre |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `balanced` (83 GB / 262K) | `fast` | 8/8 | 8/8 | 6/10 | 4/14 | 26/40 (65,0%) | 25,6 tok/s | 0,54 s | 0,0 GB | 9,9 GiB |
| `balanced` (83 GB / 262K) | `balanced` | 8/8 | 8/8 | 9/10 | 7/14 | 32/40 (80,0%) | 28,3 tok/s | 0,76 s | 438 GB | 9,9 GiB |
| `balanced` (83 GB / 262K) | `exact` | — | — | — | 12/14 | — | 8,6 tok/s | 3,47 s | 5,2 TB | 9,9 GiB |
| `low-ram` (64 GB / 262K) | `fast` | 8/8 | 8/8 | 3/10 | 5/14 | 24/40 (60,0%) | 29,6 tok/s | 0,50 s | 0,0 GB | 31,5 GiB |
| `low-ram` (64 GB / 262K) | `balanced` | 8/8 | 8/8 | 7/10 | 5/14 | 28/40 (70,0%) | 28,7 tok/s | 0,75 s | 658 GB | 31,5 GiB |
| `low-ram` (64 GB / 262K) | `exact` | — | — | — | 11/14 | — | 5,2 tok/s | 6,11 s | 8,6 TB | 31,5 GiB |
| `max-quality` (86 GB / 102K) | `fast` | 8/8 | 8/8 | 6/10 | 5/14 | 27/40 (67,5%) | 26,2 tok/s | 0,57 s | 0,0 GB | 11,3 GiB |
| `max-quality` (86 GB / 102K) | `balanced` | 8/8 | 8/8 | 8/10 | 9/14 | 33/40 (82,5%) | 30,0 tok/s | 0,80 s | 559 GB | 11,4 GiB |
| `max-quality` (86 GB / 102K) | `exact` | — | — | — | 12/14 | — | 8,6 tok/s | 3,92 s | 5,9 TB | 11,4 GiB |

Calidad frente a la referencia NVFP4 de dos DGX Spark:

| Checkpoint | Hardware | Delta PPL codigo | Delta PPL prosa |
|---|---|---:|---:|
| NVIDIA GLM-5.3-Flash-FP4-Local (4,27 bpw) | 2x DGX Spark | 0,00% (ref) | 0,00% (ref) |
| Lex4 3,50 bpw, residencia completa (`exact`) | 1x DGX Spark | +0,27% | +0,91% |
| Lex4 3,50 bpw, paginado (`balanced`) | 1x DGX Spark | +0,17% – +1,00% | +2,91% |
| Ultra-low-bit 2,01 bpw todo en RAM | 1x DGX Spark | +26,6% | +142,3% |

## Requisitos de hardware

- VRAM/RAM: minimo 64 GB de expertos residentes (preset `low-ram`), recomendado 83 GB (preset `balanced`), maximo 86 GB (preset `max-quality`). El hardware objetivo es una unica NVIDIA DGX Spark de 128 GB (Blackwell GB10, SM121a).
- GPU recomendadas: NVIDIA DGX Spark (128 GB). No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no, requiere una DGX Spark o hardware equivalente con 128 GB de memoria unificada; no cabe en RTX 4090 (24 GB).
- Almacenamiento: 133,2 GB para el checkpoint `.lex4` mas 10,6 GB de pesos no-MoE; se recomienda NVMe rapido (4,16 GB/s medidos en carga).
- Opciones de despliegue: CLI Lex4 (`lex4 up --preset balanced`), servidor compatible con la API de OpenAI en `http://127.0.0.1:8888/v1`, Open WebUI opcional con `--with-webui`, chat de terminal con `lex4 chat`. El tag `vllm` sugiere integracion con vLLM, aunque no se detalla en la informacion.
- Latencia y throughput medidos: 25,6–30,0 tok/s en modos `fast` y `balanced`; 5,2–8,6 tok/s en modo `exact`. TTFT entre 0,50 s y 6,11 s segun preset y modo. Carga de arranque en 20,1 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-LEX4-3.5bpw (este) | 9,48B en safetensors; base 320B MoE | 262K / 102K | 1x DGX Spark 128 GB | NVIDIA Open Model Agreement | Hugging Face (0 descargas) |
| NVIDIA GLM-5.3-Flash-FP4-Local (4,27 bpw) | Base 320B MoE | No disponible | 2x DGX Spark | NVIDIA Open Model Agreement | Hugging Face (`nvidia/...`) |
| Ultra-low-bit 2,01 bpw (referencia de la model card) | Base 320B MoE | No disponible | 1x DGX Spark | No disponible | No disponible |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion de perplejidad: +0,27% en codigo y +0,91% en prosa respecto a NVFP4 en modo `exact`, y hasta +2,91% en prosa en modo paginado `balanced`.
- El modo `exact` reduce el throughput a 8,6 tok/s y eleva el TTFT a 3,47 s, ademas de generar hasta 5,2 TB de lectura NVMe por suite, lo que puede desgastar el almacenamiento en uso intensivo.
- El modo paginado depende del rendimiento del NVMe; discos mas lentos degradaran latencia y throughput.
- El drafter DFlash2 opcional tiene licencia CC-BY-NC-ND-4.0 (no comercial); para uso comercial debe lanzarse con `--no-drafter`.
- La licencia NVIDIA Open Model Agreement impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- No se documentan los idiomas soportados, los sesgos conocidos ni las tasas de alucinacion del modelo base.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- El formato `.lex4` es propietario y requiere la CLI Lex4; no es directamente compatible con llama.cpp, Ollama o TGI.
- El modelo requiere hardware especifico (DGX Spark con SM121a); no se garantiza funcionamiento en otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Lex4-dev/GLM-5.3-Flash-LEX4-3.5bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint NVIDIA FP4: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Repositorio Lex4: https://github.com/lex4-dev/lex4
- Sitio web Lex4: https://lex4.dev
- Script de instalacion: https://raw.githubusercontent.com/lex4-dev/lex4/main/install.sh
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Paper de referencia: arxiv:2611.37751 (segun tag del repo)
