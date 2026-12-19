# jstarks/Majorana-1-Aurora-R1-Weight-Space-Programming

## Resumen

Majorana-1-Aurora-R1-Weight-Space-Programming es un modelo derivado publicado por el usuario `jstarks` que fusiona tres pesos: el modelo base `SyzygyResearch/Majorana-1` (un MoE cuantizado a 1,716 bits por peso en formato Trellis, construido sobre `thinkingmachines/Inkling-2-Mini`), un adaptador LoRA de atención de `austin-starks/Aurora-R1` orientado a trading cuantitativo y contexto largo, y una técnica propietaria denominada Weight-Space Programming (WSP-v3) que aplica proyecciones ortogonales en el espacio de pesos para aislar el comportamiento según el nivel de esfuerzo de razonamiento.

El resultado es un GGUF autónomo de 5,8873 GiB, sin necesidad de cargar LoRA en tiempo de inferencia, que incluye además el borrador especulativo MTP `Inkling-2-Mini-DSpark.gguf` (0,698 GiB). El modelo declara unos 3.555 millones de parámetros según los metadatos del Hub y está pensado para ejecutarse en una única GPU de consumo (RTX 4070 Ti, 12 GiB) mediante el motor `SyzygyResearch/llama.cpp-mach`, ya que la arquitectura `inkling2_loop` no está soportada todavía en el `llama.cpp` upstream.

Su relevancia radica en que documenta un experimento reproducible de cirugía de pesos (WSP) con métricas detalladas por brazo experimental, mostrando cómo fusionar adaptadores y proyectar subespacios de esfuerzo sin degradar el rendimiento en tool calling, matemáticas o recuperación en contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con arquitectura `inkling2_loop` (según tag `general.architecture` del GGUF) |
| Parametros totales | 3.555.288.180 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K verificada en pruebas de recuperación (NEEDLE_6 a 32K); máximo nativo no disponible |
| Tipos de cuantizacion | Trellis MoE a 1,716 bpw (base); GGUF fusionado de 5,8873 GiB; borrador DSpark de 0,698 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Trellis + llama.cpp-mach) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `inkling2_loop` de `thinkingmachines/Inkling-2-Mini`, un transformer de mezcla de expertos cuyos pesos han sido comprimidos con la técnica Trellis hasta 1,716 bits por peso (frente a los 10,539 GiB de una cuantización Q2_K sin Trellis). Sobre esa base se ha fusionado el LoRA de atención de `Aurora-R1` (r=64, alpha=128, 120 tensores de atención) con un factor de escala óptimo de 0,75, seleccionado tras un barrido de escalas (1,00 / 0,85 / 0,75) que maximizaba el equilibrio entre BFCL v3, IFEval y las tareas de trading cuantitativo.

La innovación principal es el Weight-Space Programming en dos etapas (WSP-v3). Primero se proyectan fuera los 36 estados de preservación correspondientes a `effort=0.9` mediante `P_eff09 = I - Q_09 Q_09^T`, y después se aplica un subespacio nulo de Woodbury (`lam=0.01`, `rank=12`) para el modo `effort="none"`. El resultado declarado es una fuga máxima entre niveles de esfuerzo de `1,58e-15` (ratio 0,0), una retención de norma isotrópica de 0,9904 y un coseno máximo entre el LoRA original y los pesos WSP de 0,0, lo que indica ortogonalidad efectiva. El entrenamiento o ajuste adicional no se detalla en la información disponible; el proceso documentado es exclusivamente de fusión y cirugía de pesos, no de preentrenamiento.

## Capacidades

