# FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF

## Resumen

Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario FreedomAISVR para su uso con llama.cpp. No se trata de un modelo nuevo, sino de una conversion del checkpoint original en bf16 a un esquema mixto MXFP4_MOE que reduce el peso de 113,6 GB a 42,44 GB, manteniendo los tensores de expertos en 4 bits (MXFP4) y el resto de pesos en Q8_0 o F32. El modelo base es un transformer disperso de tipo mixture-of-experts (MoE) con arquitectura `qwen4exp`, 56.376 millones de parametros residentes (35B con 3B activados, mas 20B de embeddings n-gram y 2B de cabezas MTP) y capacidades multimodales de imagen-texto.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante offload parcial de expertos a CPU. El autor documenta una prueba real en una RTX 5060 Ti de 16 GB con un Ryzen 7 5700X y 64 GB de DDR4, alcanzando 16,5 tokens por segundo en generacion con `-ncmoe 36`. Incluye ademas la cabeza MTP para decodificacion especulativa y un proyector de vision separado en F16.

La licencia Apache-2.0 del modelo base se mantiene en esta cuantizacion, lo que facilita su adopcion comercial. El modelo soporta ingles y chino, con modo de razonamiento activado por defecto mediante la variable `effort` de su plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE disperso con vision) |
| Parametros totales | 56.376.690.560 (~56,4B residentes; 35B nominales con 3B activados, mas 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B (por token, segun model card del autor) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos usan `-c 2048` a `-c 32768`) |
| Tipos de cuantizacion | MXFP4_MOE (6,0207 BPW); expertos en MXFP4, resto en Q8_0 y F32; proyector de vision en F16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), 912 tensores en el archivo de texto |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 41 capas que contienen tensores de expertos enrutables (`ffn_up_exps`, `ffn_gate_exps`, `ffn_down_exps`), lo que da 123 tensores de expertos en total. La arquitectura interna se identifica como `qwen4exp` en llama.cpp. Ademas de los expertos, el modelo incorpora una cabeza de prediccion multi-token (MTP) con 6 tensores `blk.40.nextn.*`, que permite decodificacion especulativa, y un proyector de vision separado con arquitectura `clip` y proyector `qwen3vl_merger` de 27 bloques.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La cuantizacion se genero en dos pasos: primero una conversion de bf16 a Q8_0 mediante `convert_hf_to_gguf.py`, y despues una requantizacion a MXFP4_MOE con `llama-quantize --allow-requantize`, usando el commit `c3e91d61` de llama.cpp (2026-12-04). El autor reconoce que este doble paso introduce una perdida de aproximadamente 0,2% de perplejidad respecto a una conversion directa desde bf16.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo de pensamiento activado por defecto, controlable mediante la variable `effort` de la plantilla de chat (etiquetas think).
- Comprension de imagenes mediante el proyector `mmproj-qwen4-35b-a3b-f16.gguf` (pipeline image-text-to-text).
- Decodificacion especulativa mediante la cabeza MTP incluida (`--spec-type draft-mtp`).
- Soporte de plantillas Jinja (`--jinja`) para formateo de chat y control de parametros.
- Compatibilidad con endpoints de servidor mediante `llama-server`.
- Capacidad de ejecucion con offload parcial de expertos a CPU (`-ncmoe`), lo que permite desplegarlo en GPUs de 16 GB.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local con vision: el modelo puede describir imagenes y mantener conversaciones multi-turno en una estacion de trabajo con GPU de 16 GB usando `llama-mtmd-cli` con el proyector F16 y offload de expertos a CPU.
- Procesamiento de documentos con imagenes en ingles y chino: digitalizacion y descripcion de capturas, diagramas o formularios escaneados en entornos donde no se quiere enviar datos a la nube, gracias a su pipeline image-text-to-text.
- Razonamiento asistido con modo thinking: tareas de analisis que requieren cadena de pensamiento, activando o desactivando el modo `effort` segun la latencia deseada.
- Servicio de inferencia local autoalojado: despliegue con `llama-server` en `127.0.0.1:8080` con contexto de 32K para integrarse en aplicaciones internas mediante API compatible con OpenAI.
- Prototipado de agentes con decodificacion especulativa: uso de la cabeza MTP (`--spec-type draft-mtp --spec-draft-n-max 3`) para acelerar la generacion en flujos iterativos donde la latencia importa.
- Investigacion sobre cuantizacion MoE: el archivo sirve como referencia reproducible para estudiar el impacto de MXFP4 en expertos frente a Q8_0, con el script de construccion documentado paso a paso.
- Educacion y demostraciones offline: ejecucion en un equipo de sobremesa con 64 GB de RAM y una GPU consumer para ensenar el funcionamiento de modelos MoE multimodales sin depender de servicios externos.

