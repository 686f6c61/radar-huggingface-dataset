# aakanksha0205/claimshield-qwen3.5-4b

## Resumen

ClaimShield es un ajuste fino de Qwen3.5-4B, desarrollado por el usuario aakanksha0205, orientado a la auditoría de deducciones en siniestros de seguros de salud en la India. El modelo recibe los términos de la póliza, la factura hospitalaria y la hoja de deducciones del asegurador, y para cada deducción emite un veredicto (`valid`, `invalid`, `partially_valid`, `cannot_determine`), la cláusula en la que se basa, una nota regulatoria IRDAI cuando procede, el importe exacto en rupias recuperable y una carta de reclamación breve en inglés o hindi. La salida es JSON estricto seguido de la etiqueta `GRIEVANCE:` y el texto de la carta.

El modelo parte de la arquitectura Qwen3.5-4B (4.539.265.536 parámetros según safetensors) y se ha entrenado mediante LoRA fusionado con la herramienta AutoScientist de Adaption, sobre un conjunto de datos construido con Adaptive Data. El núcleo de entrenamiento son 3.749 filas derivadas de 3.000 liquidaciones sintéticas sobre 6 redacciones reales de pólizas, con etiquetas generadas por un motor de reglas determinista; una segunda iteración añade 1.500 casos sintéticos con la forma de disputas reales del Defensor del Asegurado (Ombudsman), hasta 5.249 filas.

Su relevancia es doble: por un lado, aborda un problema práctico muy concreto (la opacidad de las deducciones en seguros de salud indios) con un formato de salida verificable y accionable; por otro, documenta con inusual honestidad la brecha entre rendimiento sintético y real, con resultados en conjuntos ciegos de resoluciones reales del Ombudsman. La licencia es Apache 2.0 y el repo ocupa 9,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B), ajuste fino LoRA fusionado |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | claimshield-claim-audits (3.749 filas + 1.500 casos estilo resolución = 5.249) |
| Pipeline | text-generation |
| Tamaño del repo | 9,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4B parámetros (Qwen3.5-4B) sobre el que se aplicó un ajuste fino LoRA con los siguientes hiperparámetros: 3 épocas, learning rate 2e-4, LoRA r=16, alpha=32, dropout 0,0, módulos entrenables `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`, scheduler coseno con warmup del 10 % y `train_on_inputs: false`. Los adaptadores se fusionaron en los pesos finales. El entrenamiento se ejecutó con AutoScientist de Adaption (run `100984a4-f12b-4742-8082-deeb60cd1deb`).

Los datos de entrenamiento combinan 3.000 liquidaciones sintéticas sobre 6 redacciones reales de pólizas, con etiquetas de un motor de reglas determinista, más 749 cartas de reclamación en hindi generadas con Translate y reformulaciones de motivos del asegurador generadas con Invent. Un 49 % de las reescrituras guiadas por Blueprint cambiaron una etiqueta exacta y fueron reparadas mediante una puerta de preservación de etiquetas. La segunda iteración (este modelo) añade 1.500 casos sintéticos con la forma de disputas reales del Ombudsman: partidas de factura agrupadas, motivos del asegurador escuetos, términos de póliza recortados y más disputas de alquiler de habitación y conceptos no pagaderos; la mitad se reescribieron con Blueprint y pasaron la misma puerta. No se usó ninguna resolución real en el entrenamiento. Dos pólizas (Universal Sompo Arogya Sanjeevani y Oriental Mediclaim) quedan fuera del entrenamiento como conjunto de evaluación. No se documenta RLHF ni DPO (`dpo_beta: null`).

## Capacidades

- Auditoría de deducciones: clasifica cada deducción como `valid`, `invalid`, `partially_valid` o `cannot_determine`.
- Cita de cláusulas: identifica la cláusula de la póliza en la que se apoya cada veredicto, con identificadores entre corchetes.
- Notas regulatorias: separa la nota IRDAI de la cláusula de póliza, con estado `unverified-current`.
- Cálculo de importes: emite el importe exacto en rupias recuperable por deducción.
- Redacción de reclamaciones: genera una carta breve de queja en inglés o hindi.
- Salida estructurada: JSON estricto seguido de `GRIEVANCE:` y la carta, apto para parseo automático.
- Multilingüe limitado: inglés e hindi, con un slice de evaluación específico en hindi.
- Manejo de facturas y hojas de deducción: interpreta el formato `line_id | category | description | amount | days` y `line_id | bill line | amount | reason`.
- Facturación diferencial: acepta un indicador de si el hospital aplica facturación diferencial.
- Modo thinking: debe ejecutarse con thinking desactivado y decodificación greedy, según la model card.

## Casos de uso

- Revisión de deducciones para el asegurado: el modelo recibe la póliza, la factura y la hoja de deducciones y devuelve, deducción a deducción, si es válida y cuánto se puede reclamar, lo que permite al usuario impugnar partidas concretas con base documental.
- Redacción de reclamaciones al defensor del asegurador: genera cartas en inglés o hindi citando la cláusula aplicable, listas para enviar al grievance officer de la aseguradora.
- Apoyo a ONG y mesas de hospital: organizaciones que ayudan a pacientes pueden usar el modelo para triaje rápido de deducciones dudosas antes de derivar a un asesor humano.
- Formación de revisores de TPA: como herramienta de explicación, muestra por qué una deducción es válida o no según la póliza, útil para capacitar a revisores noveles.
- Preprocesado en flujos de reclamación: al emitir JSON estricto primero, puede integrarse en un pipeline que valide la estructura y derive la carta a revisión humana antes del envío.
- Análisis agregado de deducciones: procesar lotes de liquidaciones para identificar patrones de deducciones recurrentes por aseguradora o por tipo de partida, siempre con revisión humana posterior.
- Soporte multilingüe en hindi: atención a asegurados que solo manejan hindi, con evaluación específica en ese idioma (macro-F1 0,882 en el slice sintético).

