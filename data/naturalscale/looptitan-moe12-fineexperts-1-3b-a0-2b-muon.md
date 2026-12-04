# NaturalScale/LoopTitan-MoE12-FineExperts-1.3B-A0.2B-Muon

## Resumen

LoopTitan-MoE12-FineExperts-1.3B-A0.2B-Muon es un modelo de lenguaje de tipo mezcla de expertos (MoE) entrenado desde cero por NaturalScale como parte de la familia de investigación LoopTitan. Se trata de un modelo base, no ajustado por instrucciones, diseñado específicamente para estudiar cómo afecta el diseño de la arquitectura y el optimizador al rendimiento de un MoE con un presupuesto de cómputo fijo. El modelo emplea 12 capas de anchura 1280 con 72 expertos por capa de tamaño oculto 384 y enrutamiento top-9, lo que da lugar a 1,32B parámetros no de embedding y 0,20B activos por token.

El modelo se entrenó sobre 5.000 millones de tokens del dataset DCLM y utiliza el optimizador Muon en lugar del habitual AdamW, una de las dos variantes (junto con AdamW) que el equipo publica para cada uno de los ocho diseños arquitectónicos de su estudio. La variante "FineExperts" se distingue por usar un número elevado de expertos de menor tamaño, y los resultados del paper muestran que esta configuración concreta obtiene una mejora modesta frente al MoE estándar cuando se entrena con Muon (-0,86 mBPB), muy inferior a la que consigue con AdamW (-4,2 mBPB).

Su relevancia es fundamentalmente investigadora: sirve como punto de comparación reproducible para estudiar el efecto de la revisión de parámetros (parameter revisit) en MoE, el impacto del optimizador y el diseño de la distribución de expertos. No está pensado como modelo de producción ni como asistente conversacional, sino como artefacto de investigación con licencia MIT que cualquiera puede reproducir y analizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (12 capas, anchura 1280, 72 expertos por capa, top-9) |
| Parametros totales | 1.706.684.160 (1,71B con embeddings); 1,32B sin embeddings |
| Parametros activos | 0,20B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, requiere transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 12 capas con anchura de modelo 1280 y una capa de mezcla de expertos con 72 expertos por capa, cada uno con tamaño oculto 384 y enrutamiento top-9 (se activan 9 expertos por token). Esta configuración de "expertos finos" (muchos expertos de dimensión reducida) es precisamente la variable que el diseño "FineExperts" pretende estudiar frente a un MoE estándar. El modelo se entrenó desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet), un corpus web filtrado de alta calidad, y utiliza el optimizador Muon, una alternativa a AdamW basada en actualizaciones ortogonalizadas de la matriz de momentos.

El modelo forma parte de un estudio comparativo más amplio (LoopTitan Phase 1) en el que se entrenan ocho diseños arquitectónicos distintos, cada uno con AdamW y con Muon, para aislar el efecto de la revisión de parámetros y del optimizador en modelos MoE. No se dispone de información sobre la longitud de contexto de entrenamiento, la composición detallada del dataset más allá de DCLM, ni sobre si hubo fases de ajuste fino supervisado o preferencias (el modelo es explícitamente base, sin instruction tuning).

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base.
- Modelado de lenguaje y continuación de texto; no está ajustado para seguir instrucciones.
- Razonamiento y conocimiento factual limitados por su escala (0,20B parámetros activos) y por el pequeño presupuesto de entrenamiento (5B tokens).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la model card.
- No dispone de modo thinking, visión ni audio.
- Sirve como base para experimentación e investigación sobre arquitecturas MoE y optimizadores.

## Casos de uso

- Investigación sobre arquitecturas MoE: el modelo permite reproducir y comparar el efecto de distintas distribuciones de expertos (número y tamaño) sobre la perplejidad, sirviendo como referencia del diseño "FineExperts" frente a los otros siete del estudio LoopTitan.
- Estudio comparativo de optimizadores: al existir una variante gemela entrenada con AdamW, permite aislar el impacto de Muon frente a AdamW en un mismo diseño arquitectónico y presupuesto de cómputo.
- Experimentos de eficiencia en inferencia: con solo 0,20B parámetros activos por token, es adecuado para medir el equilibrio entre calidad y coste computacional en despliegues con recursos limitados.
- Base para ajuste fino supervisado: al ser un modelo base con licencia MIT, puede servir como punto de partida para experimentos de instruction tuning o adaptación a dominios concretos en entornos de investigación.
- Docencia y formación: su tamaño reducido y su naturaleza reproducible lo hacen útil para ilustrar el funcionamiento interno de un MoE (enrutamiento top-9, expertos finos) en cursos y talleres.
- Evaluación de técnicas de cuantización: al ser un modelo pequeño, es un banco de pruebas asequible para medir la degradación de calidad al cuantizar modelos MoE.
- Reproducibilidad de resultados: permite verificar los valores de BPB publicados (0,9735 en test) sobre los splits held-out de DCLM.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Test BPB | mlfoundations/dclm-baseline-1.0-parquet (held-out) | 0,973517 |
| Validation BPB | mlfoundations/dclm-baseline-1.0-parquet (held-out) | 0,975193 |
| Delta test vs MoE estandar (Muon) | — | -0,86 mBPB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,4 GB solo para los pesos (1,71B parámetros), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 1,7-2 GB; en 4 bits, en torno a 1 GB (estimaciones a partir del recuento de parámetros, no confirmadas por el autor).
- Cabe holgadamente en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090.
- GPU profesionales recomendadas para mayor throughput: A100, H100, L40S; también funciona en T4 para pruebas.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` por el custom_code `moeloop`); no se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LoopTitan-MoE12-FineExperts-1.3B-A0.2B-Muon | 1,71B / 0,20B | no disponible | MIT | Modelo base de investigación, MoE con 72 expertos top-9 |
| Variantes LoopTitan Phase 1 (otros 7 diseños) | ~1,3-1,7B / variable | no disponible | MIT | Mismo estudio, distinta arquitectura y optimizador |
| Modelos densos pequeños tipo GPT-2 / Pythia-1.4B | ~1,4B / 1,4B | 1K-2K típicamente | MIT / Apache-2.0 | Referencias habituales de investigación a escala similar |

No se dispone de datos de benchmarks comparativos directos con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Entrenado solo con 5.000 millones de tokens, muy por debajo de los modelos de producción; su conocimiento factual y su calidad de generación son limitados.
- Solo soporta inglés según la model card.
- Riesgo elevado de alucinación y de generar texto incoherente en tareas complejas.
- Sesgos heredados del corpus DCLM (texto web filtrado), no mitigados mediante RLHF ni técnicas de alineación.
- Longitud de contexto no documentada; no debe asumirse una ventana larga.
- Requiere `trust_remote_code=True` y el código personalizado `moeloop`, lo que implica ejecutar código del autor.
- Aunque la licencia MIT permite uso comercial, el modelo no está validado para producción y su uso comercial no está recomendado sin ajuste y evaluación adicionales.
- Los resultados de BPB son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE12-FineExperts-1.3B-A0.2B-Muon
- Paper: https://arxiv.org/abs/2611.34821
- Página del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de código: https://github.com/datamllab/LoopTitan
- Documentación: https://datamllab.github.io/LoopTitan/docs/
- Resultados Phase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Colección de modelos LoopTitan Phase 1: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
