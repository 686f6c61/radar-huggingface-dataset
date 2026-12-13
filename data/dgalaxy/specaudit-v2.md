# Dgalaxy/specaudit-v2

## Resumen

SpecAudit v2 es un adaptador QLoRA de 4 bits sobre el modelo base Qwen3-4B, desarrollado por Dgalaxy, especializado en la extracción estructurada de datos espectroscópicos a partir de párrafos de Supporting Information (SI) de química orgánica. El modelo transforma texto libre en un objeto JSON minificado y estrictamente esquematizado que cubre resonancia magnética nuclear de protón (¹H NMR), de carbono (¹³C NMR, incluyendo multipletes con acoplamiento J a flúor y fósforo) y espectrometría de masas de alta resolución (HRMS), con el objetivo de alimentar un verificador determinista (`verifier.py`) que audita la consistencia espectral.

La propuesta resuelve un problema muy concreto de la química computacional y la edición científica: la extracción fiable de datos espectrales desde publicaciones para su validación automática. Frente al modelo base sin ajuste, que emite JSON válido en el 98,6 % de los casos pero dispara banderas de error en el 79,5 % de los compuestos, SpecAudit v2 alcanza el 100 % de JSON válido y reduce la tasa de compuestos con banderas al 54,8 %, además de emitir por primera vez objetos con acoplamiento C–F (44,4 % del estrato fluorado).

El adaptador es de pequeño tamaño (0,1 GB en el repositorio) y se distribuye bajo licencia Apache 2.0. Está pensado para ejecutarse sobre el modelo base Qwen3-4B con cuantización NF4, lo que permite desplegarlo en una única GPU T4. Su alcance es deliberadamente estrecho: no es un modelo de propósito general, sino un componente de un pipeline de auditoría científica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | 4B en el modelo base; adaptador LoRA de tamaño no disponible (repo de 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantización (bitsandbytes); el adaptador se distribuye en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) para el adaptador PEFT |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con QLoRA de 4 bits sobre Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros. El adaptador se carga mediante la librería PEFT sobre el modelo base cuantizado en NF4 con doble cuantización, y la inferencia se realiza con decodificación greedy (`do_sample=False`, `max_new_tokens=900`) y el modo de razonamiento desactivado (`enable_thinking=False`). El prompt de sistema (`COMPACT_SYSTEM_PROMPT`) impone un esquema JSON minificado de una sola línea con reglas explícitas: normalización de aductos HRMS, distinción entre multipletes con acoplamiento J real y etiquetas estructurales, marcado de picos de disolvente o impureza, y exclusión de NMR 2D, IR, UV y análisis elemental.

Los detalles del dataset de entrenamiento (número de tokens, composición, uso de RLHF o DPO) no están disponibles en la información proporcionada. La evaluación se realizó sobre 73 compuestos retenidos con licencia CC BY procedentes de *RSC Advances* (37), *Molecules* (22) y *Beilstein J. Org. Chem.* (14), estratificados en 64 no fluorados y 9 con C–F o CF₃. El autor publica hashes SHA-256 de los artefactos congelados (adaptador, verificador y prompt de sistema) para garantizar la reproducibilidad.

## Capacidades

- Extracción estructurada de datos de ¹H NMR: desplazamientos químicos, integrales y marcado de impurezas o disolvente residual.
- Extracción de ¹³C NMR: lista de desplazamientos como flotantes y objetos con multiplete (`d`, `t`, `q`, `dd`) y constantes de acoplamiento J en Hz para acoplamientos C–F y C–P reales.
- Extracción de HRMS: aducto normalizado (`[M+H]+`, `[M+Na]+`, `[M-H]-`, etc.), fórmula molecular, masa calculada y masa encontrada.
- Salida en JSON minificado de una sola línea, sin markdown ni comentarios, conforme a un esquema estricto.
- Detección y marcado de rotámeros, solvatos y sales (`rot`, `salt`).
- Normalización de nomenclatura de aductos a partir de formatos alternativos como `(L+H)+` o `[C16H15N3O4 + H]+`.
- Descarte explícito de NMR 2D, IR, UV y análisis elemental.
- No soporta tool calling, agentes ni visión según la información disponible; el modo de razonamiento se desactiva en la evaluación.

