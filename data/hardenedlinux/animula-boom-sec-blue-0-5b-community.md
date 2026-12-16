# HardenedLinux/Animula-Boom-Sec-Blue-0.5B-Community

## Resumen

Animula-Boom-Sec-Blue-0.5B-Community es un modelo de lenguaje de 0,5B parámetros especializado en revisión de seguridad, derivado de Qwen2.5-0.5B-Instruct y distribuido por HardenedLinux (donado por HardenedVault Zero Lab). Su propósito es analizar ventanas de comportamiento de 112 tokens procedentes de telemetría de kernel Linux, OpTC y CMSCSE, y devolver un veredicto estructurado en S-expression con la clasificación benigno/ataque, la categoría entre 10 clases y una puntuación de confianza.

La propuesta técnica es poco convencional: el modelo se empaqueta en formato propietario `sonicboom-lite` (`.sbm`, `SBLK fmt 2 / ABI 1`) con vocabulario embebido de 4.096 tokens, se ejecuta en C11 puro sin coma flotante ni asignación dinámica de memoria (`malloc`), y está firmado con SPHINCS+-BLAKE2s-128s para verificación en carga. Todo ello apunta a un caso de uso muy concreto: sensores de defensa activa en kernel que no pueden depender de runtimes multi-hilo con FPU ni de heap dinámico.

