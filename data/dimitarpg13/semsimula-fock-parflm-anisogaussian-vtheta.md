# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta

## Resumen

`semsimula-fock-parflm-anisogaussian-vtheta` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del marco Semantic Simulation (SemSimula). No es un transformer: se trata de un Fock-PARFLM v2.1, una arquitectura de modelo de lenguaje conservativo basada en un potencial escalar `V_theta` y mecánica lagrangiana, sin atención y con memoria constante en inferencia. El checkpoint corresponde a la variante anisotrópica del potencial gaussiano multi-contexto condicionado por profundidad, entrenada sobre el dataset TinyStories en inglés.

El modelo comparte el andamiaje Fock-PARFLM v2.1 (dimensión d=256, L=8 capas, 4 canales de contexto xi y 16 registros de Fock) con sus hermanos de la familia, pero introduce una matriz de precisión por pozo formada por una parte diagonal más una corrección de bajo rango aprendida (rango 4), lo que da a cada pozo una forma elipsoidal no alineada con los ejes. Además, añade un regularizador log-barrera de acoplamiento de Fock sobre las intensidades de acoplamiento de los canales xi.

Su relevancia radica en que, con 26,6 millones de parámetros, alcanza una perplejidad de validación de 9,04 en TinyStories, superando por primera vez a las variantes de potencial no acotado de la misma familia (MLP con 9,70 y SQ3 con 10,90) manteniendo un potencial estructuralmente acotado e interpretable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM v2.1 (modelo de lenguaje conservativo no transformer, sin atención, basado en potencial escalar `V_theta`) |
| Parametros totales | 26,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; tamaño del repo 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es un Fock-PARFLM v2.1 con d=256, L=8 capas, 4 canales de contexto xi y 16 registros de Fock. Frente a un transformer, el modelo no usa atención: emplea un potencial escalar `V_theta` con forma de mezcla acotada de pozos gaussianos, con 32 centros atractores explícitos (un banco por horizonte temporal) y especialización por capa mediante un banco compartido más un desplazamiento de código de profundidad aprendido por capa. En esta variante, la matriz de precisión de cada pozo es `Sigma_k^{-1} = diag(a_k) + B_k B_k^T`, es decir, diagonal más una corrección de bajo rango de rango 4, lo que produce pozos elipsoidales no alineados con los ejes. El potencial está acotado por construcción en `V_theta in [-4, 0]` y la magnitud de la fuerza tiene un tope. El modelo incluye gradiente analítico, registros virtuales, enrutamiento disperso y geometría riemanniana (geodésicas riemannianas).

El entrenamiento se realizó sobre `roneneldan/TinyStories` durante 20.000 pasos y se añadió un regularizador auxiliar log-barrera de acoplamiento de Fock sobre las intensidades de acoplamiento de los canales xi, ausente en la variante isotrópica. El checkpoint se entrenó desde el paso 0 con `prefix_causal_registers=True`, por lo que no requirió reentrenamiento para corregir fugas causales; según la model card, las sondas de perturbación futura bit-exactas y las comprobaciones de perplejidad honesta frente a estándar pasan a lo largo del entrenamiento. La model card no detalla el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés, orientada a historias cortas y vocabulario sencillo (dominio TinyStories).
- Modelado de lenguaje autorregresivo con potencial acotado e interpretable.
- Inferencia con memoria constante, al no emplear atención.
- Gradiente analítico y estructura de potencial inspeccionable (32 centros atractores explícitos).
- Especialización por capa mediante código de profundidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas reproducible para estudiar modelos de lenguaje conservativos basados en potencial escalar frente a baselines MLP y SQ3 de la misma familia.
- Estudio de interpretabilidad de potenciales: los 32 centros atractores explícitos y el potencial acotado en `[-4, 0]` permiten analizar qué regiones del espacio de estados atraen la dinámica, algo imposible en un transformer caja negra.
- Experimentos de memoria constante en inferencia: al ser libre de atención, es adecuado para medir coste de memoria y latencia en secuencias largas en entornos de investigación.
- Evaluación de regularización física: el regularizador log-barrera de acoplamiento de Fock permite estudiar cómo restricciones estructurales afectan la perplejidad en modelos pequeños.
- Generación de historias cortas en inglés como tarea de validación: con PPL 9,04 en TinyStories, puede usarse para generar microrrelatos simples en pipelines de prueba.
- Reproducción de ablaciones controladas: la comparación con la variante isotrópica aísla el efecto de la corrección de precisión de bajo rango (de 16,33 a 9,04 de PPL) en condiciones idénticas de andamiaje y pasos de entrenamiento.
- Docencia y divulgación: ejemplo didáctico de modelo de lenguaje no transformer con mecánica lagrangiana y geometría riemanniana.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| TinyStories (validation) | Perplejidad (potencial gaussiano anisotrópico multi-contexto condicionado por profundidad, gamma=0,30) | 9,04 |

Comparación declarada en la model card con variantes de la misma familia:

| Modelo | Perplejidad (TinyStories) | Parametros |
|---|---|---|
| Aniso-Gaussian + fock-reg (este modelo) | 9,04 | 26,6 M |
| MLP (baseline, no acotado) | 9,70 | 17,4 M |
| SQ3 structured (no acotado) | 10,90 | 18,2 M |
| Isotropic Gaussian (hermano) | 16,33 | 18,2 M |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 26,6 M de parámetros en precisión completa (FP32) el peso ronda los 106 MB, y el repositorio ocupa 0,3 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: la librería declarada es PyTorch; no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card destaca memoria constante en inferencia por ser libre de atención, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad TinyStories | Potencial | Licencia |
|---|---|---|---|---|---|
| `semsimula-fock-parflm-anisogaussian-vtheta` (este) | 26,6 M | no disponible | 9,04 | Acotado en [-4, 0], elipsoidal | CC-BY-4.0 |
| `semsimula-fock-parflm-depthcond-vtheta` (isotrópico) | 18,2 M | no disponible | 16,33 | Acotado en [-4, 0], alineado a ejes | CC-BY-4.0 |
| `semsimula-fock-parflm-structured-vtheta` (SQ3) | 18,2 M | no disponible | 10,90 | No acotado | CC-BY-4.0 |
| `semsimula-fock-parflm` (MLP) | 17,4 M | no disponible | 9,70 | No acotado | CC-BY-4.0 |

Todas las alternativas pertenecen a la misma familia Fock-PARFLM v2.1 del mismo autor y se entrenaron a la misma escala (d=256, L=8, 20.000 pasos) sobre TinyStories.

## Limitaciones y advertencias

- Modelo de investigación: la model card lo etiqueta como `research`; no está pensado para producción.
- Dominio muy restringido: entrenado solo en TinyStories, con vocabulario y estructuras narrativas simples; el rendimiento fuera de ese dominio no está caracterizado.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Sesgos conocidos: no documentados; el dataset TinyStories puede arrastrar sesgos de su generación sintética.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es experimental y no se ha validado su robustez.
- Longitud de contexto no especificada: se desconoce la ventana máxima efectiva.
- Perplejidad declarada como no verificada (`verified: false`) en el model-index.
- No hay soporte documentado de tool calling, agentes ni cuantización.
- El repositorio no ofrece scripts de despliegue estándar (vLLM, llama.cpp, Ollama).

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Hermano isotrópico: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta
- Hermano SQ3 estructurado: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-structured-vtheta
- Baseline MLP: https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Marco Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories
