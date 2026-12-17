# loom-draft/hletrd-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/hletrd-Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom` programs y un `model.json`) generado a partir del checkpoint GGUF `hletrd/Qwen4-35B-A3B-Uncensored-GGUF` (variante `Q4_K_M`). Lo publica el usuario `loom-draft` y esta pensado para ejecutarse en GPUs AMD mediante el runtime hrx-loom/Lemonade, en concreto sobre Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un Qwen4 de 35B de parametros totales con 3B activos, es decir, una arquitectura MoE dispersa, en una version "uncensored" (sin el ajuste de rechazo habitual) y cuantizada a Q4_K_M. El paquete Loom no es un modelo nuevo: es una traduccion del GGUF original a programas Loom generados con `loom-port`, sin intervencion de un LLM en el proceso.

Su relevancia es acotada pero concreta: permite servir un MoE de 35B en hardware AMD integrado con API compatible con OpenAI (`/v1/chat/completions`), 40.960 tokens de contexto por peticion y 1 peticion concurrente. Es un draft runtime: la release publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo, y hay que compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, segun la nomenclatura A3B del checkpoint base |
| Parametros totales | 35B (segun el nombre del checkpoint) |
| Parametros activos | 3B (segun el nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint fuente) empaquetado como programas `.loom` + `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Decodificacion especulativa | No aplicable en este paquete |
| Tool calling | No determinado |
| Modo razonamiento / thinking | No determinado |
| Esfuerzo de razonamiento | No determinado |
| Muestreo | No determinado |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El checkpoint base es un Qwen4-35B-A3B, un modelo de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un denso de tamano equivalente. La variante "Uncensored" indica que se ha retirado o reducido el ajuste de alineacion orientado a rechazos. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otras tecnicas de alineacion.

Este paquete concreto no modifica los pesos: `loom-port` (commit `c78994a957`, construido contra ROCm/hrx-system `4804a0259e`) traduce el GGUF `Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf` a programas `.loom` y genera un `model.json` que actua como tarjeta. El runtime usa `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado. No hay innovaciones de arquitectura propias del paquete; la innovacion esta en el pipeline de compilacion a Loom para GPUs AMD.

## Capacidades

- Generacion de texto conversacional a traves de API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Capacidad de vision: el modelo upstream la tiene, pero Loom no la soporta en este paquete.
- Tool calling: estado no determinado; la tarjeta no confirma ni descarta su funcionamiento.
- Modo razonamiento/thinking y esfuerzo de razonamiento: estado no determinado.
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado no determinado.
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el paquete esta disenado para Strix Halo con gfx1151, de modo que se puede servir un MoE de 35B en un equipo de escritorio con GPU integrada y API OpenAI, util para prototipos sin depender de la nube.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion se pueden resumir o analizar contratos, informes o expedientes de decenas de paginas en una sola llamada.
- Evaluacion de modelos sin censura: al tratarse de una variante "Uncensored", sirve para estudiar el comportamiento del modelo en dominios donde el ajuste de rechazo introduce sesgo (investigacion de seguridad, red teaming, analisis de contenido sensible).
- Pruebas de integracion con Lemonade: el flujo `lemonade pull` y `loom-serve` permite validar el runtime hrx-loom en un entorno de desarrollo antes de desplegarlo en produccion.
- Chat multi-turno con historial: la API `/v1/chat/completions` admite conversaciones con contexto acumulado, adecuada para asistentes tecnicos de sesiones largas.
- Benchmarking de kernels generados: las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) permiten comparar el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF.
- Inferencia en entornos con restricciones de privacidad: al ejecutarse en local sobre amdgpu, los datos no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento para este paquete "no se han vuelto a medir todavia" en Strix Halo (gfx1151), y todas las puertas de correccion aparecen como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares para el modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el nombre del checkpoint (35B en Q4_K_M) se situa en torno a 20-22 GB de pesos, aunque la tarjeta no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no disponible; el paquete esta orientado a amdgpu y no declara compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en Strix Halo con memoria unificada; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, aunque la tarjeta advierte que esa release no sirve estos programas y hay que compilar desde el commit `c78994a957` de loom-port), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.
- Concurrencia maxima: 1 peticion simultanea.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo base en la informacion disponible, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| hletrd-Qwen4-35B-A3B-Uncensored-loom (este) | 35B totales / 3B activos | 40.960 tokens | MIT | Paquete Loom (`.loom`), runtime hrx-loom / Lemonade |
| hletrd/Qwen4-35B-A3B-Uncensored-GGUF (base) | 35B totales / 3B activos | no disponible | MIT | GGUF Q4_K_M, compatible con llama.cpp |
| Qwen4-35B-A3B (upstream, sin variante uncensored) | 35B totales / 3B activos | no disponible | no disponible | no disponible |

La diferencia principal frente al GGUF base es el runtime: el paquete Loom anade programas generados y una tarjeta `model.json`, pero limita la concurrencia a 1 y no soporta vision. No se dispone de datos para comparar rendimiento con llama.cpp en esta publicacion.

## Limitaciones y advertencias

- Draft runtime: la release publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Paquete recien creado: 0 descargas, 0 likes, repo de 0.0 GB y actualizado en el mismo minuto que se creo; no hay evidencia de uso en produccion.
- Puertas de correccion sin medir: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", por lo que no hay evidencia de que la salida coincida con llama.cpp.
- Rendimiento sin medir en Strix Halo: no hay cifras de latencia ni throughput.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con trafico paralelo.
- Sin soporte de vision en Loom, aunque el modelo upstream la tenga.
- Tool calling, razonamiento y muestreo en estado "not determined": no se puede asumir que funcionen en produccion.
- Variante "Uncensored": al haberse retirado el ajuste de rechazo, el modelo puede generar contenido sensible o inapropiado sin filtros; requiere moderacion externa si se expone a usuarios.
- Riesgo de alucinacion: no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del checkpoint base y del modelo Qwen4 upstream, que no se detalla en la informacion proporcionada.
- La tarjeta advierte de que `completion_spin_ns=4294967295` consume CPU mientras hay trabajo de GPU en vuelo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/hletrd-Qwen4-35B-A3B-Uncensored-loom
- Checkpoint base en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
