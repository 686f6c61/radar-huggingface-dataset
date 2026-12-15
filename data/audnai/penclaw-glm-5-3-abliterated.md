# audnai/penclaw-GLM-5.3-abliterated

## Resumen

`audnai/penclaw-GLM-5.3-abliterated` es un modelo de lenguaje de gran escala publicado por el usuario audnai en Hugging Face, derivado de GLM-5.3 y sometido a un proceso de "abliteration" (eliminación selectiva de direcciones de activación asociadas a rechazos) para producir una variante sin censura. El modelo se distribuye en formato `safetensors` bajo la librería `transformers` y emplea la arquitectura `glm_moe_dsa`, un transformer de mezcla de expertos (MoE) con atención dispersa (DSA, *DeepSeek Sparse Attention* o similar según la nomenclatura del tag).

Los metadatos del Hub indican 753.329.940.480 parámetros totales (aproximadamente 753 mil millones) y un tamaño de repositorio de 3773,6 GB, lo que lo sitúa en la categoría de modelos frontera de muy gran escala. Su relevancia radica en combinar esa escala con una variante "uncensored/warlock" orientada a usos conversacionales sin las restricciones de rechazo típicas de los modelos alineados, lo que atrae a desarrolladores que necesitan evaluar comportamiento sin filtros o investigar los efectos del abliteration a gran escala.

El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia figura como "other", sin que se detallen sus términos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (transformer MoE con atención dispersa) |
| Parametros totales | 753.329.940.480 (~753B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (términos no detallados; acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tag de arquitectura `glm_moe_dsa` indica un transformer de mezcla de expertos con atención dispersa, coherente con la familia GLM de Zhipu AI. En un MoE de este tipo, cada token activa solo un subconjunto de expertos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño total. La atención dispersa (DSA) reduce el coste cuadrático de la atención al restringir qué posiciones atiende cada token, lo que suele emplearse para habilitar ventanas de contexto largas con menor huella de memoria.

El modelo es un derivado "abliterated" de GLM-5.3: se ha aplicado una técnica de edición de pesos que identifica y neutraliza las direcciones de activación responsables de los comportamientos de rechazo, manteniendo el resto de capacidades. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni sobre la metodología exacta de abliteration empleada. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o modos de razonamiento.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational`.
- Razonamiento y resolución de tareas complejas, heredados de la base GLM-5.3 (no verificable con datos concretos en la información disponible).
- Generación de código y matemáticas: capacidad esperable en un modelo de esta familia y escala, aunque no se documenta explícitamente.
- Comportamiento sin censura: la variante abliterated está diseñada para reducir rechazos ante peticiones que un modelo alineado declinaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están listados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre alineación y abliteration: comparar el comportamiento de GLM-5.3 base frente a esta variante para medir cuánto cambian las tasas de rechazo y la calidad de las respuestas tras la edición de pesos.
- Evaluación de robustez en entornos controlados: usar el modelo como caso de estudio para diseñar filtros de seguridad externos, ya que un modelo sin rechazos internos exige salvaguardas a nivel de sistema.
- Generación de texto creativo sin restricciones de contenido: escritura de ficción, guiones o narrativa donde los modelos alineados suelen aplicar rechazos innecesarios.
- Red teaming y pruebas de seguridad: generar prompts adversarios y respuestas para auditar sistemas de moderación propios.
- Investigación académica sobre MoE a gran escala: estudiar el comportamiento de un MoE de ~753B parámetros con atención dispersa en tareas de razonamiento, siempre que se disponga de la infraestructura adecuada.
- Experimentación con cuantización de modelos frontera: evaluar técnicas de compresión sobre un MoE de gran tamaño y medir la degradación de calidad.
- Desarrollo de asistentes conversacionales de nicho: en dominios donde el filtrado excesivo perjudica la utilidad (por ejemplo, análisis de contenido sensible en contextos legales o médicos), con las salvaguardas y la revisión legal oportunas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~753B parámetros totales, en precisión BF16 se requerirían aproximadamente 1,5 TB de VRAM (2 bytes por parámetro). En cuantización de 8 bits, ~753 GB; en 4 bits, ~377 GB. Estos cálculos son estimaciones basadas en el número de parámetros, no datos publicados.
- GPU recomendadas: no es viable en una GPU consumer. Requeriría clústeres multi-GPU de clase enterprise (A100 80GB, H100 80GB, H200) en número elevado; el número exacto de tarjetas no está disponible.
- Cabe en consumer GPU: no, en ninguna configuración realista.
- Opciones de despliegue: no disponibles en la información proporcionada. Por arquitectura (`glm_moe_dsa`, `transformers`), cabría esperar soporte vía `transformers` y potencialmente vLLM/TGI si la arquitectura está integrada, pero no se confirma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| audnai/penclaw-GLM-5.3-abliterated | ~753B | no disponible | other (gated) | Hugging Face, acceso restringido |
| GLM-5.3 (base, Zhipu AI) | no disponible en la información | no disponible | no disponible | no disponible |
| Otros MoE frontera (p. ej. DeepSeek-V3, Qwen3-MoE) | no disponible en la información | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo puede producir contenido que los modelos alineados rechazarían; no debe desplegarse en producción orientada al público sin salvaguardas externas.
- Riesgo de alucinación: no cuantificado en la información disponible; los modelos de gran escala sin datos de evaluación publicados no permiten estimar su fiabilidad.
- La edición de pesos por abliteration puede degradar capacidades de razonamiento o coherencia; no hay benchmarks que lo confirmen o descarten.
- Licencia "other": los términos no están detallados en la información disponible; es imprescindible revisar el acuerdo de acceso antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la distribución.
- Idiomas y longitud de contexto no documentados: no se puede garantizar el rendimiento multilingüe ni el manejo de contextos largos.
- Tamaño de repositorio de 3773,6 GB: la descarga y el almacenamiento exigen infraestructura muy considerable.
- No hay información sobre sesgos conocidos ni sobre el proceso de entrenamiento de la base GLM-5.3.

## Enlaces

- Hugging Face: https://huggingface.co/audnai/penclaw-GLM-5.3-abliterated
