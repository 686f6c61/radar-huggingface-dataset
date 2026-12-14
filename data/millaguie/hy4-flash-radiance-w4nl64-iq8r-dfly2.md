# millaguie/Hy4-flash-radiance-W4NL64-IQ8R-DFly2

## Resumen

Hy4-flash-radiance-W4NL64-IQ8R-DFly2 es un contenedor cuantizado y reempaquetado del modelo tencent/Hy4-flash, publicado por el usuario millaguie. No es una release oficial de Tencent ni cuenta con su respaldo: se trata de una conversión del checkpoint en BF16 a un formato propietario denominado radiance (`.rad`, 140 GiB) pensado para servirse en GPU AMD mediante el servidor de inferencia radiance 2.2.0 y un conjunto de plugins externos.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 512 expertos enrutados por capa y 41 capas, más un tronco denso con atención MLA, expertos compartidos, tablas Engram en cuatro capas y un drafter de decodificación especulativa DFly2. La conversión aplica GPTQ de 4 bits a los expertos enrutados (códigos `w4nl64` con rotación Hadamard de 128 y escala E4M3 cada 64 pesos), IQ8R al tronco y al drafter, y códigos E4M3 a las tablas Engram, reduciendo estas últimas de 118 GiB a 59 GiB. La torre de visión se elimina: el contenedor es solo texto.

Su relevancia es acotada pero técnica: demuestra que un MoE de gran tamaño puede servirse en hardware AMD consumer/prosumer (dos Radeon AI PRO R9700 de 32 GB) con expertos escalonados entre VRAM y memoria de host, tablas Engram leídas desde NVMe y decodificación especulativa selectiva. El contexto máximo declarado es de 65.536 tokens y la licencia es la tencent-hy-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, expertos compartidos, tablas Engram y drafter DFly2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (512 expertos enrutados por capa, 41 capas) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | GPTQ 4 bits (`w4nl64`) en expertos enrutados; IQ8R en tronco y drafter; E4M3 en tablas Engram; bf16 sin cambios en indexer, normas, router, hyper-connections, `lm_head` y `kv_a` |
| Idiomas soportados | no disponible (la calibración GPTQ usó conversaciones de agentes con tool calling en español) |
| Licencia | tencent-hy-license (licencia "other" con nombre propio) |
| Formato de pesos | Contenedor radiance `.rad` (140 GiB, dividido en cuatro partes de menos de 50 GB), no Transformers ni GGUF |
| Modelo base | tencent/Hy4-flash (revisión `d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959`) |
| Profundidad del drafter | 5 |
| Tamaño del repositorio | 150,7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 41 capas y 512 expertos enrutados por capa, complementado con un tronco denso (proyecciones de atención, FFN densa, experto compartido y proyecciones latentes de los expertos), atención MLA con `kv_a` y `kv_b` (esta última almacenada en forma absorbida, por cabeza, para una caché KV latente), hyper-connections y tablas Engram en cuatro capas. Sobre esa base se añade un drafter DFly2 de profundidad 5 para decodificación especulativa. La conversión añade también las constantes de hash de Engram, que el checkpoint original no incluye y que su código calcula al cargar.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. Lo que sí se documenta es el proceso de cuantización: la calibración GPTQ de los expertos se realizó con conversaciones de agentes que usan herramientas en español y con BigCodeBench-hard, un corpus privado que no se distribuye. El tronco y el drafter se cuantizaron a IQ8R (int8 rotado, redondeo al más cercano con búsqueda de escala, sin calibración). Las tablas Engram se almacenan como códigos E4M3 de un byte por valor, descartando las escalas por fila porque la RMSNorm posterior las cancela. La plantilla de chat se reescribió sustituyendo 22 llamadas `.format(HYTK)` por concatenación para que la renderice el motor Jinja de radiance, manteniendo el mismo prompt.

## Capacidades

- Generación de texto en modo solo texto: el contenedor no incluye torre de visión.
- Razonamiento y generación de código, con calibración específica sobre BigCodeBench-hard y conversaciones de agentes con herramientas.
- Tool calling y function calling: el modelo obtiene 79,56 % en BFCL v4 `non_live` con el drafter activado y 8 clientes concurrentes.
- Soporte de agentes y razonamiento multi-paso, evidenciado por el uso de conversaciones de agentes con herramientas en la calibración.
- Decodificación especulativa mediante drafter DFly2 de profundidad 5, con aceptación del 97 % en tool calls y del 66 % en código.
- Capacidades multilingües: no disponibles como dato explícito, aunque la calibración incluyó español.
- Etiquetas think: no disponible en la información proporcionada.
- Visión y audio: no soportados.