## Benchmarks y rendimiento

Resultados publicados en la model card. Base = Qwen3.5-4B sin ajuste; ClaimShield = este modelo.

| Conjunto de prueba | Macro-F1 base | Macro-F1 ClaimShield | Totalmente correctas base | Totalmente correctas ClaimShield |
|---|---|---|---|---|
| Test sintético, n=200 | 0,168 | 0,890 | 16,3 % | 93,2 % |
| Slice sintético hindi, n=100 | 0,347 | 0,882 | 20,8 % | 87,0 % |
| Resoluciones reales del Ombudsman, conjunto fresco, n=43 | 0,317 | 0,424 | 28,6 % | 51,6 % |
| Resoluciones reales del Ombudsman, ciego, n=29 | 0,291 | 0,305 | 31,1 % | 35,6 % |
| Resoluciones reales del Ombudsman, desarrollo, n=35 | 0,220 | 0,323 | 24,0 % | 47,9 % |

Datos adicionales del conjunto fresco de 43 resoluciones (91 deducciones): precisión en rupias 53,6 % frente a 34,5 % del base; casos completos correctos 25,6 % frente a 16,3 %; error en el total del caso 14.950 rupias frente a 49.129 (menor en 28 de 39 totales puntuables, mayor en 10; Wilcoxon pareado p=0,0009); McNemar exacto p=0,0031 para deducciones totalmente correctas. En el conjunto ciego de 29 resoluciones, la precisión por línea en rupias es 32,4 %, por debajo del 44,1 % del base, y la diferencia en deducciones correctas no es significativa (McNemar exacto p=0,81); el error en el total del caso es menor (MAE 18.610 frente a 52.126 rupias; menor en 12 de 18, mayor en 4; Wilcoxon pareado p=0,03, prueba añadida tras ver los resultados). El modelo de referencia alojado de 397B obtiene 51,6 % de deducciones totalmente correctas en el conjunto fresco, con un error en el total del caso de 6.764 rupias.

## Requisitos de hardware

- VRAM estimada: con 4,54B parámetros en fp16 se necesitan aproximadamente 9-10 GB solo para pesos; en 8 bits unos 5 GB; en 4 bits unos 3 GB (estimación a partir del tamaño, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto amplio; RTX 4090 (24 GB) suficiente para fp16 con margen; RTX 3090/4080 (16-24 GB) para fp16 o 8 bits.
- GPU de consumo: sí cabe en GPUs de consumo de 8 GB o más con cuantización de 4 bits; en 16 GB cabe en fp16.
- Despliegue: compatible con vLLM, TGI, llama.cpp y Ollama en la medida en que soporten la arquitectura Qwen3.5-4B; el repo solo publica safetensors, por lo que para llama.cpp u Ollama habría que convertir a GGUF previamente.
- Configuración de inferencia: thinking desactivado y decodificación greedy, según indica la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en resoluciones reales (totalmente correctas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClaimShield Qwen3.5-4B | 4,54B | no disponible | 51,6 % (n=43) / 35,6 % (n=29 ciego) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4,54B | no disponible | 28,6 % (n=43) / 31,1 % (n=29 ciego) | Apache 2.0 | Hugging Face |
| Modelo de referencia alojado de 397B | 397B | no disponible | 51,6 % (n=43) / 40,0 % (n=29 ciego) | no disponible | alojado, no especificado |

El modelo de 397B iguala a ClaimShield en el conjunto fresco y lo supera en el ciego, con menor error en el total del caso (6.764 rupias frente a 14.950). No se dispone de comparación con otros ajustes finos específicos del dominio de seguros de salud indios.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos: las reglas son una instantánea tomada el 9 de diciembre de 2026 de 8 redacciones de pólizas; otras pólizas pueden diferir.
- Las normas IRDAI 2020 de deducción proporcional se reportan con estado `unverified-current`, porque no se consultó la lista de circulares derogadas del Master Circular de 2024.
- Brecha grande entre sintético y real: 93,2 % de deducciones correctas en el test sintético frente a 35,6 % en el conjunto ciego de 29 resoluciones reales.
- En el conjunto ciego, la precisión por línea en rupias (32,4 %) es inferior a la del modelo base (44,1 %), y la mejora en deducciones correctas no es estadísticamente significativa (p=0,81).
- El error en el total del caso sigue siendo alto en términos absolutos (14.950 rupias de MAE en el conjunto fresco).
- No debe usarse para decisiones automáticas de siniestros ni como sustituto de la póliza, del asegurador o del Defensor del Asegurado; el propio autor lo describe como explicador y redactor de borradores.
- Idiomas limitados a inglés y hindi; no se documenta soporte de otras lenguas.
- Requiere un formato de prompt exacto (secciones `POLICY TERMS`, `POLICY SCHEDULE`, `HOSPITAL BILL`, `INSURER DEDUCTION SHEET`, indicador de facturación diferencial e idioma de la reclamación); desviarse de él puede degradar la salida.
- Debe ejecutarse con thinking desactivado y decodificación greedy.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso en producción recae en el integrador; el modelo no constituye asesoramiento legal ni financiero.
- Riesgo de alucinación en cláusulas y notas regulatorias, especialmente fuera de las 8 pólizas de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aakanksha0205/claimshield-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/claimshield-claim-audits (referenciado en la model card)
- Resultados completos: archivo `results.md` en el repositorio del modelo
- Formato de prompt: archivo `prompts.py` en el repositorio del modelo
- AutoScientist de Adaption: no disponible (enlace no incluido en la información proporcionada)
- Paper, blog o demo: no disponibles en la información proporcionada
