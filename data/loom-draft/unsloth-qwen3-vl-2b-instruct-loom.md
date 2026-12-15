# loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `Qwen3-VL-2B-Instruct-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-VL-2B-Instruct-GGUF`. No es un modelo nuevo: es una reempaquetadura del Qwen3-VL-2B-Instruct de 2.000 millones de parametros en cuantizacion UD-Q4_K_XL para ejecutarse sobre el runtime Loom de ROCm/hrx-system en GPUs AMD, en particular la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Su relevancia es acotada pero concreta: permite servir un modelo de vision-lenguaje pequeno mediante una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD sin depender de llama.cpp. El paquete se publica como borrador de runtime: la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo y que es necesario compilar `loom-serve` desde el commit concreto de `loom-port`. La licencia es MIT y el pipeline declarado en Hugging Face es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-VL-2B-Instruct) |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen empaquetado como programas Loom (`program/*.loom`, `weights.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3-VL-2B-Instruct ni sus datos de entrenamiento: la tarjeta solo identifica el checkpoint GGUF de origen (`unsloth/Qwen3-VL-2B-Instruct-GGUF`, revision `8dcb98e`, fichero `Qwen3-VL-2B-Instruct-UD-Q4_K_XL.gguf`) y el proceso de generacion del paquete. Este proceso lo realiza `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system (`4804a0259e`) con backports de runtime, sin ningun LLM en el bucle, y produce programas `.loom` junto con `tokenizer.json`, `llm_config.json` e `info.json`.

El detalle tecnico relevante del paquete es el runtime: `loom-serve` expone una API estilo OpenAI, con espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). La tarjeta incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) frente a referencias de llama.cpp sobre el mismo GGUF, pero todas aparecen como "not yet re-measured" en Strix Halo, es decir, sin evidencia registrada.

## Capacidades

- Generacion de texto en chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Multilingue: no disponible (no se declaran idiomas).
- Tool calling: estado "not determined" en la tarjeta; existe una puerta de correccion `agent` para bucles multi-turno de llamadas a herramientas, pero sin medicion registrada.
- Razonamiento / modo thinking: no aplicable segun la tarjeta.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom en este paquete, aunque el modelo de origen si la tiene. La puerta `vision` existe pero no tiene medicion registrada.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio de chat local en APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, lo que permite integrarlo en clientes y SDK compatibles con OpenAI sin adaptar codigo, aprovechando los 40.960 tokens de contexto.
- Asistentes de documentacion larga en local: con 40.960 tokens de contexto y 4.096 de salida, el modelo puede resumir o responder preguntas sobre documentos extensos en un entorno sin GPU NVIDIA.
- Prototipado de agentes con llamadas a herramientas: la API admite el formato de mensajes de OpenAI y existe una puerta `agent` para validar bucles multi-turno, aunque el soporte de tool calling esta sin determinar y conviene verificarlo antes de produccion.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye `REPORT.md` e `info.json` con el metodo de medicion y las puertas de correccion, por lo que es util para comparar precision (gate `kl`, `golden`, `compare`) y muestreo frente a llama.cpp sobre el mismo GGUF.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos internos o comerciales, siempre que se respete la licencia del modelo base.
- Pruebas de inferencia multimodal pendientes de habilitar: el modelo de origen acepta imagenes y el pipeline declarado es `image-text-to-text`, de modo que el paquete sirve como base para validar la puerta `vision` cuando Loom la soporte.
- Banco de pruebas de cuantizacion Q4_K_XL: permite medir el impacto de la cuantizacion UD-Q4_K_XL en un modelo de 2B sobre hardware AMD con el runtime Loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion figuran como "not yet re-measured". No hay cifras de latencia, throughput ni calidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un checkpoint de 2B en cuantizacion Q4 ocupa del orden de 1-2 GB de pesos, pero la tarjeta no publica el consumo medido del pool de memoria de Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con dispositivo `amdgpu://` en `loom-serve`. No se mencionan otras GPU.
- GPU consumer: el paquete esta orientado a APUs AMD con memoria unificada; no consta soporte para RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que esa version publicada no puede servir el paquete y hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom`), con la misma advertencia de version.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom` | 2B | 40.960 tokens | Loom (`.loom`), runtime hrx-loom | MIT | Paquete borrador; sin puertas de correccion medidas; sin imagen en Loom |
| `unsloth/Qwen3-VL-2B-Instruct-GGUF` | 2B | no disponible en la informacion | GGUF, llama.cpp | MIT (segun el paquete derivado) | Checkpoint de origen, sin modificar; soporta imagen en el modelo base |
| Qwen3-VL-2B-Instruct (modelo original) | 2B | no disponible en la informacion | safetensors / GGUF | no disponible en la informacion | Modelo de referencia del que derivan los anteriores |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte de que hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavia; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Sin datos de rendimiento: no hay mediciones de latencia ni throughput frente a llama.cpp.
- Sin soporte de imagen en Loom: aunque el modelo base es multimodal, la tarjeta indica "image input: not supported by Loom".
- Tool calling sin determinar: el estado es "not determined"; no debe asumirse en produccion sin validacion previa.
- Muestreo sin determinar: temperature, top_k y seed no estan verificados.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe escenarios de servidor con carga.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica.
- Sesgos y alucinacion: no se documentan en la informacion disponible; son riesgos inherentes a un modelo de 2B.
- Dependencia de hardware: orientado a AMD Strix Halo (gfx1151); no consta soporte para otras GPU.
- Licencia MIT del paquete, pero conviene verificar la licencia y condiciones del modelo base Qwen3-VL-2B-Instruct antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-VL-2B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
