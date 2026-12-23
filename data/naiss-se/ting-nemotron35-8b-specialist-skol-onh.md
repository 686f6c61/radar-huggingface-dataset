# naiss-se/ting-nemotron35-8b-specialist-skol-onh

## Resumen

`naiss-se/ting-nemotron35-8b-specialist-skol-onh` es un adaptador LoRA en BF16 publicado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. Está especializado en dos tareas concretas de la administración pública sueca: las inspecciones de Skolinspektionen (autoridad escolar) y los recursos ante ÖNH (Överklagandenämnden för högskolan, el organismo de apelación de educación superior). El adaptador se entrenó con una pérdida conjunta de entropía cruzada más calibración Brier, con temperatura de desarrollo congelada en T = 2,60.

El modelo resuelve un problema de clasificación y decisión administrativa en sueco: predecir el resultado de expedientes y recursos con probabilidades calibradas. Según la model card, alcanza un 78,43 % en ÖNH Överklagande (una mejora de 8,8 puntos porcentuales sobre `ting-nemotron35-8b-v1` y de 10,7 puntos sobre el modelo base `v2`) y un 90,72 % en Skolinspektionen Tillsyn. Combinado con `naiss-se/ting-nemotron35-8b-v2` en un sistema enrutado, reporta 96,73 puntos SDB y un 97,56 % de precisión en el conjunto de validación retenido.

Es relevante porque demuestra que adaptadores LoRA pequeños (el repositorio ocupa 0,7 GB) sobre un modelo de decisión de 8 000 millones de parámetros pueden superar a modelos frontera propietarios en dominios administrativos regulados, con pesos completamente abiertos y entrenamiento realizado en el clúster Berzelius de NAISS con GPU NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 8 000 millones (8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en BF16; el modelo base es BF16) |
| Idiomas soportados | Sueco (sv) |
| Licencia | OpenMDW-1.1 (`open-model-data-workflow-1.1`) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, un modelo de decisión de 8 000 millones de parámetros. El adaptador en sí es un LoRA en BF16, lo que implica que los pesos base permanecen congelados y solo se entrenan las matrices de baja dimensión. El repositorio ocupa 0,7 GB, coherente con un adaptador de este tipo y no con un modelo completo.

El entrenamiento emplea una función de pérdida conjunta de entropía cruzada (Cross-Entropy) y calibración Brier, con una temperatura de desarrollo congelada en T = 2,60. La calibración Brier es la innovación técnica destacable: no solo optimiza la precisión de la clasificación, sino que produce probabilidades bien calibradas, algo crítico en decisiones administrativas donde la confianza del modelo debe ser interpretable. El entrenamiento se realizó en el clúster Berzelius de NAISS con GPU NVIDIA H200 (arquitectura Hopper). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Clasificación y decisión administrativa en sueco para expedientes de Skolinspektionen (inspección escolar) y recursos ante ÖNH (apelación de educación superior).
- Producción de probabilidades calibradas gracias a la pérdida Brier, adecuadas para umbrales de confianza y revisión humana.
- Especialización de dominio: el adaptador está entrenado específicamente para estas dos tareas, no como modelo de propósito general.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo sueco (sv) según las etiquetas del modelo.
- Modo de pensamiento (thinking mode), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Triaje de recursos ante ÖNH: el adaptador puede clasificar recursos de apelación de educación superior con probabilidades calibradas (78,43 % de precisión reportada), permitiendo priorizar expedientes y derivar los casos de baja confianza a revisión humana.
- Predicción de resultados de inspecciones de Skolinspektionen: con un 90,72 % de precisión reportada, sirve para estimar el desenlace de expedientes de inspección escolar y apoyar la planificación de recursos de la autoridad.
- Sistema enrutado de decisiones administrativas: combinado con `naiss-se/ting-nemotron35-8b-v2` en un sistema que enruta Skol/ÖNH al adaptador especialista, alcanza 96,73 puntos SDB y 97,56 % de precisión en validación retenida, lo que lo hace apto como componente de una arquitectura de decisión de mayor alcance.
- Investigación académica en modelos de decisión calibrados: el adaptador es un caso reproducible de cómo una pérdida Brier mejora la calibración en dominios regulados, útil para estudiar incertidumbre y confianza en modelos de decisión.
- Auditoría y transparencia administrativa: al ser pesos abiertos y un adaptador pequeño, permite a organismos públicos inspeccionar, reproducir y auditar el comportamiento del modelo en decisiones sensibles.
- Prototipado de asistentes para funcionarios: integrado en herramientas internas de redacción de informes o preevaluación de expedientes, con la ventaja de que las probabilidades calibradas permiten mostrar al funcionario un nivel de confianza explícito.
- Evaluación comparativa de modelos de decisión: sirve como referencia abierta para comparar con modelos frontera propietarios en tareas administrativas suecas, tal como reporta la model card con la figura de frontera abierto frente a ciego.