## Casos de uso

- Agentes con tool calling en producción: el modelo alcanza 79,56 % en BFCL v4 `non_live` y una tasa de aceptación del drafter del 97 % en tool calls, lo que lo hace adecuado para pipelines de agentes donde la latencia por turno importa y las llamadas a funciones son el patrón dominante.
- Generación de código asistida en IDE o CI/CD: con 66 % de tokens aceptados por el drafter y 79 tok/s en un cliente sobre prompts de código, es viable para autocompletado y revisión de parches en entornos con GPU AMD.
- Atención al cliente en español: la calibración GPTQ se hizo con conversaciones de agentes en español, y el contexto de 65.536 tokens permite gestionar hilos multi-turno largos con historial extenso.
- Procesamiento de documentos largos: la ventana de 65.536 tokens y un prefill de 3.290 tok/s (5,7K tokens) y 3.000 tok/s (18K tokens) permiten resumir o extraer información de contratos, informes o expedientes de decenas de miles de tokens.
- Servicio batch multi-cliente: sin especulación, el contenedor sostiene 207,6 tok/s con 4 clientes y 355 tok/s con 8 clientes (suma agregada), útil para colas de generación offline donde prima el throughput sobre la latencia individual.
- Evaluación e investigación de cuantización en hardware AMD: el contenedor sirve como referencia reproducible de GPTQ 4 bits + IQ8R + E4M3 sobre un MoE grande, con divergencia KL media de 0,186 frente a la pasada FP32 de referencia y 88,19 % de acuerdo top-1.
- Despliegue en entornos con VRAM limitada: al escalonar expertos entre dos Radeon AI PRO R9700 y memoria de host, y leer las tablas Engram desde NVMe, permite servir un MoE que no cabe en 64 GB de VRAM.

## Benchmarks y rendimiento

Mediciones realizadas en 2x AMD Radeon AI PRO R9700 (gfx1201, 32 GB cada una), tensor parallel 2, 64 GB de RAM de host, radiance 2.2.0, límite de potencia de 330 W por tarjeta, con benchmark contra la API HTTP y 256 tokens generados por petición.

| Escenario | Decode, 1 cliente | 4 clientes | 8 clientes | Prefill 5,7K | Prefill 18K |
|---|---|---|---|---|---|
| Sin especulación | 61,4 tok/s | 207,6 tok/s | 355 tok/s | 3.290 tok/s | 3.000 tok/s |

Rendimiento con DFly2 en prompts de chat (un cliente, incluyendo tiempo hasta el primer token):

| Prompt de chat | Sin especulación | DFly2 | Tokens aceptados |
|---|---|---|---|
| Código | 52,0 tok/s | 79,0 tok/s | 66 % |
| Tool calls | 48,1 tok/s | 83,8 tok/s | 97 % |
| Prosa en español | 55,0 tok/s | 54,2 tok/s | 31 % |
| Seis chats simultáneos (suma) | 128 tok/s | 109 tok/s | 51 % |

Calidad:

| Métrica | Valor |
|---|---|
| BFCL v4 `non_live` | 79,56 % (8 clientes, DFly2 activado) |
| Divergencia KL por posición frente a FP32 de referencia | 0,186 de media (10.851 posiciones, acuerdo top-1 88,19 %) |
| Muestreo greedy con y sin drafter | Texto idéntico byte a byte |

Comparativa en la misma máquina:

