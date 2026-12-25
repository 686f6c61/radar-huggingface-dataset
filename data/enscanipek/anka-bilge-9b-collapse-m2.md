# enscanipek/ANKA-Bilge-9B-Collapse-M2

## Resumen

ANKA-Bilge-9B-Collapse-M2 es un adaptador LoRA de investigación sobre el modelo base Bilge-9B (derivado de la arquitectura Qwen3) desarrollado por el usuario enscanipek. Forma parte de un estudio experimental sobre el fenómeno de colapso de modelos (model collapse) en entrenamiento recursivo: el adaptador se entrenó utilizando como objetivos continuaciones generadas por el checkpoint anterior (Collapse M1), que a su vez se entrenó con texto humano sintetizado. El objetivo es medir cómo degrada la perplexity cuando los datos de entrenamiento provienen de un estudiante previo en lugar de texto humano.

El adaptador contiene 47.185.920 parámetros LoRA distribuidos en las proyecciones q, k, v, o, gate, up y down de las 36 capas del modelo base, con rango 16 y alpha 32. Se entrenó durante 512 actualizaciones sobre 8.192 continuaciones sintéticas de 128 tokens como máximo, partiendo de un prefijo de 48 tokens, con un objetivo de entropía cruzada y tasa de aprendizaje 1×10⁻⁴. El resultado es una degradación de la perplexity de validación de 18,90 (referencia M0) a 68,36 (Collapse M2), frente a 27,48 en Collapse M1.

Este checkpoint es relevante para investigadores que estudian la degradación de modelos generativos en ciclos recursivos y para quienes evalúan técnicas de mitigación como el modelo hermano Guard M2, que aplica regularización KL hacia un profesor fijo. No es un modelo de producción: está diseñado exclusivamente para generación de texto en turco y no soporta conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal) + adaptador LoRA |
| Parametros totales | 47.185.920 parámetros LoRA sobre Bilge-9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | safetensors (PEFT, FP32; 504 tensores, 180,06 MiB) |

## Arquitectura y entrenamiento

El modelo base es Bilge-9B, un transformer causal de arquitectura Qwen3. El adaptador aplica LoRA de rango 16 y alpha 32 sobre las proyecciones de atención (q, k, v, o) y de feed-forward (gate, up, down) en las 36 capas, sin dropout. Los pesos LoRA se almacenan en FP32 mientras que el modelo base fusionado se mueve en FP16.

El entrenamiento utilizó 8.192 continuaciones sintéticas generadas por Collapse M1, con prefijos humanos de 48 tokens y objetivos de hasta 128 tokens. Cada documento aporta 175 tokens objetivo, sumando 1.048.576 tokens puntuados. El objetivo fue entropía cruzada pura (sin regularización KL, a diferencia de la rama Guard), optimizador AdamW con weight decay 0,01, gradient clipping 1,0, batch 16 y microbatch 2, semilla 2204. El muestreo sintético empleó temperatura 0,8 y top-p 0,9 sin penalización por repetición. El entrenamiento se ejecutó en dos GPUs Tesla T4 en FP16.

La corrección R1 sustituyó una ejecución anterior tras detectar un error de decodificación de texto; se reconstruyó el panel turco, se reentrenaron M0 y los seis estudiantes y se repitieron las evaluaciones. Es imprescindible usar el orden de carga correcto: primero fusionar la referencia M0 en el base FP16 y después adjuntar solo este adaptador.

## Capacidades

- Generación de texto en turco (continuación de texto, no instrucción).
- Razonamiento y generación de código: no disponible de forma verificable en esta información.
- Tool calling / function calling: no soportado; el modelo no es de chat.
- Soporte de agentes y razonamiento multi-paso: no aplicable.
- Capacidades multilingües: solo turco según la model card.
- Capacidades especiales: ninguna más allá de la continuación de texto.

## Casos de uso

- Investigación sobre model collapse: reproducción del experimento de degradación recursiva comparando la perplexity de Collapse M2 (68,36) frente a Guard M2 (27,73) y la referencia M0 (18,90) sobre el mismo panel de 1.024 documentos turcos.
- Estudio de curvas de degradación: análisis de la progresión M0 → M1 → M2 → M3 (18,90 → 27,48 → 68,36 → 206,56) para caracterizar cómo crece la pérdida con cada generación sintética.
- Validación de técnicas de mitigación: punto de comparación en la rama Collapse frente a la rama Guard, que aplica KL forward hacia el profesor fijo M0 con peso 0,25 y tasa de aprendizaje menor.
- Reproducción de experimentos: con anka-guard 0.1.1 se puede reentrenar y auditar el flujo de objetivos sintéticos, el enrutado de tokens y la función de pérdida combinada.
- Análisis de transferencia entre estudiantes: medir el efecto de sustituir los objetivos humanos por continuaciones de un estudiante previo manteniendo la misma inicialización LoRA y el mismo M0 fusionado.
- Auditoría de artefactos de investigación: verificación de hashes en export.json y trazabilidad de revisiones para validar que los pesos corresponden a la ejecución R1.