## Benchmarks y rendimiento

El autor solo publica una prueba de humo (smoke test) en su propia maquina, no un benchmark formal:

| Metrica | Valor | Entorno |
|---|---|---|
| Prompt processing | 10,9 t/s | RTX 5060 Ti 16 GB, Ryzen 7 5700X, 64 GB DDR4-3800, `-ngl 99 -ncmoe 36 -c 2048` |
| Generacion | 16,5 t/s | Mismo entorno |
| Salida | Codigo 0, texto coherente, thinking activado | Mismo entorno |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB es el minimo practico documentado, con `-ncmoe` alrededor de 36 para volcar parte de los expertos a RAM. El archivo de texto pesa 42,44 GB, por lo que no cabe integro en GPUs de consumo.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor); 24 GB o mas (por ejemplo RTX 4090) para mejor equilibrio entre expertos en GPU y ancho de banda de RAM; 48 GB o memoria unificada para mantener el modelo completamente residente.
- Cabe en GPU consumer solo con offload de expertos a CPU; no es un archivo nativo para 16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), llama-cpp-python (con `n_cpu_moe` en builds recientes). No se documenta soporte de vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: 16,5 t/s de generacion y 10,9 t/s de prompt en el entorno medido. El rendimiento en decodificacion MoE esta limitado por el ancho de banda de memoria; valores bajos de `-ncmoe` pueden provocar desbordamiento de VRAM y caidas bruscas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original, bf16) | ~56,4B residentes, 3B activos | No disponible | Apache-2.0 | safetensors | Fuente de esta cuantizacion; 113,6 GB |
| Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF (esta ficha) | ~56,4B residentes, 3B activos | No disponible | Apache-2.0 | GGUF MXFP4_MOE | 42,44 GB; ejecutable en 16 GB con offload |
| Otras cuantizaciones GGUF del mismo modelo base | ~56,4B residentes | No disponible | Apache-2.0 | GGUF (Q8_0, K-quants) | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos comparables de otros desarrolladores en la documentacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion en dos generaciones: se requantizo desde un intermedio Q8_0 en lugar de bf16 directamente, con una perdida estimada de ~0,2% de perplejidad. Una conversion directa desde bf16 seria marginalmente mejor.
- MXFP4 es un formato de 4 bits con perdida: la calidad es inferior a Q8_0 y a un buen K-quant de 5-6 bits en tensores no expertos. Es un compromiso tamano/velocidad, no una mejora.
- La arquitectura `qwen4exp` exige una version reciente de llama.cpp; builds antiguos rechazaran cargar los archivos.
- La vision requiere el archivo `mmproj`; sin `--mmproj` el modelo es solo texto.
- Un tensor no pudo cuantizarse a MXFP4 y conserva mayor precision (comportamiento esperado de llama.cpp, registrado en la cuantizacion).
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez en la informacion proporcionada.
- El rendimiento depende fuertemente del hardware y de `-ncmoe`; valores mal ajustados pueden degradar la velocidad sin aviso claro.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/FreedomAISVR
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs o demos.
