# loom-draft/lmstudio-community-gemma-3-4b-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-3-4b-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `lmstudio-community/gemma-3-4b-it-GGUF` (concretamente la cuantizacion `gemma-3-4b-it-Q4_K_M.gguf`). No es un modelo entrenado desde cero, sino una adaptacion de inferencia: el autor, `loom-draft`, ha usado la herramienta `loom-port` para traducir el grafo del modelo a programas Loom ejecutables sobre el runtime `loom-serve` de ROCm/hrx-system.

El interes practico del paquete es que permite ejecutar Gemma 3 4B Instruct en GPU AMD (en concreto, el objetivo de optimizacion es Strix Halo, gfx1151, Ryzen AI Max+ 395) mediante una API compatible con OpenAI (`/v1/chat/completions`), sin depender de llama.cpp. Es un artefacto experimental: la propia model card lo etiqueta como runtime en borrador y advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto.

El modelo subyacente es Gemma 3 4B Instruct de Google, un transformer denso de 4B parametros con ventana de contexto amplia; el paquete Loom expone 40.960 tokens de contexto por peticion, una concurrencia de 1 y un maximo de 4.096 tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 3 4B Instruct); empaquetado como programas `.loom` generados por loom-port |
| Parametros totales | 4B (modelo base Gemma 3 4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT (segun metadatos del repo y model card) |
| Formato de pesos | GGUF de origen (`gemma-3-4b-it-Q4_K_M.gguf`); empaquetado en `weights.loom` + `program/*.loom` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API expuesta | OpenAI-style `/v1/chat/completions` |
| Modelo base | lmstudio-community/gemma-3-4b-it-GGUF (commit `d650fa0`) |
| Generador | loom-port `40c6eb6cf9`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3`, generador `7742274` |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: hereda el checkpoint Gemma 3 4B Instruct publicado por Google y reempaquetado por `lmstudio-community` en GGUF con cuantizacion Q4_K_M. Sobre ese GGUF, `loom-port` genera programas `.loom` (kernels y grafo de ejecucion) y un fichero `weights.loom`, acompanados de `tokenizer.json`, `llm_config.json`, `info.json` y `model.json` con hashes sha256 verificados por `loom-fetch`. La model card indica explicitamente que la generacion se hizo con `loom-port` "el generador solo, sin LLM en el bucle".

No se proporcionan en la informacion disponible datos sobre el dataset de entrenamiento, numero de tokens, composicion, ni si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones de arquitectura propias del paquete Loom mas alla del propio pipeline de compilacion a programas Loom y del runtime `loom-serve` sobre ROCm/hrx-system. La model card si detalla los ajustes de ejecucion usados en sus mediciones: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (pool de memoria fijo en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no aplicable segun la model card del paquete.
- Razonamiento / modo thinking: no aplicable.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original Gemma 3 4B si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): estado "no determinado" en la model card.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Chat local en hardware AMD con GPU integrada: el paquete esta pensado para ejecutarse en Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante `loom-serve`, de modo que un equipo con GPU AMD puede servir un asistente conversacional sin depender de CUDA ni de llama.cpp.
- Prototipado de aplicaciones con API OpenAI-compatible: al exponer `/v1/chat/completions` en `http://127.0.0.1:8080`, se puede apuntar un cliente existente (SDK de OpenAI, frameworks de agentes, scripts de evaluacion) cambiando solo la URL base y el nombre de modelo `google/gemma-3-4b-it`.
- Evaluacion de runtime Loom frente a llama.cpp: la model card define un conjunto de gates (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, etc.) que permiten comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, util para equipos que quieran validar el runtime antes de adoptarlo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir o responder preguntas sobre documentos de decenas de miles de tokens en un equipo de sobremesa con GPU AMD integrada.
- Integracion en Lemonade: la model card documenta `lemonade pull loom-draft/lmstudio-community-gemma-3-4b-it-loom`, pensado para entornos de escritorio que gestionan modelos locales con Lemonade (aunque con la advertencia de que las versiones publicadas actuales no pueden servirlo sin recompilar `loom-serve`).
- Generacion de codigo y texto asistido en local: al ser Gemma 3 4B Instruct, el modelo subyacente es adecuado para autocompletado, explicacion de fragmentos y tareas de redaccion en un entorno sin conexion, siempre que se acepte la cuantizacion Q4_K_M y la ausencia de tool calling en este empaquetado.
- Banco de pruebas para portar modelos a AMD: el flujo `loom-port` + `loom-serve` documentado aqui sirve como referencia reproducible para portar otros GGUF al runtime Loom en GPUs AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir todavia", y que los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada. No se aportan cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia del modelo base, Gemma 3 4B en Q4_K_M ocupa del orden de 2,5-3 GB de pesos, pero el paquete Loom no publica su huella de memoria medida.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card; el runtime es ROCm/hrx-system y el dispositivo se selecciona con `--device=amdgpu://`.
- GPU recomendadas: no disponible; no se mencionan A100, H100 ni RTX 4090 en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el paquete esta orientado a GPU AMD integradas (Strix Halo); no hay datos sobre otras GPU de consumo.
- Opciones de despliegue: `loom-serve` (con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade mediante `lemonade pull loom-draft/lmstudio-community-gemma-3-4b-it-loom`. La model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete sin compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput estimados: no disponible; las mediciones frente a llama.cpp en Strix Halo no se han vuelto a medir.
- Ajustes de ejecucion documentados: `--pool_backing=fixed` y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo).

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | lmstudio-community/gemma-3-4b-it-GGUF | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Modelo base | Gemma 3 4B Instruct | Gemma 3 4B Instruct | Gemma 3 4B Instruct |
| Cuantizacion | Q4_K_M | Q4_K_M (y otras) | Q4_K_M |
| Runtime | loom-serve (ROCm/hrx-system) | LM Studio / llama.cpp | llama.cpp |
| Contexto expuesto | 40.960 tokens por peticion | no disponible en la informacion | no disponible en la informacion |
| Concurrencia | 1 | no disponible en la informacion | no disponible en la informacion |
| Tool calling | no aplicable | no disponible en la informacion | no disponible en la informacion |
| Entrada de imagen | no soportada por Loom (el modelo base si la tiene) | no disponible en la informacion | no disponible en la informacion |
| Licencia | MIT (metadatos del paquete) | no disponible en la informacion | MIT (llama.cpp) |
| Estado | Borrador, gates sin re-medir | Publicado | Referencia de comparacion usada por la model card |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la propia model card usa llama.cpp como referencia de correccion (gates `golden`, `compare`, `kl`) pero sin valores registrados para Strix Halo.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion registrada: todos los gates de la model card aparecen como "not yet re-measured"; no hay mediciones de rendimiento frente a llama.cpp en Strix Halo.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Sin tool calling ni modo thinking en este empaquetado, aunque el modelo base Gemma 3 4B Instruct pueda soportarlos en otros runtimes.
- Sin entrada de imagen: Loom no soporta vision, pese a que el modelo original si la tiene.
- Estado del muestreo "no determinado": no hay garantia documentada sobre el comportamiento de temperature, top_k, seed, min_p ni penalizaciones.
- Repo con 0 descargas, 0 likes y tamano declarado de 0.0 GB: artefacto experimental sin adopcion registrada.
- Licencia MIT declarada en los metadatos y la model card del paquete; conviene verificar los terminos del modelo base Gemma 3 de Google antes de uso comercial, ya que la informacion proporcionada no detalla la licencia del checkpoint original.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de tasas de alucinacion en la informacion disponible; son los inherentes a un modelo de 4B cuantizado a Q4_K_M.

## Enlaces

- Pagina del paquete en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-3-4b-it-loom
- Checkpoint GGUF de origen: https://huggingface.co/lmstudio-community/gemma-3-4b-it-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, y no guardan relacion con el runtime Loom para modelos; se han descartado por no ser relevantes.
