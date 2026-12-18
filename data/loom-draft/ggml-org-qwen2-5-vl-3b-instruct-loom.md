# loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom

## Resumen

`loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/Qwen2.5-VL-3B-Instruct-GGUF`, en su variante `Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se distribuye con licencia MIT. No es un modelo entrenado desde cero: es una reempaquetado del modelo base Qwen2.5-VL-3B-Instruct de 3.000 millones de parametros, con arquitectura transformer multimodal (texto e imagen) y una ventana de contexto de 40.960 tokens por peticion en esta configuracion.

Su relevancia es de infraestructura mas que de modelado: permite servir el modelo en GPUs AMD mediante el runtime Loom (`loom-serve` del proyecto ROCm/hrx-system) y el servidor Lemonade, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete incluye mediciones de rendimiento frente a llama.cpp ROCm en hardware AMD Strix Halo, con mejoras de entre el 1 % y el 46 % segun la fase (prefill o decode).

Advertencia importante: se trata de un runtime en borrador. Los programas se generaron con `loom-port` en el commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e`, y las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlos; es necesario compilar `loom-serve` desde ese mismo commit. Ademas, en esta variante Loom no soporta entrada de imagen, aunque el modelo upstream si la tiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL), empaquetado como programa Loom sobre GGUF |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado en programas `.loom` + `model.json` |
| Modelo base | ggml-org/Qwen2.5-VL-3B-Instruct-GGUF |
| Pipeline | image-text-to-text (segun metadatos de Hugging Face; la entrada de imagen no esta soportada por Loom en esta variante) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-VL-3B-Instruct, un transformer multimodal de 3.000 millones de parametros de la familia Qwen2.5-VL, capaz de procesar texto e imagenes. Este paquete no modifica los pesos: toma el GGUF `Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf` de `ggml-org` y lo traduce a programas `.loom` mediante la herramienta `loom-port` (generador automatico, sin LLM en el bucle, segun la model card). El resultado se sirve con el runtime Loom de ROCm/hrx-system, que ejecuta los kernels generados sobre GPU AMD.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO: esa informacion no aparece en la documentacion proporcionada. Tampoco hay innovaciones tecnicas propias de este paquete mas alla del propio formato de compilacion a Loom y de las opciones de ejecucion (`completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado). La decodificacion especulativa no esta disponible: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen2.5-VL-3B-Instruct.
- Procesamiento de contexto largo: hasta 40.960 tokens por peticion.
- Capacidad multimodal de imagen: el modelo upstream la tiene, pero Loom no la soporta en esta variante (marcado como no soportado en la tabla de features).
- Tool calling / function calling: no aplicable en esta variante.
- Modo de razonamiento o thinking: no aplicable; no se exponen etiquetas think.
- Razonamiento multi-paso y agentes: no documentado; sin soporte explicito de tool calling.
- Decodificacion especulativa: no aplicable.
- Entrada o salida de audio: no aplicable.
- Multilingue: no disponible (los idiomas no estan declarados en los metadatos).
- Muestreo: estado no determinado en la model card.

## Casos de uso

- Servicio de chat en GPU AMD: desplegar un endpoint compatible con OpenAI en hardware AMD (por ejemplo, Strix Halo) usando `loom-serve` o Lemonade, aprovechando que el paquete ya incluye los programas `.loom` compilados y un preset de ejecucion.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 1.562 tokens/s en prompts de 32k, es adecuado para resumir o extraer informacion de documentos extensos en una maquina de escritorio con GPU AMD.
- Evaluacion comparativa de runtimes: el paquete incluye benchmarks frente a llama.cpp ROCm en el mismo GGUF y el mismo runner, por lo que sirve como caso de prueba reproducible para medir el rendimiento de Loom en Strix Halo.
- Prototipado de integraciones OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y SDK existentes de OpenAI sin cambiar el codigo de la aplicacion, util para pruebas de integracion en entornos AMD.
- Despliegue de un solo flujo con memoria fija: con `--pool_backing=fixed` y una sola peticion concurrente, encaja en escenarios de inferencia determinista donde se quiere reservar memoria por adelantado y evitar crecimiento elastico.
- Base para portar modelos Qwen2.5-VL a Loom: el flujo `loom-port` documentado en la model card sirve de referencia para generar paquetes Loom de otros checkpoints GGUF de la misma familia.
- Inferencia de bajo consumo en equipos de desarrollo: el limite de 85 W usado en las mediciones de Strix Halo indica un perfil de consumo moderado adecuado para estaciones de trabajo o portatiles con GPU integrada AMD.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, realizadas el 2026-12-17 en runners AMD DevLab Dispatch Strix Halo (X2-LA03-S03-D08) con limite de potencia de 85 W, comparando Loom (con espera activa) frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo runner y mismos prompts. Los valores son la mediana de 6 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 95,4 | +6 % | no calculado |
| Decode tok/s, contexto 2k | 91,0 | +4 % | no calculado |
| Decode tok/s, contexto 32k | no medido | no medido | no calculado |
| Prefill tok/s, documento 1k | 4.100,1 | +46 % | no calculado |
| Prefill tok/s, documento 2k | 3.867,1 | +38 % | no calculado |
| Prefill tok/s, documento 8k | 3.091,4 | +27 % | no calculado |
| Prefill tok/s, documento 16k | 2.342,2 | +14 % | no calculado |
| Prefill tok/s, documento 32k | 1.562,0 | +1 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no calculado |

Notas de metodologia relevantes: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; no hubo barrido de ajuste en ninguno de los dos motores; el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es un Q4_K_M de un modelo de 3.000 millones de parametros, lo que en la practica implica un peso en torno a 2 GB, pero la model card no publica cifras de memoria.
- GPU recomendadas: las mediciones se hicieron en AMD Strix Halo (GPU integrada de AMD, runner DevLab Dispatch). No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: el perfil de 85 W y el formato Q4_K_M sugieren que cabe en GPU integradas AMD de gama alta; no hay confirmacion para GPUs consumer NVIDIA en la informacion disponible.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom`). Requiere compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas.
- Latencia y throughput: decode de 95,4 tokens/s con prompt corto y 91,0 tokens/s con contexto de 2k; prefill entre 4.100,1 tokens/s (1k) y 1.562,0 tokens/s (32k). Sin datos de latencia por peticion.
- Concurrencia: 1 peticion concurrente en el preset incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom | 3B | 40.960 tokens | Loom sobre GGUF Q4_K_M | MIT | Runtime en borrador; sin entrada de imagen en Loom |
| ggml-org/Qwen2.5-VL-3B-Instruct-GGUF | 3B | no disponible en la informacion | GGUF | MIT (heredada del modelo base) | Modelo base del paquete; soporta imagen |
| Qwen2.5-VL-3B-Instruct (original) | 3B | no disponible en la informacion | safetensors (formato habitual de Qwen) | MIT | Modelo upstream; multimodal texto-imagen |

