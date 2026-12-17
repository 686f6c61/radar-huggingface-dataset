# loom-draft/tencent-Hy-MT2-7B-loom

## Resumen

`loom-draft/tencent-Hy-MT2-7B-loom` es un paquete de despliegue para AMD Loom (formato `.loom`) del checkpoint GGUF `tencent/Hy-MT2-7B-GGUF` (`Hy-MT2-7B-Q4_K_M.gguf`), generado con la herramienta `loom-port` a partir del repositorio ROCm/hrx-system. No es un modelo nuevo ni un fine-tuning: es una reempaquetado del GGUF original de Tencent en programas Loom y una tarjeta `model.json`, con el objetivo de ejecutar inferencia sobre aceleradores AMD (en particular el Ryzen AI Max+ 395 "Strix Halo", gfx1151) mediante el runtime `loom-serve`.

El modelo subyacente es un transformer de 7.000 millones de parametros cuantizado en Q4_K_M, orientado a generacion de texto y traduccion automatica multilingue (la serie Hy-MT de Tencent). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion.

Su relevancia es acotada pero tecnica: demuestra la ruta de portabilidad de GGUF a Loom y sirve como borrador de runtime para validar kernels generados en GPU AMD. El autor advierte explicitamente de que se trata de un "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion aun no se han re-medido en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de capas y atencion no disponible) |
| Parametros totales | 7B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado en programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Esquema de tarjeta | `loom-card/3` |
| Checkpoint fuente | `tencent/Hy-MT2-7B-GGUF` @ `0924f82` |

## Arquitectura y entrenamiento

La ficha del paquete no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del transformer. Lo unico verificable es que el checkpoint subyacente es `tencent/Hy-MT2-7B-GGUF` en cuantizacion Q4_K_M, y que el paquete Loom fue generado por `loom-port` (commit `c78994a957`) contra ROCm/hrx-system `4804a0259e`, sin LLM en el bucle de generacion.

El artefacto generado incluye `program/*.loom` (kernels compilados para el dispositivo), `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El paquete no implementa decodificacion especulativa, ni modo de razonamiento, ni tool calling: la tabla de caracteristicas los marca como "not applicable". El runtime `loom-serve` se invoca con `--pool_backing=fixed` (memoria de pool reservada por adelantado) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Traduccion automatica multilingue: el modelo base pertenece a la familia Hy-MT de Tencent, orientada a traduccion; el paquete no detalla los pares de idiomas soportados.
- Ventana de contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Muestreo: estado "not determined"; la puerta `sampling` (temperatura, top_k, semilla, min_p, penalizaciones) no tiene ejecucion registrada.
- Tool calling / function calling: no aplicable en este paquete.
- Razonamiento / thinking: no aplicable (no hay etiquetas think ni modo de esfuerzo de razonamiento).
- Entrada de imagen o audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Concurrencia: una unica peticion simultanea.

## Casos de uso

- Traduccion automatica de documentos largos: con 40.960 tokens de contexto, el modelo puede traducir articulos, informes o contratos completos en una sola pasada sin trocear el texto, lo que preserva la coherencia terminologica entre secciones.
- Traduccion de interfaces y cadenas de software: integrado detras de un endpoint compatible con OpenAI, un pipeline de localizacion puede enviar lotes de cadenas y recibir traducciones manteniendo el formato, con un limite de 4.096 tokens de salida por peticion.
- Asistente conversacional bilingue en local: desplegado con `loom-serve` sobre un Ryzen AI Max+ 395, permite atender conversaciones multi-turno sin depender de la nube, util en entornos con requisitos de privacidad o sin conectividad.
- Evaluacion y prototipado de la cadena Loom: el paquete sirve como banco de pruebas para validar kernels generados, la correccion frente a llama.cpp (puertas `golden`, `compare`, `kl`) y el rendimiento en gfx1151 antes de adoptar el runtime en produccion.
- Generacion de resumenes y reescritura de textos extensos: la ventana de 40k tokens permite resumir informes o actas completas y producir una version condensada en una unica llamada.
- Backend de chat para herramientas internas: al exponer `/v1/chat/completions`, cualquier cliente compatible con OpenAI puede apuntar a `http://127.0.0.1:8080` y usar el modelo como motor de texto en aplicaciones de escritorio o scripts de automatizacion.
- Procesamiento por lotes de traduccion en estaciones de trabajo AMD: con una sola peticion concurrente, encaja en flujos secuenciales donde prima la simplicidad de despliegue sobre el throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) carecen de ejecucion registrada. Una puerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia orientativa, un checkpoint de 7B en Q4_K_M ocupa del orden de 4-5 GB de pesos, a lo que hay que sumar la cache KV para 40.960 tokens de contexto; el paquete no publica la cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete se genera contra ROCm/hrx-system y se sirve con `loom-serve --device=amdgpu://`.
- GPU NVIDIA: no soportadas por este paquete (es especifico de Loom/AMD).
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es un SoC con memoria unificada; no hay datos de ejecucion en GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que 0.3.0 no puede servir este paquete y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`) y Lemonade (`lemonade pull loom-draft/tencent-Hy-MT2-7B-loom`), con la misma advertencia de compatibilidad.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han re-medido.
- Nota de configuracion: el autor recomienda `--pool_backing=fixed` y `completion_spin_ns=4294967295` para reproducir las condiciones de medida de la tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/tencent-Hy-MT2-7B-loom` | 7B | 40.960 tokens | Loom (`.loom`) | MIT | Borrador de runtime para AMD Strix Halo; sin benchmarks |
| `tencent/Hy-MT2-7B-GGUF` | 7B | no disponible | GGUF | MIT (segun este paquete) | Checkpoint original del que deriva; ejecutable con llama.cpp |
| Otros modelos de traduccion de 7B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparativa directa mas relevante es contra el propio GGUF original: el paquete Loom anade portabilidad a AMD y una API OpenAI, pero no mejora el modelo y actualmente carece de evidencia de correccion frente a llama.cpp.

## Limitaciones y advertencias

- Estado de borrador: el autor indica que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto. No es apto para produccion sin esa verificacion.
- Sin evidencia de correccion: ninguna de las puertas de calidad (kernels, comparacion token a token con llama.cpp, divergencia KL, consistencia concurrente, muestreo) tiene ejecucion registrada en Strix Halo.
- Sin benchmarks de rendimiento: no hay datos de latencia ni throughput, y los resultados frente a llama.cpp "no se han re-medido todavia".
- Concurrencia limitada a una peticion: no adecuado para servicios con trafico paralelo.
- Sin tool calling, sin modo de razonamiento, sin vision ni audio, y sin decodificacion especulativa.
- Muestreo no determinado: el comportamiento de temperatura, top_k, semilla y penalizaciones no esta verificado.
- Idiomas soportados no documentados: aunque el modelo base es de traduccion, el paquete no enumera los idiomas cubiertos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se aplican las limitaciones habituales de un modelo de 7B cuantizado en Q4_K_M.
- Sesgos conocidos: no documentados.
- Licencia MIT declarada por el paquete; el uso comercial esta permitido por esa licencia, pero conviene verificar la licencia del checkpoint original `tencent/Hy-MT2-7B-GGUF`, que no se detalla en la informacion proporcionada.
- Dependencia de hardware: exclusivo de la via AMD Loom/ROCm; no hay soporte declarado para CUDA.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o que la ficha es muy reciente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/tencent-Hy-MT2-7B-loom
- Checkpoint base: https://huggingface.co/tencent/Hy-MT2-7B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
