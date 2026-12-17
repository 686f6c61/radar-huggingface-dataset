# loom-draft/lmstudio-community-Llama-3.2-3B-Instruct-loom

## Resumen

`loom-draft/lmstudio-community-Llama-3.2-3B-Instruct-loom` es un paquete de despliegue en formato Loom (`.loom`) generado a partir del checkpoint GGUF cuantizado `Llama-3.2-3B-Instruct-Q4_K_M.gguf` de `lmstudio-community/Llama-3.2-3B-Instruct-GGUF`. No es un modelo entrenado desde cero, sino una portabilidad del modelo Llama 3.2 3B Instruct de Meta a un runtime de ejecucion propio denominado Loom, desarrollado en el ecosistema ROCm/hrx-system y orientado a GPUs AMD, en particular el chip Strix Halo (gfx1151) del Ryzen AI Max+ 395.

El paquete incluye programas `.loom` generados automaticamente por `loom-port` (sin intervencion de un LLM en el bucle), un `model.json` con metadatos de la tarjeta, el tokenizador, la configuracion del modelo y los pesos en `weights.loom`. La relevancia actual es limitada: se trata de una publicacion en estado de borrador (draft runtime) con 0 descargas y 0 likes, cuyas mediciones de rendimiento y compuertas de correccion aun no se han vuelto a medir en Strix Halo.

El modelo subyacente es un transformer denso de 3.000 millones de parametros con ventana de contexto de 40.960 tokens por peticion, licencia MIT y capacidad de servir una unica peticion concurrente con un maximo de 4.096 tokens de salida por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, checkpoint base GGUF) |
| Parametros totales | 3B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como `.loom` (`weights.loom`, `program/*.loom`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), via ROCm/hrx-system |
| Version de tarjeta | `loom-card/3` |
| Tamano del repositorio | 0,0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El paquete no contiene un entrenamiento propio: es una traduccion del checkpoint `Llama-3.2-3B-Instruct-Q4_K_M.gguf` (commit `c91307b` del repositorio `lmstudio-community/Llama-3.2-3B-Instruct-GGUF`) a programas Loom generados por `loom-port`, compilados contra ROCm/hrx-system `4804a0259e` con backports del runtime de loom-port. La generacion se realizo con el generador `loom-port` en el commit `c78994a957`, sin LLM en el bucle.

La arquitectura subyacente corresponde a Llama 3.2 3B Instruct: un transformer denso de 3.000 millones de parametros con atencion de escala de grupo (GQA) y ventana de contexto nativa de 128.000 tokens en el modelo original de Meta; en este paquete Loom la ventana configurada es de 40.960 tokens por peticion. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La innovacion tecnica destacable no esta en el modelo, sino en el runtime: Loom compila kernels especificos para gfx1151 y expone opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Capacidad de razonamiento y codigo heredada del modelo base Llama 3.2 3B Instruct, aunque no se documentan evaluaciones especificas en este paquete.
- Tool calling: estado "no determinado" en la tabla de caracteristicas de la tarjeta.
- Modo de razonamiento o thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Multilingue: no disponible en la informacion proporcionada.
- Concurrencia: 1 peticion concurrente.
- Maximo de salida: 4.096 tokens por defecto.

## Casos de uso

- Evaluacion de runtimes alternativos en GPUs AMD: el paquete sirve para comparar la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF, mediante las compuertas `golden`, `compare` y `kl`, aunque en la version publicada estas compuertas aun no se han vuelto a medir en Strix Halo.
- Prototipado local en Ryzen AI Max+ 395: con 3B de parametros en Q4_K_M y 40.960 tokens de contexto, el modelo cabe holgadamente en la memoria unificada del chip y permite experimentar con inferencia local sin GPU dedicada.
- Chat conversacional de un solo usuario: la API compatible con OpenAI y el limite de 1 peticion concurrente lo hacen adecuado para asistentes personales o demos interactivas donde no se requiere escalado horizontal.
- Generacion de resumenes de documentos de hasta 40.000 tokens: la ventana de 40.960 tokens permite procesar articulos largos, informes o transcripciones en una sola peticion, con un maximo de 4.096 tokens de salida.
- Pruebas de integracion con Lemonade: el paquete se puede descargar con `lemonade pull` y exponer en el puerto 8080, util para validar flujos de cliente contra un servidor local.
- Desarrollo de kernels y validacion de correccion en gfx1151: los programas `.loom` generados y las compuertas `kernel_tests`, `logits` y `sampling` permiten verificar que los kernels generados coinciden con las implementaciones de referencia.
- Base para portar otros checkpoints GGUF: el flujo `loom-port` documentado aqui sirve como plantilla reproducible para empaquetar modelos de 3B en formato Loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las compuertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". Una compuerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de 3B, lo que en la practica ronda los 2 GB de pesos, pero la tarjeta no publica una cifra de VRAM.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado; no se documentan otras GPU.
- Compatibilidad con GPU de consumo: el paquete esta orientado a memoria unificada de Strix Halo; no se indica soporte para RTX 4090, A100, H100 ni otras GPU NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). La tarjeta advierte que la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir.
- Opciones de runtime relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-Llama-3.2-3B-Instruct-loom` | 3B | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | MIT | Publicado, 0 descargas, runtime en borrador |
| `lmstudio-community/Llama-3.2-3B-Instruct-GGUF` | 3B | 128.000 tokens (modelo original) | GGUF | MIT | Publicado, checkpoint de origen |
| Llama 3.2 3B Instruct (Meta) | 3B | 128.000 tokens | safetensors | Licencia comunitaria Llama 3.2 | Publicado por Meta |

La comparativa se limita al linaje del propio modelo, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas de la misma categoria. La diferencia clave frente al checkpoint GGUF de origen es el runtime: Loom compila kernels especificos para gfx1151 y reduce la ventana de contexto configurada a 40.960 tokens, mientras que el GGUF original se sirve con llama.cpp y conserva la ventana nativa de 128.000 tokens del modelo.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las compuertas de correccion aparecen como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Tool calling no determinado: la tarjeta marca el soporte de tool calling como "?" y el muestreo como "?"; no se debe asumir su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion: no es adecuado para cargas multiusuario sin escalado horizontal.
- Ventana de contexto reducida: 40.960 tokens por peticion frente a los 128.000 del modelo original.
- Maximo de salida de 4.096 tokens por defecto, lo que limita respuestas largas.
- Sin datos de sesgos, alucinacion ni idiomas soportados en la informacion proporcionada; al ser un modelo de 3B, el riesgo de alucinacion es inherentemente mayor que en modelos de mayor tamano.
- Licencia MIT declarada en la tarjeta, pero el modelo base Llama 3.2 de Meta tiene su propia licencia comunitaria; conviene verificar la compatibilidad para uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay comunidad ni soporte documentado.
- Dependencia de hardware especifico: orientado a AMD Strix Halo (gfx1151); no se documenta soporte para otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Llama-3.2-3B-Instruct-loom
- Checkpoint base GGUF: https://huggingface.co/lmstudio-community/Llama-3.2-3B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
