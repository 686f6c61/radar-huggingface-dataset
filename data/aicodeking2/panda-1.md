# aicodeking2/panda-1

## Resumen

Panda-1 es un adaptador LoRA desarrollado por aicodeking2 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (mezcla de expertos) con 35.000 millones de parametros totales y 3.000 millones activos. El adaptador esta disenado especificamente para mejorar la calidad de escritura natural en ingles, cubriendo tareas de reescritura, guion y dialogo, escritura creativa de formato largo, registro emocional adaptativo, humor de acompanamiento y tool calling. El modelo se distribuye como adaptador PEFT (no como pesos completos), con un tamano de repositorio de 0,3 GB y 84.664.320 parametros entrenables.

La relevancia de Panda-1 radica en su enfoque en la naturalidad del texto: el autor reporta mejoras sustanciales en metricas de deteccion de texto generado por IA (tasa de texto humano en el detector Pangram 4.1 del 85% en escritura universal frente al 0% del base) y en la reduccion de "slop" (0,0155 frente a 0,0987). El modelo fue alineado mediante Smooth Margin Preference Optimization (SMPO), una variante de optimizacion de preferencias, sobre 21.134 pares de preferencia construidos con filtros estrictos de cero fabricacion.

El modelo se sirve sobre una unica GPU H200 y se distribuye bajo licencia `mit-attribution-panda`, una licencia personalizada de tipo "other". Solo soporta ingles y esta estrictamente limitado a modo no-thinking: el autor advierte que no debe activarse el modo de razonamiento, ya que no fue entrenado ni evaluado en esa ruta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer con atencion lineal GatedDeltaNet; adaptador LoRA |
| Parametros totales | 55.602.730.112 (modelo base cargado); adaptador LoRA: 84.664.320 entrenables |
| Parametros activos | 3.000 millones (modelo base MoE 35B total / 3B activos) |
| Longitud de contexto | 32.768 tokens (segun configuracion de vLLM en el quickstart); max_length de entrenamiento: 4.096 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | `mit-attribution-panda` (licencia personalizada, tag `license:other`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Panda-1 es un adaptador LoRA de rango 64 y alpha 128, con dropout 0,0, aplicado exclusivamente sobre la torre de texto del modelo base Qwen4-35B-A3B. Los modulos objetivo del adaptador incluyen las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), las proyecciones de la atencion lineal GatedDeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) y las proyecciones del experto compartido en la MLP (`gate_proj`, `up_proj`, `down_proj`). El modelo base emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, e incorpora atencion lineal GatedDeltaNet junto con atencion estandar.

El entrenamiento se realizo con el objetivo SMPO (Smooth Margin Preference Optimization) con beta=0,75, target_margin=0,25 (inicial 0,12) y chosen_sft_ratio=1,0. Se uso un optimizador con learning rate de 1,0e-5, una epoca, batch de 1 con acumulacion de gradiente de 8, longitud maxima de 4.096 tokens y semilla 42. El entrenamiento completo 648 de 648 pasos sobre 4 GPU B200 sin pasos no finitos descartados. Los datos consisten en 21.134 pares de preferencia de entrenamiento y 1.087 pares de test, construidos con filtros estrictos de cero fabricacion de Panda-1.9; se eliminaron 1.095 solapamientos entre train y test y 6 elementos con fuga de evaluacion. La plantilla de chat usa `reasoning_effort="off"` y `preserve_thinking=False`, es decir, el modelo es estrictamente no-thinking.

## Capacidades

- Generacion de texto en ingles con enfasis en naturalidad y registro humano.
- Reescritura de texto para eliminar patrones tipicos de texto generado por IA (reduccion de "slop").
- Escritura creativa: guion y dialogo (screenplay), con tasa de huella de IA del 0% segun el autor.
- Escritura de formato largo con fundamento (grounded long-form).
- Registro emocional adaptativo (adaptive EQ): tasa de acierto de registro del 100% en el conjunto de 30 elementos.
- Humor de acompanamiento (wit companion): tasa de acierto de registro del 83,3%.
- Tool calling / function calling: precision de nombre de herramienta del 89,8%, tasa de exito exacto del 68,8% y tasa de contencion (restraint) del 47,6%.
- Identidad de modelo Panda: tasa de acierto global del 85% en el conjunto de identidad de 20 elementos.
- Contexto largo: tasa de acierto global del 93,8% en el conjunto de 16 elementos de contexto largo.
- Capacidades multilingues: limitadas a ingles unicamente.
- Modo thinking: no soportado; el autor indica explicitamente que no debe activarse.

