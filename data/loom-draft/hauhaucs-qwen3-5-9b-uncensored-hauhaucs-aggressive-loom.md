# loom-draft/HauhauCS-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

`loom-draft/HauhauCS-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF `Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`, publicado por el usuario HauhauCS. No es un modelo entrenado desde cero: es un artefacto de empaquetado que traduce un GGUF ya existente a un formato ejecutable por el runtime `loom-serve` de ROCm/hrx-system, orientado específicamente a aceleradores AMD Strix Halo.

El paquete está pensado para servir el modelo vía una API compatible con OpenAI (`/v1/chat/completions`) sobre GPUs AMD, con un preset de inferencia preconfigurado (contexto de 40.960 tokens, 4.096 tokens máximos de salida, una petición concurrente). Su relevancia radica en que permite ejecutar un modelo de 9B cuantizado en Q4_K_M en hardware AMD Strix Halo con un rendimiento de decodificación de ~39 tok/s y de prefill de hasta ~1.552 tok/s en documentos de 2k tokens, comparable o ligeramente superior a llama.cpp ROCm en el mismo hardware.

El modelo base pertenece a la familia Qwen3.5 (9B) y ha sido ajustado por HauhauCS con un fin declarado de "uncensored" y un estilo "aggressive", lo que implica que se ha reducido o eliminado el filtrado de contenido del modelo original. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, 9B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`) generado desde GGUF Q4_K_M |

## Arquitectura y entrenamiento

El artefacto publicado no contiene informacion sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens vistos ni la composicion del dataset del modelo base. Lo unico verificable es que se trata de un modelo de la familia Qwen3.5 con 9.000 millones de parametros, cuantizado a Q4_K_M en formato GGUF y posteriormente ajustado (finetune) por HauhauCS bajo la variante "Uncensored-HauhauCS-Aggressive". No se documenta si ese ajuste empleo RLHF, DPO, SFT u otra tecnica, ni que datos se usaron.

La innovacion tecnica del repositorio no esta en el modelo sino en el runtime: `loom-port` (commit `85a695125d`) compila el GGUF a programas `.loom` ejecutables por `loom-serve` sobre ROCm/hrx-system (`cffb8e5e85`). El preset habilita espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). Se trata de un runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas y es necesario compilar `loom-serve` desde el commit indicado.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens (limite del preset).
- Concurrencia limitada a una peticion simultanea.
- Tool calling: estado no determinado en la documentacion del paquete.
- Razonamiento / modo thinking: estado no determinado; el paquete no declara soporte explicito.
- Entrada de imagen: no soportada por Loom, aunque el modelo base upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Multilingue: no se documenta que idiomas soporta el modelo base.
- Ajuste "uncensored": el modelo base ha sido modificado para reducir el filtrado de contenido, lo que amplia el rango de respuestas pero elimina salvaguardas.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta optimizado para ejecutarse en GPUs integradas Strix Halo con ROCm, ofreciendo ~39 tok/s de decodificacion y hasta ~1.552 tok/s de prefill en documentos de 2k tokens, lo que lo hace adecuado para asistentes locales en equipos con este tipo de acelerador.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre documentos extensos (contratos, informes, articulos) en una sola pasada, siempre que el documento quepa en ese limite.
- Chat conversacional multi-turno: la API compatible con OpenAI permite integrarlo en aplicaciones de chat existentes sin reescribir el cliente; el limite de una peticion concurrente lo restringe a uso personal o de baja concurrencia.
- Generacion de contenido sin filtros editoriales: al tratarse de una variante "uncensored", puede emplearse en tareas creativas o de analisis donde el modelo original rechazaria ciertos temas; requiere supervision humana por la ausencia de salvaguardas.
- Prototipado de pipelines de IA generativa: sirve como backend local para probar prompts, cadenas de razonamiento o integraciones con herramientas antes de pasar a un modelo mayor o a un servicio en la nube.
- Evaluacion comparativa de runtimes: el paquete incluye datos de rendimiento frente a llama.cpp ROCm en el mismo hardware, por lo que es util para validar el rendimiento de `loom-serve` en Strix Halo antes de adoptarlo en produccion.
- Despliegue en entornos sin acceso a la nube: al ejecutarse localmente sobre AMD, permite mantener los datos en el equipo, algo relevante para datos sensibles o entornos aislados.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento de Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre AMD Strix Halo (DevLab Dispatch, limite de 85 W), con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,8 | +1 % |
| Decode tok/s, contexto 2k | 39,0 | +1 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1542,3 | +46 % |
| Prefill tok/s, documento 2k | 1551,9 | +41 % |
| Prefill tok/s, documento 8k | 1473,3 | +33 % |
| Prefill tok/s, documento 16k | 1319,3 | +23 % |
| Prefill tok/s, documento 32k | 1030,6 | +6 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplicable | No aplicable |

