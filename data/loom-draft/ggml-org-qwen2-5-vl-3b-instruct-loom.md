# loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom

## Resumen

`loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/Qwen2.5-VL-3B-Instruct-GGUF`, en concreto la cuantizacion Q4_K_M. El modelo subyacente es Qwen2.5-VL-3B-Instruct, un modelo multimodal de vision y lenguaje de 3.000 millones de parametros desarrollado por Alibaba Qwen, aqui empaquetado para ejecutarse sobre el runtime Loom de ROCm/hrx-system en GPUs AMD.

El paquete lo publica el usuario `loom-draft` mediante la herramienta `loom-port`, sin intervencion de un LLM en el bucle. Su relevancia radica en que permite servir un modelo vision-lenguaje de 3B en hardware AMD Strix Halo con una API compatible con OpenAI, y el autor publica mediciones comparativas frente a llama.cpp ROCm en el mismo equipo. Es un paquete en estado de borrador (draft runtime): requiere una revision concreta de `hrx-loom` que no esta incluida en la version 0.3.0 publicada.

Conviene senalar que la integracion actual de Loom no soporta entrada de imagen, por lo que, pese a que el modelo base es multimodal, este paquete solo expone el pipeline de texto. El repositorio ocupa 0,0 GB y registra 113 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL), empaquetado como programa Loom |
| Parametros totales | 3B (modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom` + `model.json`), derivado de GGUF Q4_K_M |
| Modelo base | ggml-org/Qwen2.5-VL-3B-Instruct-GGUF |
| Pipeline | image-text-to-text (segun metadatos de HF) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-VL-3B-Instruct, un transformer multimodal de la familia Qwen2.5-VL de Alibaba Qwen, con 3.000 millones de parametros en configuracion densa. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron etapas de RLHF o DPO; estos datos corresponden a la model card original de Qwen y no se incluyen en el paquete Loom.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: `loom-port` (commit `85a695125d`) genera programas `.loom` y una tarjeta `model.json` a partir del GGUF sin modificar, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports del runtime. El paquete se sirve con `loom-serve`, que expone un endpoint compatible con OpenAI en `/v1/chat/completions`. El autor advierte que la version publicada hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, y que es necesario compilar `loom-serve` desde el mismo commit de loom-port.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- El modelo base Qwen2.5-VL-3B-Instruct soporta entrada de imagen, pero Loom no la implementa en este paquete: la fila `image input` figura como no soportada.
- Tool calling: no aplicable segun la tarjeta del paquete.
- Razonamiento / thinking mode: no aplicable.
- Decodificacion especulativa: no aplicable (el GGUF no tiene cabeza MTP ni hay drafter publicado para este modelo exacto).
- Entrada y salida de audio: no aplicable.
- Concurrencia limitada a 1 peticion simultanea.
- Multilingue: no se especifican idiomas en la informacion disponible.

## Casos de uso

- Servicio de chat de texto en GPU AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI, de modo que se puede integrar en aplicaciones existentes cambiando unicamente la URL base y el nombre del modelo, con 40.960 tokens de contexto por peticion.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir, extraer datos o responder preguntas sobre documentos extensos sin fragmentar el contexto, con un throughput de prefill medido de 1.578 tok/s a 32k tokens.
- Prototipado y evaluacion de modelos Qwen2.5-VL en hardware ROCm: util para equipos que quieren medir el rendimiento de Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo equipo, con datos publicados de comparacion.
- Asistente de texto embebido en aplicaciones de escritorio o servidores locales: al ser un modelo de 3B en Q4_K_M, cabe en memoria unificada de APUs y permite despliegue sin GPU dedicada de gran tamano.
- Generacion de codigo y texto tecnico en entornos sin conexion: el modelo base Qwen2.5-VL-3B-Instruct esta orientado a instrucciones generales y codigo; el paquete permite servirlo en local sin depender de APIs externas.
- Banco de pruebas de infraestructura de inferencia: el autor publica metodologia reproducible (DevLab Dispatch, 85 W, 6 sesiones) y resultados de decode y prefill, lo que sirve para validar configuraciones de `completion_spin_ns` y `pool_backing` en despliegues ROCm.
- Nota: los casos que requieran vision (descripcion de imagenes, OCR, VQA) no son viables con este paquete, ya que Loom no soporta entrada de imagen en la version documentada.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. Valores en tokens por segundo:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 96,5 | +5 % |
| Decode, contexto 2k | 91,4 | +4 % |
| Decode, contexto 32k | no medido | no medido |
| Prefill, documento 1k | 4.187,1 | +50 % |
| Prefill, documento 2k | 4.028,9 | +44 % |
| Prefill, documento 8k | 3.177,6 | +32 % |
| Prefill, documento 16k | 2.387,2 | +17 % |
| Prefill, documento 32k | 1.578,0 | +3 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 6 sesiones, con 3 muestras para prefill 8k y 4 para decode 2k; Loom servido con espera activa (`completion_spin_ns=4294967295`); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. El roofline no se calculo.

En cuanto a correctitud, la tarjeta marca como "no evidence" las puertas `kernel_tests`, `golden`, `compare` y `kl`, es decir, no hay evidencia publicada de validacion frente a la referencia de llama.cpp.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 3B, lo que en la practica ronda los 2-3 GB de pesos mas el coste del contexto (hasta 40.960 tokens).
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU NVIDIA o consumer GPU dedicadas: no documentada en este paquete; el runtime es ROCm/hrx-system.
- Despliegue: `lemonade pull loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom` (segun la tarjeta, aun no funcional con la version publicada) o `loom-fetch` + `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`.
- Compilacion requerida: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `85a695125d` de loom-port.
- Latencia y throughput: decode 96,5 tok/s en prompt corto y 91,4 tok/s con 2k de contexto; prefill de 4.187,1 tok/s a 1k y 1.578,0 tok/s a 32k, en Strix Halo a 85 W.
- vLLM, llama.cpp, Ollama o TGI: no aplican a este paquete, que usa el runtime Loom; el GGUF original de ggml-org si es utilizable en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom | 3B | 40.960 | Loom (desde GGUF Q4_K_M) | MIT | Runtime Loom en AMD Strix Halo, solo texto |
| ggml-org/Qwen2.5-VL-3B-Instruct-GGUF | 3B | no disponible en la informacion | GGUF | MIT (heredada) | Checkpoint de origen, sin empaquetar |
| Qwen2.5-VL-3B-Instruct (original) | 3B | no disponible en la informacion | safetensors | MIT | Modelo base multimodal completo, con vision |
| llama.cpp ROCm (b1412) sobre el mismo GGUF | 3B | 65.536 configurado (`-c 65536`) | GGUF | MIT | Referencia de rendimiento: hasta 50 % mas lento en prefill 1k |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks frente a otros modelos de 3B en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con loom-port `85a695125d` y no los sirven hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin soporte de imagen: aunque el modelo base es Qwen2.5-VL, Loom no implementa entrada de imagen en este paquete.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay validacion publicada frente a la referencia de llama.cpp.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Salida maxima de 4.096 tokens por peticion, inferior a la ventana de contexto de 40.960 tokens.
- Sin decodificacion especulativa: el GGUF no tiene cabeza MTP ni drafter publicado para este modelo.
- Rendimiento medido en un unico tipo de hardware (AMD Strix Halo a 85 W); no hay datos para otras GPU.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son inherentes a un modelo de 3B.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue sin verificar.
- Licencia MIT heredada del modelo base; conviene revisar las condiciones de la model card original de Qwen para uso comercial.
- El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face, lo que puede indicar que los artefactos no estan incluidos o que el tamano no se ha calculado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-VL-3B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50558919191
- Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y Loom (marca de ropa), sin relacion con este modelo.
