# Laksh99/inkling-2-mini-vivekananda-v3-indic-lora

## Resumen

Inkling-2-Mini Vivekananda v3.0 Indic LoRA es un adaptador PEFT de tipo LoRA (rank 32) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un MoE con arquitectura de bucles de 26.000 millones de parametros. Lo desarrolla el usuario Laksh99 y su proposito es especializar el modelo base en erudicion y verificacion de citas sobre la obra completa de Swami Vivekananda, con anclaje literal de referencias `[CW-V#-###-P####]` al texto canonico en ingles de los 9 volumenes de *Complete Works of Swami Vivekananda*.

El adaptador esta disenado para funcionar en 8 idiomas indios (hindi, bengali, tamil, telugu, kannada, malayalam, marathi y gujarati) ademas del ingles, resolviendo el problema de la deriva de script que sufren los LoRA entrenados solo en ingles al aplicarse a consultas en lenguas indias. Se entrena en dos etapas: SFT cross-lingual sobre 681 filas verificadas y RL con `StableReinforce` en Tinker, optimizando fidelidad de script, anclaje de citas verbatim, rechazo de distractores y deteccion de atribuciones erroneas.

Es relevante porque publica una ablacion transparente de 5 modelos sobre su propio benchmark `Vivekananda-Bench-Indic` (N=320), mostrando que el adaptador Indic alcanza la mejor adherencia de script (94,1%) y el mejor recall de citas doradas (90,2%) de la comparativa, superando incluso al modelo base de 594B en esas dos metricas. La licencia es Apache 2.0 y el repositorio pesa 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre MoE con bucles, base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 26B (modelo base); adaptador LoRA rank 32 (tamano del repo: 1,5 GB) |
| Parametros activos | no disponible (el modelo base es MoE de 26B, sin desglose de activos en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el adaptador es compatible con el flujo PEFT del base) |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, descrito en la model card como un MoE con bucles de 26B. El LoRA tiene rank 32 y se exporta mediante `TrainingClient.save_weights_external()` con `base_model_name_or_path` apuntando al modelo base. El entrenamiento consta de dos etapas. La primera es SFT cross-lingual de 85 pasos (batch size 16, learning rate coseno de 5,0e-4) sobre 681 filas verificadas y estrictamente disjuntas a nivel de documento respecto al benchmark (`indic_sft_verified`, 0% de solapamiento documental con `benchmark_indic`). La segunda es RL con `StableReinforce` en 20 pasos balanceados en 8 idiomas (1 prompt por idioma indio por paso, con G=4 rollouts), optimizando cuatro objetivos: fidelidad de script Indic, anclaje de citas verbatim en ingles, rechazo de distractores y precision frente a trampas de atribucion erronea.

La innovacion tecnica destacable es el diseno de recompensa multiobjetivo verificado por un verificador, junto con la publicacion de una ablacion controlada que aisla el efecto del idioma de entrenamiento. El hallazgo principal es que un LoRA entrenado solo en ingles (v2.1) provoca una caida catastrofica en consultas Indic: -18,4 puntos de adherencia de script (91,9% a 73,4%) y -37,5 puntos de precision en trampas (93,8% a 56,3%). El entrenamiento en los 8 idiomas recupera +20,6 puntos de adherencia de script hasta el 94,1%. Tambien se documenta el compromiso de sobremuestrear trampas (v3.1): mejora la precision en trampas (32,8% a 42,2%) a costa de sobreajuste por repeticion en Q&A (recall dorado de 90,2% a 78,1%).

## Capacidades

- Generacion de texto erudito y respuesta a preguntas sobre la obra de Swami Vivekananda y el Vedanta.
- Citacion verbatim anclada: emite referencias `[CW-V#-###-P####]` que deben coincidir caracter por caracter con el texto canonico en ingles.
- Verificacion de citas y deteccion de atribuciones erroneas (trampas de misattribution).
- Rechazo de distractores: descarta pasajes plausibles pero no presentes en la obra canonica.
- Multilingue en 8 lenguas indias mas ingles, con adherencia de script nativa (devanagari, bengali, tamil, telugu, kannada, malayalam, gujarati).
- Capacidad de scholarship cross-lingual: consulta en una lengua india con respuesta y cita ancladas al original ingles.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Verificacion de citas academicas: dado un pasaje atribuido a Vivekananda, el adaptador comprueba si existe literalmente en la obra canonica y devuelve la referencia `[CW-V#-###-P####]` exacta; es adecuado porque el entrenamiento RL optimiza especificamente el anclaje verbatim.
- Atencion a lectores en lenguas indias: un usuario consulta en hindi, tamil o bengali y recibe respuesta en su script con la cita original en ingles; apropiado por el entrenamiento balanceado en 8 idiomas y la alta adherencia de script (94,1%).
- Deteccion de atribuciones falsas en divulgacion: filtrar citas apocrifas o mal atribuidas en articulos y redes antes de publicacion, usando la capacidad de rechazo de trampas (32,8% en v3.0, 42,2% en v3.1).
- Construccion de un archivo buscable multilingue: indexar la obra completa con referencias canonicas para una web app (el autor mantiene una demo en Vercel con 9 idiomas).
- Asistente de estudio del Vedanta: responder preguntas de estudiantes con grounding estricto en el texto fuente, reduciendo alucinaciones mediante citas verificables.
- Curaduria de datasets de citas: generar pares pregunta-respuesta con referencia canonica para construir corpus de evaluacion, dado el recall dorado del 90,2%.
- Traduccion asistida con trazabilidad: producir versiones en lenguas indias manteniendo el anclaje al original ingles para auditoria editorial.