| Sistema | Prefill | Decode, 1 cliente | 4 clientes | 8 clientes | BFCL v4 `non_live` |
|---|---|---|---|---|---|
| llama.cpp (PR #32517), AngelSlim Q4_K_M GGUF, ajustado | 360 tok/s | 13,75 tok/s | — | — | — |
| Este contenedor, sin especulación | 3.290 tok/s | 61,4 tok/s | 207,6 tok/s | 355 tok/s | 79,56 % (con DFly2) |
| Qwen3.8-Flash-Next en radiance (todos los pesos en VRAM) | ~6.400 tok/s | 201 tok/s | 581 tok/s | 972 tok/s | 84,17 % |

El autor advierte de que las cifras DFly2 de la primera release estaban infladas: el benchmark usaba un prompt de completion crudo sobre el que el modelo entra en bucle (solo el 29,5 % de los 6-gramas de palabras de la salida son distintos), y un drafter predice muy bien un bucle, lo que produjo 109,8 tok/s con un cliente. La fila de seis chats se midió con kernels anteriores; el resto, con los actuales.

## Requisitos de hardware

- VRAM: el modelo no cabe en 64 GB de VRAM. Se probó con 2x AMD Radeon AI PRO R9700 (32 GB cada una) más 64 GB de RAM de host; los expertos se escalonan entre las tarjetas y memoria de host fijada, y las tablas Engram se leen desde un NVMe.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201) en configuración tensor parallel 2. No se documentan pruebas en otras GPU AMD ni en NVIDIA (radiance es un servidor para GPU AMD).
- GPU consumer: no disponible como dato; el despliegue de referencia usa dos tarjetas de 32 GB, por encima del rango consumer habitual.
- Almacenamiento: contenedor `.rad` de 140 GiB repartido en cuatro partes, más espacio para las tablas Engram en NVMe.
- Despliegue: exclusivamente radiance 2.2.0 (`docker pull stilldeadcode/radiance:2.2.0`) con los plugins radiance-hy4flash compilados contra esa versión (`tools/build-hip.sh`). No es compatible con Transformers, llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: 61,4 tok/s con un cliente sin especulación; 79,0 tok/s en código y 83,8 tok/s en tool calls con DFly2; prefill de 3.290 tok/s a 5,7K tokens y 3.000 tok/s a 18K tokens.
- Configuración recomendada: activar DFly2 solo con uno o dos clientes y en código o tool calls; para prosa y concurrencia alta, servir con `num-speculative-tokens: 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la misma máquina | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-radiance-W4NL64-IQ8R-DFly2 (este) | no disponible (MoE, 512 expertos, 41 capas) | 65.536 | 61,4 tok/s decode 1 cliente; 3.290 tok/s prefill; BFCL v4 79,56 % | tencent-hy-license | Hugging Face, contenedor `.rad` en 4 partes |
| tencent/Hy4-flash (BF16 original) | no disponible | no disponible | no disponible | tencent-hy-license | Hugging Face, checkpoint BF16 |
| AngelSlim Q4_K_M GGUF de Hy4-flash en llama.cpp | no disponible | no disponible | 13,75 tok/s decode 1 cliente; 360 tok/s prefill | tencent-hy-license | GGUF |
| Qwen3.8-Flash-Next en radiance | no disponible | no disponible | 201 tok/s decode 1 cliente; ~6.400 tok/s prefill; BFCL v4 84,17 % | no disponible | radiance, todos los pesos en VRAM |

## Limitaciones y advertencias

- No es una release oficial de Tencent: los pesos están cuantizados y reempaquetados, y Tencent no respalda esta versión.
- Requiere radiance 2.2.0 y los plugins radiance-hy4flash; sin ellos el servidor no reconoce la arquitectura y rechaza el archivo. No funciona con Transformers, llama.cpp, vLLM, TGI ni Ollama.
- Solo texto: la torre de visión se ha eliminado del contenedor.
- El formato `.rad` es propietario y el repositorio está dividido en cuatro partes que hay que descargar, concatenar y verificar con `sha256sum -c SHA256SUMS`.
- La decodificación especulativa DFly2 degrada el rendimiento en prosa en español (54,2 frente a 55,0 tok/s) y con seis chats concurrentes (109 frente a 128 tok/s); debe desactivarse en esos casos.
- Las métricas DFly2 de la primera release estaban infladas por un artefacto de bucle en el prompt de benchmark; las cifras válidas son las de la tabla de prompts de chat.
- La calibración GPTQ usó un corpus privado que no se distribuye, lo que limita la reproducibilidad de la cuantización.
- La divergencia KL media de 0,186 y el acuerdo top-1 del 88,19 % frente a FP32 implican degradación medible respecto al modelo original; no se han publicado evaluaciones exhaustivas de calidad más allá de BFCL v4.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Restricciones de licencia: la tencent-hy-license es una licencia "other" con términos propios; no se dispone del texto en la información proporcionada, por lo que debe revisarse antes de cualquier uso comercial.
- El modelo no cabe en 64 GB de VRAM y depende de memoria de host fijada y de lectura de las tablas Engram desde NVMe, lo que condiciona la latencia y el rendimiento sostenido.
- Idiomas soportados: no disponibles como dato explícito; la única evidencia es el uso de español en la calibración.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/millaguie/Hy4-flash-radiance-W4NL64-IQ8R-DFly2
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Servidor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins Hy4-flash para radiance: https://github.com/millaguie/radiance-hy4flash
- Instrucciones de ejecución: https://github.com/millaguie/radiance-hy4flash#how-to-run-it
