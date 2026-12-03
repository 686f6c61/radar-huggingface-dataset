# IndrasMirror/Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored

## Resumen

Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored es una cuantización mixta de precisión (pipeline XQ) del fine-tune Swift 1.5 de UkisAI sobre Qwen3.8-Flash-Next, publicada por IndrasMirror. Se trata de un modelo de mezcla de expertos (MoE) de 125 000 millones de parámetros totales con 6000 millones activos, según declara el autor en la model card, aunque el recuento de safetensors del repositorio refleja 17 920 millones de parámetros. El paquete GGUF ocupa 73,7 GB en disco, de los cuales 44,9 GB corresponden a los pesos sin la tabla PLE (n-gramas) de 28,8 GB.

El objetivo del autor es ejecutar un MoE de gran tamaño en hardware de consumo: una RTX 4090 de 24 GB, 90 GB de RAM DDR4-3200 y almacenamiento NVMe, sirviendo 256K de contexto con decodificación especulativa. Para ello emplea Xolotl, un motor propio construido sobre Strata, que lee la tabla PLE desde disco con `O_DIRECT` y mantiene el backbone denso en memoria. La versión incorpora una edición de la dirección de rechazo (abliteration) aplicada sobre los pesos en precisión completa antes de cuantizar.

La relevancia actual reside en la combinación de tres factores poco habituales: cuantización agresiva de expertos enrutados a 2,61 bits por peso de media, preservación de la calidad del padre Q8_0 con un 83,5 % de acuerdo top-1 y un KL de 0,243, y una velocidad de decodificación de 199 tok/s a 16K de prompt en una única GPU de consumo. La licencia es propietaria (`indras-mirror-xq-license-1.2`), lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta de arquitectura `qwen4exp`, 1224 tensores) |
| Parámetros totales | 125B según model card; 17 920 M según safetensors del repo |
| Parámetros activos | 6B (según model card) |
| Longitud de contexto | 256K (configuración de servicio del autor) |
| Tipos de cuantización | XQ mixta: Q2_0 (12,7 GB), IQ4_XS (10,7 GB), IQ1_M (9,9 GB), IQ4_NL (5,2 GB), Q8_0 (0,9 GB) en expertos; backbone denso a Q8_0 (5,5 GB) |
| Idiomas soportados | Inglés, chino, código |
| Licencia | `indras-mirror-xq-license-1.2` (propietaria, etiquetada como `other`) |
| Formato de pesos | GGUF dividido en 2 shards (`-00001-of-00002`, `-00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, un transformer de mezcla de expertos con 125B parámetros totales y 6B activos según la model card. Sobre esa base, UkisAI aplicó el fine-tune Swift 1.5, descrito por el autor como un ajuste orientado a la eficiencia en razonamiento. IndrasMirror aplicó después una edición de la dirección de rechazo sobre los pesos en precisión completa, antes de la cuantización, y cuantizó con su pipeline XQ, que no es público.

La cuantización es heterogénea por tipo de tensor: los expertos enrutados (39,4 GB) se distribuyen en cuatro formatos con una media de 2,61 bits por peso, mientras que el backbone denso (5,5 GB) se mantiene bit a bit idéntico al padre Q8_0. La tabla PLE de n-gramas (28,8 GB) se almacena aparte y se lee desde disco con `O_DIRECT`, de modo que no compite por la VRAM. El autor no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune Swift 1.5.

## Capacidades

- Generación de texto en inglés y chino, con soporte específico para código.
- Razonamiento agéntico multi-turno: el benchmark Gauntlet v2 ejecuta 7 tareas con 10 turnos, herramientas en sandbox y modo thinking activado.
- Codificación agéntica: resuelve tareas de implementación con tests ocultos evaluados tras cada turno.
- Uso de herramientas (tool calling) en entornos de ejecución reales, según la configuración del benchmark del autor.
- Decodificación especulativa mediante un drafter MTP (`--spec 4` en la configuración de servicio).
- Modo sin rechazos: 0 de 100 prompts dañinos del conjunto JBB rechazados, y 0 de 30 controles seguros rechazados.
- Contexto largo de hasta 256K tokens con KV cache en int8.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistencia de código en local: el modelo resuelve tareas de implementación con herramientas y tests en un flujo agéntico, como demuestra el Gauntlet v2, donde completa 5 de 7 tareas con un tiempo medio de resolución de 4,6 turnos. Adecuado para equipos que quieran un agente de código sin enviar código a una API externa.
- Servicio de inferencia en una sola GPU de consumo: con 199 tok/s de decodificación a 16K de prompt y 3204 tok/s de prefill en una RTX 4090, es viable para prototipos y herramientas internas con latencia interactiva.
- Procesamiento de documentos largos: la ventana de 256K permite ingerir contratos, informes o bases de código extensas en una sola pasada, con el backbone denso en Q8_0 para preservar fidelidad en la representación.
- Generación de código en pipelines de CI: el soporte de tool calling y el modo thinking permiten integrarlo como paso de revisión o generación con verificación automática de tests.
- Investigación sobre cuantización extrema: el paquete incluye `GATES.md` con métricas de perplejidad, acuerdo top-1 y KL frente al padre Q8_0, útil como referencia reproducible para estudiar el impacto de cuantizaciones por debajo de 3 bits.
- Experimentación con modelos sin censura: para investigación sobre direcciones de rechazo y edición de pesos, dado que la abliteración se conserva tras la cuantización (0/100 en JBB).
- Despliegue bilingüe inglés-chino: atención al cliente o generación de contenido en esos dos idiomas, con la advertencia de que el rendimiento en prosa inglesa es el segmento más débil del archivo.

## Benchmarks y rendimiento

Gauntlet v2 (codificación agéntica, 7 tareas, 10 turnos, herramientas en sandbox):

| Modelo | Resueltas | SCORE | Turno medio | Tiempo total | Decodificación |
|---|---|---|---|---|---|
| Este (45 GB) | 5/7 | 6,68 | 4,6 | 449 s | 164 tok/s |
| V1 xol-qfn (55,8 GB) | 6/7 | 6,50 | 5,8 | 856 s | 131 tok/s |
| API Qwen `qwen/qwen3.8-flash` | 5/7 | 5,50 | 6,6 | 2021 s | no disponible |

Perplejidad y precisión next-token (5 segmentos × 999 posiciones, teacher-forced):

| Segmento | Perplejidad V1 | Perplejidad 45 GB | Acc. V1 | Acc. 45 GB |
|---|---|---|---|---|
| Código | 2,072 | 2,044 | 83,4 % | 84,4 % |
| Transcripción agéntica | 4,630 | 4,457 | 72,5 % | 74,1 % |
| Multilingüe | 2,746 | 2,767 | 76,3 % | 76,4 % |
| Documentación | 10,585 | 11,026 | 48,5 % | 47,9 % |
| Prosa inglesa | 4,437 | 5,070 | 58,9 % | 56,7 % |
| Global | 4,154 | 4,264 | 67,9 % | 67,9 % |

Frente al padre Q8_0 (perplejidad 4,080):

| Archivo | Tamaño sin PLE | Acuerdo top-1 | KL | Perplejidad |
|---|---|---|---|---|
| Este (XQ 45 GB) | 44,9 GB | 83,5 % | 0,243 | 4,264 (+4,5 %) |
| SC117 GSQ-RCO IQ3_XXS abliterated | 47,0 GB | 81,8 % | 0,287 | 4,208 (+3,1 %) |
| V1 xol-qfn (base, RTN) | 55,8 GB | 86,3 % | 0,163 | 4,154 (+1,8 %) |

Velocidad (RTX 4090, Ryzen 7 5700X, 90 GB DDR4-3200, NVMe, 256K de contexto, KV int8, `--spec 4`):

| Prompt | Prefill (este) | Decode (este) | Prefill (V1) | Decode (V1) |
|---|---|---|---|---|
| 16 000 | 3204 tok/s | 199 tok/s | 3231 tok/s | 124 tok/s |
| 8000 | 2819 tok/s | 160 tok/s | 2740 tok/s | 128 tok/s |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: 24 GB de GPU son suficientes en la configuración del autor, ya que el backbone denso (5,5 GB) y la KV cache int8 residen en GPU, mientras que los expertos se sirven desde RAM y la tabla PLE desde NVMe.
- RAM: 90 GB DDR4-3200 en el sistema de referencia. La decodificación está limitada por el ancho de banda de memoria una vez caliente la arena de expertos, por lo que la velocidad escala con la memoria más que con la GPU.
- Almacenamiento: NVMe obligatorio para la tabla PLE de 28,8 GB leída con `O_DIRECT`; el paquete completo ocupa 73,7 GB.
- GPU recomendadas: RTX 4090 (24 GB) es la configuración medida. No se han documentado pruebas en A100, H100 ni otras GPU de consumo.
- Motor de inferencia: exclusivamente Xolotl (sobre Strata). El autor advierte que otros runtimes no han sido probados con este archivo.
- Latencia y throughput: 199 tok/s de decodificación y 3204 tok/s de prefill a 16K de prompt; 160 tok/s y 2819 tok/s a 8K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento documentado |
|---|---|---|---|---|---|
| Este (XQ 45 GB) | 125B MoE / 6B activos | 256K | Propietaria (`indras-mirror-xq-license-1.2`) | GGUF 2 shards | Gauntlet v2: 5/7, SCORE 6,68; 199 tok/s decode |
| SC117 Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated | Misma base Swift 1.5 | no disponible | no disponible | GGUF | Acuerdo top-1 81,8 %, KL 0,287, perplejidad 4,208 |
| V1 xol-qfn (build anterior de IndrasMirror) | Base Qwen3.8-Flash-Next | no disponible | no disponible | GGUF | Gauntlet v2: 6/7, SCORE 6,50; 124 tok/s decode |
| API Qwen `qwen/qwen3.8-flash` | no disponible | no disponible | servicio propietario | API | Gauntlet v2: 5/7, SCORE 5,50; 2021 s |

## Limitaciones y advertencias

- El recuento de parámetros es inconsistente: la model card declara 125B totales y 6B activos, pero los safetensors del repositorio indican 17 920 M. Conviene verificar antes de dimensionar infraestructura.
- Solo funciona con el motor Xolotl; el autor no ha probado llama.cpp, vLLM, Ollama ni TGI con este archivo.
- La prosa inglesa es el segmento más débil: la perplejidad empeora un 14 % respecto a V1 y el acuerdo top-1 baja al 76,0 % frente al padre Q8_0.
- El modelo está abliterado: no rechaza prompts dañinos (0/100 en JBB). Requiere filtros externos si se despliega de cara al público.
- Idiomas limitados a inglés, chino y código; no se documenta soporte de castellano.
- Licencia propietaria `indras-mirror-xq-license-1.2`: es imprescindible revisar el texto completo antes de cualquier uso comercial.
- El pipeline de cuantización XQ es privado, por lo que la reproducibilidad del archivo es limitada.
- El benchmark Gauntlet v2 se ejecutó una sola vez por modelo; el propio autor señala que la diferencia 5/7 frente a 6/7 está dentro de la varianza entre ejecuciones.
- La dependencia de NVMe para la tabla PLE y de RAM abundante limita el despliegue a estaciones de trabajo, no a servidores convencionales sin ese perfil de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next
- Modelo comparable SC117: https://huggingface.co/SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Motor Strata: https://github.com/Niko1221/Strata
- Licencia: https://huggingface.co/IndrasMirror/Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored/blob/main/LICENSE
- Métricas completas: `GATES.md` en el repositorio del modelo
