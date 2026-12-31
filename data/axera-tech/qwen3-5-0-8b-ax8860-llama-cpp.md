# AXERA-TECH/Qwen3.5-0.8B-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3.5-0.8B-AX8860-llama.cpp es una distribucion cuantizada del modelo Qwen3.5-0.8B, publicada por AXERA-TECH y empaquetada en formato GGUF para su ejecucion sobre los SoC de IA de borde AX8860 y AX8860P mediante el backend NPU generico ggml-axera integrado en llama.cpp. El modelo base es multimodal (image-text-to-text) y combina un backbone de atencion hibrida con un codificador de vision nativo.

El paquete incluye los pesos 8-bit `qwen3.5-0.8b-q8_0.gguf` (795 MiB), el codificador visual BF16 `mmproj-qwen3.5-0.8b-bf16.gguf` (198 MiB), binarios ARM64 precompilados (build `4206a7744`) y scripts de arranque y benchmark. Segun la model card, la inferencia se ejecuta al 100 % en la NPU, sin retorno a CPU, con soporte de hasta 8 peticiones concurrentes, contexto de 32 768 tokens y ocupacion de CMM de aproximadamente 2,06 GiB.

Su relevancia practica esta en que permite desplegar un modelo de ~0,77 mil millones de parametros con vision integrada en una placa embebida de 4 nucleos NPU, con cifras declaradas de 177,1 tok/s en decodificacion de un flujo y 753,1 tok/s agregados con 8 flujos, y con aislamiento fisico de nucleos NPU para instanciar varios servicios en la misma placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion lineal Gated DeltaNet + atencion completa Gated Attention, con codificador visual nativo |
| Parametros totales | 772.845.888 (metadatos del Hub, equivalentes a ~0,77 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32 768 tokens (valor por defecto de los scripts de arranque; con 8 flujos se reportan pruebas con 8x2048) |
| Tipos de cuantizacion | 8-bit `q8_0` para el modelo principal (en la NPU se ejecuta con MXFP8 de hardware); BF16 para el codificador visual; KLD declarado en WikiText-2: Mean KLD = 0,0135 |
| Idiomas soportados | chino (zh) y ingles (en), segun las etiquetas de la model card |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-0.8B) |
| Formato de pesos | GGUF (`qwen3.5-0.8b-q8_0.gguf`, `mmproj-qwen3.5-0.8b-bf16.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es una hibridacion de dos esquemas de atencion: Gated DeltaNet con atencion lineal y Gated Attention con atencion completa. Segun la model card, el modelo anade de forma nativa un codificador de vision multimodal, empaquetado aparte como pesos de proyeccion multimodales en BF16. La ejecucion grafica usa el proyecto `mmproj` de llama.cpp con un maximo de 768 tokens de imagen (`--image-max-tokens 768`).

No se publican en la informacion disponible detalles sobre el corpus de entrenamiento (numero de tokens, composicion del dataset) ni sobre fases de alineacion como RLHF o DPO del modelo base. Si se documenta el proceso de despliegue: adaptacion Day-0 del backend generico ggml-axera sobre el estandar GGUF de la comunidad, ejecucion 100 % en NPU sin retorno a CPU, con asignacion fisica de nucleos mediante los parametros `AXERA_CORES` (numero de nucleos) y `AXERA_AFFINITY` (mascara de afinidad de nucleos fisicos). La cuantizacion a 8-bit se ejecuta en hardware como MXFP8, con una desviacion de perplejidad medida de KLD=0,0135 en WikiText-2.

## Capacidades

- Generacion de texto conversacional multi-turno, con interfaz compatible con la API de OpenAI.
- Comprension de imagenes (image-text-to-text), con transcripcion de texto presente en la imagen. En la model card se cita como ejemplo la identificacion correcta de rotulos como "EMT MADRID", "SEVILLA" y "cero emisiones" en `bus.jpg`.
- Modo de pensamiento de Qwen3.5: la model card no detalla su comportamiento; la informacion disponible no describe etiquetas think ni parametros de razonamiento.
- Inferencia concurrente: hasta 8 peticiones simultaneas con 32 768 tokens de contexto (-np 8 -c 32768 -b 2048 -ub 2048).
- Multilingue limitado a chino e ingles.
- No se documentan en la informacion disponible soporte de tool calling, function calling, agentes ni audio.

## Casos de uso

- Atencion visual en kioscos y señalizacion urbana: el modelo puede recibir una captura de camara y describir o transcribir texto del entorno. La placa mide 240,8 ms de TTFT en tareas imagen-texto y 151,4 tok/s de generacion, valido para respuestas casi en tiempo real en flotas de dispositivos.
- Modulo de OCR asistido en logistica y transporte: con 51,1 ms de codificacion ViT pura en NPU, se puede procesar cada fotograma o imagen de etiquetas y sorpresas en un flujo de verificacion documental en un SoC de bajo consumo. El modelo esta validado en la model card con lectura de rotulos en un cartel publicitario complejo.
- Asistente conversacional embebido multiusuario: 8 vias de concurrencia con 753,1 tok/s agregados permiten atender a varios usuarios o varios canales de voz tratados mediante STT externo desde una sola placa.
- Segmentacion de servicios por aislamiento fisico de nucleo NPU: los scripts permiten fijar `AXERA_CORES` y `AXERA_AFFINITY` para asignar nucleos 0, 1, 2 o 3 a instancias independientes (por ejemplo, una para el asistente de vision y otra para un clasificador de texto), evitando conflictos de recursos en una misma placa.
- Procesamiento de documentos en el borde: contexto de 32 768 tokens para resumir o extraer campos de contratos y facturas, incluido OCR de capturas, sin enviar datos a la nube.
- Evaluacion de modelos y control de calidad en produccion: `llama-bench` y `llama-perplexity` estan incluidos en `bin/` y con `bench.sh` se puede reproducir el perfil de rendimiento de la placa tras actualizaciones de firmware o del backend ggml-axera.
- Prototipado rapido con API compatible OpenAI: `llama-server` expone el endpoint de chat y permite insertar el modelo en aplicaciones existentes que usen el cliente de OpenAI sin adaptadores nuevos.

## Benchmarks y rendimiento

Rendimiento declarado por el autor en una placa AX8860P (4 nucleos NPU, 48 GiB CMM), modelo `qwen3.5-0.8b-q8_0.gguf`, build `4206a7744`, inferencia 100 % NPU:

| Modo | Prefill 512 (total) | Prefill 2048 (total) | Decode (total) | Decode por flujo |
|---|---|---|---|---|
| Pico 1 flujo (`llama-bench`, 4 nucleos) | 11 770 t/s | 17 741 t/s (4K: 14 915) | 177,1 t/s | 177,1 t/s (7,76 ms/step) |
| 1 flujo (`B=1`) | 5 990–6 427 t/s | 12 678–13 504 t/s | 128,9 t/s | 128,9 t/s |
| 2 flujos (`B=2`) | 8 717–9 787 t/s | 14 615–14 738 t/s | 227,1 t/s | 113,6 t/s |
| 4 flujos (`B=4`) | 11 209–12 891 t/s | 14 297–14 680 t/s | 412,2 t/s | 103,0 t/s |
| 8 flujos (`B=8`) | 13 323–14 233 t/s | 14 008–14 383 t/s | 753,1 t/s | 94,1 t/s |
| 8 flujos, KV largo (8x2048, 17,4K KV) | — | — | 375,3 t/s | 40,7–46,9 t/s |

| Metrica multimodal (`bus.jpg`, `--image-max-tokens 768`) | Valor |
|---|---|
| Codificacion ViT pura en NPU | 51,1 ms |
| Codificacion ViT de extremo a extremo | 57,6 ms |
| TTFT imagen-texto | 240,8 ms |
| Decode en generacion imagen-texto | 151,4 tok/s |

| Metrica de calidad | Valor |
|---|---|
| KLD medio en WikiText-2 (8-bit) | 0,0135 |

No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/CMM estimada: 2,06 GiB de CMM para el modelo 8-bit en modo MXFP8 (segun la model card, el repositorio ocupa 1,8 GB: 795 MiB de modelo y 198 MiB de proyector visual).
- GPU recomendada: no se trata de una ficha para GPU. El destino declarado es la NPU integrada de los SoC AX8860 y AX8860P, con 4 nucleos.
- Consumer GPU: no aplica; el paquete incluye binarios ARM64 especificos para AX8860/AX8860P (`llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench`, `llama-perplexity`).
- Opciones de despliegue: `run.sh` (script de un solo comando para servidor, 8 flujos concurrentes, vinculacion de nucleos y comandos CLI) y `bench.sh`. La API es compatible con OpenAI; los tags del Hub incluyen `endpoints_compatible`.
- Latencia y throughput declarados: 240,8 ms de TTFT en multimodal; 7,76 ms por paso por flujo a un flujo; 177,1 tok/s en el pico y 753,1 tok/s con 8 flujos; 10,62 ms por paso con 8 flujos.
- Dependencias: librerias de sistema preinstaladas (`/opt/lib`, `/soc/lib`). Los scripts descargados del Hub no traen permiso de ejecucion por defecto y se lanzan con `sh`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados comparativos frente a otras distribuciones cuantizadas de Qwen3.5-0.8B ni frente a modelos multimodales de borde, de modo que no es posible construir una comparativa numérica con datos verificados. Como referencia estructural:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-0.8B (base) | 772.845.888 (metadatos del Hub) | no disponible | safetensors (original) / no indicado | Apache-2.0 | Modelo base del que deriva esta ficha |
| AXERA-TECH/Qwen3.5-0.8B-AX8860-llama.cpp | 772.845.888 | 32 768 tokens (scripts) | GGUF q8_0 + mmproj BF16 | Apache-2.0 | Distribucion para NPU AX8860/AX8860P; rendimiento declarado solo en esa placa |

Los tags del Hub incluyen `base_model:quantized:Qwen/Qwen3.5-0.8B`, lo que indica una cuantizacion del modelo base, aunque la model card declara que los pesos del repositorio son de "alta fidelidad 8-bit" (no una cuantizacion de baja calidad).

## Limitaciones y advertencias

- Rendimiento declarado por el autor (datos de "temperatura estable" en placa): no son mediciones independentes ni se han reproducido; conviene validar el perfil en la propia placa y con el firmware del equipo.
- Cobertura idiomatica limitada: las etiquetas solo declaran chino e ingles; no hay evidencia en la informacion disponible sobre el rendimiento en castellano.
- No se documentan capacidades de razonamiento encadenado, uso de herramientas ni comportamiento de agentes; los datos publicados se centran en generacion de texto y vision.
- Tamaño reducido: con ~0,77 B de parametros es previsible un riesgo elevado de alucinacion y una precision menor en tareas complejas. No se aportan datos de benchmark academicos que sirvan para cuantificarlo.
- Dependencia fuerte de plataforma: los binarios solo son para ARM64 en AX8860/AX8860P; no se documenta funcionamiento en otras GPU/NPU ni un procedimiento de compilacion alternativo.
- Contorno de memoria: la model card indica 2,06 GiB de CMM y recomienda terminar con `Ctrl+C` (SIGINT) para liberar recursos de NPU y CMM; un parado brusco puede dejar recursos ocupados.
- Cuantizacion 8-bit: aunque el KLD de 0,0135 es bajo, no se documenta comparativa frente a BF16 en tareas de vision, por lo que la degradacion multimodal concreta es desconocida.
- Licencia: Apache-2.0 permitida para uso comercial segun la licencia de Qwen3.5-0.8B, pero con la obligacion de conservar avisos y texto de licencia; este detalle esta declarado en la informacion, aunque no se han revisado los ficheros LICENSE del repositorio.
- Los scripts descargados no son ejecutables por defecto; hay que invocarlos con `sh`.
- El contenido de la model card esta mayoritariamente en chino; conviene revisar los terminos en original para precision tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-0.8B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Pagina principal de AXERA-TECH en Hugging Face: no disponible
- Paper del modelo: no disponible
- Repositorio ggml-axera / codigo fuente del backend: no disponible
- Demo o documentacion adicional: no disponible
