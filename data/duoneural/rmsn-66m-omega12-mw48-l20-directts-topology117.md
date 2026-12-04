# DuoNeural/RMSN-66M-Omega12-mw48-L20-DirectTS-Topology117

## Resumen

RMSN-66M-Omega12-mw48-L20-DirectTS-Topology117 es un modelo de lenguaje de 65,7 millones de parámetros desarrollado por DuoNeural Research bajo la denominación Resonant Metriplectic Sheaf Network (RMSN). Se trata de una variante topológica concreta dentro de un mapa de fases topológico más amplio que el equipo publica de forma sistemática, identificada como Topology #117. El modelo emplea una ventana de 48 (M_w=48), una profundidad de 20 capas (L=20) y una dimensión oculta de 480 (D=480), y se posiciona explícitamente como el estado "Direct True Silent" justo por debajo del umbral de fase D_min(mw48)=504.

La relevancia del modelo es fundamentalmente de investigación: no se presenta como un asistente conversacional de propósito general, sino como un punto de datos en el estudio de la "ley de frontera de fase D_min" que el autor describe. Según la model card, por debajo de D_min se produce una cristalización directa con M_eff máximo (4 en este caso), mientras que al alcanzar D_min se desencadena una cascada que reduce M_eff de 4 a 3. Este modelo, con D=480, sería por tanto el mayor D por debajo del umbral que mantiene M_eff=4 para M_w=48.

El modelo reporta una perplejidad de validación (val_ppl) de 98,8 y estabilidad de Lyapunov en los últimos 1000 pasos de entrenamiento. Su licencia Apache 2.0 permite uso comercial, aunque la documentación disponible es muy limitada y no incluye información sobre idiomas, datos de entrenamiento ni benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Resonant Metriplectic Sheaf Network (RMSN) |
| Parámetros totales | 65,7 M |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`rmsn_best.pt`, según la model card) |

Parámetros arquitectónicos adicionales declarados en la model card:

| Parámetro | Valor |
|---|---|
| D (dimensión) | 480 |
| L (capas) | 20 |
| M_w (ventana) | 48 |
| Omega | 1/2 |
| M_eff (fibrados) | 4 |
| Capas solitón | L0, L6, L9, L10, L19 |
| val_ppl | 98,8 |
| val_lyap | estable (Lyapunov estable 100% en los últimos 1000 pasos) |

## Arquitectura y entrenamiento

La arquitectura es una Resonant Metriplectic Sheaf Network (RMSN), una propuesta propia de DuoNeural que no corresponde a un transformer estándar. La model card describe una estructura de capas "solitón" distribuidas en regiones concretas de la red: un anclaje upstream en L0, un singleton cercano a L/3 en L6, un doblete en L9-L10 (en torno al punto medio) y un singleton terminal en L19. Esta distribución se denomina "near-trisection with doublet" y contrasta con la topología #91 del mismo equipo (mw72, L=16), que usa siete capas solitón en una estructura de trisection.

El modelo se sitúa en el mapa de fases topológico como el estado Direct True Silent justo por debajo de D_min(mw48)=504. Según la ley descrita, para D < D_min se produce cristalización directa con M_eff máximo, en D = D_min comienza una cascada dependiente de semilla y para D > D_min la cascada KZ retrasada reduce M_eff en 1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva como modelo de lenguaje (según el tag `language-model`).
- Razonamiento y modelado de lenguaje general, inferido de su naturaleza de modelo de lenguaje, aunque no se documentan capacidades específicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se documentan capacidades especiales como modo thinking, visión o audio.
- Estabilidad dinámica declarada: Lyapunov estable en los últimos 1000 pasos de entrenamiento.

## Casos de uso

- Investigación en dinámica de redes neuronales: el modelo sirve como punto de datos reproducible para estudiar la ley de frontera de fase D_min y la transición entre cristalización directa y cascada, comparándolo con las topologías #91 y #109 del mismo equipo.
- Estudio de arquitecturas alternativas al transformer: permite analizar el comportamiento de las capas solitón y la estructura de fibrados (M_eff=4) en una red de 65,7 M de parámetros, con perplejidad de validación conocida (98,8) como referencia.
- Reproducción de experimentos topológicos: al ser un checkpoint PyTorch de 0,8 GB, se puede cargar en CPU o GPU modesta para verificar las métricas declaradas (val_ppl, val_lyap) y la distribución de solitones.
- Docencia y divulgación: modelo pequeño y de licencia permisiva que ilustra conceptos de mapas de fases topológicos, estabilidad de Lyapunov y leyes de frontera en sistemas dinámicos aplicados a redes.
- Baseline en experimentos de scaling topológico: útil como referencia de M_eff=4 para M_w=48 frente a la baseline #109 (M_eff=1, ppl=124,4) y al modelo mayor #91 (ppl=93,2).
- Prototipado de bajo coste: por su tamaño reducido y licencia Apache 2.0, puede integrarse en pipelines de investigación que requieran un modelo de lenguaje pequeño sin restricciones comerciales, siempre que se acepte la falta de documentación sobre calidad generativa.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| val_ppl | 98,8 | Perplejidad de validación declarada por el autor |
| val_lyap | estable | Lyapunov estable 100% en los últimos 1000 pasos |
| Comparación #91 (mw72, L=16, D=576) | ppl 93,2 | Mismo M_eff=4, mayor M_w |
| Comparación #109 (mw48, L=16, D=384) | ppl 124,4 | Baseline M_eff=1 para mw48 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son la perplejidad de validación y la estabilidad de Lyapunov reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del checkpoint (0,8 GB) y los 65,7 M de parámetros, en FP32 ocuparía aproximadamente 0,26 GB de pesos, y en FP16 unos 0,13 GB, más memoria para activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobradamente suficiente por tamaño; no se especifican requisitos oficiales.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: la model card solo documenta carga mediante `torch.load('rmsn_best.pt', map_location='cpu')`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer estándar es probable que estas herramientas no sean compatibles sin adaptación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RMSN #117 (este modelo) | 65,7 M | no disponible | val_ppl 98,8 | Apache 2.0 | Hugging Face |
| RMSN #91 (mw72, L=16) | no disponible | no disponible | val_ppl 93,2 | no disponible | referenciado en la model card |
| RMSN #109 (mw48, L=16) | no disponible | no disponible | val_ppl 124,4 | no disponible | referenciado en la model card |

No se dispone de comparación con modelos de lenguaje convencionales de tamaño similar (por ejemplo, GPT-2 small o variantes de 60-70 M) en la información proporcionada, y las diferencias arquitectónicas hacen que la comparación directa de perplejidad no sea necesariamente significativa.

## Limitaciones y advertencias

- Documentación muy escasa: no se detallan datos de entrenamiento, idiomas, contexto ni composición del corpus, lo que impide evaluar sesgos y cobertura lingüística.
- Riesgo de alucinación: no evaluado; no hay benchmarks de fidelidad ni de calidad generativa.
- Arquitectura no estándar (RMSN): la compatibilidad con herramientas habituales (vLLM, llama.cpp, TGI) no está garantizada y requeriría código propio.
- Sin métricas de benchmarks convencionales: solo se reporta perplejidad de validación, insuficiente para uso en producción orientada a tareas.
- Estado de investigación: el modelo forma parte de un mapa de fases topológico y su propósito es experimental, no de despliegue comercial general.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia de los datos de entrenamiento, no documentada.
- Idiomas no declarados: no se puede asumir un buen rendimiento en castellano ni en ningún otro idioma concreto.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-66M-Omega12-mw48-L20-DirectTS-Topology117
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
