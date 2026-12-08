# infosave/Qwen4-35B-A3B-cmf

## Resumen

Qwen4-35B-A3B-cmf es una distribucion cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario infosave en formato CMF (un contenedor de pesos propio del motor de inferencia cortiq, escrito en Rust). El modelo original es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, complementado por una tabla de embeddings n-gram de 20.500 millones de parametros y una cabeza de borrador para prediccion multi-token.

La relevancia de esta publicacion no esta en el modelo base, sino en el empaquetado: ofrece tres ficheros autonomos con distintos niveles de cuantizacion (q2tp, q4tp y q8_2f) que permiten ejecutar un MoE de 35B en tarjetas de consumo, incluyendo configuraciones de 8 y 6 GB de VRAM mediante offload de expertos a memoria del sistema. El motor cortiq no depende de Python ni de frameworks de ML, lo que simplifica el despliegue y reduce el peso del stack.

La model card documenta mediciones propias de velocidad y fidelidad (KL respecto a un forward en f32 sobre los pesos bf16 originales), lo que permite evaluar el compromiso entre calidad y memoria de cada variante. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura Qwen4) con Gated DeltaNet, hyper-connections y tabla de embeddings n-gram |
| Parametros totales | 35B (mas tabla n-gram de 20,5B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | Configurado para 1.048.576 tokens; limite por defecto del servidor `CMF_MAX_SEQ` de 32.768 tokens |
| Tipos de cuantizacion | q2tp, q4tp, q8_2f (con capas en f16 para hyper-connections, norms y routers) |
| Idiomas soportados | Ingles, ruso, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (contenedor propio de cortiq), con fichero `.mtp.cmf` opcional para la cabeza de borrador |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos sobre la arquitectura Qwen4, con 35B de parametros totales y unos 3B activos por token. Incorpora componentes Gated DeltaNet y hyper-connections, ademas de una tabla de embeddings n-gram de 20,5B de parametros y una cabeza de prediccion multi-token (draft head) que permite decodificacion especulativa. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La aportacion tecnica de esta publicacion es la cuantizacion por bloques diferenciada: en la variante q2tp, las proyecciones `gate_proj`/`up_proj` de los expertos enrutados y compartidos se guardan en q2tp, mientras que sus `down_proj` y la tabla n-gram se almacenan en q4tp; atencion, Gated DeltaNet, embeddings y `lm_head` van en q8_2f, y hyper-connections, norms y routers en f16. La variante q4tp sube expertos y tabla n-gram a q4tp, y q8_2f guarda todas las matrices en q8_2f. El motor cortiq soporta decodificacion especulativa cargando el fichero `.mtp.cmf`, que genera tres tokens por paso en decodificacion greedy.

## Capacidades

- Generacion de texto con cuatro niveles de razonamiento configurables (`xhigh`, `high`, `low`, `off`) mediante `reasoning_effort` o `--no-think`.
- Generacion de codigo: los ejemplos de la model card incluyen funciones Python y contextos de codigo.
- Razonamiento multi-paso con modo thinking y etiquetas think gestionadas por la plantilla de chat.
- Tool calling / function calling a traves del parametro `tools` en el endpoint `/v1/chat/completions`.
- Conversacion multi-turno con ventana de contexto configurable hasta 1.048.576 tokens (32.768 por defecto en el servidor).
- Capacidades multilingues limitadas a ingles, ruso y chino segun los metadatos.
- Decodificacion especulativa mediante la cabeza de borrador (tres tokens por paso en modo greedy).
- Servidor compatible con la API de OpenAI (chat completions, completions, models, healthz y dashboard web).

## Casos de uso

- Asistencia de programacion en local: el modelo genera funciones y parches de codigo en un portatil con GPU de 24 GB usando q2tp, sin depender de servicios en la nube ni de Python en el stack.
- Despliegue en estaciones de trabajo con GPU de consumo: con q2tp cabe en 12, 8 y hasta 6 GB de VRAM dejando expertos en memoria del sistema, lo que permite ejecutar un MoE de 35B en tarjetas como la RTX 4090 o inferiores.
- Servicio interno compatible con OpenAI: `cortiq serve` expone `/v1/chat/completions` con streaming y tool calling, de modo que clientes existentes (SDK de OpenAI, LangChain) apuntan a `base_url` local sin cambios de codigo.
- Procesamiento de documentos largos: la ventana configurable hasta 1.048.576 tokens permite analizar repositorios o expedientes extensos, ajustando `CMF_MAX_SEQ` segun la memoria disponible.
- Agentes con llamadas a funciones: el soporte de `tools` y los niveles de razonamiento permiten construir flujos de varios pasos donde el modelo decide que funcion invocar y con que argumentos.
- Evaluacion de cuantizaciones en investigacion: las tres variantes con KL medido frente a un forward f32 permiten estudiar el compromiso fidelidad/memoria en un MoE real sobre CUDA, Vulkan y Metal.
- Atencion al cliente multilingue (ingles, ruso, chino): conversaciones multi-turno con contexto largo en un servidor local sin coste por token.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si documenta mediciones de velocidad y fidelidad propias:

| Metrica | q2tp | q4tp | q8_2f |
|---|---|---|---|
| KL medio vs. forward f32 (bf16 original) | 0,43-0,74 | 0,09-0,13 | 0,04-0,06 |
| Decodificacion en L4 24 GB (CUDA) | 80-119 tok/s | 80-112 tok/s | no disponible |
| Lectura de prompt de 5.288 tokens (CUDA, L4) | 2,6 s | no disponible | no disponible |
| VRAM ocupada en L4 (CUDA) | 15,6 GB | no disponible | no disponible |
| Decodificacion en L4 (Vulkan) | 61-84 tok/s | no disponible | no disponible |
| Lectura de prompt 5.288 tokens (Vulkan) | 7,5 s | no disponible | no disponible |
| Decodificacion con 12 GB (CUDA) | 84-104 tok/s | no disponible | no disponible |
| Decodificacion con 8 GB (CUDA) | 54-73 tok/s | no disponible | no disponible |
| Decodificacion con 6 GB (CUDA) | 30-34 tok/s | no disponible | no disponible |
| Decodificacion con 12 GB (Vulkan) | 45-49 tok/s | no disponible | no disponible |
| Decodificacion con 8 GB (Vulkan) | 23-27 tok/s | no disponible | no disponible |
| MacBook Air M4 24 GB (Metal via wgpu) | 8-10 tok/s | no disponible | no disponible |

Como referencia, la model card indica que Qwen3.6-35B-A3B en q4tp sobre la misma L4 alcanza 72-88 tok/s, lee el mismo prompt en 3,7 s y ocupa 19,0 GB.

## Requisitos de hardware

- VRAM estimada: q2tp ocupa 15,6 GB en una L4 de 24 GB; funciona con 12, 8 y 6 GB dejando expertos en memoria del sistema. q4tp pesa 31,4 GB y q8_2f 56,5 GB en disco, por lo que requieren GPUs de mayor capacidad o particionado con offload.
- GPU recomendadas: NVIDIA L4 (medida oficial), A100/H100 para las variantes de mayor precision, RTX 4090 (24 GB) para q2tp y q4tp con margen.
- GPU de consumo: si, q2tp cabe en tarjetas de 12, 8 y 6 GB con rendimiento decreciente (84-104, 54-73 y 30-34 tok/s respectivamente en CUDA).
- Apple Silicon: MacBook Air M4 de 24 GB ejecuta q2tp a 8-10 tok/s mediante Metal a traves de wgpu.
- Opciones de despliegue: motor cortiq (CLI `cortiq run` y servidor `cortiq serve`) con backends CUDA, Vulkan, DX12 y Metal. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para el formato CMF.
- Latencia y throughput: ver tabla de benchmarks; la lectura de prompt de 5.288 tokens es de 2,6 s en CUDA y 7,5 s en Vulkan sobre L4.
- Perfil de cache de expertos: `CMF_QWEN_PROFILE=qwen4-35b-a3b.profile` precarga en la cache de la GPU los expertos mas usados cuando no caben todos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-cmf (q2tp) | 35B | ~3B | 1.048.576 (32.768 por defecto en servidor) | Apache 2.0 | CMF / cortiq | 80-119 tok/s en L4 CUDA, 15,6 GB |
| Qwen4-35B-A3B (original) | 35B | ~3B | 1.048.576 | Apache 2.0 | safetensors (bf16) | Pesos de referencia sin cuantizar |
| Qwen3.6-35B-A3B (q4tp) | 35B | ~3B | no disponible | no disponible | CMF / cortiq | 72-88 tok/s en L4 CUDA, 19,0 GB |

No se dispone de datos de benchmarks estandar que permitan comparar la calidad frente a alternativas de la misma categoria; la comparativa se limita a tamano, contexto, licencia y rendimiento medido en la model card.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; no hay informacion disponible al respecto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de error en tareas factuales.
- Cobertura idiomatica limitada a ingles, ruso y chino; no se garantiza un rendimiento adecuado en castellano.
- Las cuantizaciones agresivas degradan la fidelidad: q2tp presenta un KL medio de 0,43-0,74 frente al modelo original, lo que puede afectar a tareas sensibles a la precision.
- El contexto maximo real esta limitado por `CMF_MAX_SEQ` (32.768 por defecto) y por la memoria disponible, no por la configuracion teorica de 1.048.576 tokens.
- El formato CMF solo es compatible con el motor cortiq; no se puede cargar en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- El servidor `cortiq serve` no valida API key por defecto y escucha en todas las interfaces salvo que se indique `--host 127.0.0.1`; requiere proteccion adicional en produccion.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones del modelo Qwen4 original y de las dependencias del motor cortiq.
- La cabeza de borrador `.mtp.cmf` solo acelera la decodificacion greedy; sin ella el modelo funciona pero sin decodificacion especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor cortiq (CMF): https://github.com/infosave2007/cmf