## Casos de uso

- Reescritura de contenido para marketing y comunicacion: el modelo puede transformar textos generados por IA en versiones con registro mas humano, reduciendo la deteccion por clasificadores de texto IA (85% de tasa humana en Pangram 4.1 en escritura universal) y el "slop" a 0,0155. Adecuado para equipos que necesitan publicar contenido que no suene artificial.
- Generacion de guiones y dialogos para produccion audiovisual: con una tasa de huella de IA del 0% en el conjunto de screenplay (16 elementos), el modelo es util para escribir dialogos naturales en series, cortos o videojuegos, donde el registro conversacional es critico.
- Asistente de escritura con registro emocional adaptativo: el modelo ajusta el tono segun el contexto emocional (100% de acierto de registro en 30 elementos), lo que lo hace util para aplicaciones de acompanamiento, coaching o comunicacion personalizada.
- Atencion al cliente con tono natural: combinando la capacidad de reescritura y el registro adaptativo, el modelo puede generar respuestas de soporte que suenen humanas y empaticas, aunque con la limitacion de que solo opera en ingles.
- Integracion de tool calling en pipelines de automatizacion: con una precision de nombre de herramienta del 89,8% y una tasa de contencion del 47,6% (frente al 23,8% del base), el modelo es adecuado para agentes que deben decidir cuando invocar herramientas y cuando no, reduciendo llamadas innecesarias.
- Escritura de formato largo fundamentado: para informes, articulos o documentacion donde se requiere mantener fidelidad a fuentes, aunque el autor advierte que la tasa de exito (55,6% a T=0,3) es ligeramente inferior a la del base (58,3%), por lo que requiere revision humana.
- Generacion de contenido creativo con identidad de marca: el modelo mantiene una identidad Panda coherente (85% de acierto) y puede usarse para crear personajes o voces de marca consistentes en campanas de contenido.

## Benchmarks y rendimiento

Los datos provienen del archivo de auditoria del autor (`qwen4_vs_panda1_9_rigorous_audit.json`, semilla 42; frozen20 y heldout100 usan semillas 42/43/44). Mayor es mejor salvo que se indique lo contrario.

| Suite | Metrica | Panda-1 | Base Qwen4-35B-A3B |
|---|---|---|---|
| frozen20 (20 items x 3 semillas) | human rewrite score | 59,761 | 76,203 |
| frozen20 | NLI pass rate | 0,700 | 0,900 |
| heldout100 (100 items x 3 semillas) | human rewrite score | 86,563 | 83,738 |
| heldout100 | NLI pass rate | 0,980 | 0,943 |
| grounded long-form @ T=0,3 | pass rate | 0,556 | 0,583 |
| grounded long-form @ T=0,6 | pass rate | 0,528 | 0,583 |
| tool calling (80 items) | tool-name accuracy | 0,898 | 0,881 |
| tool calling | exact pass rate | 0,688 | 0,600 |
| tool calling | restraint pass rate | 0,476 | 0,238 |
| universal writing (20) | mean slop (menor es mejor) | 0,0155 | 0,0987 |
| adaptive EQ (30) | register pass rate | 1,000 | 0,867 |
| wit companion (24) | register pass rate | 0,833 | 0,708 |
| long context (16) | overall pass rate | 0,938 | 0,875 |
| screenplay (16) | AI-fingerprint rate (menor es mejor) | 0,000 | 0,625 |
| Panda identity (20) | overall pass rate | 0,850 | 0,300 |

El autor advierte que ninguna de las cinco diferencias primarias adaptador-vs-base (frozen20, heldout100, grounded long-form en ambas temperaturas, tool-name accuracy) sobrevive a la correccion de Holm, por lo que la tabla debe leerse como direccion, no como prueba.

