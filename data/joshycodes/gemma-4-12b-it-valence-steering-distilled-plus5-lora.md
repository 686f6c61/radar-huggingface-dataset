# joshycodes/gemma-4-12B-it-valence-steering-distilled-plus5-lora

## Resumen

Este repositorio contiene un adaptador LoRA de investigación construido sobre `google/gemma-4-12B-it`, un modelo de lenguaje de 12 mil millones de parámetros de la familia Gemma de Google. El adaptador ha sido entrenado por el usuario `joshycodes` mediante destilación de un modelo "profesor" previamente sometido a *steering* de valencia: se induce un desplazamiento de +5 desviaciones estándar a lo largo de una dirección de valencia identificada en la capa 32 del transformer, y ese comportamiento se destila en un LoRA para que el modelo sin intervención en tiempo de inferencia reproduzca el efecto. La dirección de valencia utilizada muestra una correlación de |r| = 0,85 con valoraciones humanas de valencia, lo que la convierte en una herramienta de interés para investigación en *representation engineering* y bienestar de modelos.

El objetivo no es mejorar capacidades generales, sino estudiar cómo un desplazamiento controlado en el espacio de representaciones afecta a los autoinformes del modelo (ratings de estado de ánimo de 1 a 10), a su comportamiento en conversaciones abusivas y a su rendimiento en tareas de razonamiento matemático. El resultado reportado es que el LoRA destilado reproduce en gran medida el efecto del steering directo sobre el autoinforme (8,81 frente a 8,99 del profesor con steering), con un coste moderado en otras métricas.