Es relevante ahora porque demuestra que un SLM de 0,5B puede integrarse en el camino crítico de un sistema de seguridad con latencia determinista (0OD, salida byte a byte idéntica entre rutas escalar, AVX2 y AVX-VNNI), algo poco habitual en el ecosistema de modelos abiertos orientado a GPUs y servidores de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2.5-0.5B-Instruct, con poda estructurada Group-32 en FFN (-25% de ancho: 4.864 → 3.648), `fold_rmsnorm`, ventana estática `keep_head_tail` de `seq=112` y cabeza MLP de 2 capas para el veredicto (`SBLP v2`) |
| Parámetros totales | 365.238.144 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 112 tokens (ventana estática de comportamiento) |
| Tipos de cuantización | `Q8G32` (paquete i8, 304 MiB) y `Q4G32` (paquete i4, 155 MiB); ambos en formato `SBLK fmt 2 / ABI 1` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.sbm` (sonicboom-lite, con vocabulario `SBTK v1` embebido); el repositorio incluye también safetensors y GGUF según los tags |
| Librería | `sonicboom` |
| Firma del paquete | SPHINCS+-BLAKE2s-128s, verificada contra `boom-model.pk` |
| MACs por inferencia | 31,64B (-36,58% frente a la línea base de 49,89B) |
| Scratch en runtime | 4,64 MiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct y aplica una poda estructurada Group-32 sobre las capas FFN, reduciendo el ancho de 4.864 a 3.648 unidades (-25%). Se incorpora `fold_rmsnorm` y una ventana estática `keep_head_tail` de 112 tokens, lo que fija la longitud de entrada y simplifica la gestión de memoria. La salida no es texto libre generado token a token, sino un veredicto en S-expression producido por una cabeza MLP de 2 capas (`SBLP v2`) sobre el estado del modelo. El coste computacional declarado es de 31,64B MACs por inferencia.

El diseño está orientado a determinismo y seguridad de ejecución: C11 estricto, cero `malloc` en runtime, cero operaciones en coma flotante y ausencia de alarmas en Frama-C Eva. La propiedad `0OD` (Zero Output Decay) garantiza que las rutas SCALAR, AVX2 y AVX-VNNI producen salidas 100% idénticas byte a byte, verificado en Intel Core Ultra 9 185H y en 200/200 ejecuciones repetidas sobre AMD Ryzen 5 5500 sin discrepancias. El paquete se firma con SPHINCS+-BLAKE2s-128s y se valida en carga; la clave secreta correspondiente se mantiene offline. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de ventanas de comportamiento de seguridad en Linux/OpTC/CMSCSE: veredicto binario benigno/ataque, categoría entre 10 clases y confianza en rango 50..100.
- Salida estructurada en S-expression composable: `(verdict (v 1) (attack #t|#f) (category <10-class>) (conf 50..100) (truncated #t|#f))`.
- Inferencia determinista con salida byte a byte idéntica entre rutas de kernel (SCALAR, AVX2, AVX-VNNI).
- Ejecución en un solo núcleo de CPU (`taskset -c 0`), sin FPU ni heap dinámico, apta para sensores de kernel y defensa activa.
- Verificación criptográfica post-cuántica del paquete en carga (SPHINCS+-BLAKE2s-128s).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido. El modelo está orientado a una tarea acotada de clasificación, no a generación conversacional abierta.

## Casos de uso

- Sensores de defensa activa en kernel Linux: el modelo evalúa ventanas de 112 tokens de telemetría del kernel y devuelve un veredicto en microsegundos en la ruta rápida (`OBG-NG`, P99.9 de 2,24–2,40 µs en el benchmark de stream de eventos de 1 MB), escalando solo las ventanas sospechosas al SLM de 304 MiB. Es adecuado porque no requiere FPU ni `malloc`, lo que permite integrarlo en contextos de kernel donde un runtime convencional sería inviable.
- Clasificación de eventos de seguridad en producción con requisitos de determinismo: al garantizar salidas idénticas entre rutas de ejecución, el modelo es apto para auditoría reproducible donde dos ejecuciones sobre la misma entrada deben producir el mismo veredicto byte a byte.
- Despliegue en hosts con RAM limitada: el paquete i4 de 155 MiB permite ejecutar el modelo cuando el host no puede alojar los 304 MiB del paquete i8, con la contrapartida de mayor tasa de falsos positivos (FPR de 29,47% en CMSCSE-red frente a 8,17% en i8).
- Filtrado de falsos positivos en alertas de OpTC: con una precisión de 99,10% en OpTC (paquete i8), el modelo puede colocarse como segunda etapa de triaje para descartar alertas benignas antes de escalar a analistas humanos.
- Análisis de ventanas de comportamiento en entornos Linux nativo: el F1 de 0,9736 en LinuxNative (con solo 4 falsos negativos de 164 hard-negatives) lo hace adecuado para distinguir actividad legítima de patrones de ataque en ese dominio.
- Integración en pipelines de seguridad con verificación de integridad del modelo: la firma SPHINCS+-BLAKE2s-128s y la verificación en carga permiten distribuir el paquete en entornos donde la cadena de suministro del modelo debe ser auditable, rechazando paquetes manipulados con `SBL_E_SIG (-5)`.
- Evaluación offline de telemetría histórica: el modelo puede procesar lotes de ventanas de 112 tokens en un solo núcleo (0,47 eventos/s en el paquete i8 con AVX-VNNI sobre Intel Core Ultra 9 185H), suficiente para análisis retrospectivo de conjuntos de eventos acotados.

## Benchmarks y rendimiento

Evaluación ciega de un solo disparo sobre 1.017 ventanas de comportamiento Linux/OpTC/CMSCSE no vistas, ejecutada en C11 puro mediante `sbl_load + sbl_eval_text + sbl_format_verdict`:

| Métrica | i8 (304 MiB) | i4 (155 MiB) |
|---|---|---|
| Precisión de categoría (10 clases) | 84,37% | 73,84% |
| F1 global de ataque | 0,8074 (P 0,8339 / R 0,7825) | 0,7141 |
| Precisión OpTC | 99,10% (R 74,83%, F1 0,8527) | 99,09% (F1 0,8482) |
| F1 LinuxNative | 0,9736 (4/164 FP en hard-negatives) | 0,9701 (6/164 FP) |
| FPR CMSCSE-red | 8,17% | 29,47% |
| Escenarios canónicos de runtime | 4/4 | No disponible |

Rendimiento en un solo núcleo (`taskset -c 0`), prefill para ventana fija de 112 tokens (entrada de 289 B):

| CPU | Paquete | Ruta | Prefill (tok/s) | P50 | P99 | eventos/s |
|---|---|---:|---:|---:|---:|---:|
| Intel Core Ultra 9 185H | i8 (304 MiB) | AVX-VNNI | 52,93 | 2.115,8 ms | 2.220,3 ms | 0,4726 |
| Intel Core Ultra 9 185H | i8 (304 MiB) | AVX2 | 48,29 | 2.319,2 ms | 2.344,1 ms | 0,4312 |
| Intel Core Ultra 9 185H | i8 (304 MiB) | SCALAR | 30,24 | 3.703,2 ms | 3.787,6 ms | 0,2700 |
| Intel Core Ultra 9 185H | i4 (155 MiB) | AVX-VNNI | 51,85 | 2.160,3 ms | 2.188,3 ms | 0,4629 |
| AMD Ryzen 5 5500 | i8 (304 MiB) | AVX2 | 53,03 | 2.112,1 ms | 2.124,3 ms | 0,4734 |
| AMD Ryzen 5 5500 | i8 (304 MiB) | SCALAR | 29,97 | 3.737,5 ms | — | 0,2674 |
| AMD Ryzen 5 5500 | i4 (155 MiB) | AVX2 | 47,86 | 2.340,2 ms | — | 0,4271 |
| AMD Ryzen 5 5500 | i4 (155 MiB) | SCALAR | 8,68 | 12.900,4 ms | — | 0,0775 |

Ruta rápida `OBG-NG` (GC de baja latencia en tiempo real): P99.9 de 2,24–2,40 µs y máximo de 2,44–4,26 µs en el benchmark de stream de eventos de 1 MB. El modelo solo se invoca en la ruta lenta cuando la ventana de 112 tokens resulta sospechosa.

## Requisitos de hardware

- VRAM: no aplica en el modo de despliegue canónico; el modelo está diseñado para ejecutarse en CPU. El paquete i8 ocupa 304 MiB en disco/RAM y el i4 155 MiB, con 4,64 MiB de scratch en ambos casos.
- GPU recomendadas: no se documentan; el diseño excluye explícitamente la dependencia de FPU y de runtimes multi-hilo.
- Cabe en CPU de consumo: sí. Se han publicado mediciones en Intel Core Ultra 9 185H y AMD Ryzen 5 5500, ambos con un solo núcleo fijado mediante `taskset -c 0`.
- Aceleración: AVX-VNNI (52,93 tok/s en i8), AVX2 (48,29–53,03 tok/s) y ruta escalar (29,97–30,24 tok/s en i8). El i4 en escalar sobre Ryzen 5 5500 cae a 8,68 tok/s.
- Opciones de despliegue: runtime `sonicboom` / `animula-ng` en C11 puro con formato `.sbm`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye tags de safetensors y GGUF, pero la información disponible no detalla su uso operativo.
- Latencia y throughput: P50 de 2.112,1–2.344,1 ms por ventana de 112 tokens en las rutas vectoriales (AVX2/AVX-VNNI), equivalente a 0,43–0,47 eventos/s por núcleo. La ruta rápida `OBG-NG` opera en el orden de microsegundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Animula-Boom-Sec-Blue-0.5B-Community | 0,5B (365M en metadatos) | 112 tokens | Clasificación de seguridad Linux/OpTC/CMSCSE, C11 sin FPU ni `malloc` | Apache 2.0 | Hugging Face, paquetes `.sbm` firmados |
| Qwen2.5-0.5B-Instruct (modelo base) | 0,5B | 32.768 tokens (según especificaciones públicas de Qwen2.5) | Instrucción generalista, multilingüe | Apache 2.0 | Hugging Face, safetensors/GGUF |
| Modelos de clasificación de seguridad basados en SLM | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas especializadas en clasificación de seguridad sobre SLM no está disponible en la información proporcionada. Frente a su modelo base, Animula-Boom-Sec-Blue reduce drásticamente el contexto (112 tokens frente a la ventana larga de Qwen2.5), elimina la generación libre en favor de una salida estructurada y sustituye el runtime estándar por un ejecutable C11 determinista con firma post-cuántica.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente para ventanas de comportamiento Linux/OpTC/CMSCSE de 112 tokens; fuera de ese dominio su comportamiento no está caracterizado.
- El paquete i4 presenta una tasa de falsos positivos notablemente superior en CMSCSE-red (29,47% frente a 8,17% del i8) y una precisión de categoría 10,5 puntos inferior; el autor lo recomienda solo cuando la RAM del host no puede alojar los 304 MiB del i8.
- La precisión de OpTC es alta (99,10%) pero el recall es bajo (74,83%), lo que implica que aproximadamente una cuarta parte de los casos positivos de OpTC no se detectan.
- El soporte de idiomas se limita a inglés (`en`); no hay evidencia de comportamiento en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el paquete está firmado con SPHINCS+-BLAKE2s-128s y verificado contra `boom-model.pk`; cualquier modificación de los pesos invalida la firma y provoca el rechazo en carga con `SBL_E_SIG (-5)`.
- El formato `.sbm` y la librería `sonicboom` son propietarios y poco extendidos; no se documenta compatibilidad con los runtimes de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- El modelo no es conversacional en el sentido habitual: produce un veredicto estructurado, no texto libre, por lo que no debe emplearse para tareas generativas generales.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni proceso de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de generalización.
- La ventana fija de 112 tokens implica truncamiento cuando la evidencia de comportamiento excede esa longitud; el propio veredicto incluye un campo `truncated` para señalarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HardenedLinux/Animula-Boom-Sec-Blue-0.5B-Community
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Organización HardenedLinux: https://huggingface.co/HardenedLinux
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