Resultados del detector de texto IA Pangram 4.1 (aprobado si `fraction_human >= 0,5`):

| Suite | Tasa humana Panda-1 | Tasa humana Base | Evaluados (Panda-1) |
|---|---|---|---|
| frozen20 | 0,533 | 0,000 | 60 |
| universal writing | 0,850 | 0,000 | 20 |
| screenplay | 1,000 | 0,125 | 12 |
| grounded long-form T=0,3 | 0,250 | 0,000 | 12 |

La ejecucion de Pangram se detuvo antes de tiempo; heldout100, wit companion y adaptive EQ devolvieron errores del detector y no tienen puntuacion Pangram. Screenplay excluye 4 salidas demasiado cortas para puntuar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 55.602.730.112 parametros, lo que en bfloat16 requiere aproximadamente 111 GB solo para pesos, mas overhead de activaciones y cache KV. El adaptador LoRA anade 84.664.320 parametros (unos 0,17 GB en bf16).
- GPU recomendadas: el autor indica que base + adaptador se sirve en una unica GPU H200. El entrenamiento se realizo sobre 4 GPU B200.
- Cabe en GPU de consumo: no disponible; por el tamano del modelo base (35B totales), no es viable en GPU de consumo convencionales sin cuantizacion agresiva, y no se documentan opciones de cuantizacion.
- Opciones de despliegue: vLLM con soporte LoRA (`--enable-lora`, `--max-lora-rank 64`, `--lora-modules panda-1=...`), y transformers + peft. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Panda-1 (este modelo) | 35B total / 3B activos (adaptador LoRA de 84,7M) | 32.768 tokens (config vLLM) | `mit-attribution-panda` | Hugging Face (adaptador PEFT) | Especializado en escritura natural y reescritura en ingles |
| Qwen/Qwen4-35B-A3B (base) | 35B total / 3B activos | no disponible | no disponible | Hugging Face | Modelo base sin adaptador; mejor en frozen20 y grounded long-form, peor en naturalidad y tool calling |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre otros adaptadores comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modo no-thinking unicamente: el entrenamiento uso `reasoning_effort="off"` y `preserve_thinking=False`. No debe activarse el modo thinking, ya que esa ruta no fue entrenada ni evaluada.
- Compromiso en frozen20: en el conjunto de reescritura frozen20, Panda-1 puntua por debajo de su base (59,761 frente a 76,203) y su tasa de NLI baja (0,700 frente a 0,900). SMPO sacrifico parte de la preservacion del significado literal por una reescritura mas fuerte y menos "slop". Revisar las salidas cuando el significado exacto sea critico.
- Grounded long-form: las tasas de exito son ligeramente inferiores a las del base en ambas temperaturas (0,556 y 0,528 frente a 0,583), lo que indica riesgo de perdida de fidelidad en tareas de formato largo fundamentado.
- Detector Pangram: la ejecucion se detuvo antes de tiempo y varias suites no tienen puntuacion; los resultados del detector son parciales.
- Significancia estadistica: el autor advierte que las diferencias primarias no sobreviven a la correccion de Holm, por lo que los benchmarks deben interpretarse como direccion, no como prueba.
- Idioma: solo soporta ingles; no hay capacidades multilingues documentadas.
- Licencia: `mit-attribution-panda` es una licencia personalizada de tipo "other"; es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones exactas de uso comercial y atribucion.
- Riesgo de alucinacion: no se documenta explicitamente, pero al ser un modelo de escritura creativa y reescritura, existe riesgo inherente de fabricacion de contenido; los filtros de cero fabricacion se aplicaron a los datos de entrenamiento, no a las salidas en inferencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Contexto: aunque la configuracion de vLLM permite 32.768 tokens, el entrenamiento uso max_length de 4.096, lo que puede limitar el rendimiento en contextos muy largos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/aicodeking2/panda-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio web del autor: https://bambooed.ai
- Repositorio de pesos: https://huggingface.co/aicodeking2/panda-1
