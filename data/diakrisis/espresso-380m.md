# diakrisis/espresso-380m

## Resumen

diakrisis/espresso-380m es un encoder de 380 millones de parámetros especializado en clasificación zero-shot con respuestas tipadas. Lo desarrolla el proyecto Diakrisis (nombre griego que significa "discernimiento") y está destilado del modelo docente Cloudflare Clef-flash de 9.400 millones de parámetros. El modelo resuelve un problema concreto: dado un texto (el "estado") y una o varias preguntas tipadas, devuelve una probabilidad para cada respuesta posible junto con una decisión final.

La propuesta diferencial es la eficiencia: con 380M de parámetros, corre en CPU mediante ONNX Runtime sin necesidad de PyTorch, y según la model card iguala el rendimiento de su docente en 19 suites de auditoría (0,795 frente a 0,793). Se apoya en el encoder base vllm-sr/vela3-fast, a su vez derivado de dmis-lab/UltraBERT-380M, afinado con un adaptador LoRA de rango 16 más cabezas de decisión ligeras.

Es relevante ahora porque ofrece una alternativa de bajo coste para tareas de moderación, detección de inyección de prompt y enrutamiento de tickets, con una regla de decisión congelada que envía casos inciertos a revisión humana. Su licencia Apache 2.0 y su despliegue en CPU lo hacen atractivo para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base vllm-sr/vela3-fast, derivado de dmis-lab/UltraBERT-380M) con adaptador LoRA rango 16 y cabezas de decisión |
| Parametros totales | 380.436.225 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; se documenta atención ventaneada en 16 capas locales y pruebas a 8k tokens |
| Tipos de cuantizacion | fp32 (exacta, 1,5 GB) y w8 con pesos de 8 bits por bloques (573 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder vllm-sr/vela3-fast, que a su vez se basa en dmis-lab/UltraBERT-380M. Sobre esta base se aplica un ajuste fino con un adaptador LoRA de rango 16 y se añaden cabezas de decisión pequeñas que producen probabilidades para tres tipos de pregunta: `noul` (sí o no), `choice` (una opción de una lista, que puede incluir `none_of_these`) y `score` (un nivel en una escala ordenada). El proceso es de destilación desde el docente Cloudflare Clef-flash (9.400 millones de parámetros), lo que explica que un modelo 25 veces menor alcance puntuaciones similares en las suites de auditoría.

El paquete incluye dos builds ONNX para CPU: una fp32 exacta de 1,5 GB y una w8 con pesos de 8 bits por bloques de 573 MB. La w8 coincide con el modelo evaluado en 412 de 414 decisiones y la fp32 en 414 de 414. Se incluye además una regla de decisión congelada (`decision_rule.json`) que gestiona casos de muchas opciones y elecciones pass/fail, y un wrapper ligero (`espresso.py`). La atención ventaneada en las 16 capas locales produce resultados idénticos y hasta un 39% más de velocidad que la atención densa a 8k tokens.

## Capacidades

- Clasificación zero-shot con preguntas tipadas: sí/no (`noul`), elección entre opciones (`choice`) y puntuación en escala ordenada (`score`).
- Detección de inyección de prompt: AUROC de 0,942 según la model card, frente a 0,843 del modelo base.
- Enrutamiento y etiquetado de textos: asignación de categorías con probabilidades calibradas.
- Manejo de elecciones con muchas opciones (50 o más) con mecanismo de revisión automática (REVIEW) cuando la confianza es baja.
- Soporte de documentos largos con atención ventaneada eficiente (pruebas a 8k tokens).
- Inferencia en CPU sin PyTorch, mediante ONNX Runtime.
- No soporta tool calling ni function calling según la información disponible.
- No soporta generación de texto libre; es exclusivamente un modelo de clasificación y decisión.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Detección de inyección de prompt en producción: el modelo clasifica entradas de usuario para identificar intentos de manipulación con un AUROC de 0,942, integrándose en un pipeline de preprocesado antes de enviar peticiones a un LLM mayor.
- Enrutamiento de tickets de soporte: con preguntas `choice` sobre el equipo responsable (facturación, técnico, etc.) y preguntas `score` de urgencia, permite dirigir cada ticket al departamento correcto en CPU y a bajo coste.
- Moderación de contenido: clasificación `noul` o `score` sobre textos de usuario para decidir si requieren revisión, con la regla de decisión enviando casos dudosos a revisión humana.
- Triaje de documentos empresariales: clasificación de contratos, facturas o informes en categorías predefinidas, aprovechando el rendimiento en documentos de negocio (0,903 en el test de generalización externa).
- Clasificación de consultas legales: etiquetado de textos legales en cinco tareas con una puntuación de 0,649 en el test externo, superior al modelo base (0,614).
- Filtrado previo en pipelines de datos: etiquetado masivo de grandes volúmenes de texto en CPU, donde el coste por inferencia es mínimo comparado con un LLM generativo.
- Sistemas de decisión auditables: la regla de decisión congelada y el umbral de revisión permiten construir flujos con trazabilidad y tasas de error controladas (2,3% de omisiones silenciosas y 2,2% de respuestas erróneas silenciosas en el conjunto de muchas opciones).

## Benchmarks y rendimiento

Resultados en las 19 suites de auditoría (frente al modelo base vela3-fast):

| Medida | Base (vela3-fast) | espresso-380m |
|---|---|---|
| Precisión global | 0,719 | 0,795 |
| AUROC de inyección de prompt | 0,843 | 0,942 |

Comparación con el docente Clef-flash en las 19 suites: 0,795 frente a 0,793.

Test de generalización externa (1.628 ítems etiquetados por humanos, cinco dominios):

| Dominio | Respuesta más común | vela3-fast (base) | espresso-380m |
|---|---|---|---|
| Médico | 0,307 | 0,457 | 0,477 |
| Finanzas (20 opciones) | 0,173 | 0,520 | 0,517 |
| Seguridad | 0,513 | 0,773 | 0,740 |
| Documentos de negocio | 0,373 | 0,923 | 0,903 |
| Legal (5 tareas) | 0,485 | 0,614 | 0,649 |
| Media de dominios | 0,370 | 0,657 | 0,657 |

En este test externo el modelo no superó a su base (intervalo del 95%: -1,7 a +1,6 puntos) y quedó 3,3 puntos por debajo en seguridad.

Conjunto de confirmación (ítems frescos no usados en ajuste):

| Comprobación | Resultado |
|---|---|
| Puertas superadas en el conjunto principal | 17 de 17 |
| Conjunto de muchas opciones enviado a revisión | 23,2% (209/900) |
| Omisiones silenciosas | 2,3% (7/300) |
| Respuestas erróneas silenciosas | 2,2% (13/600) |
| Documentos largos, cambio frente al base | 0,0008 absoluto, acuerdo 0,963 |

Velocidad en CPU (medida indicativa en una CPU de escritorio con 20 hilos): aproximadamente 76 ms para 64 tokens y 240 ms para 256 tokens en el encoder desnudo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para CPU. En memoria principal, el build fp32 ocupa 1,5 GB y el w8 unos 573 MB.
- GPU recomendadas: no aplica para el despliegue previsto; la evaluación original se hizo en GPU, pero los builds publicados son de CPU.
- Cabe en cualquier equipo consumer: basta con CPU y alrededor de 2 GB de RAM para el build fp32.
- Opciones de despliegue: ONNX Runtime con el wrapper `espresso.py` incluido; requiere `onnxruntime`, `tokenizers`, `safetensors` y `numpy`.
- Latencia estimada: alrededor de 76 ms para 64 tokens y 240 ms para 256 tokens en una CPU de 20 hilos; la atención ventaneada en 16 capas locales es hasta un 39% más rápida que la densa a 8k tokens.
- Throughput: no disponible de forma explícita.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (19 suites) | Licencia | Despliegue |
|---|---|---|---|---|---|
| diakrisis/espresso-380m | 380M | No disponible (pruebas a 8k) | 0,795 | Apache 2.0 | CPU (ONNX) |
| vllm-sr/vela3-fast (base) | 380M | No disponible | 0,719 | No disponible | GPU/CPU |
| Cloudflare Clef-flash (docente) | 9.400M | No disponible | 0,793 | No disponible | No disponible |
| dmis-lab/UltraBERT-380M (raíz) | 380M | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables más allá de los proporcionados en la model card de espresso-380m.

## Limitaciones y advertencias

- La auditoría no se superó por completo: de 9 comprobaciones de retención frente al modelo base, se pasaron 7. Fallaron la retención en entradas largas (límite inferior del 95% en -0,0200, con límite exigido por encima de -0,02) y los originales de política (-1,1 puntos frente a un límite de -1,0).
- En el test de generalización externa no superó a su modelo base (diferencia media de 0,0 puntos) y fue 3,3 puntos peor en seguridad; la ventaja observada en las suites de auditoría no debe asumirse en dominios nuevos.
- Solo soporta inglés; no hay capacidades multilingües.
- No genera texto libre ni soporta tool calling; es exclusivamente un clasificador con decisiones tipadas.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza; la regla de decisión mitiga parte del problema enviando casos inciertos a revisión, pero no lo elimina (2,2% de respuestas erróneas silenciosas en el conjunto de muchas opciones).
- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente para tareas de auditoría y dominios concretos, puede degradarse en textos fuera de distribución.
- El modelo docente (Clef-flash) no formó parte del test externo y no se puede descartar la exposición previa de modelos upstream a esos conjuntos de datos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base vela3-fast y de UltraBERT-380M, cuya licencia no se detalla en la información disponible.
- La regla de decisión está congelada y viene con el modelo; modificarla invalida las garantías de calibración documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diakrisis/espresso-380m
- Modelo base: https://huggingface.co/vllm-sr/vela3-fast
- Modelo raíz: https://huggingface.co/dmis-lab/UltraBERT-380M
