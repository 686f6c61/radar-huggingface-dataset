# Helmcode/Legal-Spain-Qwen4-35B-A3B-LoRA

## Resumen

Helmcode Legal Spain 0.2 es un adaptador LoRA en fase de vista previa (preview) experimental para Qwen/Qwen4-35B-A3B, un modelo base de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos. Lo desarrolla Helmcode y está orientado a la revisión exploratoria de acuerdos comerciales entre empresas en España: extracción de cláusulas, detección de evidencia faltante, prioridad documental y cálculos. El adaptador se entrenó con 2.833 conversaciones sintéticas en español y añade 2.048.000 parámetros entrenables sobre las proyecciones query y value del modelo base.

Es relevante porque ejemplifica el patrón de especialización vertical mediante LoRA sobre modelos MoE grandes, con un coste de adaptación muy bajo (pesos de unos 8,2 MB) frente al despliegue completo del modelo base. Sin embargo, la propia model card advierte de que se trata de una preview de investigación que requiere más entrenamiento, pruebas independientes y revisión jurídica profesional: en 7 de 24 casos sintéticos donde faltaba una elección de ley o foro, el servicio devolvió un valor geográfico inventado, y en otros 3 no recuperó el campo esperado. No debe usarse como asesoramiento jurídico ni con expedientes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B, modelo base MoE |
| Parametros totales | 2.048.000 parámetros entrenables del adaptador (rango 16, alpha 16, proyecciones query y value); el base tiene 35B totales |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | 1.024 tokens en entrenamiento; 4.096 tokens en la evaluación del servicio gestionado |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del base) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT, archivo de ~8,2 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las proyecciones query y value del modelo base Qwen4-35B-A3B (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`). El conjunto de entrenamiento consistió en 2.833 conversaciones sintéticas organizadas en 215 grupos de generación relacionados, con 591.053 tokens renderizados en total y un ejemplo más largo de 473 tokens. El límite de secuencia fue de 1.024 tokens, con tasa de aprendizaje 0,00002, semilla 731 y paso final 2.833 tras dos reanudaciones desde checkpoint. El entrenador gestionado incluyó los prompts en la pérdida y parte del trabajo pudo repetirse tras un reinicio.

No entraron documentos de clientes ni filas de conjuntos de datos de terceros en el entrenamiento. Los ejemplos de entrenamiento y evaluación comparten estilos relacionados, y la model card señala explícitamente que los ejemplos sintéticos cortos no permiten establecer el rendimiento en acuerdos largos ni en asuntos jurídicos reales. El conjunto de entrenamiento y los prompts de evaluación son privados. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en español orientada a revisión de contratos comerciales entre empresas.
- Extracción de cláusulas y detección de evidencia faltante en documentos.
- Identificación de prioridad documental y realización de cálculos sencillos.
- Respuestas con citas textuales cuando se solicitan.
- Marcado explícito de campos ausentes (por ejemplo, indicar que no consta una elección de tribunal).
- No incluye base de datos jurídica ni servicio de recuperación (RAG) propio.
- No disponible: soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No disponible: capacidades multimodales (visión, audio) o modo de razonamiento extenso.

## Casos de uso

- Revisión preliminar de acuerdos comerciales B2B: el adaptador puede extraer cláusulas y señalar campos ausentes en contratos sintéticos o anonimizados, como prueba de concepto para flujos de revisión documental.
- Detección de elección de ley y foro: útil para comprobar si un contrato incluye una cláusula expresa de jurisdicción, aunque la preview falla en una parte significativa de los casos según la propia evaluación.
- Prototipado de asistentes jurídicos internos: permite explorar interfaces de preguntas y respuestas sobre contratos antes de invertir en un sistema con base de datos legal y recuperación.
- Investigación sobre adaptación LoRA en dominio legal: sirve como referencia metodológica para especializar modelos MoE grandes con conjuntos sintéticos pequeños.
- Evaluación comparativa de formatos de salida: los tests muestran mejoras en el cumplimiento estricto de formato (191/240 frente a 55/240 del base), lo que puede interesar en investigación sobre instrucciones estructuradas.
- Pruebas de regresión de pipelines de revisión contractual: el adaptador puede integrarse en entornos de desarrollo con documentos ficticios para validar extracción de campos y citas.
- Formación y demostraciones: adecuado para talleres o demos sobre IA jurídica con ejemplos ficticios, nunca con datos confidenciales.

## Benchmarks y rendimiento

La model card reporta una evaluación del 18 de diciembre de 2026 con 449 peticiones idénticas enviadas a dos servicios dedicados NaN con dos GPU RTX PRO 6000 cada uno, contexto de 4.096 tokens, temperatura cero y límite de generación de 3.072 tokens:

| Prueba | Base | Adaptador solicitado |
|---|---:|---:|
| Aprobación estricta prespecificada | 55/240 | 191/240 |
| Aprobación tras eliminar Markdown externo | 217/240 | 191/240 |
| Valores correctos de ley y foro tras desenvolver | 48/48 | 32/48 |
| Marcado correcto de elección ausente | 24/24 | 14/24 |
| Número de artículo sin opciones | 6/80 | 5/80 |
| Número de artículo con cuatro opciones | 18/80 | 24/80 |

La diferencia emparejada fue de +56,7 puntos porcentuales en puntuación estricta y −10,8 tras desenvolver, con intervalos bootstrap del 95 % de +50,0 a +62,9 y de −16,3 a −5,8 respectivamente. El adaptador devolvió ocho salidas vacías y un truncamiento en la prueba primaria; el base devolvió 240 respuestas completas. En la prueba de artículos, la selección aleatoria uniforme entre cuatro opciones acertaría 20 de 80 de media; el base alcanzó el límite de salida 86 veces en 160 peticiones. La prueba no evaluó el razonamiento jurídico. Estos resultados describen únicamente servicios observados en un benchmark sintético y no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 8,2 MB, pero requiere cargar el modelo base Qwen4-35B-A3B completo, incluidos sus expertos.
- VRAM estimada: no disponible en la información proporcionada; depende de la cuantización del base y de si se despliega en BF16 o cuantizado.
- GPU recomendadas: la evaluación se realizó con dos RTX PRO 6000 por servicio; no se especifican otras GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT con Transformers (versiones verificadas: PEFT 0.22.0, Transformers 5.27.1, PyTorch 2.15.0) y CLI NaN para comprobar compatibilidad sin reservar GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El adaptador es específico de un modelo base concreto (Qwen/Qwen4-35B-A3B) y de un dominio muy acotado (revisión contractual en España), y no se ofrecen alternativas en la model card.

## Limitaciones y advertencias

- Preview experimental: necesita más entrenamiento, pruebas independientes y revisión jurídica profesional.
- Puede inventar la ley o el tribunal elegido y equivocarse al citar artículos.
- En 7 de 24 casos sintéticos sin elección de ley o foro, devolvió un valor geográfico inventado; en otros 3 no recuperó el campo esperado.
- Produjo ocho salidas vacías y un truncamiento en la prueba primaria de 240 peticiones.
- No usar como asesoramiento jurídico, con expedientes reales, para aprobación de contratos ni para calcular plazos.
- No enviar documentos confidenciales ni datos personales; usar solo ejemplos ficticios.
- Los ejemplos sintéticos cortos no permiten extrapolar a acuerdos largos ni a asuntos legales reales.
- El límite de secuencia de entrenamiento fue de 1.024 tokens, inferior al contexto de 4.096 usado en evaluación.
- La licencia Apache 2.0 no añade restricciones, pero las advertencias de uso describen riesgos reales de la preview.
- El proveedor no certificó la activación por petición, la revisión efectiva del base ni la precisión del runtime en la evaluación.
- Solo soporta español; no hay datos sobre otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Helmcode/Legal-Spain-Qwen4-35B-A3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Repositorio base: https://huggingface.co/Qwen/Qwen4-35B-A3B
