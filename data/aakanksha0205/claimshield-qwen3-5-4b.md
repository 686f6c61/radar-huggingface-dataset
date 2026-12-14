# aakanksha0205/claimshield-qwen3.5-4b

## Resumen

ClaimShield es un ajuste fino del modelo Qwen3.5-4B, desarrollado por el usuario aakanksha0205, especializado en la auditoría de deducciones en siniestros de seguros de salud en la India. El modelo recibe los términos de la póliza, la factura hospitalaria y la hoja de deducciones del asegurador, y para cada deducción emite un veredicto (`valid`, `invalid`, `partially_valid` o `cannot_determine`), la cláusula contractual en la que se basa, una nota regulatoria de IRDAI cuando procede, el importe exacto recuperable en rupias y una carta de reclamación breve en inglés o hindi. La salida es JSON estricto seguido de una sección `GRIEVANCE:` con la carta.

El modelo parte de Qwen3.5-4B, un transformer de 4.000 millones de parámetros, y se ha entrenado mediante LoRA fusionado con la herramienta AutoScientist de Adaption sobre un conjunto de datos construido con Adaptive Data. El conjunto de entrenamiento combina 3.749 filas sintéticas generadas a partir de 3.000 liquidaciones sobre 6 redacciones reales de pólizas, más 1.500 casos sintéticos con la forma de disputas reales del Ombudsman de seguros, hasta un total de 5.249 filas. Las etiquetas provienen de un motor de reglas determinista.

