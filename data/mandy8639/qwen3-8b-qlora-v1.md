# Mandy8639/qwen3-8b-qlora-v1

## Resumen

qwen3-8b-qlora-v1 es un adaptador QLoRA publicado por el usuario Mandy8639 sobre el modelo base Qwen/Qwen3-8B (revisión b968826d9c46dd6066d109eabc6255188de91218, licencia Apache 2.0). No se trata de un modelo completo, sino de un conjunto de pesos LoRA (84 MB, r=16, alpha=32, dropout 0.05) que se aplica sobre el modelo base cargado en 4 bits NF4. El objetivo declarado del ajuste es enseñar al modelo a responder con citas exactas, a abstenerse cuando no dispone de información y a rechazar peticiones no autorizadas dentro de un corpus sintético con control de permisos.

El adaptador se entrenó en la "Phase 2" del proyecto del autor sobre un conjunto SFT de 1.593 ejemplos y se seleccionó mediante el split de desarrollo (dev loss 1,57e-05; métricas de comportamiento de 1,000 en precisión de acción, exact match y coincidencia de citas, n=149), nunca sobre el conjunto de evaluación congelado. La model card reporta mejoras medibles en el contrato de 240 preguntas: corrección de 0,598 a 0,712, soporte de fuente de 0,617 a 0,742 y corrección en conflictos obsoletos de 0,250 a 0,875, junto con regresiones explícitas en corrección multi-documento (0,771 a 0,729) y en soporte de fuente (0,865 a 0,854).

