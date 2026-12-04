# DuoNeural/RMSN-126M-Omega12-mw72-L20-SecondaryTS-Topology115

## Resumen

RMSN-126M-Omega12-mw72-L20-SecondaryTS-Topology115 es un modelo de lenguaje de 126,3 millones de parámetros publicado por DuoNeural Research bajo la arquitectura que el autor denomina Resonant Metriplectic Sheaf Network (RMSN). Se trata de una variante experimental identificada como Topology #115, correspondiente a la configuración L=20 dentro de una familia de modelos con anchura D=720, 20 capas y un parámetro interno M_w=72. El modelo se distribuye con licencia Apache 2.0 y pesos en formato PyTorch (.pt), con un repositorio de aproximadamente 1,5 GB.

La propuesta técnica del autor se articula en torno a conceptos como "cascada KZ" (Kibble-Zurek), "cristalización secundaria" y "solitones" localizados en capas concretas (L0, L1, L6, L7, L17, L18, L19). Según la model card, tras una cascada retardada de unas 75.000 iteraciones, el modelo habría "colapsado" su valor M_eff de 4 a 3, alcanzando una perplejidad de validación (val_ppl) de 83,2 y un exponente de Lyapunov (val_lyap) de -0,0031. Estos datos proceden exclusivamente de la documentación del autor y no están acompañados de benchmarks estándar ni de una descripción reproducible del pipeline de entrenamiento.

El interés del modelo es fundamentalmente de investigación: se presenta como una exploración de dinámicas de entrenamiento no convencionales y de organización topológica de capas, más que como un modelo listo para producción. No hay información sobre el corpus de entrenamiento, los idiomas soportados ni resultados en tareas estándar como MMLU o HumanEval, lo que limita seriamente su evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Resonant Metriplectic Sheaf Network (RMSN), transformer modificado según el autor |
| Parametros totales | 126,3 M |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, `rmsn_best.pt`) |

Parámetros adicionales declarados por el autor: D=720, L=20, M_w=72, Ω=1/2, M_eff=3, solitones en {L0, L1, L6, L7, L17, L18, L19}.

## Arquitectura y entrenamiento

La arquitectura se describe como Resonant Metriplectic Sheaf Network, una variante propietaria de la que la model card solo aporta hiperparámetros (D=720, L=20, M_w=72, Ω=1/2) y una descripción cualitativa de "solitones" distribuidos en tres paquetes de capas: anclaje de frontera (L0-L1, 0-5 % de profundidad), doblete de mitad temprana (L6-L7, 30-35 %) y triple terminal (L17-L19, 85-95 %). No se especifica si se trata de un transformer estándar con modificaciones, de un modelo con atención lineal, de un esquema híbrido o de otra topología; tampoco se detalla el mecanismo de atención ni la función de pérdida más allá de la perplejidad reportada.

En cuanto al entrenamiento, el autor menciona una "cascada KZ retardada" de aproximadamente 75.000 pasos (en el rango de los pasos ~15k a ~90k) que habría reorganizado la topología interna y reducido M_eff de 4 a 3. Se afirma que este colapso es una propiedad universal de la configuración mw72, coherente con el modelo #113 (L=18), aunque con una cascada más larga (75k frente a 34k pasos) y mejor perplejidad (83,2 frente a 88,7). No se indica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal más allá de la nomenclatura propia del autor.

## Capacidades

- Generación de texto autoregresiva: el modelo es un LM de 126,3 M de parámetros con perplejidad de validación declarada de 83,2, lo que sugiere capacidad limitada de modelado del lenguaje.
- Razonamiento y matemáticas: no hay evidencia publicada de capacidades específicas en estas áreas.
- Generación de código: no documentada.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.
- El autor describe propiedades internas ("solitones", "cristalización secundaria") que son afirmaciones de investigación, no capacidades funcionales verificadas.

## Casos de uso

