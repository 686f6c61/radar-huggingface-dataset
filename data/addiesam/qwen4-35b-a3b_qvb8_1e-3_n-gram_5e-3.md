# addiesam/Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3

## Resumen

Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3 es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario addiesam. No es un modelo nuevo ni un fine-tune: es una compresion con el formato propietario QVB8 del checkpoint original en bf16, disenada para ejecutarse exclusivamente con el motor de inferencia QVB8 del mismo autor. El paquete aplica una compresion con cota L-infinito (tau = 0.001 en todos los pesos, salvo la tabla n-gram, a tau = 0.005), lo que garantiza que el error maximo de cada peso restaurado frente al original queda acotado.

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion dispersa (cada token lee como maximo 2.048 tokens previos), cuatro flujos de residual con compuertas, una tabla n-gram con hashing de 20.000 millones de pesos y un drafter MTP integrado. El paquete ocupa 55,7 GB en disco frente a los 113,6 GB del checkpoint bf16, y el motor lo ejecuta con aproximadamente 31 GiB de VRAM si la tabla n-gram se mantiene en RAM de host (opcion por defecto).

La relevancia de este paquete es doble: por un lado, demuestra una estrategia de compresion con garantia de error maximo en lugar de error medio; por otro, permite ejecutar un MoE de 35B en hardware relativamente modesto (una DGX Spark GB10) a velocidades de 21-33 tok/s. La contrapartida es que no es cargable en transformers ni en otros motores: requiere el motor QVB8 v1.5.1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (indexer, max. 2.048 tokens previos), 4 flujos de residual con compuertas, tabla n-gram con hashing y drafter MTP |
| Parametros totales | 828.760.723 en el fichero safetensors del repo (los pesos comprimidos se empaquetan en bundles; el modelo base se denomina 35B-A3B) |
| Parametros activos | no disponible (el nombre del modelo base sugiere aproximadamente 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible (se documenta que cada token atiende como maximo a 2.048 tokens previos en la atencion dispersa) |
| Tipos de cuantizacion | QVB8 con cota L-infinito: tau = 0.001 en todos los pesos, tau = 0.005 en la tabla n-gram; media de 7,71 bits por peso en los tensores comprimidos (8,5 en la tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | QVB8 (bundles `experts_gate_up_proj.bundle` y `experts_down_proj.bundle` por carpeta, mas `model.safetensors` con los tensores en bf16 exacto y `manifest.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina mixture of experts con atencion dispersa: un indexer selecciona como maximo 2.048 tokens previos por token, lo que reduce el coste de atencion en contextos largos. Incorpora cuatro flujos de residual con compuertas, una tabla n-gram con hashing de 20.000 millones de pesos (un unico gather por token) y un drafter MTP (multi-token prediction) incluido en el checkpoint para decodificacion especulativa. El paquete comprimido conserva en bf16 exacto los routers del MoE, los pesos de los residuales con compuertas, `in_proj_a`/`in_proj_b` de la atencion lineal, normas, compuertas y la torre de vision; comprime 21.435 tensores, incluidos los 20.992 matrices de expertos y los 128 fragmentos de la tabla n-gram.

El entrenamiento del modelo base no se detalla en la informacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). La innovacion del paquete es la compresion con cota L-infinito: tras empaquetar cada tensor se verifica el error maximo frente al valor bf16 original y se registra en `manifest.json` (`max_err`). La fidelidad medida frente a la referencia bf16 en GPU es KL 0,077 y acuerdo top-1 del 90,7%; la misma referencia ejecutada en CPU frente a GPU difiere ya en KL 0,070 y top-1 del 91,6%, de modo que el paquete anade menos de 0,01 de KL sobre el redondeo bf16.

## Capacidades

- Generacion de texto conversacional y prosa (aproximadamente 21 tok/s en una DGX Spark GB10 con 8 borradores especulativos).
- Generacion y reescritura de codigo (aproximadamente 33 tok/s en el mismo hardware).
- Razonamiento multi-paso mediante el drafter MTP y decodificacion especulativa `n-gram_with_mtp`.
- Entrada de imagen: la torre de vision se almacena exacta en bf16 y se activa con `--vision on` en el motor v1.5.1.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente: no confirmadas en la informacion disponible.
- Multilingue: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue de un MoE de gran tamano en hardware de una sola GPU: con la tabla n-gram en RAM de host, el motor ocupa unos 31 GiB de VRAM, lo que permite servir Qwen4-35B-A3B en una DGX Spark GB10 o en una GPU con 32-48 GB.
- Generacion de prosa y documentacion tecnica: a 21 tok/s en una sola peticion, es adecuado para asistentes de escritura interactivos donde la latencia importa mas que el throughput agregado.
- Reescritura y generacion de codigo en pipelines de desarrollo: los 33 tok/s reescribiendo codigo y el soporte del drafter MTP lo hacen util para tareas de refactorizacion asistida o generacion de tests en local.
- Procesamiento de imagenes con la torre de vision exacta: activando `--vision on` se pueden construir flujos de descripcion de imagenes o extraccion de informacion visual sin degradar la torre.
- Servicio multiusuario ligero: con dos peticiones simultaneas mantiene 15-20 tok/s por peticion, suficiente para un equipo pequeno o un entorno de investigacion.
- Evaluacion de tecnicas de compresion: el paquete sirve como referencia reproducible de compresion con cota L-infinito, con `max_err` verificable por tensor en `manifest.json`.
- Investigacion sobre decodificacion especulativa: el drafter MTP incluido y el modo `n-gram_with_mtp` permiten medir el impacto del borrador n-gram en la velocidad de generacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fidelidad vs bf16 original (texto de 3.232 tokens) | KL 0,077; acuerdo top-1 90,7% |
| Referencia bf16 en CPU vs GPU (solo redondeo) | KL 0,070; acuerdo top-1 91,6% |
| Generacion de prosa nueva, 1 peticion, 8 borradores | ~21 tok/s |
| Reescritura de codigo, 1 peticion | ~33 tok/s |
| Dos peticiones simultaneas | 15-20 tok/s por peticion |
| Prefill | ~1.570 tok/s |
| VRAM en tarjeta, tabla n-gram en RAM de host | ~30,7 GiB |
| VRAM en tarjeta, tabla n-gram en GPU | ~51,5 GiB |

Hardware de medida: una DGX Spark (GB10), motor QVB8 v1.5.1, `scripts/qwen4_server.sh`, decodificacion greedy. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 31 GiB con la tabla n-gram en RAM de host (opcion por defecto, `NGRAM_DEVICE=cpu`); unos 51,5 GiB con la tabla en la GPU (`NGRAM_DEVICE=cuda`).
- GPU recomendadas: DGX Spark (GB10) validada por el autor; por VRAM, encajan A100 40/80 GB, H100 y GPUs consumer de 32 GB o mas (RTX 5090) con la tabla n-gram en host.
- Cabe en GPU consumer: si, en tarjetas con al menos 32 GB de VRAM manteniendo la tabla n-gram en RAM de host.
- Despliegue: exclusivamente con el motor QVB8 v1.5.1 o superior (script `scripts/qwen4_server.sh`); no es cargable en transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~21 tok/s en prosa y ~33 tok/s en codigo con una peticion; 15-20 tok/s por peticion con dos simultaneas; prefill de ~1.570 tok/s.
- Almacenamiento: 55,7 GB en disco; el checkpoint bf16 equivalente ocupa 113,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3 | MoE 35B-A3B (828,8M en safetensors del repo) | no disponible | QVB8 | apache-2.0 | QVB8 v1.5.1+ |
| Qwen4-35B-A3B (original) | MoE 35B-A3B | no disponible | bf16 | apache-2.0 | transformers y otros |
| Otros paquetes QVB8 del mismo modelo | MoE 35B-A3B | no disponible | QVB8 | apache-2.0 | QVB8 v1.5.1+ |

No se dispone de datos de benchmarks estandar para comparar el rendimiento frente a alternativas de la misma categoria; la comparacion disponible se limita a tamano en disco, VRAM y fidelidad frente al original.

## Limitaciones y advertencias

- No es cargable en transformers ni en otros motores: requiere el motor QVB8 v1.5.1 o superior, lo que limita la portabilidad y crea dependencia de un unico implementador.
- La cota L-infinito cubre solo los pesos almacenados: no garantiza que las respuestas sean identicas a las del original ni correctas.
- El modelo base es sensible al redondeo bf16: dos ejecuciones bf16 correctas ya difieren en KL 0,070, por lo que parte de la divergencia no es atribuible a la compresion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales de un modelo generativo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- La tabla n-gram de 20.000 millones de pesos se carga por defecto en RAM de host; si se mueve a la GPU, la VRAM sube a ~51,5 GiB.
- Uso comercial: la licencia apache-2.0 del paquete lo permite, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y las condiciones del motor QVB8.
- El repo contiene 543 ficheros con bundles de expertos; el motor debe leerlos sin descomprimir, lo que anade requisitos de version estrictos.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/addiesam/Qwen4-35B-A3B_qvb8_1e-3_n-gram_5e-3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor QVB8: https://github.com/addiesam/qvb8
- Release del motor v1.5.1: https://github.com/addiesam/qvb8/releases/tag/v1.5.1