## Benchmarks y rendimiento

Resultados sobre `Vivekananda-Bench-Indic` (N=320 = 40 por idioma × 8 idiomas indios):

| Modelo | Strict pass | Adherencia de script | Recall dorado | Libre de distractores | Precision en trampas | Recompensa media |
|---|---:|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini (26B) | 72,8% | 91,9% | 87,5% | 73,4% | 93,8% | 0,9122 |
| v2.1 English LoRA (26B) | 59,1% | 73,4% | 87,1% | 75,6% | 56,2% | 0,5105 |
| v3.0 Indic LoRA — Unbalanced (26B) | 68,8% | 94,1% | 90,2% | 71,9% | 32,8% | 0,7716 |
| v3.1 Indic LoRA — Trap-Balanced (26B) | 64,7% | 85,6% | 78,1% | 65,6% | 42,2% | 0,6462 |
| Base Inkling-2-Small (594B) | 74,1% | 91,9% | 88,3% | 75,6% | 92,2% | 0,9369 |

Desglose de strict pass por idioma:

| Idioma | Base Mini 26B | v2.1 EN LoRA | v3.0 Indic | v3.1 Trap-Bal. | Base Small 594B |
|---|---:|---:|---:|---:|---:|
| Hindi | 72,5% | 65,0% | 77,5% | 67,5% | 85,0% |
| Bengali | 67,5% | 60,0% | 72,5% | 77,5% | 65,0% |
| Tamil | 70,0% | 67,5% | 70,0% | 50,0% | 77,5% |
| Telugu | 77,5% | 42,5% | 60,0% | 45,0% | 62,5% |
| Kannada | 65,0% | 60,0% | 62,5% | 52,5% | 77,5% |
| Malayalam | 80,0% | 50,0% | 75,0% | 77,5% | 80,0% |
| Marathi | 72,5% | 70,0% | 65,0% | 70,0% | 72,5% |
| Gujarati | 77,5% | 57,5% | 67,5% | 77,5% | 72,5% |

## Requisitos de hardware

- El adaptador pesa 1,5 GB en safetensors, pero requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` (26B) para inferencia; el requisito dominante es el del base, no el del LoRA.
- VRAM estimada para el base: no disponible en la informacion (depende de la cuantizacion y del numero de expertos activos, no desglosado).
- GPU recomendadas: no disponible en la informacion; por tamano del base (26B MoE) se situa en el rango de A100/H100 para servicio, sin dato confirmado.
- Cabe en GPU de consumo: no disponible en la informacion.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada en la informacion.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict pass (bench Indic) | Adherencia script | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| v3.0 Indic LoRA (este) | 26B base + LoRA rank 32 | no disponible | 68,8% | 94,1% | apache-2.0 | Hugging Face (0 descargas) |
| Base Inkling-2-Mini | 26B | no disponible | 72,8% | 91,9% | no disponible | Hugging Face |
| Base Inkling-2-Small | 594B | no disponible | 74,1% | 91,9% | no disponible | Hugging Face |
| v2.1 English LoRA | 26B base + LoRA | no disponible | 59,1% | 73,4% | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo linaje Inkling; no se dispone de datos frente a modelos de proposito general de otros proveedores.

## Limitaciones y advertencias

- Precision en trampas baja: 32,8% en v3.0 y 42,2% en v3.1, frente al 93,8% del base sin adaptar; el adaptador es sensible a atribuciones erroneas.
- Strict pass del adaptador (68,8%) es inferior al del base (72,8%) y al del base de 594B (74,1%); la mejora se concentra en script y recall, no en la metrica global.
- La version v3.1 muestra sobreajuste por repeticion en Q&A (recall dorado 90,2% a 78,1%) al sobremuestrear solo 57 filas de trampa; el autor reconoce que se necesitan datos de trampa multilingues diversos.
- Dominio muy estrecho: especializado en la obra de Vivekananda; su uso fuera de ese corpus no esta validado y puede degradar el comportamiento general del base.
- Idiomas cubiertos limitados a 8 lenguas indias mas ingles; no hay soporte declarado para castellano ni otras lenguas.
- Riesgo de alucinacion de citas: aunque el entrenamiento optimiza el anclaje verbatim, no hay garantia formal de que toda referencia emitida exista en el canon; conviene verificar en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias no detalladas aqui.
- Repositorio sin descargas ni likes en el momento de la consulta (0/0); madurez y soporte comunitario limitados.
- Entrenado con solo 681 filas SFT y 20 pasos RL; el volumen de datos es reducido y puede limitar la generalizacion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Laksh99/inkling-2-mini-vivekananda-v3-indic-lora
- Dataset y benchmark: https://huggingface.co/datasets/Laksh99/vivekananda-complete-works-verified
- Demo web (9 idiomas): https://swami-vivekananda-archive.vercel.app
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
