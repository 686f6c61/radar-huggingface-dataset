# loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-VL-32B-Instruct-GGUF`, en su variante cuantizada `Qwen3VL-32B-Instruct-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tune: es una reempaquetadura de inferencia orientada al runtime Loom de ROCm/hrx-system, pensada para ejecutarse en GPUs AMD Strix Halo (APUs con memoria unificada).

El valor del repositorio es de infraestructura, no de modelado: permite servir el modelo Qwen3-VL-32B-Instruct en hardware AMD mediante `loom-serve` o Lemonade, con una API compatible con OpenAI (`/v1/chat/completions`). El autor publica mediciones comparativas frente a llama.cpp ROCm en runners Strix Halo a 85 W, donde Loom destaca en prefill (hasta +47 % en documentos de 2k tokens) y queda ligeramente por debajo en decodificacion (-1 % a -20 % segun contexto).

Es relevante ahora porque documenta una via alternativa de inferencia para modelos de 32B en GPUs AMD de consumo/prosumer con memoria unificada, un nicho donde el soporte de runtimes suele ser limitado. Conviene senalar que el propio autor lo etiqueta como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas sin compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-VL-32B-Instruct, familia Qwen3-VL) |
| Parametros totales | 32B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el modelo base no se detalla |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica pesos: empaqueta el GGUF `Qwen3VL-32B-Instruct-Q4_K_M.gguf` del modelo base `Qwen/Qwen3-VL-32B-Instruct-GGUF`. La generacion se realizo con `loom-port` (commit `85a695125d`), compilado contra ROCm/hrx-system `cffb8e5e85`, y el autor indica explicitamente que se uso "el generador solo, sin LLM en el bucle". Por tanto, no hay datos de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO atribuibles a este repositorio; habria que consultar la model card del modelo base Qwen para esos detalles, que no estan incluidos en la informacion proporcionada.

La innovacion tecnica relevante es el propio runtime Loom sobre AMD: el paquete incluye kernels generados, un preset de memoria con `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico) y la opcion `completion_spin_ns=4294967295` para espera activa de finalizacion en GPU. Segun la tabla de caracteristicas, la decodificacion especulativa no aplica (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto), el razonamiento/thinking no aplica y la entrada de imagen no esta soportada por Loom aunque el modelo upstream si la tenga.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion con una concurrencia de 1 peticion simultanea.
- Limite de salida de 4.096 tokens (valor `max_tokens` del preset).
- Tool calling / function calling: no determinado en la model card ("not determined").
- Razonamiento / thinking mode: no aplica en este empaquetado.
- Entrada de imagen: no soportada por Loom (el modelo base Qwen3-VL si la tiene, pero este paquete no la expone).
- Entrada/salida de audio: no aplica.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa: no aplica.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Servir un LLM de 32B en un equipo con APU AMD Strix Halo: el paquete esta disenado para `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`, de modo que un unico equipo con memoria unificada puede alojar el GGUF Q4_K_M y exponer una API OpenAI local sin GPU NVIDIA.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 211,2 tok/s en prompts de 32k (frente a llama.cpp ROCm), es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no deben salir de la maquina.
- Evaluacion comparativa de runtimes en AMD: el repositorio incluye metodologia reproducible (mismo GGUF, mismo runner, mismos prompts) y enlaces a runs de DevLab Dispatch, util para ingenieros que comparan Loom frente a llama.cpp ROCm en Strix Halo.
- Integracion en Lemonade como backend local: mediante `lemonade pull loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom` se puede incorporar el modelo a un servidor local de chat, una vez que la version publicada de hrx-loom incluya la revision necesaria.
- Asistente de chat de un solo usuario en estacion de trabajo: con 1 peticion concurrente y 11,1 tok/s de decodificacion en prompt corto, encaja en un flujo interactivo individual mas que en un servicio multiusuario.
- Prototipado de pipelines con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar codigo cliente existente a `http://127.0.0.1:8080` sin reescribir la capa de integracion.
- Banco de pruebas de cuantizacion Q4_K_M en AMD: util para medir latencia y throughput reales de un 32B en Q4_K_M sobre memoria unificada antes de decidir el despliegue definitivo.

## Benchmarks y rendimiento

El autor publica mediciones de throughput de Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts (mediana de 3 sesiones, medida el 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,1 | -1 % |
| Decode tok/s, contexto 2k | 10,5 | -4 % |
| Decode tok/s, contexto 32k | 6,3 | -20 % |
| Prefill tok/s, documento 1k | 415,9 | +40 % |
| Prefill tok/s, documento 2k | 436,2 | +47 % |
| Prefill tok/s, documento 8k | 368,6 | +34 % |
| Prefill tok/s, documento 16k | 298,5 | +22 % |
| Prefill tok/s, documento 32k | 211,2 | +7 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La seccion de correccion de la model card muestra el resultado "sin evidencia" para las puertas `kernel_tests`, `golden`, `compare` y `kl`, lo que significa que la equivalencia numerica frente a la referencia de llama.cpp no esta verificada en este paquete.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 32B, lo que en la practica ronda los 19-20 GB de pesos, aunque el autor no publica la cifra. En Strix Halo la memoria es unificada y se reserva con `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun los runners DevLab Dispatch empleados (X2-LA03-S02-D01).
- GPU NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (hrx-loom, compilado desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom`); tambien `loom-fetch` para descargar el paquete. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: 11,1 tok/s de decode en prompt corto, 6,3 tok/s en contexto de 32k y prefill entre 211,2 y 436,2 tok/s segun longitud, medidos a 85 W en Strix Halo.
- Limitacion de concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Qwen3-VL-32B-Instruct-loom (este) | 32B (Q4_K_M) | 40.960 tokens | 11,1 tok/s decode corto; prefill 415,9 tok/s en 1k (Strix Halo) | MIT | Hugging Face, runtime Loom (draft) |
| Qwen/Qwen3-VL-32B-Instruct-GGUF (base) | 32B | no disponible | no disponible | MIT (segun este repo) | Hugging Face |
| llama.cpp ROCm `b1412` con el mismo GGUF | 32B | 65.536 en la configuracion medida (`-c 65536`) | Base de comparacion: Loom queda entre -20 % y +47 % segun metrica | MIT (del modelo) | Compilacion local |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria (por ejemplo, otros VLM de 32B) en calidad o rendimiento.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Sin soporte de imagen: aunque el modelo base Qwen3-VL es multimodal, este paquete no expone entrada de imagen.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens, lo que restringe el uso en produccion multiusuario.
- Tool calling y muestreo sin determinar: no se puede asumir su funcionamiento en integraciones que dependan de function calling.
- Rendimiento en contexto largo: la decodificacion cae a 6,3 tok/s con 32k tokens de contexto y queda un 20 % por debajo de llama.cpp en esa fila.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en este repositorio; son los del modelo base Qwen3-VL-32B-Instruct, no evaluados aqui.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue desde esta ficha.
- Licencia MIT declarada en el repositorio, pero conviene verificar las condiciones del modelo base Qwen3-VL-32B-Instruct antes de uso comercial.
- Repositorio de 0,0 GB y solo 142 descargas: el paquete puede no incluir los pesos completos y descargarse bajo demanda mediante `loom-fetch`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50635983580
