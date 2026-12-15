# loom-draft/ornith-ai-Ornith-1.5-9B-loom

## Resumen

Ornith-ai-Ornith-1.5-9B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ornith-ai/Ornith-1.5-9B-GGUF`, en concreto la cuantizacion `Ornith-1.5-9B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar un modelo existente al runtime Loom para ejecutarlo sobre GPUs AMD, en particular el APU Strix Halo (gfx1151). La generacion se realizo con la herramienta `loom-port` (commit `40c6eb6cf9`) sin intervencion de un LLM en el bucle, compilada contra ROCm/hrx-system `4804a0259e` con backports del runtime.

El modelo subyacente es Ornith-1.5-9B, un modelo de 9.000 millones de parametros en cuantizacion Q4_K_M, con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de 1 peticion simultanea. La tarjeta declara licencia MIT. Es relevante porque demuestra la ruta de ejecucion de modelos GGUF en hardware AMD integrado mediante un runtime alternativo a llama.cpp, exponiendo una API compatible con OpenAI (`/v1/chat/completions`).

Se trata de una publicacion en estado de borrador ("draft runtime"): la tarjeta advierte de que la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas, y que las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Ornith-1.5-9B; la tarjeta de Loom no detalla la arquitectura) |
| Parametros totales | 9B (segun el nombre del checkpoint; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint `Ornith-1.5-9B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json`, `llm_config.json` y `model.json` |

## Arquitectura y entrenamiento

La tarjeta de este repositorio no describe la arquitectura interna del modelo base ni su proceso de entrenamiento; solo indica que se parte del GGUF `ornith-ai/Ornith-1.5-9B-GGUF` (revision `abdd624`) y que los programas Loom se generan automaticamente con `loom-port`, una herramienta que traduce el grafo del modelo a programas `.loom` sin un LLM en el bucle. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica de este paquete no esta en el modelo sino en el runtime: Loom compila kernels especificos para el dispositivo (en este caso `amdgpu://`, orientado a gfx1151) y expone un servidor `loom-serve` con API compatible con OpenAI. La tarjeta incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a llama.cpp sobre el mismo GGUF; en esta publicacion todas aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" (no determinado).
- Razonamiento / modo thinking: estado "not determined".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene segun la tarjeta.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un APU AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://`, de modo que un equipo con Ryzen AI Max+ 395 puede servir un modelo de 9B en Q4_K_M sin GPU dedicada, con contexto de 40.960 tokens.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos (contratos, informes, articulos) en una sola peticion, siempre que se respete el limite de 4.096 tokens de salida.
- Integracion con clientes compatibles con OpenAI: al exponer `/v1/chat/completions`, cualquier SDK o herramienta que hable el protocolo de OpenAI puede apuntar a `http://127.0.0.1:8080` y usar el modelo sin cambios de codigo.
- Despliegue mediante Lemonade: la tarjeta documenta `lemonade pull loom-draft/ornith-ai-Ornith-1.5-9B-loom`, orientado a entornos de escritorio donde se quiera gestionar el modelo con esa herramienta (con la caveat de que la version publicada de Lemonade aun no sirve estos programas).
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye un conjunto de puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, etc.) que permiten comparar token a token la salida de Loom frente a llama.cpp sobre el mismo GGUF, util para ingenieros que validan portabilidad de inferencia en AMD.
- Prototipado de pipelines de generacion de codigo o texto en local: con 9B en Q4_K_M y una sola peticion concurrente, es adecuado para uso interactivo de un solo usuario (asistentes de linea de comandos, generacion de borradores, resumenes) mas que para servicio multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion aparecen sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es de 9B en Q4_K_M, lo que en la practica ronda los 5-6 GB de pesos mas overhead de contexto, pero la tarjeta no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento de la tarjeta.
- Compatibilidad con GPU consumer: no confirmada; el runtime Loom usa `amdgpu://` y no se mencionan GPUs NVIDIA ni otras AMD.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull ...`), con la advertencia de que la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia y hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Flags recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; la tarjeta no publica cifras para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| Ornith-1.5-9B-loom (este) | 9B (Q4_K_M) | 40.960 tokens | Loom (`.loom`), `loom-serve`, AMD | MIT | Borrador; puertas sin re-medir |
| ornith-ai/Ornith-1.5-9B-GGUF | 9B (Q4_K_M) | no disponible en esta ficha | GGUF, llama.cpp | no disponible en esta ficha | Checkpoint base |
| Alternativas de 9B en GGUF | no disponible | no disponible | GGUF, llama.cpp | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la unica comparacion documentada es metodologica (las puertas de correccion frente a llama.cpp sobre el mismo GGUF), sin resultados registrados.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de loom-port y requieren compilar `loom-serve` desde ese mismo commit; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo; una puerta sin ejecucion registrada no aporta evidencia.
- Tool calling y razonamiento sin determinar: la tarjeta marca ambos como "not determined", por lo que no se recomienda asumir soporte en produccion.
- Sin soporte de imagen en Loom, aunque el modelo original la tenga.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de 9B en cuantizacion Q4_K_M, cabe esperar la perdida de precision tipica de la cuantizacion, aunque no hay mediciones publicadas.
- Licencia MIT declarada en la tarjeta, pero la licencia y condiciones del modelo base (`ornith-ai/Ornith-1.5-9B-GGUF`) no se detallan en la informacion proporcionada; conviene verificarlas antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.5-9B-loom
- Modelo base (GGUF): https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a servicios no relacionados (Loom de grabacion de video y la marca de ropa Loom) y no se han incluido por no ser relevantes para este modelo.