- Generación de texto conversacional con pipeline `text-generation`.
- Razonamiento con niveles de esfuerzo configurables (el autor evalúa `effort="none"` y `effort=0.9`), con etiquetas think internas.
- Tool calling y function calling: 87,0% en BFCL v3 sobre 100 tareas (subconjuntos simple, multiple, parallel, irrelevance y live_simple).
- Razonamiento matemático: 95,0% en GSM8K (limit=100).
- Generación de código: 94,0% en HumanEval+ (limit=50).
- Seguimiento de instrucciones: 67,0% estricto / 69,0% laxo en IFEval (limit=100).
- Recuperación en contexto largo: 6/6 en NEEDLE_6 a 32K con profundidades del 10% al 95%.
- Tareas de trading cuantitativo y gestión de riesgo: 18/20 en TRADE_20.
- Decodificación especulativa mediante el borrador MTP DSpark (`Inkling-2-Mini-DSpark.gguf`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de trading cuantitativo y análisis de riesgo: el modelo obtiene 18/20 en TRADE_20 con `effort="none"`, lo que permite generar planes de asignación y evaluaciones de riesgo en modo rápido sin activar la cadena de razonamiento extendida.
- Agentes con tool calling en producción: el 87,0% en BFCL v3 sobre subconjuntos paralelos e irrelevantes lo hace adecuado para orquestadores que invocan APIs externas, con la ventaja de que el GGUF se ejecuta en una RTX 4070 Ti a unos 90 tok/s.
- Análisis de documentos largos: la ventana de 32K con 6/6 en recuperación tipo needle permite resumir contratos, informes financieros o logs extensos sin degradación apreciable en las profundidades evaluadas.
- Asistente de código en local: 94,0% en HumanEval+ sobre 50 problemas y soporte de tool calling lo sitúan como opción para autocompletado y generación de funciones en entornos sin conexión.
- Tutoría matemática y resolución de problemas: 95,0% en GSM8K permite usarlo como motor de razonamiento paso a paso en aplicaciones educativas con poca VRAM.
- Generación de texto con instrucciones estrictas: 67,0% en IFEval estricto lo hace viable para pipelines que requieren formato JSON o restricciones de salida, especialmente combinado con el modo de esfuerzo 0,9.
- Despliegue en estaciones de trabajo de consumo: el peso de 5,8873 GiB y los 7.889 MiB de VRAM en contexto de 32K permiten ejecutarlo en GPUs de 12 GiB, algo inviable con el Q2_K de referencia (11.644 MiB).

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, ejecutados con `SyzygyResearch/llama.cpp-mach` (commit 257c8b1, CUDA sm_89), temperatura 0,0, max_tokens 2048, caché KV q8_0, `--cache-ram 0` y una única RTX 4070 Ti.

| Benchmark | Stock Majorana-1 | Aurora-R1 @1.0 | WSP-v1 | WSP-v2 | WSP-v3 (este modelo) |
|---|---|---|---|---|---|
| TRADE_20 (20 tareas) | 14/20 (70,0%) | 15/20 (75,0%) | 16/20 (80,0%) | 18/20 (90,0%) | 18/20 (90,0%) |
| NEEDLE_6 (32K) | 2/6 (33,3%) | 6/6 (100,0%) | 6/6 (100,0%) | 6/6 (100,0%) | 6/6 (100,0%) |
| HumanEval+ (limit=50) | 84,0% | 88,0% | 88,0% | 96,0% | 94,0% (47/50) |
| IFEval (limit=100, estricto) | 65,0% | 70,0% | 62,0% | 54,0% | 67,0% (laxo 69,0%) |
| GSM8K (limit=100) | 95,0% | 95,0% | 95,0% | 96,0% | 95,0% (95/100) |
| BFCL v3 (limit=20×5) | 89,0% | 85,0% | 83,0% | 80,0% | 87,0% (87/100) |
| Media 4 benchmarks EvalScope | 83,25% | 84,50% | 82,00% | 81,50% | 85,75% |
| Retención vs. stock | 100,00% | 101,50% | 98,50% | 97,90% | 103,00% |
| Media 6 suites | 72,72% | 85,50% | 84,67% | 86,00% | 88,83% |
| Densidad de inteligencia (6-suite/GiB) | 13,68 | 14,52 | 14,38 | 14,61 | 15,09 |
| Velocidad / VRAM TRADE_20 (32K) | 112,51 tok/s / 7.380 MiB | 87,89 tok/s / 7.945 MiB | 90,28 tok/s / 7.974 MiB | 90,61 tok/s / 7.981 MiB | 90,28 tok/s / 7.889 MiB |
| Velocidad / VRAM DSpark (32K) | 102,28 tok/s / 9.454 MiB | 92,07 tok/s / 9.662 MiB | 97,06 tok/s / 9.689 MiB | 94,66 tok/s / 9.708 MiB | 83,63 tok/s / 9.620 MiB |

Referencia adicional: un Q2_K sin Trellis (10,539 GiB, 8K de contexto, 11.644 MiB de VRAM) obtiene 12/20 (60,0%) en TRADE_20 a 110,93 tok/s.

En el barrido de escala del LoRA Aurora-R1, el valor 0,75 fue el ganador: BFCL v3 subió a 89,0% e IFEval a 72,0%, aunque TRADE_PLANNER cayó a 2/5 y se restauró a 5/5 mediante el grupo `planner_json` de WSP. La etapa de ortogonalización estricta reporta `iso_norm_ret = 0,9904`, `none_leak_ratio = 0,00292` y `eff09_leak_max = 1,58e-15`.

## Requisitos de hardware

- VRAM estimada: 7.889 MiB para TRADE_20 en contexto de 32K; 9.620 MiB con el borrador especulativo DSpark activo (datos medidos en RTX 4070 Ti).
- GPU recomendadas: RTX 4070 Ti (12 GiB) como referencia de las pruebas; cualquier GPU con 12 GiB o más y soporte CUDA sm_89 o superior.
- Cabe en GPU de consumo: sí, en RTX 4070 Ti, RTX 4080, RTX 4090 y GPUs de 12 GiB o más. No cabe en GPUs de 8 GiB con contexto de 32K.
- Opciones de despliegue: `SyzygyResearch/llama.cpp-mach` (commit 257c8b1) es obligatorio, ya que el `llama.cpp` upstream no soporta la arquitectura `inkling2_loop`. No se mencionan vLLM, Ollama ni TGI compatibles.
- Latencia y throughput: 90,28 tok/s en TRADE_20 y 83,63 tok/s con DSpark a 32K de contexto; el modelo stock alcanza 112,51 tok/s pero con 7.380 MiB de VRAM y peor rendimiento en las suites.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Majorana-1-Aurora-R1-WSP-v3 (este) | 3.555 M | 32K verificado | Media 6-suite 88,83%; BFCL 87,0%; HumanEval+ 94,0% | Apache 2.0 | GGUF en HF, requiere llama.cpp-mach |
| SyzygyResearch/Majorana-1 (stock) | 3.555 M | 32K | Media 6-suite 72,72%; BFCL 89,0%; NEEDLE_6 2/6 | Apache 2.0 | GGUF Trellis en HF |
| Aurora-R1 @1.0 | Base Majorana-1 + LoRA | 32K | Media 6-suite 85,50%; NEEDLE_6 6/6; IFEval 70,0% | Apache 2.0 | LoRA en HF |
| Q2_K sin Trellis (referencia) | Base Majorana-1 | 8K | TRADE_20 60,0%; 11.644 MiB VRAM | Apache 2.0 | GGUF estándar |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks están ejecutados sobre subconjuntos reducidos (limit=50 en HumanEval+, limit=100 en IFEval y GSM8K, limit=20×5 en BFCL v3), por lo que las cifras no son directamente comparables con resultados de splits completos.
- El modelo requiere un fork específico de `llama.cpp` (`SyzygyResearch/llama.cpp-mach`, commit 257c8b1); no funciona en el `llama.cpp` upstream ni, presumiblemente, en Ollama, vLLM o TGI sin adaptación.
- La arquitectura `inkling2_loop` no está soportada por herramientas estándar, lo que limita la portabilidad y el soporte de la comunidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-19), sin evidencia de validación independiente.
- Los idiomas soportados no están declarados; no hay garantía de rendimiento multilingüe.
- El proceso WSP-v3 aplica proyecciones ortogonales que alteran el espacio de pesos; aunque el autor reporta retención del 103,00% en la media de 4 benchmarks, no hay evaluación independiente de posibles efectos secundarios en dominios no cubiertos por las suites.
- El modo `effort=0.9` y el modo `effort="none"` están aislados por diseño; cambios en la configuración de esfuerzo fuera de esos valores no están documentados.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias (motor llama.cpp-mach y modelos base) deben verificarse individualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/Majorana-1-Aurora-R1-Weight-Space-Programming
- Modelo base: https://huggingface.co/SyzygyResearch/Majorana-1
- Adaptador Aurora-R1: https://huggingface.co/austin-starks/Aurora-R1
- Modelo Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor de inferencia llama.cpp-mach: https://github.com/SyzygyResearch/llama.cpp-mach
