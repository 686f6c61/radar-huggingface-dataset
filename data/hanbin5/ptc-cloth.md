# hanbin5/ptc-cloth

## Resumen

`hanbin5/ptc-cloth` es un repositorio de artefactos de investigación asociado al informe *PhD-WM: Patch-level phase-space Dynamics World Model*, no un modelo de lenguaje convencional. Contiene los checkpoints, decodificadores, estadísticas y salidas de evaluación que respaldan la Sección 4 (Experimentos) y los apéndices A–C del informe, centrados en la predicción de dinámica de telas (cloth) en entornos simulados.

El modelo subyacente, denominado PT-C, es un world model que opera sobre los tokens de parche congelados de un DINOv2 ViT-S/14 (196 tokens de 384 dimensiones por fotograma), producidos por el encoder de DINO-WM, que no se almacena en este repositorio. PT-C se entrena con distintas formulaciones (formas hamiltonianas A y B, y una forma libre C) y se compara frente a DINO-WM en modo autorregresivo y teacher-forced.

El repositorio es relevante para investigadores en world models y planificación basada en modelos, ya que publica los pesos y las evaluaciones que permiten reproducir las tablas y figuras del informe, incluyendo rollouts de 50 pasos y experimentos de planificación en PushT. El tamaño total del repositorio es de 41,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model sobre tokens de parche de DINOv2 ViT-S/14 (196 tokens de 384 dimensiones por fotograma); variantes con formas hamiltonianas (PT-A, PT-B) y forma libre (PT-C) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts evaluados de hasta 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.pth` (PyTorch); decodificadores y salidas `.npz` |

## Arquitectura y entrenamiento

PT-C es un predictor de dinámica a nivel de parche que trabaja sobre los 196 tokens de 384 números por fotograma extraídos por el encoder congelado de DINO-WM (DINOv2 ViT-S/14). El repositorio incluye varias formulaciones: PT-A y PT-B (formas hamiltonianas A y B sobre los 196 tokens), PT-C (forma libre C sobre los 196 tokens) y PV-A, PV-B, PV-C (sobre el token medio). También se incluyen filas de ablación y mecanismo: R1 (teacher-forced), R1b (solo q, teacher-forced), E3 (solo q, autorregresivo), E6 (salida residual), F2a, F2b, F2c y LG.

Los datos de entrenamiento proceden del conjunto `hanbin5/cloth-sim`, con evaluaciones en `hanbin5/cloth-sim-eval` (incluyendo `long50/` para evaluación de 50 pasos). Los experimentos cubren telas en cuatro tamaños (0,60, 0,80, 1,25 y 1,60x) y dos tamaños (0,80 y 1,25x), con semillas 0 a 2. Se comparan frente a DINO-WM en modo teacher-forced (checkpoints en `hanbin5/dino-wm-cloth-size`) y autorregresivo (fila M). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Predicción de dinámica de telas en entornos simulados a nivel de parche (196 tokens por fotograma).
- Rollouts autorregresivos de hasta 50 pasos (evaluados en `long_rollout/runs/`).
- Modo teacher-forced y autorregresivo.
- Planificación basada en modelo en el entorno PushT (`pusht_planning/`).
- Evaluación multi-entorno: telas (cloth), Pour Water y Push Sand (uno y tres montos, dos semillas).
- Decodificación de tokens predichos a píxeles de tela mediante decodificadores compartidos D0 y D1.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües ni visión/audio en el sentido de un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos del informe PhD-WM: los checkpoints y salidas permiten regenerar las tablas 1–4 y las figuras 3 y 4 del informe, así como las tablas W1–W3 de rollouts largos.
- Investigación en world models de dinámica de telas: comparar PT-C frente a DINO-WM (teacher-forced y autorregresivo) en predicción de estados futuros de tela a partir de tokens de parche.
- Planificación basada en modelo: usar los checkpoints de `pusht_planning/` para evaluar planes en PushT con error en lazo abierto y objetivos inicio–meta.
- Evaluación de consistencia física: emplear las salidas de evaluación de las tablas 1 y 2 para medir propiedades físicas de los rollouts predichos.
- Estudio de formulaciones hamiltonianas: comparar PT-A, PT-B y PT-C (formas A, B y C) y PV-A, PV-B, PV-C (token medio) para analizar el efecto de la estructura dinámica en la predicción.
- Análisis de ablaciones: usar las filas E3, E6, R1b, F2a–F2c y LG para estudiar el impacto de proyecciones por parche, salidas residuales y condicionamiento en q.
- Decodificación visual de predicciones: aplicar los decodificadores D0 y D1 para convertir fotogramas de tokens predichos en píxeles de tela y contar píxeles de tela por episodio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye salidas de evaluación (por ejemplo, `eval/cloth_mid4/eval`, `mech/runs/eval`, `long_rollout/runs/report_v2`, `pusht_planning/runs/`), pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; se menciona un directorio `ptc_split/seed0_colab_a100/`, lo que sugiere ejecución en A100 en Colab para al menos una semilla.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible (los artefactos son checkpoints `.pth` de PyTorch y salidas `.npz`; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PT-C (este repo) | World model sobre tokens DINOv2 ViT-S/14 | no disponible | no disponible (rollouts de 50 pasos) | no disponible | Checkpoints `.pth` en `hanbin5/ptc-cloth` |
| DINO-WM (teacher-forced) | World model baseline | no disponible | no disponible | no disponible | `hanbin5/dino-wm-cloth-size` |
| DINO-WM (autorregresivo) | World model baseline | no disponible | no disponible | no disponible | Fila M en `cloth_mid4/M_s*` |
| R-TF / R1 (Ours, teacher-forced) | Variante de PT-C | no disponible | no disponible | no disponible | `mech/checkpoints/R1_s*` |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni código; opera sobre tokens de parche de DINOv2 para predicción de dinámica visual.
- El encoder DINOv2 ViT-S/14 no se almacena en el repositorio; es necesario obtenerlo por separado para usar los checkpoints.
- La licencia no está especificada, por lo que el uso comercial no está autorizado de forma explícita.
- Los checkpoints están orientados a investigación y reproducción de un informe; no se documenta robustez en producción ni generalización fuera de los entornos simulados evaluados (cloth, Pour Water, Push Sand, PushT).
- No se dispone de información sobre sesgos, tasas de alucinación ni limitaciones de idioma.
- El repositorio tiene 41,2 GB, lo que implica requisitos de almacenamiento considerables.
- Las evaluaciones dependen de conjuntos de datos externos (`hanbin5/cloth-sim`, `hanbin5/cloth-sim-eval`) y de código en un commit concreto (`dd5320f88a86a17976658cf03c98b0e108e75f58`).

## Enlaces

- Hugging Face: https://huggingface.co/hanbin5/ptc-cloth
- Informe (PDF): https://github.com/jongmin-s-multicore/paper/blob/main/main.pdf
- Página del proyecto: https://jongmin-s-multicore.github.io/PhD-WM/
- Código: https://github.com/jongmin-s-multicore/PhD-WM
- Rama de desarrollo: https://github.com/jongmin-s-multicore/thread0/tree/hanbin5/ptc-cloth
- Dataset de entrenamiento: https://huggingface.co/datasets/hanbin5/cloth-sim
- Dataset de evaluación: https://huggingface.co/datasets/hanbin5/cloth-sim-eval
- Checkpoints DINO-WM (teacher-forced): https://huggingface.co/hanbin5/dino-wm-cloth-size