## Benchmarks y rendimiento

Los únicos resultados disponibles provienen de la model card y corresponden a `SwedishDecisionBench v1`:

| Tarea / metrica | Resultado | Comparacion |
|---|---|---|
| ÖNH Överklagande | 78,43 % | +8,8 pp sobre `ting-nemotron35-8b-v1`; +10,7 pp sobre `v2` en crudo |
| Skolinspektionen Tillsyn | 90,72 % | No disponible comparacion directa |
| Sistema enrutado combinado (`v2` + adaptador en Skol/ÖNH) | 96,73 SDB / 97,56 % precision retenida | #1 en `SwedishDecisionBench v1` abierto, 100 % pesos abiertos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador ocupa 0,7 GB, pero la inferencia requiere cargar el modelo base de 8 000 millones de parámetros en BF16 (aproximadamente 16 GB de pesos, más overhead de contexto y activaciones).
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H200 (Hopper) del clúster Berzelius de NAISS. Para inferencia, el modelo base de 8B en BF16 cabe en GPU de 24 GB o superiores (A100, H100, H200, RTX 4090 con cuantización).
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) con el modelo base en BF16 o cuantizado; no se confirma en la información disponible.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/ting-nemotron35-8b-specialist-skol-onh` | Adaptador LoRA sobre base 8B | No disponible | 78,43 % ÖNH; 90,72 % Skol | OpenMDW-1.1 | Pesos abiertos en HF |
| `naiss-se/ting-nemotron35-8b-v1` | Base 8B (variante previa) | No disponible | 8,8 pp por debajo en ÖNH | No disponible | Pesos abiertos en HF |
| `naiss-se/ting-nemotron35-8b-v2` | Base 8B (variante v2) | No disponible | 10,7 pp por debajo en ÖNH en crudo; 96,73 SDB enrutado | No disponible | Pesos abiertos en HF |
| `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` | 8B | No disponible | No disponible | No disponible | Pesos abiertos en HF |

La comparativa se limita a las variantes de la misma familia `ting-nemotron35-8b`, ya que no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en dos tareas administrativas suecas (Skolinspektionen y ÖNH); no es un modelo de propósito general y su uso fuera de ese dominio no está respaldado por datos.
- Solo soporta sueco; no hay evidencia de capacidades en otros idiomas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; al ser un modelo de decisión/clasificación, el riesgo principal es de calibración y no de generación libre, pero no se documenta.
- Restricciones de licencia: OpenMDW-1.1 (`open-model-data-workflow-1.1`), una licencia de tipo "other"; deben revisarse los términos exactos antes de uso comercial o de redistribución.
- El adaptador requiere el modelo base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` para funcionar; no es un modelo autónomo.
- Los resultados reportados (78,43 % y 90,72 %) provienen de la model card del autor y no han sido verificados de forma independiente en la información disponible.
- No se documentan la longitud de contexto, los requisitos de hardware de inferencia ni las opciones de despliegue, lo que dificulta la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/ting-nemotron35-8b-specialist-skol-onh
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Variante previa: https://huggingface.co/naiss-se/ting-nemotron35-8b-v1
- Variante v2: https://huggingface.co/naiss-se/ting-nemotron35-8b-v2
- Figura de frontera abierto frente a ciego: `assets/fig_open_vs_blind_frontier.png` (referenciada en la model card)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
