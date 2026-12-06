# loom-fun-staging/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/Qwen4-35B-A3B-GGUF`, concretamente del fichero `MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`. Lo publica el usuario `loom-fun-staging` dentro del ecosistema Loom, un stack de inferencia para GPU AMD que compila kernels específicos para arquitecturas ROCm concretas. El modelo subyacente es un Qwen4 de 35B parametros totales con 3B activos (arquitectura MoE, segun la nomenclatura A3B), multimodal (entrada de imagen y texto) y con decodificacion especulativa MTP.

El paquete no contiene pesos nuevos ni un fine-tuning: es un artefacto de empaquetado y optimizacion orientado a dos GPUs AMD concretas, la Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). Su relevancia es practica: permite servir un modelo MoE de 35B con vision, tool calling y contexto nativo de 1.048.576 tokens mediante una API compatible con OpenAI, usando `loom-serve` o el gestor Lemonade.

La ficha refleja el estado del paquete en el momento de su publicacion (diciembre de 2026), con las puertas de correctitud y las mediciones de rendimiento aun sin re-medir segun la propia model card. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal, con decodificacion especulativa MTP |
| Parametros totales | 35B (aprox., segun nomenclatura del modelo base) |
| Parametros activos | 3B (aprox., segun nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens nativos; 1.048.576 por peticion en Strix Halo; 131.072 por peticion en Radeon AI PRO R9700 |
| Tipos de cuantizacion | Q8_0 en el GGUF de origen (`mtp-Qwen4-35B-A3B-Q8_0.gguf`); el paquete se etiqueta como UD-Q4_K_XL; proyector de vision en BF16 (`mmproj-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 65.536 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| GPUs objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un denso del mismo tamano. Incorpora un proyector multimodal (`mmproj-BF16.gguf`) que habilita la entrada de imagenes junto al texto, y soporta decodificacion especulativa mediante MTP (multi-token prediction) con profundidad 2 por defecto (profundidad 3 en la Radeon AI PRO R9700).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO; la model card del paquete Loom no los detalla y el checkpoint de origen es un GGUF de Unsloth. La innovacion tecnica destacable de este artefacto no esta en el modelo sino en el empaquetado: kernels generados especificamente para gfx1151 y gfx1201, pool de memoria de tamano fijo (`--pool_backing=fixed`), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y decodificacion especulativa activada por defecto. El modo de razonamiento esta siempre activo y se controla con `reasoning_effort` (low, high, xhigh; por defecto high).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento siempre activo y niveles de esfuerzo configurables (`low`, `high`, `xhigh`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`, partes `image_url` al estilo OpenAI).
- Tool calling / function calling con formato OpenAI (`tools` y `tool_calls`), validado en el bucle de agente multi-turno.
- Soporte de agentes y razonamiento multi-paso, con reutilizacion de historial y renderizado exacto de prompts.
- Decodificacion especulativa MTP activada por defecto, con salida identica a la decodificacion sin especulacion segun la puerta de correctitud `spec`.
- Contexto largo: hasta 1.048.576 tokens por peticion en Strix Halo.
- Concurrencia de 4 peticiones simultaneas con consistencia de salida respecto a ejecuciones aisladas.
- Sin soporte de audio (entrada ni salida).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos extensos gracias a su ventana de hasta 1.048.576 tokens en Strix Halo, manteniendo contexto de historial completo sin truncar.
- Analisis de documentos largos con imagenes: informes, facturas o capturas combinados con texto en una misma peticion, usando la entrada multimodal y el contexto extendido.
- Generacion de codigo en produccion: el soporte de tool calling permite integrarlo en pipelines de CI/CD que invocan herramientas externas (ejecucion de tests, consulta de repositorios) dentro de un bucle de agente.
- Asistentes de agentes multi-paso: el bucle de tool calling validado (`agent`, `agent_think_off`) lo hace adecuado para orquestacion de tareas con varias llamadas encadenadas y reutilizacion de historial.
- Despliegue en estaciones de trabajo AMD: sirve como backend local compatible con OpenAI en equipos con Strix Halo o Radeon AI PRO R9700, evitando dependencias de GPU NVIDIA.
- Procesamiento por lotes con concurrencia moderada: 4 peticiones simultaneas con salida consistente permiten servir cargas de trabajo pequenas o medianas en una sola GPU.
- Razonamiento con esfuerzo ajustable: tareas que requieren profundidad (analisis, matematicas) pueden usar `reasoning_effort=xhigh`, mientras que consultas simples usan `low` para reducir latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp para Strix Halo y Radeon AI PRO R9700 "no se han vuelto a medir" en este paquete, y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

| Puerta de correctitud | Strix Halo | Radeon AI PRO R9700 |
|---|---|---|
| `kernel_tests` | no medida | no medida |
| `golden` | no medida | no medida |
| `compare` | no medida | no medida |
| `vision` | no medida | no medida |
| `consistency` | no medida | no medida |
| `spec` | no medida | no medida |
| `agent` | no medida | no medida |
| `agent_think_off` | no medida | no medida |
| `sampling` | no medida | no medida |
| `logits` | no medida | no medida |
| `decision` | no medida | no medida |

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) o AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No hay soporte declarado para GPUs NVIDIA ni para otras arquitecturas AMD.
- VRAM estimada: no disponible de forma explicita; en la Radeon AI PRO R9700 (32 GB) el preset limita el contexto a 131.072 tokens por peticion, lo que indica que el paquete completo no deja margen para la ventana nativa en 32 GB.
- Memoria del pool: se reserva por adelantado con `--pool_backing=fixed`.
- Cabe en GPU de consumo: no hay evidencia de soporte en GPUs de consumo; las dos plataformas soportadas son APU de gama alta (Strix Halo) y GPU profesional (R9700).
- Despliegue: `loom-serve` (instalacion via `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch`, o el gestor Lemonade (`lemonade pull loom-fun-staging/Qwen4-35B-A3B-UD-Q4_K_XL-loom`).
- Parametros de servicio: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; las mediciones del paquete no se han vuelto a realizar.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en este paquete, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-loom | 35B totales / 3B activos (MoE) | 1.048.576 nativo; 131.072 en R9700 | MIT | Paquete Loom para AMD gfx1151 y gfx1201 |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B totales / 3B activos (MoE) | no disponible en la informacion | no disponible en la informacion | GGUF generico |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete esta atado a dos arquitecturas AMD concretas (gfx1151 y gfx1201); no es portable a otras GPUs sin regenerar los programas Loom.
- En la Radeon AI PRO R9700 el contexto por peticion se reduce a 131.072 tokens por la VRAM de 32 GB, muy por debajo del contexto nativo.
- No hay mediciones de rendimiento ni de correctitud publicadas para este paquete; las puertas figuran como no medidas, por lo que no hay evidencia registrada de equivalencia con llama.cpp.
- El modo de razonamiento esta siempre activo, lo que incrementa el consumo de tokens de salida y la latencia en consultas simples si no se ajusta `reasoning_effort`.
- La espera activa de finalizaciones (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU en vuelo.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni datos de entrenamiento del modelo base.
- El modelo base es un GGUF de Unsloth; la licencia MIT declarada en el paquete debe verificarse contra la del checkpoint de origen antes de uso comercial.
- El identificador del paquete (`UD-Q4_K_XL`) y el fichero de origen (`Q8_0`) no coinciden en la etiqueta de cuantizacion, lo que conviene aclarar antes de desplegar en produccion.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