## Benchmarks y rendimiento

| Checkpoint | Mean NLL | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 2,9393 | 18,90 | Texto humano |
| Collapse M1 | 3,3133 | 27,48 | D1 compartido |
| Guard M1 | 3,1440 | 23,20 | D1 compartido |
| Collapse M2 | 4,2248 | 68,36 | D2 desde Collapse M1 |
| Guard M2 | 3,3224 | 27,73 | D2 desde Guard M1 |
| Collapse M3 | 5,3306 | 206,56 | D3 desde Collapse M2 |
| Guard M3 | 3,3645 | 28,92 | D3 desde Guard M2 |

En M3, la perplexity de Guard fue un 86,00 % menor que la de Collapse (intervalo de confianza pareado al 95 %: 85,55 % a 86,43 %). La diferencia media pareada de pérdida por documento, Guard menos Collapse, fue −1,96605 nats por token objetivo (IC 95 %: −1,99725 a −1,93422). Cada documento aporta 175 tokens objetivo. Las perplexities entre familias de modelos no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 180,06 MiB en FP32 y debe sumarse al modelo base Bilge-9B fusionado en FP16.
- GPU recomendadas: el entrenamiento se realizó en dos Tesla T4; para inferencia se requiere una GPU con memoria suficiente para el base de 9B en FP16 (no se especifica el umbral exacto).
- Caben en GPU de consumo: no disponible (depende del base de 9B, no documentado en esta ficha).
- Opciones de despliegue: PEFT con el script load_anka.py incluido; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplexity de validación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANKA-Bilge-9B-Collapse-M2 | 47,2M LoRA sobre 9B | no disponible | 68,36 (M2) | bilge-community-1.0 | Hugging Face, 0 descargas |
| ANKA-Bilge-9B-Guard-M2 | 47,2M LoRA sobre 9B | no disponible | 27,73 (M2) | bilge-community-1.0 | Hugging Face |
| ANKA-Bilge-9B-M0 | 9B referencia | no disponible | 18,90 | bilge-community-1.0 | Hugging Face |
| ANKA-Bilge-9B-Collapse-M3 | LoRA sobre 9B | no disponible | 206,56 (M3) | bilge-community-1.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de chat: solo soporta continuación de texto en turco; no debe usarse como asistente.
- Riesgo de alucinación alto por diseño: el entrenamiento con objetivos generados por un estudiante previo degrada la fidelidad del texto, como muestran las perplexities crecientes.
- Sesgos: heredados del modelo base Bilge-9B y de Turkish Wiki-40B, más los introducidos por el ciclo recursivo; no se documenta cuantificación de sesgos.
- Solo turco: no hay soporte verificado de otros idiomas.
- Restricciones de licencia: bilge-community-1.0; no se detallan condiciones para uso comercial en esta información. Además, el base oficial BILGEM-AI/Bilge-9B-base es un modelo gated que requiere aceptar términos y un token con acceso.
- Advertencia de carga: el orden es crítico; fusionar primero M0 en el base FP16 y cargar después solo este adaptador. Cargarlo sobre el base sin adaptar o apilar estudiantes previos invalida el experimento.
- Corrección R1: las revisiones anteriores describen una representación de entrada distinta; usar únicamente artefactos R1.
- El checkpoint es intermedio y solo se evaluó en el mismo panel de 1.024 documentos; los paneles de generación y preferencia únicamente cubren M0, Guard M3 y Collapse M3.

## Enlaces

- Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M2
- Modelo base: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Guard M2: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M2
- Guard M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Collapse M1: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M1
- Collapse M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3
- Guard M1: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M1
- Colección: https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Código: https://github.com/enscanipek/anka-guard
- PyPI: https://pypi.org/project/anka-guard/0.1.1/
- Espacio de investigación: https://huggingface.co/spaces/enscanipek/anka-guard
- Licencia Bilge: https://bilge.gov.tr/license
- Base oficial gated: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset Turkish Wiki-40B: https://huggingface.co/datasets/google/wiki40b
- Historial de revisiones: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M2/commits/main
- LoRA config: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M2/student/adapter_config.json
- Configuración LoRA: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M2/student/adapter_model.safetensors
- Hashes: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M2/export.json
- Script de carga: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M2/load_anka.py
