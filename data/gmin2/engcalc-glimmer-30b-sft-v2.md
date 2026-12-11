# Gmin2/engcalc-glimmer-30b-sft-v2

## Resumen

engcalc-glimmer-30b-sft-v2 es un ajuste fino por LoRA SFT del modelo multimodal Muse-Glimmer-30B (29.776.626.688 parámetros), desarrollado por el usuario Gmin2 para la competición White Circle Halo (pista ft-meta). El modelo está especializado en la verificación de cálculos de diseño de edificios —cargas, elementos estructurales, alimentadores eléctricos, drenaje pluvial y bombas— contrastándolos contra una base de diseño (normas, tablas y cláusulas) que se proporciona en el propio prompt. El objetivo declarado es maximizar la precisión con esfuerzo de razonamiento bajo.

La relevancia práctica del modelo reside en su enfoque de entrenamiento: en lugar de generar datos sintéticos de forma indiscriminada, emplea generadores con semilla que producen problemas de ingeniería con respuesta exacta y un verificador que valida cada entregable con tolerancia del 1%. Solo se conservan las respuestas que superan el verificador, lo que reduce el ruido en el conjunto de entrenamiento. El resultado es un adaptador que mejora la precisión del modelo base en modo de bajo esfuerzo computacional, acercándose al rendimiento del modelo base en modo de alto esfuerzo pero con una fracción de los tokens generados.