La relevancia del modelo radica en que aborda un problema concreto y poco cubierto: la opacidad de las deducciones aplicadas por las aseguradoras indias en siniestros de salud. Los resultados publicados muestran mejoras sustanciales frente al modelo base en conjuntos sintéticos (macro-F1 de 0,890 frente a 0,168) y mejoras más moderadas pero estadísticamente significativas en conjuntos de resoluciones reales del Ombudsman (51,6 % de deducciones totalmente correctas frente al 28,6 % del modelo base).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste fino con LoRA fusionado |
| Parámetros totales | 4.000 millones (según el nombre del modelo base; no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer Qwen3.5-4B mediante LoRA con rango 16, alpha 32 y dropout 0,0, aplicado sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj` y `gate_proj`. Los adaptadores se fusionaron en los pesos finales. El entrenamiento se realizó con AutoScientist de Adaption durante 3 épocas, con tasa de aprendizaje de 2e-4, scheduler coseno con 0,5 ciclos, warmup del 10 % y `max_grad_norm` de 1,0. No se aplicó DPO ni ninguna otra fase de alineación posterior; el ajuste es puramente supervisado sobre las etiquetas del motor de reglas.

Los datos de entrenamiento constan de 5.249 filas. El núcleo original son 3.749 filas derivadas de 3.000 liquidaciones sintéticas sobre 6 redacciones reales de pólizas, con etiquetas generadas por un motor de reglas determinista. Se añadieron 749 cartas de reclamación en hindi generadas con la herramienta Translate y frases de motivos del asegurador generadas con Invent. Las reescrituras guiadas por blueprint se conservaron solo si pasaban una puerta de preservación de etiquetas; el 49 % de las reescrituras cambiaban una etiqueta exacta y fueron reparadas. La ejecución de seguimiento (este modelo) añadió 1.500 casos sintéticos con la forma de disputas reales del Ombudsman, con cabeceras de factura agrupadas, motivos del asegurador escuetos y términos de póliza recortados. Dos pólizas (Universal Sompo Arogya Sanjeevani y Oriental Mediclaim) nunca aparecen en el entrenamiento.

## Capacidades

- Auditoría de deducciones en siniestros de salud: clasifica cada deducción como `valid`, `invalid`, `partially_valid` o `cannot_determine`.
- Cita de cláusulas contractuales: identifica la cláusula de la póliza que sustenta cada veredicto.
- Notas regulatorias: adjunta observaciones sobre las normas de deducción proporcional de IRDAI 2020, marcadas con estado `unverified-current`.
- Cálculo de importes recuperables en rupias.
- Redacción de cartas de reclamación en inglés y hindi.
- Salida estructurada en JSON estricto seguida de la sección `GRIEVANCE:`.
- Generación de texto conversacional (pipeline `text-generation`).
- No soporta tool calling, function calling, agentes multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Reclamación de reclamaciones denegadas parcialmente: el modelo recibe la póliza y la hoja de deducciones y devuelve, deducción por deducción, el veredicto y el importe recuperable, lo que permite al asegurado saber cuánto puede reclamar antes de presentar la queja.
- Redacción de cartas de reclamación al defensor del asegurado: genera la carta en inglés o hindi citando la cláusula concreta, lista para enviar al grievance officer de la aseguradora.
- Asistencia en mostrador hospitalario: el personal del hospital o la TPA puede usar el modelo para explicar al paciente por qué se ha aplicado cada deducción, con la cláusula correspondiente.
- Apoyo a ONG y organizaciones de consumidores: permite procesar casos de forma masiva y priorizar aquellos con deducciones potencialmente inválidas para revisión humana.
- Formación y concienciación: el modelo puede generar explicaciones de deducciones típicas sobre pólizas de ejemplo, útil para talleres sobre derechos del asegurado.
- Pre-revisión de reclamaciones antes de acudir al Ombudsman: el modelo estima la probabilidad de éxito de una disputa identificando deducciones clasificadas como inválidas y los importes en juego.
- Análisis de carteras de siniestros: un investigador puede ejecutar el modelo sobre lotes de liquidaciones sintéticas para estudiar patrones de deducción por aseguradora y tipo de póliza.

## Benchmarks y rendimiento

| Conjunto de prueba | Macro-F1 base | Macro-F1 ClaimShield | Totalmente correctas base | Totalmente correctas ClaimShield |
|---|---|---|---|---|
| Test sintético, n = 200 | 0,168 | 0,890 | 16,3 % | 93,2 % |
| Test sintético en hindi, n = 100 | 0,347 | 0,882 | 20,8 % | 87,0 % |
| Resoluciones reales del Ombudsman, conjunto nuevo, n = 43 | 0,317 | 0,424 | 28,6 % | 51,6 % |
| Resoluciones reales del Ombudsman, ciego, n = 29 | 0,291 | 0,305 | 31,1 % | 35,6 % |
| Resoluciones reales del Ombudsman, desarrollo, n = 35 | 0,220 | 0,323 | 24,0 % | 47,9 % |

En el conjunto de 43 resoluciones reales, la precisión en rupias fue del 53,6 % frente al 34,5 % del modelo base, y los casos completos correctos del 25,6 % frente al 16,3 %. El error en el total del caso fue de 14.950 rupias frente a 49.129 del modelo base (Wilcoxon pareado p = 0,0009). El modelo de referencia alojado de 397B puntúa un 51,6 % de deducciones totalmente correctas en el mismo conjunto, con un error de total de caso menor (6.764 rupias). En el conjunto ciego de 29 resoluciones, la diferencia frente al modelo base no es estadísticamente significativa (McNemar exacto p = 0,81).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 9,1 GB, lo que sugiere pesos en precisión completa o media para un modelo de 4.000 millones de parámetros, pero el autor no publica requisitos de hardware.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El autor menciona una demo alojada en Hugging Face Spaces, pero no especifica el stack de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClaimShield Qwen3.5-4B | 4.000 M (no verificado) | No disponible | Auditoría de deducciones de seguros de salud en India | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4.000 M (no verificado) | No disponible | Propósito general | Apache 2.0 | Hugging Face |
| Modelo de referencia alojado de 397B | 397.000 M | No disponible | Propósito general | No disponible | Referenciado en la model card, sin identificar |

El modelo de referencia de 397B mencionado en la model card iguala a ClaimShield en el conjunto de 43 resoluciones reales (51,6 % de deducciones totalmente correctas) y obtiene un error de total de caso menor (6.764 rupias frente a 14.950), pero no se identifica su nombre ni su licencia. No se dispone de otros modelos comparables especializados en auditoría de siniestros de seguros de salud en India.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos: las etiquetas provienen de un motor de reglas y no de resoluciones reales. Las reglas son una instantánea del 9 de diciembre de 2026 tomada de 8 redacciones de pólizas; otras pólizas pueden diferir.
- Las normas de deducción proporcional de IRDAI 2020 se reportan como notas regulatorias con estado `unverified-current`, porque no se consultó la lista de circulares derogadas del Master Circular de 2024.
- En el conjunto ciego de 29 resoluciones reales, la mejora frente al modelo base no es estadísticamente significativa (McNemar exacto p = 0,81): por deducción, no es claramente mejor que el modelo base en ese conjunto.
- El rendimiento en resoluciones reales del Ombudsman es muy inferior al de los conjuntos sintéticos: 35,6 % de deducciones totalmente correctas en el conjunto ciego frente al 93,2 % en el test sintético.
- El modelo no debe usarse para decisiones automatizadas de siniestros ni como sustituto del documento de póliza, del asegurador o del Ombudsman de seguros.
- La model card advierte explícitamente de que el modelo es un explicador y redactor de borradores, no asesoramiento legal o financiero.
- Solo soporta inglés y hindi; no se ha validado en otros idiomas.
- No se han documentado sesgos específicos, pero al entrenarse sobre redacciones de pólizas indias y un motor de reglas concreto, puede heredar los sesgos de esas fuentes.
- Riesgo de alucinación en la cita de cláusulas y en los importes recuperables, especialmente en pólizas no vistas durante el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud de las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aakanksha0205/claimshield-qwen3.5-4b
- Dataset: https://huggingface.co/datasets/aakanksha0205/claimshield-claim-audits
- Demo Space: https://huggingface.co/spaces/aakanksha0205/claimshield-demo
- Sitio web: https://claimshield-ai.netlify.app
- Notebook de Kaggle: https://www.kaggle.com/code/aakankshasingh02/claimshield-audit-20-real-ombudsman-cases
- Código: https://github.com/aakanksha-singh-hub/ClaimShield
