# hantungpao/strata-ep2-loop-qwen4

## Resumen

Strata EP2+Loop es un parche de motor de inferencia, no un modelo de pesos completo. Lo publica el usuario hantungpao sobre el motor open source Strata y su objetivo es habilitar la combinación de dos técnicas que el proyecto upstream rechaza explícitamente: la decodificación en paralelo de dos tarjetas (EP2, tensor + expert parallel) y el adaptador Loop de profundidad recurrente. El modelo base sobre el que opera es Qwen4-35B-A3B, un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, según la nomenclatura del identificador.

La relevancia del repositorio es práctica: demuestra que un MoE de ese tamaño puede servirse con 256K de contexto en dos GPUs consumer de 12 GB (2× RTX 3060) manteniendo los 10.240 expertos residentes en VRAM y sin fallos de experto en CPU. El autor reporta 78,6 tok/s de media en caliente con Loop activo, frente a 54,6 tok/s del camino layer-split convencional con Loop, y 103-110 tok/s con EP2 sin Loop.

El repositorio contiene el parche, la receta de compilación, la configuración de ejemplo y los resultados medidos. No incluye los pesos GGUF de Qwen4-35B-A3B ni el adaptador Loop, que el usuario debe obtener por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4) con capas core recurrentes vía adaptador Loop; decodificación EP2 (tensor + expert parallel) en Strata |
| Parametros totales | 35B (según identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (según identificador A3B; no confirmado en la model card) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | GGUF UD-IQ4_XS para pesos; KV cache en int8 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (pesos base) + safetensors (adaptador Loop) |
| Expertos enrutados | 256 |
| Geometría del motor | q4_lite (n_embd 2048, n_ff 512) |
| Precisión KV | int8 |
| Drafting | MTP (multi-token prediction), automático |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados más un experto compartido, con las matrices densas (GDN/QSA, experto compartido y cabeza de salida) distribuidas en tensor parallel entre dos GPUs y los expertos enrutados en expert parallel, cada uno residente en una sola tarjeta con colocación hottest-first y swaps adaptativos. La ruta EP2 realiza dos all-reduce por capa mediante un mailbox mapeado en host.

La innovación del port es el "dual-coda itinerary": las capas core en el rango [12, 28) se ejecutan dos veces por token con un adaptador entrenado de pequeño tamaño, y cada pasada mantiene slots de estado GDN y QSA independientes para que la recurrencia y la atención de la segunda pasada no aliasen el estado de la primera. El autor no detalla en la model card el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base y no está disponible en la documentación proporcionada.

El parche incluye tres correcciones de toolchain obligatorias: forzar la geometría q4_lite (la geometría flash_next por defecto falla la comprobación de bloques nativos de experto porque 640 no es múltiplo del bloque de cuantización de 256), sustituir `cudaDeviceProp::clockRate` (eliminado en CUDA 13) por `cudaDevAttrClockRate` con fallback, y fijar `CMAKE_INSTALL_RPATH "$ORIGIN"` para superar la comprobación de empaquetado del build desde fuente.

## Capacidades

- Generación de texto con razonamiento multi-paso; el adaptador Loop reduce drásticamente los tokens de pensamiento (55 frente a 705 en el problema de las tuberías, mismo resultado correcto).
- Razonamiento aritmético y detección de errores plantados: el autor reporta que el modelo detecta una multiplicación errónea (17×4 escrito como 58) y la corrige con una segunda descomposición.
- Resolución de trampas lógicas clásicas (bat-and-ball, cajas mal etiquetadas).
- Generación de código: solución O(n) correcta con tests de casos límite para una tarea de `second_largest_unique`.
- Contexto largo real: prefill de 121.851 tokens a 939 tok/s y generación posterior sin OOM con ~210 MB de VRAM libre por tarjeta.
- Decodificación especulativa con MTP como drafter, verificada contra el objetivo con Loop.
- Capacidad de desactivar Loop por petición (`loop_passes=1`) sin reiniciar el motor, para priorizar velocidad.
- Idiomas: inglés y chino.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Servicio de razonamiento en hardware de gama media: desplegar un MoE de 35B con 256K de contexto en dos RTX 3060 de 12 GB permite ofrecer razonamiento de calidad a coste de hardware bajo, con los 10.240 expertos residentes y sin misses de CPU.
- Razonamiento con presupuesto de tokens ajustado: el modo Loop reduce los tokens de pensamiento hasta ~13× en problemas aritméticos, lo que abarata la factura de inferencia en tareas donde la latencia de salida importa más que el throughput bruto.
- Análisis de documentos largos: con 262.144 tokens de ventana y prefill medido a 939 tok/s sobre 121.851 tokens, es adecuado para resumir o consultar contratos, informes o bases de código extensas en una sola pasada.
- Asistencia a la programación en local: la generación de código verificada con casos límite y el contexto largo permiten integrarlo en editores o pipelines de revisión que necesitan ver varios ficheros a la vez.
- Moderación y verificación de cálculos: la capacidad demostrada de detectar errores aritméticos plantados sirve para pipelines de doble comprobación de cifras en informes financieros o técnicos.
- Investigación sobre paralelismo de inferencia: el repositorio sirve como banco de pruebas reproducible de EP2+Loop, con JSON crudo de benchmarks en `bench/`, para estudiar el equilibrio entre tensor parallel, expert parallel y decodificación especulativa.
- Despliegue bilingüe inglés-chino: atención o generación para usuarios de ambos idiomas en una única instancia.

## Benchmarks y rendimiento

Hardware de referencia: 2× RTX 3060 12 GB (segunda tarjeta en PCIe Gen3 x4), Intel Core i5-7500, 31 GB de RAM. Modelo Qwen4-35B-A3B UD-IQ4_XS + adaptador Loop, contexto 262.144, drafting MTP, KV int8. Ensayos de 500 tokens, temperatura 0,7, con calentamiento y tres repeticiones en caliente más una generación larga de 2.000 tokens.

| Configuracion | Media en caliente (tok/s) | Larga 2000 tok (tok/s) | Aceptacion del draft | Expertos residentes |
|---|---:|---:|---:|---:|
| EP2+Loop (este port) | 78,6 | 78,9 | ~72–75% | 10240/10240 |
| EP2 sin Loop | 103–110 | no disponible | 70–77% | 10240/10240 |
| Layer-split + Loop (stock) | 54,6 | ~75 | ~30–40% | no aplica |

Tasa de acierto de caché de expertos: 94,9%, con `cpu_miss_layers=0` durante el benchmark registrado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Exactamente 2 GPUs CUDA (requisito de EP2). Probado en 2× RTX 3060 12 GB (sm_86); otras parejas de 2×12 GB o más deberían funcionar, según el autor, pero no están testadas.
- ~31 GB de RAM de sistema para streaming de expertos y buffers KV en host.
- Toolchain CUDA 13 para compilar desde fuente.
- VRAM: el modelo UD-IQ4_XS más KV int8 y slots de experto cabe en 2×12 GB con `--kv-resident 8192` y `--vram-reserve-mib 192`; en la prueba de contexto largo quedaban ~210 MB libres por tarjeta.
- No cabe en una sola GPU consumer de 12 GB con esta configuración; el requisito de dos tarjetas es estructural del camino EP2.
- Despliegue mediante el motor Strata compilado desde fuente (Docker con `CUDA_ARCHITECTURES=86`); no se documenta soporte de vLLM, llama.cpp u Ollama para esta ruta.
- Throughput medido: 78,6 tok/s con Loop y 103-110 tok/s sin Loop; prefill de 939 tok/s en un prompt de 121.851 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput en 2×3060 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strata EP2+Loop (Qwen4-35B-A3B) | 35B totales / ~3B activos | 262.144 | 78,6 tok/s (Loop) / 103–110 (sin Loop) | MIT | Repo de parche + pesos base aparte |
| Qwen4-35B-A3B en Strata layer-split + Loop | 35B / ~3B activos | 262.144 | 54,6 tok/s | MIT | Motor upstream |
| Qwen4-35B-A3B en Strata EP2 sin Loop | 35B / ~3B activos | 262.144 | 103–110 tok/s | MIT | Motor upstream (PR #9420) |

No se dispone de datos de benchmarks estándar ni de comparación con modelos de otros fabricantes en la información proporcionada; la comparativa se limita a las tres configuraciones medidas por el autor sobre el mismo modelo base y hardware.

## Limitaciones y advertencias

- No es un modelo: es un parche de motor más documentación. Sin los pesos GGUF de Qwen4-35B-A3B y el adaptador `Qwen4-35B-A3B-Loop.safetensors` no se puede ejecutar.
- Requiere exactamente dos GPUs CUDA; no hay ruta de una sola tarjeta ni de CPU documentada para EP2.
- La ruta EP2 es experimental (PR #9420) y el propio upstream rechaza la combinación con adaptadores Loop; la estabilidad a largo plazo en producción no está avalada por el proyecto principal.
- Solo inglés y chino; no se documenta soporte de español ni de otros idiomas.
- El autor no reporta métricas de sesgo ni de tasa de alucinación; los benchmarks de calidad se limitan a cinco preguntas de razonamiento, una muestra demasiado pequeña para extrapolar.
- El throughput depende de la topología PCIe: la segunda tarjeta del banco de pruebas iba en Gen3 x4, lo que puede infrautilizar el ancho de banda en configuraciones distintas.
- La licencia MIT del repositorio cubre el parche; la licencia de los pesos base y del adaptador debe verificarse por separado antes de uso comercial.
- El rendimiento medido con Loop baja aproximadamente un 25-30% frente a EP2 sin Loop; hay que elegir entre velocidad y reducción de tokens de pensamiento.
- La documentación está parcialmente en chino tradicional y el repositorio no tiene descargas ni likes en el momento de la consulta, lo que indica ausencia de validación por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hantungpao/strata-ep2-loop-qwen4
- Motor Strata: https://github.com/Niko1221/Strata
- PR de EP2 en Strata: https://github.com/Niko1221/Strata/pull/9420
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