No se dispone de datos de rendimiento de calidad para comparar con alternativas de la misma categoria. La unica comparativa cuantitativa publicada es de rendimiento de inferencia frente a llama.cpp ROCm con el mismo GGUF.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` en el commit `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit.
- Sin soporte de imagen en Loom: aunque el modelo base es multimodal, esta variante no acepta imagenes, lo que elimina el caso de uso principal de Qwen2.5-VL.
- Sin tool calling ni modo de razonamiento: no apto para flujos de agentes que dependan de function calling.
- Concurrencia limitada a 1 peticion: no adecuado para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Sin evidencia de correccion: las puertas de calidad `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card, por lo que no hay verificacion publicada de que los kernels generados reproduzcan fielmente la salida de llama.cpp.
- Decodificacion especulativa no disponible: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Muestreo no determinado: el comportamiento de parametros de muestreo no esta documentado.
- Sesgos y alucinaciones: no hay informacion especifica en la documentacion proporcionada; son riesgos inherentes al modelo base Qwen2.5-VL-3B-Instruct.
- Idiomas: no declarados en los metadatos; no se puede confirmar cobertura multilingue.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-VL-3B-Instruct y del checkpoint GGUF de origen.
- Hardware: las mediciones solo cubren AMD Strix Halo a 85 W; el rendimiento en otras GPU AMD o NVIDIA no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-VL-3B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50087259348): https://github.com/loom-fun/loom-port/actions/runs/50087259348
- `info.json` con throughput y fuentes de medida: https://huggingface.co/loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom/blob/main/info.json
