# JohnWang10086/BM-OPL-GS1-9B

## Resumen

BM-OPL-GS1-9B es un adaptador PEFT (LoRA) junto con una cabeza de predicción desarrollado por JohnWang10086 sobre el modelo base bigai/GS1-9B (8.8B parámetros). Está diseñado para puntuar diálogos de orientación psicológica y líneas de ayuda (helplines), devolviendo distribuciones de probabilidad sobre conceptos clínicos observables en lugar de generar respuestas de consejo.

El modelo implementa BM-OPL (Bregman-Martingale Ontology-Projected Learning), un método que tiene en cuenta qué etiquetas anota cada fuente de datos, aplica reglas lógicas entre conceptos relacionados y modela cómo la evidencia evoluciona a lo largo de los turnos de la conversación. Distingue explícitamente entre etiquetas no anotadas en el corpus e información insuficiente en la conversación.

Es relevante porque aborda un problema poco resuelto en NLP clínico: la calibración de probabilidades y la coherencia lógica entre etiquetas relacionadas (por ejemplo, que la probabilidad de "pregunta abierta" no supere la de "pregunta"). Se publica bajo licencia Apache 2.0 con soporte para cinco idiomas (en, zh, ko, ja, es).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer bigai/GS1-9B con adaptador LoRA (rank 16, alpha 32) y cabeza de predicción de 12 shards |
| Parametros totales | 8.8B (modelo base); adaptador y cabeza adicionales no cuantificados en la ficha |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors del adaptador y de la cabeza en BF16/FP estándar según repo) |
| Idiomas soportados | en, zh, ko, ja, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA en `lora_lm/`, cabeza en `decision_head.safetensors.index.json` con 12 shards) |

## Arquitectura y entrenamiento

El modelo parte de bigai/GS1-9B, un transformer de 8.8B parámetros, al que se añade un adaptador LoRA de rango 16 y alpha 32. Sobre la representación resultante se acopla una cabeza de predicción distribuida en 12 shards que produce tres tipos de salida: `choice3` (probabilidades de presencia, ausencia e información insuficiente), `noul` (probabilidad de una conducta observable concreta) y `score` (distribución sobre los niveles ordenados de una escala clínica).

El entrenamiento aplica Bregman-Martingale Ontology-Projected Learning, que proyecta las probabilidades crudas sobre un politopo definido por reglas ontológicas (por ejemplo, restricciones de exclusión mutua o de jerarquía entre conceptos). El repo incluye además un `calibrator.safetensors` para ajuste de calibración, aunque su presencia no garantiza que esté calibrado en nuevas poblaciones. No se han publicado detalles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Clasificación de diálogos de consejo y líneas de ayuda mediante puntuaciones de probabilidad sobre conceptos clínicos observables.
- Predicción tripartita (`choice3`): presencia, ausencia o información insuficiente para un concepto.
- Predicción binaria de conductas observables (`noul`), como si el consejero formula preguntas abiertas.
- Puntuación ordinal (`score`) sobre escalas clínicas especificadas.
- Proyección lógica de probabilidades coherente con reglas ontológicas entre conceptos (jerarquía, exclusión mutua).
- Modelado del cambio de evidencia a lo largo de los turnos de la conversación.
- Capacidad multilingüe declarada sobre en, zh, ko, ja y es (no se aportan benchmarks por idioma).
- No genera texto de consejo ni respuestas al cliente.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Supervisión de calidad de sesiones de consejo: un supervisor introduce la transcripción de una sesión y el modelo devuelve probabilidades de que el consejero haya realizado preguntas abiertas, validado emociones u otras conductas observables. Es adecuado porque produce probabilidades calibradas y no requiere que el supervisor lea la sesión completa.
- Investigación clínica con códigos SWDO: el modelo puede asignar distribuciones de probabilidad sobre conceptos SWDO (`core_48` y `extended_102`) a diálogos anotados parcialmente, reduciendo el coste de etiquetado manual y manteniendo coherencia lógica entre conceptos relacionados.
- Auditoría de protocolos en líneas de ayuda: el modelo permite detectar sesiones donde faltan conductas esperadas (por ejemplo, no se realizó pregunta abierta en ningún turno) mediante la salida `noul`, lo que facilita revisión dirigida.
- Estudio de evolución de la evidencia a lo largo del turno: al modelar evidencia por turno, permite analizar en qué momento de la conversación se obtiene información suficiente para cada concepto, útil para evaluar guiones de consejo.
- Evaluación de escalas clínicas ordinales: las salidas `score` permiten estimar distribuciones sobre escalas ordinales definidas, útiles para estudios de concordancia entre evaluadores y modelos.
- Investigación multilingüe en salud mental: el soporte declarado para cinco idiomas permite aplicar el mismo esquema de puntuación a corpus en distintas lenguas, aunque no se aportan métricas por idioma.
- Formación de consejeros supervisados: como herramienta de revisión con probabilidades y niveles de incertidumbre explícitos, el modelo puede ayudar a identificar sesiones donde la evidencia es insuficiente para una clasificación fiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Modelo base de 8.8B parámetros: en BF16 aproxima 17-18 GB de VRAM, más el adaptador LoRA y la cabeza de predicción (esta última en 12 shards).
- En cuantización 8-bit serían necesarios aproximadamente 9-10 GB y en 4-bit aproximadamente 5-6 GB, aunque la ficha no publica cuantizaciones oficiales del adaptador ni del modelo base.
- GPU recomendadas para inferencia en BF16: A100 (40/80 GB), H100 u otras con al menos 24 GB. En GPU de consumo, RTX 4090 (24 GB) puede alojar el modelo en BF16, y tarjetas con 8-12 GB podrían servir con cuantización INT4/INT8 si se generasen pesos.
- Opciones de despliegue: al ser PEFT sobre bigai/GS1-9B, el flujo natural es `transformers` + `peft` para cargar el adaptador, más el repositorio BM-OPL para la proyección y la cabeza de predicción. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Para referencia, un transformer de 8.8B en A100 (80 GB) suele operar en el orden de decenas de tokens/s por stream en BF16, pero no se aportan medidas oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BM-OPL-GS1-9B | 8.8B base + LoRA | no disponible | Clasificación clínica calibrada | Apache 2.0 | Hugging Face (PEFT) |
| bigai/GS1-9B | 8.8B | no disponible | Modelo general de base | No disponible en la informacion | Hugging Face |
| Otros clasificadores clínicos | no disponible | no disponible | Clasificación clínica | no disponible | no disponible |