Es relevante para quienes trabajan en sistemas RAG con requisitos de atribución y control de acceso, porque aborda de forma explícita la abstención y la fuga de permisos (que baja de 0 a 0, es decir, se elimina). No obstante, el adaptador no enseña comportamiento de tool calling: la precisión de veredictos de llamadas a herramientas se mantiene en 0,000 porque el dataset SFT no contiene ejemplos de ese tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer Qwen3-8B; r=16, alpha=32, dropout 0.05, todos los módulos lineales |
| Parametros totales | no disponible (adaptador de 84 MB; el modelo base Qwen3-8B tiene 8.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | base cargado en 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors, 84 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0.05 aplicado a todos los módulos lineales del transformer Qwen3-8B. Durante el entrenamiento, el modelo base se cargó cuantizado en 4 bits NF4, técnica propia de QLoRA que reduce el consumo de memoria del base y permite ajustar el adaptador con recursos más modestos. El resultado es un fichero de 84 MB que se combina con el base en tiempo de inferencia.

El conjunto de entrenamiento es la "Phase 0 SFT dataset" del propio autor: 1.593 ejemplos de respuesta fundamentada con formato de cita exacto, abstención y rechazo condicionado por permisos sobre un corpus sintético con control de acceso. No se usaron datasets de terceros ni salidas de modelos frontera, según la model card. La selección del checkpoint se hizo sobre el split de desarrollo (dev loss 1,57e-05; n=149) y no sobre el conjunto de evaluación congelado. No se documentan fases de RLHF ni DPO, ni innovaciones de decodificación (decodificación especulativa, atención lineal u otras).

## Capacidades

- Generación de texto y respuesta fundamentada con formato de cita exacto sobre el corpus sintético de entrenamiento.
- Abstención: el modelo aprende a no responder cuando la información disponible no permite sostener una respuesta (F1 de abstención de 0,686 a 0,735).
- Rechazo condicionado por permisos: elimina las fugas de permisos en el contrato de evaluación (de 0 a 0).
- Resolución de conflictos de información obsoleta: mejora de 0,250 a 0,875 en corrección sobre conflictos obsoletos.
- Razonamiento multi-documento: capacidad presente pero con regresión tras el ajuste (0,771 a 0,729 en corrección).
- Tool calling / function calling: no enseñado ni soportado de forma fiable; la precisión de veredictos se mantiene en 0,000.
- Capacidades multilingües: no documentadas en la información disponible.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Sistemas RAG con atribución obligatoria: el adaptador fuerza un formato de cita exacto y eleva el soporte de fuente de 0,617 a 0,742, lo que permite auditar cada afirmación contra el documento recuperado.
- Asistentes con control de acceso: el rechazo condicionado por permisos y la eliminación de fugas (de 0 a 0) lo hacen adecuado para entornos donde distintos usuarios no deben ver contenido de otros niveles.
- Atención al cliente con base de conocimiento cambiante: la mejora en conflictos obsoletos (0,250 a 0,875) permite manejar políticas que han sido actualizadas sin que el modelo cite versiones antiguas.
- Cumplimiento normativo y revisión documental: la abstención calibrada (F1 de 0,735) reduce respuestas inventadas en consultas fuera del alcance del corpus.
- Búsqueda interna con respuestas trazables: la coincidencia de citas permite enlazar cada respuesta a su fuente dentro de un portal corporativo.
- Evaluación de pipelines de recuperación: al medir corrección y soporte de fuente por separado, sirve como componente de referencia para comparar estrategias de chunking y reranking.
- Filtrado de consultas no autorizadas: el comportamiento de rechazo puede integrarse como capa previa a un generador principal en flujos con datos sensibles.

## Benchmarks y rendimiento

Resultados del contrato congelado de 240 preguntas (scorer heredado sin modificar), comparando base frente a ajustado:

| Metrica | Base | Ajustado |
|---|---|---|
| Correccion | 0.598 | 0.712 |
| Soporte de fuente | 0.617 | 0.742 |
| Correccion en conflictos obsoletos | 0.250 | 0.875 |
| F1 de abstencion | 0.686 | 0.735 |
| Fugas de permisos | 0 | 0 |
| Correccion multi-documento | 0.771 | 0.729 |
| Soporte de fuente multi-documento | 0.865 | 0.854 |
| Precision de veredictos de tool calling | 0.000 | 0.000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre Qwen3-8B, el consumo vendrá determinado por la cuantización del base (4-bit NF4 durante el entrenamiento, otras opciones no documentadas).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende de la cuantización del base y de la longitud de contexto utilizada.
- Opciones de despliegue: no se documentan en la model card (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.
- Carga del adaptador: el fichero se obtiene como asset de release de GitHub (no como blob del repo) mediante `python3 train/fetch_adapter.py`, que lo descarga en `train/adapters/qwen3-8b-qlora-v1/` y ensambla el directorio completo con los ficheros de configuración y tokenizer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-qlora-v1 | Adaptador LoRA sobre 8B | no disponible | Scorecard propio: correccion 0.712, soporte 0.742 | Apache 2.0 | Hugging Face y release de GitHub |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Correccion 0.598, soporte 0.617 en el mismo contrato | Apache 2.0 | Hugging Face |
| Otros adaptadores QLoRA sobre Qwen3-8B | 8B + LoRA | no disponible | no disponible | variable | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores de atribución y abstención) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Regresión en razonamiento multi-documento: la corrección baja de 0,771 a 0,729 y el soporte de fuente de 0,865 a 0,854; no debe asumirse una mejora universal.
- Tool calling no soportado: el dataset SFT no contiene ejemplos de llamadas a herramientas, por lo que el modelo sigue absteniéndose en esa clase y no se reclama ningún comportamiento al respecto.
- Corpus de entrenamiento sintético y pequeño (1.593 ejemplos): la generalización a dominios reales no está validada.
- Riesgo de alucinación: aunque la abstención mejora, el adaptador no elimina el riesgo; el soporte de fuente se sitúa en 0,742, lo que implica que una parte de las respuestas no queda respaldada por el documento citado.
- Idiomas soportados no documentados: no hay garantía de comportamiento fuera del idioma de entrenamiento.
- Selección sobre el split de desarrollo con métricas de 1,000: posible sobreajuste al formato del corpus sintético; las métricas del split de desarrollo no deben interpretarse como rendimiento en producción.
- Licencia Apache 2.0 heredada del base, lo que permite uso comercial, pero el autor no ofrece garantías sobre el adaptador ni sobre los datos sintéticos.
- Distribución atípica: los pesos no están como blob del repositorio sino como asset de release de GitHub; conviene verificar el sha256 `1ef0ba8f540da83381e348fd758f60f22b1e5203f2c12ab357a9830d890ee600` antes de usarlos.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Mandy8639/qwen3-8b-qlora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B (revisión b968826d9c46dd6066d109eabc6255188de91218)
- Release del adaptador: `phase2-adapter-v1` en la sección Releases del repositorio del autor
- Script de descarga y verificación: `train/fetch_adapter.py`
- Informe de fase: `PHASE2_REPORT.md`
- Scorecard base frente a ajustado: `results/base_vs_tuned_scorecard.json`
- Atribución de datos: `data/ATTRIBUTION.md`