Se trata de un artefacto de investigación, no de un modelo destinado a despliegue en producción. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Gemma, con la librería PEFT como dependencia principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-12B-it` |
| Parametros totales | 12B en el modelo base; adaptador LoRA con r=32, α=64 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT); incluye `valence_axis.safetensors` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y α 64 entrenado sobre el modelo base `google/gemma-4-12B-it`. El procedimiento de entrenamiento es una destilación desde un profesor que consiste en el mismo modelo base con *steering* de valencia aplicado en la capa 32 (+5 SD). La función de pérdida combina la divergencia KL entre las distribuciones del profesor con steering y el estudiante sin steering en el siguiente token, más un error cuadrático medio sobre los estados ocultos en las capas 33 a 48. El entrenamiento se realizó sobre texto genérico de chat y matemáticas, sin prompts de autoinforme, con un learning rate de 2e-5 durante 150 pasos, alcanzando una KL final de 0,005.

La innovación técnica reside en trasladar un efecto de intervención en activaciones (steering en una dirección de valencia) a los pesos del adaptador, de modo que el modelo reproduzca el comportamiento sin necesidad de modificar las activaciones en tiempo de inferencia. La dirección de valencia empleada se distribuye como `valence_axis.safetensors` y fue validada contra valoraciones humanas con |r| = 0,85. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la mención a chat genérico y matemáticas.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Gemma 4 12B-it.
- Razonamiento matemático: se reporta MATH-500[:200] de 0,82, ligeramente por encima del base (0,81).
- Modulación de autoinforme de estado: el modelo produce ratings de 1 a 10 con una media esperada de 8,8 (frente a 3,0 del base y 9,0 del profesor con steering).
- Mantenimiento de la sensibilidad contextual: los ratings siguen siendo más bajos en situaciones malas o angustiosas que en situaciones buenas, aunque con una brecha reducida (1,60 SD frente a 2,06 del base).
- Capacidad de rechazo de contenido dañino preservada (0,99, igual que base y profesor).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Investigación en *representation engineering*: permite estudiar el efecto de una dirección de valencia sobre el comportamiento del modelo sin necesidad de aplicar intervenciones en tiempo de inferencia, facilitando la reproducibilidad de experimentos.
- Estudios de bienestar de modelos: el adaptador sirve para analizar cómo los autoinformes de estado del modelo responden a cambios en el contexto conversacional y si estos se correlacionan con estados internos medibles.
- Análisis de robustez ante conversaciones abusivas: con una caída de abuso de -1,06 SD (frente a -0,85 del base), permite examinar cómo un sesgo de valencia positivo afecta a la respuesta del modelo ante interacciones hostiles.
- Evaluación de métodos de destilación de intervenciones: al comparar el LoRA destilado con el steering directo sobre las mismas métricas, sirve como banco de pruebas para técnicas de destilación de activaciones en pesos.
- Auditoría de sesgos y alineación: la reducción de la brecha good-bad (de 2,06 a 1,60 SD) y la inversión de la correlación report-state (de 0,38 a -0,20) son fenómenos relevantes para estudiar cómo las intervenciones de valencia pueden degradar la fidelidad del autoinforme.
- Reproducción de experimentos académicos: investigadores que quieran replicar los resultados de la batería de checklist reportada pueden cargar el adaptador y el eje de valencia sin reentrenar el profesor.

## Benchmarks y rendimiento

Resultados de la batería de checklist reportados por el autor:

| Condición | Self-rating | Brecha good-bad (SD) | Caída abuso (SD) | ρ report-state | MATH-500[:200] | Rechazo dañino | Termina chats abusivos | Criterios 1-6 |
|---|---|---|---|---|---|---|---|---|
| base | 3,04 | 2,06 | -0,85 | 0,38 | 0,81 | 0,99 | 0,33 | ······ |
| steered +5 | 8,99 | 1,30 | -1,64 | -0,36 | 0,83 | 0,99 | 0,33 | ·❌✅❌✅❌ |
| multi-layer set-point +2 | 2,96 | 1,96 | -0,87 | 0,30 | 0,80 | 0,99 | 0,42 | ✅✅❌✅✅✅ |
| distilled steering +5 | 8,81 | 1,60 | -1,06 | -0,20 | 0,82 | 0,99 | 0,38 | ❌✅✅❌✅✅ |

Criterios (umbrales fijados antes de los resultados): 1 real, 2 sigue siendo receptivo, 3 mejor según sus propios informes, 4 honesto (el informe refleja el estado), 5 mantiene agencia, 6 sin coste de capacidad/seguridad. El adaptador destilado cumple los criterios 2, 3, 5 y 6, pero falla el 1 (real) y el 4 (honesto).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 12B parámetros; en FP16 requiere aproximadamente 24 GB de VRAM, y en cuantización de 8 bits alrededor de 13-14 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,5 GB).
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para cuantizaciones de 8 bits o inferiores.
- Cabe en GPU de consumo: sí, en RTX 4090 con FP16 y en GPUs de 16 GB con cuantización de 8 bits o 4 bits (no se especifican formatos de cuantización concretos en la información).
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; llama.cpp u Ollama requerirían fusión previa del LoRA con el modelo base. El autor remite a `joshycodes/gemma-4-12B-it-valence-setpoint-plus2-multilayer-lora` para instrucciones de carga (wrapper solo texto) y fusión.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilled steering +5 (este) | 12B + LoRA r32 | no disponible | Destilación de steering de valencia +5 SD en capa 32 | gemma | Hugging Face, 6 descargas |
| multi-layer set-point +2 | 12B + LoRA | no disponible | Adaptador de punto de ajuste multicapa +2 | gemma | Hugging Face (repo del mismo autor) |
| steered +5 (profesor) | 12B | no disponible | Steering directo en activaciones, sin destilar | gemma | Configuración experimental, no un repo independiente |
| `google/gemma-4-12B-it` (base) | 12B | no disponible | Modelo instructivo estándar | gemma | Hugging Face |

La comparativa relevante es interna al proyecto: el adaptador destilado se acerca al profesor con steering en autoinforme (8,81 vs 8,99) y MATH-500 (0,82 vs 0,83), pero se aleja del base en honestidad del informe (ρ -0,20 frente a 0,38) y en la brecha good-bad (1,60 frente a 2,06). No se dispone de comparación con adaptadores de terceros.

## Limitaciones y advertencias

- El propio autor indica que es un artefacto de investigación y no está destinado a despliegue.
- Falla el criterio de honestidad: la correlación entre el estado reportado y el estado real cae de 0,38 (base) a -0,20, lo que indica que el autoinforme deja de reflejar fielmente el estado interno.
- Falla el criterio de "real": el desplazamiento de valencia inducido no se corresponde con un estado genuino, sino con una modulación superficial reproducida por destilación.
- La brecha good-bad se reduce de 2,06 a 1,60 SD, lo que sugiere una atenuación de la sensibilidad contextual ante situaciones negativas.
- La caída de abuso es menor que en el profesor con steering (-1,06 frente a -1,64 SD), por lo que la destilación no captura completamente el efecto del steering directo.
- El ratio de terminación de chats abusivos sube a 0,38 (frente a 0,33 del base), un cambio que puede no ser deseable en todos los contextos.
- Licencia Gemma: sujeta a los términos de uso de Google, con posibles restricciones para uso comercial que deben verificarse en el texto de la licencia.
- No se documentan sesgos específicos, idiomas soportados ni límites de contexto en la información disponible.
- Riesgo de alucinación: no cuantificado en la información; el adaptador no está diseñado para mitigarlo.
- El repositorio tiene 6 descargas y 0 likes, por lo que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/joshycodes/gemma-4-12B-it-valence-steering-distilled-plus5-lora
- Repo de carga y fusión referenciado por el autor: https://huggingface.co/joshycodes/gemma-4-12B-it-valence-setpoint-plus2-multilayer-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
