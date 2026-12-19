# loom-draft/sergiogmn-Inkling-2-Mini-Cyber-loom

## Resumen

Inkling-2-Mini-Cyber-loom es un paquete de despliegue para el runtime AMD Loom, generado a partir del checkpoint GGUF `Inkling-2-Mini-Cyber-Q8_0.gguf` del modelo sergiogmn/Inkling-2-Mini-Cyber. No se trata de un modelo nuevo ni de un fine-tune adicional: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, producida automáticamente por la herramienta loom-port (sin intervención de un LLM en el bucle) y publicada por el usuario loom-draft.

El objetivo del paquete es permitir la inferencia del checkpoint original sobre GPUs AMD mediante el stack ROCm/hrx-system, en particular en el Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El modelo base es un modelo multimodal (el paquete menciona que el modelo original admite entrada de imagen), con una ventana de contexto configurada de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

Su relevancia es acotada pero específica: ofrece una vía de ejecución de un GGUF Q8_0 sobre hardware AMD con un servidor compatible con la API OpenAI (`/v1/chat/completions`), aunque en estado de borrador y sin mediciones de rendimiento ni de corrección publicadas todavía para esta plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de despliegue sobre el GGUF `Inkling-2-Mini-Cyber-Q8_0.gguf`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q8_0 (checkpoint de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) convertido a programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Entrada de imagen | no soportada por Loom (el modelo original sí la admite) |
| Tool calling | no determinado |
| Modo razonamiento | no aplicable |
| Decodificación especulativa | no aplicable |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (transformer, MoE, híbrido, etc.), ni el número de parámetros, ni los datos de entrenamiento, ni si hubo RLHF o DPO. Lo único documentado es el procedimiento de conversión: loom-port (commit `85a695125d`) generó los programas `.loom` a partir del GGUF `Inkling-2-Mini-Cyber-Q8_0.gguf` (revisión `0e63937` del repositorio sergiogmn/Inkling-2-Mini-Cyber-GGUF), compilando contra ROCm/hrx-system (commit `cffb8e5e85`) con backports del propio runtime.

El paquete incluye `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), los programas `program/*.loom` y `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. La tarjeta declara el esquema `loom-card/3` y no registra mediciones ni evidencias de gates de corrección para Strix Halo: todas las filas de las tablas de rendimiento y corrección aparecen como "not yet re-measured".

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, adecuada para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: no determinado en la documentación del paquete.
- Razonamiento / thinking: no aplicable según la tabla de características.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo upstream sí la admite.
- Audio: no aplicable.
- Multilingüismo: no disponible (no se declaran idiomas).
- Concurrencia: una única petición simultánea.

## Casos de uso

- Evaluación de modelos GGUF sobre hardware AMD: el paquete permite ejecutar el checkpoint Q8_0 en GPUs gfx1151 (Strix Halo) sin pasar por llama.cpp, útil para comparar el rendimiento y la fidelidad numérica de Loom frente a la referencia.
- Prototipado de asistentes conversacionales en local: el servidor expone `/v1/chat/completions` con formato OpenAI, por lo que clientes existentes pueden apuntar a `127.0.0.1:8080` sin cambios de código.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede recibir informes o expedientes extensos en una sola llamada, siempre que la salida no supere 4.096 tokens.
- Integración en pipelines de desarrollo sobre ROCm: al ejecutarse con `loom-serve` y `--pool_backing=fixed`, encaja en entornos donde se quiere memoria de GPU preasignada y comportamiento determinista de asignación.
- Experimentación con el ecosistema Loom: el paquete sirve como ejemplo reproducible de conversión GGUF a `.loom` mediante loom-port, útil para quien quiera portar otros checkpoints.
- Despliegue en Lemonade: la instalación con `lemonade pull` permite incorporar el modelo a una interfaz de servidor local gestionada, aunque la tarjeta advierte que la versión publicada de hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para Strix Halo "are not yet re-measured", tanto en la comparativa de rendimiento frente a llama.cpp como en todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`).

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint de origen es Q8_0, pero no se publica el número de parámetros ni el tamaño en disco del GGUF.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU de consumo: no confirmada; el paquete está orientado a ROCm/hrx-system y a la arquitectura gfx1151.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port `85a695125d`), Lemonade y `loom-fetch` para descarga.
- Ajustes de ejecución documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU) y `--pool_backing=fixed` (memoria preasignada).
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta plataforma.

## Comparativa con modelos similares

| Aspecto | Inkling-2-Mini-Cyber-loom | Inkling-2-Mini-Cyber-GGUF (origen) | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF Q8_0 | GGUF Q8_0 |
| Runtime | ROCm/hrx-system (Loom) | Cualquiera compatible con GGUF | llama.cpp |
| Contexto | 40.960 tokens por petición | no disponible en esta ficha | no disponible en esta ficha |
| Entrada de imagen | No soportada por Loom | Sí (según la tarjeta) | Sí, con el proyector adecuado |
| Licencia | MIT | MIT | MIT |
| Estado de validación | Borrador; gates sin medir | Publicado por el autor original | Referencia de comparación del paquete |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencias de corrección: todos los gates aparecen como "not yet re-measured", por lo que no hay garantía publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a una petición simultánea, lo que restringe su uso en producción con múltiples usuarios.
- Entrada de imagen no disponible en Loom, pese a que el modelo upstream la soporta.
- Tool calling y parámetros de muestreo no determinados en la documentación.
- Sin datos de sesgos, riesgo de alucinación, idiomas soportados ni composición del entrenamiento; no se pueden evaluar esos aspectos con la información disponible.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes (ROCm/hrx-system, loom-port) cuyos términos deben verificarse por separado.
- El ajuste `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU, lo que puede afectar a despliegues compartidos.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/sergiogmn-Inkling-2-Mini-Cyber-loom
- Checkpoint de origen: https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port utilizado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