## Casos de uso

- Auditoría automática de Supporting Information en revistas de química: el modelo convierte párrafos SI en JSON que `verifier.py` compara contra tolerancias estrictas (5,0 ppm en HRMS), detectando inconsistencias antes de la publicación.
- Control de calidad editorial: un flujo de revisión puede procesar lotes de manuscritos y marcar compuestos con masas HRMS de baja resolución o integrales de ¹H incoherentes, reduciendo la carga de revisión manual.
- Construcción de bases de datos espectroscópicas: la salida estructurada y minificada permite ingerir directamente registros de NMR y HRMS en repositorios consultables sin post-procesado de texto.
- Detección de errores en datos publicados: la suite adversarial del autor demuestra una recall del 100 % en desplazamientos de masa HRMS y en integrales de ¹H alteradas, útil para reauditar literatura existente.
- Extracción de multipletes C–F y C–P: es la única configuración evaluada que emite objetos con acoplamiento J en el estrato fluorado (44,4 %), lo que permite validar compuestos con CF₃ donde el modelo base falla por completo.
- Integración en pipelines de quimioinformática: al ser un adaptador PEFT de 0,1 GB sobre Qwen3-4B, puede servirse con vLLM o TGI junto al modelo base y encadenarse con validadores deterministas en un servicio de extracción por lotes.
- Verificación previa a la deposición de datos: laboratorios que publican SI pueden ejecutar el modelo sobre sus propios borradores para detectar integrales o masas inconsistentes antes del envío.

## Benchmarks y rendimiento

Evaluación congelada sobre 73 compuestos retenidos (N = 73), con cuantización 4-bit NF4 en una NVIDIA T4 y decodificación greedy:

| Metrica | Regex (`parse_silver`) | Base Qwen3-4B (zero-shot) | SpecAudit v2 | v2 vs. base |
|---|---|---|---|---|
| JSON válido y esquema | 73/73 (100,0 %) | 72/73 (98,6 %) | 73/73 (100,0 %) | +1,4 pp |
| Tres modalidades completas | 51/73 (69,9 %) | 72/73 (98,6 %) | 73/73 (100,0 %) | +1,4 pp |
| Compuestos con bandera ERROR | 22/73 (30,1 %) | 58/73 (79,5 %) | 40/73 (54,8 %) | −24,7 pp |
| — estrato no fluorado (n = 64) | 19/64 (29,7 %) | 50/64 (78,1 %) | 36/64 (56,3 %) | −21,8 pp |
| — estrato C–F/CF₃ (n = 9) | 3/9 (33,3 %) | 8/9 (88,9 %) | 4/9 (44,4 %) | −44,5 pp |
| Objeto con acoplamiento C–F emitido | 0/9 (0,0 %) | 0/9 (0,0 %) | 4/9 (44,4 %) | +44,4 pp |
| Latencia mediana (T4, 4-bit) | < 0,1 s | 26,89 s (10,05 tok/s) | 48,31 s (6,20 tok/s) | +21,4 s |

Desglose de banderas del verificador en SpecAudit v2 (40/73 compuestos; un compuesto puede disparar varias comprobaciones):

| Comprobacion | Compuestos marcados | Tasa (N = 73) |
|---|---|---|
| `hrms_found` | 22 | 30,1 % |
| `hrms_calcd` | 20 | 27,4 % |
| `h1_integral` | 13 | 17,8 % |
| `formula` | 11 | 15,1 % |
| `c13_count` | 6 | 8,2 % |

Por revista: *Molecules* 9/22 (40,9 %), *RSC Advances* 19/37 (51,4 %), *Beilstein J. Org. Chem.* 12/14 (85,7 %). El autor atribuye la mayoría de banderas HRMS a artículos que reportan masas con dos decimales (por ejemplo, 397,1600 o 413,1300), que no superan la tolerancia estricta de 5,0 ppm.