Los valores son la mediana de 3 sesiones (mediana de 4 muestras para decode_2k; una muestra para el resto). No se realizo barrido de ajuste en ninguno de los dos motores. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medicion realizada el 2026-12-20 en un runner AMD Strix Halo (X2-LA03-S02-D02) con Linux.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la documentacion, es decir, no hay evidencia publicada de que la salida de Loom coincida con la referencia de llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; un modelo de 9B en Q4_K_M ocupa aproximadamente 5-6 GB de pesos, pero el paquete no declara el consumo exacto del preset.
- GPU objetivo: AMD Strix Halo (GPU integrada AMD, con ROCm). El paquete esta etiquetado con `strix-halo` y las mediciones se realizaron en runners AMD DevLab Dispatch Strix Halo a 85 W.
- Compatibilidad con GPU consumer NVIDIA (RTX 4090, etc.): no disponible; el runtime Loom esta orientado a AMD (`amdgpu://`).
- Opciones de despliegue: `loom-serve` (via `hrx-loom[hf]==0.3.0` o compilado desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull loom-draft/HauhauCS-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-loom`), aunque la documentacion advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.
- Latencia y throughput: decodificacion de ~39 tok/s en prompt corto y ~32,5 tok/s a 32k de contexto; prefill de ~1.542 tok/s en 1k y ~1.031 tok/s en 32k, segun las mediciones del autor en Strix Halo.
- Concurrencia: 1 peticion simultanea en el preset publicado.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con otros modelos de la misma categoria, ya que la informacion proporcionada no incluye resultados de calidad ni especificaciones detalladas del modelo base. A modo orientativo:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HauhauCS-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-loom (este) | 9B | 40.960 (preset Loom) | ~39 tok/s decode, ~1.552 tok/s prefill en Strix Halo | MIT | Paquete Loom en HF |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive (base) | 9B | No disponible | No disponible | MIT (segun el paquete) | GGUF en HF |
| Qwen3.5-9B (familia original) | 9B | No disponible | No disponible | No disponible | No disponible |

Los datos de rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas `.loom` se generaron con un commit concreto de `loom-port` y no son servibles por las versiones publicadas de hrx-loom 0.3.0 ni por Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Modelo "uncensored": el ajuste de HauhauCS elimina o reduce el filtrado de contenido del modelo original, lo que incrementa el riesgo de generar contenido inapropiado, ofensivo o inseguro; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; como cualquier modelo de 9B, puede inventar datos.
- Contexto y concurrencia limitados: 40.960 tokens por peticion y una sola peticion concurrente en el preset, insuficiente para cargas de produccion con multiples usuarios.
- Idiomas no documentados: no se especifica que idiomas soporta el modelo base, por lo que el rendimiento en castellano no esta garantizado.
- Sin soporte de imagen en Loom: aunque el modelo base upstream acepta imagenes, el runtime Loom no las soporta.
- Tool calling y modo thinking sin determinar: no hay confirmacion de que funcionen en este paquete.
- Licencia MIT declarada, pero el modelo base es un finetune de Qwen3.5; conviene verificar las condiciones de la licencia del modelo original antes de uso comercial.
- El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos pueden no estar alojados directamente en el repo o que la medicion es incompleta; conviene verificarlo antes de descargar.
- La busqueda web no devolvio informacion tecnica relevante sobre el modelo (solo un resultado no relacionado sobre decoracion de bodas), por lo que no hay fuentes externas que contrasten los datos del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50563440893