El modelo conserva la arquitectura y capacidades multimodales del base (pipeline image-text-to-text), se distribuye bajo licencia Apache 2.0 con pesos fusionados en bf16 y el adaptador LoRA por separado, y está pensado para desplegarse con vLLM usando una plantilla de chat específica de razonamiento con niveles de esfuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Muse-Glimmer-30B; adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 33792` y el entrenamiento usó max_length 17408 |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 fusionado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionado en la raíz; adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B, un transformer multimodal de aproximadamente 29,8 mil millones de parámetros con capacidad de entrada de imagen y texto. Sobre él se aplica un ajuste fino supervisado (SFT) mediante LoRA con rango 64, alpha 128, aplicado a las proyecciones de atención y MLP. Los pesos resultantes se fusionan en bf16 y se publican en la raíz del repositorio, mientras que el adaptador original se conserva en `adapter/` junto con su configuración de entrenamiento en `adapter/train-config.yaml`.

El entrenamiento se apoya en un pipeline de datos generados con semilla: ocho tareas de fórmula única, cuatro paquetes de edificación (alimentador, drenaje pluvial, viga de forjado, bomba) y siete paquetes estructurales (viento, sísmico ELF, acumulación de nieve, diafragma de madera, viga de hormigón armado, zapata aislada, columna de acero), con dificultad de fácil a experto. Cada entregable se verifica con tolerancia del 1% y solo se conservan las respuestas que pasan todas las comprobaciones. En los paquetes difíciles y expertos se muestreó además una respuesta de alto esfuerzo por ítem, conservándola solo si era correcta y no superaba los 12.000 tokens, de modo que el modo de bajo esfuerzo aprendiera el razonamiento cuidadoso en lugar de atajos. El conjunto final contiene 7.713 filas de ingeniería etiquetadas como bajo esfuerzo, más 600 filas de oasst2 y 200 de gsm8k para preservar conversación general y matemáticas. El entrenamiento se ejecutó en una RTX PRO 6000 de 96 GB, con 237 pasos de 32 filas, learning rate 1e-4 con decaimiento coseno, max_length 17408, durante 5,6 horas.

## Capacidades

- Verificación de cálculos de ingeniería de edificación contra una base de diseño proporcionada en el prompt: cargas, elementos estructurales, alimentadores eléctricos, drenaje pluvial y bombas.
- Razonamiento estructurado con niveles de esfuerzo configurables (plantilla de razonamiento con `reasoning_effort`), incluyendo modo de bajo esfuerzo optimizado.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text del modelo base).
- Generación de texto conversacional multi-turno, conservada mediante el conjunto oasst2.
- Razonamiento matemático (GSM8K) y conocimiento general (MMLU-Pro) preservados parcialmente tras el ajuste.
- Seguimiento de instrucciones (IFEval), con mejora observada tras el SFT.
- Soporte de tool calling / function calling: no evaluado (BFCL no ejecutado); no disponible.
- Capacidades de agente multi-paso: no documentadas específicamente; no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Verificación de memorias de cálculo estructural: el modelo recibe la base de diseño (cláusulas normativas, tablas de cargas) y los cálculos propuestos, y comprueba cada entregable con tolerancia del 1%, adecuado por su entrenamiento específico en paquetes de viento, sismo, nieve, vigas y zapatas.
- Revisión de dimensionado de vigas de forjado y columnas de acero: con los datos de carga y la norma aplicable en el prompt, el modelo reproduce el cálculo y señala discrepancias, aprovechando su precisión del 0,86 en columna de acero en dificultad alta y experta.
- Comprobación de drenaje pluvial y bombas en proyectos de instalaciones: el modelo contrasta caudales y dimensionado contra la base indicada, uno de los paquetes de edificación con los que fue entrenado.
- Auditoría de alimentadores eléctricos: verificación de cálculos de feeders contra tablas y cláusulas incluidas en el prompt, con salida en modo de bajo esfuerzo para reducir coste por consulta.
- Asistente de revisión en pipelines de ingeniería: integrado vía vLLM con la plantilla de razonamiento, puede procesar lotes de comprobaciones a bajo esfuerzo (unas 2.200 tokens de salida de media en el conjunto completo) para triaje previo a revisión humana.
- Preservación de conversación general y matemáticas: gracias a las filas de oasst2 y gsm8k, puede usarse como asistente conversacional técnico con capacidad aritmética (0,968 en GSM8K), aunque con ligeras pérdidas frente al base.
- Evaluación comparativa de alternativas de diseño: al recibir varias propuestas y la base de diseño, el modelo puede verificar cada una y facilitar la comparación, si bien la decisión final requiere juicio de ingeniero colegiado.

## Benchmarks y rendimiento

Resultados de la model card. Eval v2, 1000 ítems, precisión de todas las partes, media ± desviación típica sobre semillas 0-2, y tokens de salida medios:

| Slice | n | base low | sft-v2 low | base high |
|---|---|---|---|---|
| all | 1000 | 0,945 ± 0,005 (1707 tok) | 0,954 ± 0,009 (2211 tok) | 0,988 (8131 tok) |
| hard+expert | 400 | 0,901 (2396 tok) | 0,922 ± 0,024 (3580 tok) | 0,980 (11195 tok) |
| expert | 100 | 0,820 (3155 tok) | 0,887 (6097 tok) | 0,953 (14675 tok) |
| building hard+expert | 200 | 0,867 ± 0,015 (2799 tok) | 0,907 ± 0,037 (5164 tok) | 0,970 (12684 tok) |

Conjunto estructural, 700 ítems, semilla 0:

| Slice | n | base low | sft-v2 low | base high |
|---|---|---|---|---|
| all | 700 | 0,839 (2344 tok) | 0,869 (3236 tok) | 0,940 (8425 tok) |
| hard+expert | 350 | 0,734 | 0,789 | 0,923 (12681 tok) |
| expert | 175 | 0,680 | 0,789 | 0,909 |

Hard+expert por paquete (base low / sft-v2 low / base high): diafragma 0,86 / 0,98 / 0,96; columna de acero 0,64 / 0,86 / 0,94; viento 0,42 / 0,60 / 0,70; viga de hormigón armado 0,68 / 0,70 / 0,88; nieve 0,76 / 0,74 / 0,98; sísmico 0,96 / 0,90 / 1,00; zapata 0,82 / 0,74 / 1,00.

Habilidades generales, bajo esfuerzo, semilla 0 (base / sft-v2): GSM8K (primeros 250) 0,984 / 0,968; MMLU-Pro (300, estratificado) 0,810 / 0,793; IFEval (primeros 200, estricto a nivel de prompt) 0,860 / 0,920. El error estándar es de aproximadamente 1,1 puntos en GSM8K y 2,3 en MMLU-Pro a esos tamaños. BFCL no se ejecutó.

Todas las ejecuciones con temperatura 0,6, top-p 0,95, máximo 32768 tokens, vLLM 0.32.0 y la plantilla de razonamiento de Glimmer.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos fusionados en bf16 ocupan aproximadamente 60 GB (el repositorio completo son 60,3 GB), por lo que se requiere al menos esa cantidad más margen para caché KV y contexto. Con cuantización de 8 bits o 4 bits podría reducirse, pero no se documentan cuantizaciones oficiales.
- GPU recomendadas: una RTX PRO 6000 de 96 GB fue suficiente para el entrenamiento LoRA; para inferencia en bf16 encajan A100 80 GB, H100 80 GB y RTX PRO 6000 96 GB.
- Cabe en GPU de consumo: no en bf16 (60 GB de pesos). No se dispone de versiones GGUF ni cuantizadas que permitan ejecución en GPU de 24 GB o menos; no disponible.
- Opciones de despliegue: vLLM (versión usada en las evaluaciones, 0.32.0) con `--max-model-len 33792`, plantilla de chat `jinja-templates/muse-glimmer/muse-glimmer-reasoning-effort.jinja` y `--reasoning-parser muse_glimmer`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles. Como referencia de coste, la salida media en modo de bajo esfuerzo es de unas 2.200 tokens en el conjunto completo y hasta 6.097 en el slice experto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card compara únicamente el modelo ajustado con su base (Muse-Glimmer-30B) en distintos niveles de esfuerzo, sin referencias a otros modelos de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| engcalc-glimmer-30b-sft-v2 | ~29,8B | no disponible | 0,954 (eval v2, low) | apache-2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | ~29,8B | no disponible | 0,945 (eval v2, low); 0,988 (high) | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo verifica cálculos contra la base que se le proporciona; no es una herramienta de cumplimiento normativo y no sustituye a un ingeniero colegiado.
- Las evaluaciones proceden de generadores propios con semilla; los 60 problemas de manuales de dominio público del conjunto Gmin2/engcalc-eval no se puntuaron para sft-v2, y los proyectos reales incluyen juicio que ningún verificador califica.
- En paquetes de edificación difíciles y expertos, el bajo esfuerzo aún queda por detrás del modelo base en alto esfuerzo (0,907 frente a 0,970), con amplia dispersión entre semillas.
- Los paquetes de zapata, sísmico y nieve empeoraron ligeramente tras el ajuste (por ejemplo, zapata 0,82 a 0,74; sísmico 0,96 a 0,90).
- Ligeras caídas en habilidades generales: GSM8K de 0,984 a 0,968 y MMLU-Pro de 0,810 a 0,793, aunque dentro del margen de error.
- No se evaluó tool calling (BFCL no ejecutado); no disponible.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado en la model card; el modelo puede producir cálculos plausibles pero incorrectos si la base de diseño es ambigua o incompleta.
- Idiomas soportados: no disponibles; el entrenamiento y las evaluaciones son en inglés técnico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Muse-Glimmer-30B, no indicada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gmin2/engcalc-glimmer-30b-sft-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Gmin2/engcalc-sft-v2
- Dataset de evaluación: https://huggingface.co/datasets/Gmin2/engcalc-eval
- Código, generadores, verificador y evaluación: https://github.com/Gmin2/halo/tree/ft-meta/engcalc
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: meta-models/Muse-Glimmer-30B (referenciado en la model card; no se proporciona URL directa)
