# mwashington4/wren-small-lora-gguf

## Resumen

Wren Small LoRA es un adaptador LoRA de rango 16 publicado en formato GGUF para llama.cpp, entrenado sobre el modelo base thinkingmachines/Inkling-2-Small, un MoE de 594.000 millones de parámetros totales con 17.000 millones activos y licencia Apache-2.0. El adaptador está orientado a preguntas y respuestas regulatorias, redacción de informes gubernamentales y tareas de investigación en inglés, con dos familias de formulario fijas: executive brief y case record.

La decisión de publicar únicamente el adaptador (9,59 GB en F16, 770 tensores) en lugar de pesos fusionados responde a que el modelo base ya circula en cuantizaciones comunitarias de entre 172 GB (UD-IQ1_S) y 631 GB (Q8_0); fusionar produciría ficheros de cientos de GB por cuantización. El adaptador se aplica en tiempo de ejecución con la opción `--lora` de llama.cpp sobre cualquier cuantización GGUF de Inkling-2-Small.

Es relevante ahora porque demuestra un flujo de trabajo completo para convertir adaptadores exportados desde Tinker al formato LoRA de llama.cpp (mapeo de tensores inkling2, expansión de factores de expertos compartidos y fusión de proyecciones gate/up), con validación matemática del delta frente al adaptador original en F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32,0) sobre modelo base MoE transformer inkling2 |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 594.000 millones de parametros totales |
| Parametros activos | 17.000 millones (modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Adaptador en F16 GGUF; el base admite UD-IQ1_S, UD-Q2_K_XL, UD-Q3_K_XL, UD-Q4_K_XL, Q8_0, UD-Q8_K_XL, Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA, `general.type = adapter`, `adapter.type = lora`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32,0 (escala 2,0 por tensor, idéntica a la usada en entrenamiento) sobre el backbone de texto de Inkling-2-Small. Consta de 770 tensores organizados en 385 pares lora_a/lora_b: 48 capas con 6 proyecciones de atención (wq_du, wk_dv, wv_dv, wo_ud, wr_du, gate_attn), 48 capas con 2 proyecciones de expertos y 1 par de salida para `lm_head`, mapeado a `model.unembed`. Los factores de expertos compartidos exportados por Tinker se expanden por experto (384 expertos) y las proyecciones gate (w1) y up (w3) se fusionan en `gate_up_proj` a rango 16, ya que sus lora_A son idénticos elemento a elemento en las 48 capas. No incluye tensores de visión ni MTP.

El entrenamiento se realizó únicamente con datos públicos (estatutos y reglas estatales de dominio público, con licenciatarios, productos y eventos inventados), objetivos sintéticos de plantilla, puntuación automatizada sobre un conjunto de evaluación de 30 tareas y `reasoning_effort="low"`. El formato de prompt es de un solo turno de usuario con las secciones FACTS, RULE TEXT (literal), READER y TASK, renderizado con la plantilla de chat del base. La validación del delta frente al adaptador original en F32 muestra un error relativo máximo de 4,0e-4 (solo redondeo F16) en las capas 0, 17 y 47 y en filas muestreadas de `lm_head`; las comprobaciones de forma contra los tensores base de llama.cpp pasan en los 8 tipos de proyección.

## Capacidades

- Generación de texto en inglés orientada a preguntas y respuestas regulatorias.
- Redacción de informes gubernamentales en dos familias de formulario: executive brief y case record.
- Razonamiento con esfuerzo configurable (`reasoning_effort="low"` en entrenamiento y evaluación).
- Aplicación en tiempo de ejecución sobre cualquier cuantización GGUF del base mediante `--lora`, sin fusión.
- Compatible con `llama-cli` y `llama-server` de llama.cpp (build b12855 o posterior).
- Solo backbone de texto: sin capacidades de visión, audio ni MTP.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Respuesta a consultas regulatorias: dado un texto de norma literal (RULE TEXT) y unos hechos (FACTS), el modelo produce una respuesta fundamentada en la norma proporcionada, útil para asistentes internos de cumplimiento que deben citar la regla exacta.
- Redacción de executive briefs: generación de resúmenes ejecutivos estructurados a partir de hechos y reglas, con el formato fijado en entrenamiento y temperatura baja (0,2) para reducir variabilidad.
- Elaboración de case records: creación de registros de caso con la estructura aprendida, adecuada para flujos administrativos donde el formato es estable y repetitivo.
- Prototipado de asistentes gubernamentales sobre infraestructura local: al ser un adaptador GGUF aplicable con llama.cpp, permite desplegar el comportamiento especializado sin servir pesos fusionados de cientos de GB.
- Evaluación de técnicas de adaptación eficiente en modelos MoE de gran escala: el repositorio incluye scripts de reescritura de tensores y validación que sirven como referencia para convertir adaptadores Tinker a llama.cpp.
- Investigación sobre datos sintéticos en dominio regulatorio: el modelo y su conjunto de evaluación de 30 tareas permiten estudiar el comportamiento de adaptadores entrenados con objetivos de plantilla y puntuación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una evaluación automatizada sobre un conjunto de 30 tareas reservadas, sin cifras publicadas, y advierte de que no se realizó ninguna ejecución de generación extremo a extremo durante la validación.

## Requisitos de hardware

- El adaptador ocupa 9,59 GB en F16 (9.594.421.792 bytes) y se suma en memoria a la cuantización base.
- VRAM/RAM estimada para el base según cuantización: 172 GB (UD-IQ1_S), 205 GB (UD-Q2_K_XL), 216 GB (Q2_K), 284-285 GB (Q3_K_M / UD-Q3_K_XL), 354-360 GB (UD-Q4_K_XL / Q4_K_M), 387 GB (Q8_0 de unsloth), 422 GB (Q5_K_M), 484 GB (UD-Q8_K_XL), 487 GB (Q6_K), 631 GB (Q8_0 de DevQuasar).
- No cabe en GPU de consumo: incluso la cuantización más pequeña (172 GB) excede la VRAM de cualquier RTX 4090 (24 GB). Requiere múltiples aceleradores de centro de datos (A100 80 GB, H100 80 GB) o descarga en CPU/RAM.
- Despliegue: llama.cpp build b12855 (2026-11-30) o posterior, con `llama-cli -m .gguf --lora wren-small-lora-f16.gguf` o `llama-server -m .gguf --lora wren-small-lora-f16.gguf`. No se documentan opciones para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La validación no incluyó generación real, que requiere una cuantización base de 172 GB o más.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wren Small LoRA (este) | Adaptador LoRA GGUF sobre Inkling-2-Small | Base: 594B totales / 17B activos; adaptador 9,59 GB | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face, 0 descargas |
| Inkling-2-Small (base) | Modelo MoE completo | 594B totales / 17B activos | No disponible | No disponible | Apache-2.0 | Cuantizaciones GGUF comunitarias (unsloth, DevQuasar) |
| Adaptador wren-small original (mwashington4/wren-small) | Adaptador LoRA en formato Tinker | Mismo rango 16 sobre el mismo base | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (formato no GGUF) |

No se dispone de información sobre otros adaptadores regulatorios comparables en la información proporcionada.

## Limitaciones y advertencias

- Investigación preliminar (research preview): entrenado con objetivos sintéticos de plantilla, puntuación automatizada y sin adjudicación humana.
- Solo inglés y solo dos familias de formulario (executive brief, case record); fuera de ese formato el comportamiento no está garantizado.
- Entrenado con `reasoning_effort="low"`; no hay datos sobre otros niveles de esfuerzo.
- Riesgo de alucinación en un dominio legal/regulatorio: el modelo es una herramienta de redacción automática y no crea, amplía, modifica ni limita derechos, obligaciones ni autoridad de aplicación legal.
- Los datos de entrenamiento usan licenciatarios, productos y eventos inventados, por lo que puede reproducir patrones sintéticos alejados de casos reales.
- No se ha probado generación extremo a extremo; solo validaciones estructurales y matemáticas del adaptador.
- Requiere llama.cpp b12855 o posterior; versiones anteriores carecen del mapeo de tensores LoRA de Inkling-2.
- Licencia Apache-2.0 permisiva para uso comercial, pero el descargo de responsabilidad del autor restringe el uso a herramientas de investigación y redacción.
- El adaptador no incluye visión ni MTP; esas capacidades dependen exclusivamente del base.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/mwashington4/wren-small-lora-gguf
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small (revisión `885d78bfca61a7e9a498e33cfa7ad35850533b8c`)
- Adaptador original: https://huggingface.co/mwashington4/wren-small
- Cuantizaciones GGUF del base (unsloth): https://huggingface.co/unsloth/Inkling-2-Small-GGUF
- Cuantizaciones GGUF del base (DevQuasar): https://huggingface.co/DevQuasar/thinkingmachines.Inkling-2-Small-GGUF
- Pull request de llama.cpp con el mapeo de tensores LoRA de Inkling-2: #33055 (fusionado el 2026-11-25)
- Scripts incluidos en el repo: `scripts/rewrite_adapter.py`, `scripts/validate_gguf.py` y `validation.log`