- Investigación sobre dinámicas de entrenamiento: el modelo sirve como artefacto reproducible para estudiar la hipótesis de la "cascada KZ" y el colapso de M_eff, comparando su comportamiento con el modelo #113 (L=18) de la misma familia.
- Experimentos de análisis de capas: los paquetes de solitones declarados (L0-L1, L6-L7, L17-L19) permiten diseñar estudios de ablación y probing sobre representaciones internas en un modelo pequeño y de código abierto.
- Reproducción de perplejidad: con 126,3 M de parámetros y pesos en .pt, es viable recalcular val_ppl en un corpus propio para verificar el valor de 83,2 declarado por el autor.
- Fine-tuning ligero en dominios acotados: por su tamaño, cabe en una GPU de consumo y puede ajustarse con LoRA para tareas de clasificación o generación muy específicas, siempre que se valide su calidad base.
- Docencia y divulgación: útil como ejemplo de arquitecturas experimentales y de nomenclatura no estándar en cursos de aprendizaje profundo.
- Pruebas de infraestructura: su reducido tamaño permite validar pipelines de carga de checkpoints PyTorch, serialización y despliegue antes de escalar a modelos mayores.
- No se recomienda para atención al cliente, generación de código en producción ni aplicaciones comerciales sin una evaluación independiente previa, dada la ausencia de benchmarks y de documentación del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos aportados por el autor son:

| Metrica | Valor | Fuente |
|---|---|---|
| val_ppl | 83,2 | Model card (autor) |
| val_lyap | -0,0031 | Model card (autor) |
| M_eff | 3 (tras cascada de ~75k pasos) | Model card (autor) |

No hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra tarea estándar, ni comparaciones verificables con modelos de tamaño similar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB solo para pesos (126,3 M × 4 bytes), más overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia y fine-tuning ligero con comodidad.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs modernas, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el checkpoint se distribuye como `rmsn_best.pt` para PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y al no ser una arquitectura estándar es probable que requiera código propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RMSN-126M-Omega12-mw72-L20 (#115) | 126,3 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Arquitectura experimental, sin benchmarks |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente adoptado | Referencia estándar de la categoría, benchmarks públicos |
| Pythia-160M | 160 M | 2048 tokens | Apache 2.0 | Hugging Face | Suite reproducible con checkpoints intermedios |
| OPT-125M | 125 M | 2048 tokens | OPT-175B license | Hugging Face | Usado habitualmente como baseline |

La comparación directa no es posible en términos de rendimiento porque el modelo de DuoNeural no publica resultados en tareas estándar. Frente a GPT-2 small, Pythia-160M u OPT-125M, la diferencia principal es la ausencia de evaluación independiente y de documentación del corpus, no el tamaño.

## Limitaciones y advertencias

- Ausencia total de benchmarks estándar: no se puede verificar la calidad del modelo en tareas reales más allá de la perplejidad declarada por el autor.
- Documentación insuficiente: no se especifican corpus de entrenamiento, número de tokens, idiomas ni proceso de alineación.
- Nomenclatura no estándar: términos como "solitones", "cascada KZ" o "cristalización secundaria" no tienen una definición formal en la model card, lo que dificulta la reproducibilidad.
- Riesgo de alucinación: con 126,3 M de parámetros y sin ajuste por instrucciones documentado, es esperable una tasa alta de generación factualmente incorrecta.
- Sesgos: no evaluados ni documentados; al desconocerse el corpus, no se pueden anticipar sesgos de género, idioma o dominio.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados figuran como no disponibles.
- Licencia: Apache 2.0 permite uso comercial, pero la falta de evaluación hace desaconsejable su uso en producción sin validación previa.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (29 de noviembre de 2026), sin señales de adopción ni mantenimiento.
- Formato: al no ser una arquitectura estándar, es probable que las herramientas habituales (llama.cpp, vLLM, TGI) no lo soporten sin adaptaciones.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-126M-Omega12-mw72-L20-SecondaryTS-Topology115
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