No se han identificado en la información proporcionada alternativas directamente comparables en tarea (clasificación clínica calibrada con proyección ontológica). La referencia base obligada es bigai/GS1-9B, del que este modelo es un adaptador.

## Limitaciones y advertencias

- No está permitido usar los scores para diagnóstico autónomo ni para decisiones de crisis. El uso está restringido a investigación y revisión por supervisores formados.
- El repositorio excluye transcripciones restringidas de consejo, lo que limita la representatividad de los datos de entrenamiento publicados.
- La calibración de probabilidades debe verificarse en cada población u organización antes de usar el modelo; la presencia de `calibrator.safetensors` no garantiza calibración en datos nuevos.
- El código público de referencia no incluye definiciones necesarias para inferencia end-to-end, como `ORDINAL_SCORE_SPECS`.
- El campo `head_file` en `bmopl_config.json` apunta a `decision_head.pt`, que no está en el repositorio; la lectura debe hacerse mediante el `weight_map` de los 12 shards.
- Riesgo de sesgo en los datos de entrenamiento y en las etiquetas clínicas; no se documentan análisis de sesgo por idioma, género o cultura.
- El soporte multilingüe se declara pero no se acompaña de métricas por idioma, por lo que su rendimiento en es, ko, ja y zh no es verificable a partir de la ficha.
- No se publican benchmarks que permitan comparar su rendimiento con alternativas.
- Riesgo de alucinación: aunque el modelo no genera texto, sus probabilidades pueden ser erróneas en conceptos con poca evidencia en la conversación; por eso el canal `choice3` incluye la categoría de información insuficiente.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-GS1-9B
- Modelo base: https://huggingface.co/bigai/GS1-9B
- Repositorio BM-OPL (código y ejemplos): https://github.com/ZeqiangWangAI/BM-OPL
- Checkpoints: https://github.com/ZeqiangWangAI/BM-OPL#checkpoints
- Archivos del repositorio: https://huggingface.co/JohnWang10086/BM-OPL-GS1-9B/tree/main
- Catálogo de etiquetas bilingüe: https://huggingface.co/JohnWang10086/BM-OPL-GS1-9B/blob/main/label_catalog.json
- Configuración: https://huggingface.co/JohnWang10086/BM-OPL-GS1-9B/blob/main/bmopl_config.json
- Cabeza de predicción: https://huggingface.co/JohnWang10086/BM-OPL-GS1-9B/blob/main/decision_head.safetensors.index.json
- Calibrador: https://huggingface.co/JohnWang10086/BM-OPL-GS1-9B/blob/main/calibrator.safetensors