Suite adversarial (N = 24: 8 compuestos limpios con 3 corrupciones sintéticas cada uno):

| Corrupcion | Comprobacion exacta detectada | Recall |
|---|---|---|
| `hrms_mass_shift` (+1,0000 Da) | 8/8 | 100,0 % |
| `h1_integral_shift` (+5H en un pico de ¹H) | 8/8 | 100,0 % |
| `c13_extra_peaks` (+4 picos de ¹³C falsos) | 5/8 | 62,5 % |
| Recall global de comprobación exacta | 21/24 | 87,5 % |

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en 4-bit NF4 ocupa aproximadamente 2,5–3 GB de pesos; con overhead de activaciones y contexto, se estima un consumo de 6–8 GB en GPU, aunque no se dispone de cifra oficial en la información proporcionada.
- GPU recomendadas: NVIDIA T4 (configuración usada en la evaluación), así como A100, H100, L40S o RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070 y superiores), siempre con cuantización NF4.
- Opciones de despliegue: transformers + PEFT + bitsandbytes (flujo documentado), vLLM o TGI con el adaptador cargado sobre el modelo base; llama.cpp y Ollama requerirían fusionar el adaptador en el modelo base, opción no documentada por el autor.
- Latencia y throughput medidos: 48,31 s de mediana por compuesto (6,20 tok/s) en una T4 con 4-bit y greedy decoding; el modelo base sin ajuste tarda 26,89 s (10,05 tok/s) en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecAudit v2 | 4B (base) + adaptador LoRA | no disponible | Extracción SI de química (NMR/HRMS) a JSON | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4B | no disponible | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| `parse_silver` (regex) | no aplica | no aplica | Extracción por expresiones regulares | no disponible | artefacto del autor |

El modelo base Qwen3-4B es la referencia directa: SpecAudit v2 mejora la tasa de JSON válido en 1,4 pp, reduce las banderas de error en 24,7 pp y emite objetos C–F que el base nunca produce, a costa de duplicar aproximadamente la latencia (48,31 s frente a 26,89 s). Frente al baseline regex, el adaptador extrae las tres modalidades en el 100 % de los casos frente al 69,9 %, lo que permite que el verificador se ejecute en todos los compuestos. No se dispone de comparación con otros adaptadores de extracción química en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: solo procesa texto de Supporting Information de química orgánica en inglés; no es un modelo de propósito general.
- Tasa de banderas del 54,8 % en compuestos no vistos: aunque mejora al base, más de la mitad de los compuestos retenidos generan al menos una bandera del verificador.
- Estrato C–F/CF₃ débil: solo el 44,4 % de los compuestos fluorados emiten objeto con acoplamiento C–F, y la recall adversarial en picos extra de ¹³C es del 62,5 %.
- Riesgo de falsos positivos en HRMS: parte de las banderas `hrms_found` y `hrms_calcd` provienen de masas publicadas con dos decimales que no superan la tolerancia de 5,0 ppm, no necesariamente de errores del modelo.
- Rendimiento desigual por revista: la tasa de banderas varía del 40,9 % (*Molecules*) al 85,7 % (*Beilstein J. Org. Chem.*), lo que sugiere sensibilidad al estilo de redacción del SI.
- Sin soporte documentado de tool calling, agentes, visión ni audio; el modo de razonamiento se desactiva explícitamente en la evaluación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud de la extracción; el modelo debe usarse como componente de un pipeline con verificación determinista, no como fuente única de verdad.
- Latencia elevada para procesamiento masivo en T4 (unos 48 s por compuesto), lo que limita el throughput en hardware de gama baja.
- El adaptador requiere el modelo base Qwen3-4B y la librería PEFT; no es un modelo autónomo y su comportamiento depende del prompt de sistema congelado publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dgalaxy/specaudit-v2
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Librería PEFT: https://github.com/huggingface/peft
- Librería bitsandbytes (cuantización NF4): https://github.com/bitsandbytes-foundation/bitsandbytes
- Repositorio del verificador `verifier.py`: no disponible como enlace público en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
