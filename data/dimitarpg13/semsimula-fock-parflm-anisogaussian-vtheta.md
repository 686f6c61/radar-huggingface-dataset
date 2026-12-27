# dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta

## Resumen

`semsimula-fock-parflm-anisogaussian-vtheta` es un modelo de lenguaje de investigación de 26,6 millones de parámetros desarrollado por dimitarpg13 dentro del marco Semantic Simulation (SemSimula). No es un transformer: pertenece a la familia Fock-PARFLM v2.1, un modelo de lenguaje conservativo basado en energía con espacio de Fock, potencial escalar y mecánica lagrangiana, sin bloques de atención. Trabaja con un potencial acotado de mezcla de pozos gaussianos anisotrópicos, donde la matriz de precisión de cada pozo es diagonal más una corrección aprendida de rango 4, lo que permite formas elipsoidales no alineadas con los ejes.

El checkpoint se entrena sobre TinyStories en inglés con una arquitectura de 256 dimensiones, 8 capas, 4 canales xi de contexto y 16 registros de Fock. Su relevancia radica en que, a escala pequeña (d=256, L=8, 20.000 pasos), alcanza una perplejidad de validación de 9,04, superando a los baselines no acotados de la misma familia (MLP con 9,70 y SQ3 estructurado con 10,90) y mejorando en 7,29 puntos a su hermano gaussiano isotrópico (16,33), manteniendo un potencial estructuralmente acotado e interpretable.

El modelo está orientado a investigación sobre alternativas a la atención y a arquitecturas físicamente informadas, no a producción general. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM v2.1, no transformer, sin bloque de atencion; modelo de lenguaje conservativo basado en energia con potencial escalar acotado |
| Parametros totales | 26,6 M |
| Parametros activos | No aplica (no es MoE; usa enrutamiento disperso y registros de Fock) |
| Longitud de contexto | No disponible (la model card indica 4 canales xi de contexto y 16 registros de Fock, sin longitud de contexto en tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); tamano del repositorio 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue el andamiaje Fock-PARFLM v2.1 con d=256, L=8, 4 canales xi de contexto y 16 registros de Fock. La innovación principal es la forma del potencial escalar V_theta: una mezcla acotada de pozos gaussianos donde la matriz de precisión de cada pozo se define como `Sigma_k^{-1} = diag(a_k) + B_k B_k^T`, es decir, diagonal más una corrección de rango 4 aprendida. Esto dota a cada pozo de una forma elipsoidal no alineada con los ejes, a diferencia del hermano isotrópico que solo usa precisión diagonal. El potencial está acotado por construcción en el rango [-4, 0], con la magnitud de la fuerza limitada. Existen 32 centros atractores explícitos, con un banco compartido y un desplazamiento por capa aprendido mediante código de profundidad, lo que aporta especialización por capa e interpretabilidad. El modelo utiliza gradiente analítico, geometría riemanniana con geodésicas, enrutamiento disperso y registros virtuales.

El entrenamiento se realiza sobre el conjunto de datos roneneldan/TinyStories (inglés) durante 20.000 pasos, y se añade un regularizador auxiliar de barrera logarítmica de acoplamiento de Fock sobre las intensidades de acoplamiento de los canales xi, que el hermano isotrópico no empleaba. El checkpoint se entrenó desde el paso 0 con `prefix_causal_registers=True`, por lo que no requirió reentrenamiento para corregir fugas causales; las sondas de perturbación futura y las comprobaciones de perplejidad honesta frente a estándar pasan limpiamente durante todo el entrenamiento. No se indica en la información disponible si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, orientada a narrativa corta y sencilla al estilo TinyStories.
- Modelado de lenguaje autorregresivo con un potencial acotado que controla la dinamica de transicion.
- Representaciones interpretables: 32 centros atractores explicitos y especializacion por capa mediante codigo de profundidad.
- Acoplamiento de 4 canales xi de contexto y 16 registros de Fock para memoria a corto plazo dentro de la secuencia.
- Gradiente analitico y formulacion fisicamente informada (mecanica lagrangiana, geodesicas riemannianas).
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documentan capacidades de agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Investigacion academica sobre alternativas a la atencion: el modelo permite estudiar si arquitecturas conservativas basadas en energia pueden competir con transformadores a pequeña escala; su PPL de 9,04 en TinyStories sirve como referencia reproducible.
- Estudio de interpretabilidad mecanicista: los 32 centros atractores explicitos y el banco compartido con desplazamiento por profundidad permiten inspeccionar que atractores activa cada capa durante la generacion.
- Analisis de estabilidad de potenciales acotados: el rango fijo de V_theta en [-4, 0] y la fuerza limitada lo hacen adecuado para experimentos sobre control de conservatividad y evitacion de divergencias en modelos energeticos.
- Generacion de cuentos infantiles cortos en ingles: dado el entrenamiento en TinyStories, puede producir narrativas simples y coherentes de vocabulario limitado para validar la calidad cualitativa de la arquitectura.
- Comparacion controlada de variantes de potencial: sirve como punto de partida para ablaciones entre potencial isotropico, anisotropico, SQ3 y MLP dentro de la misma familia, aislar el efecto de la correccion de rango 4.
- Prototipado de modelos de bajo coste computacional: con 26,6 M de parametros y pesos en un repositorio de 0,3 GB, puede ejecutarse en hardware modesto para experimentos de investigacion sin GPU de datacenter.
- Validacion de metodologias libres de fuga causal: su entrenamiento nativo con `prefix_causal_registers=True` y las sondas de perturbacion futura lo convierten en un caso de prueba para protocolos de evaluacion honesta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por terceros):

| Tarea | Dataset | Metrica | Valor | Nota |
|---|---|---|---|---|
| text-generation | TinyStories (validation) | Perplexity | 9,04 | Depth-conditioned anisotropic multi-context Gaussian, gamma=0.30; `verified: false` |

Comparativa de perplejidad declarada por el autor dentro de la familia Fock-PARFLM v2.1 en TinyStories:

| Variante | PPL | Parametros totales | Potencial |
|---|---|---|---|
| Aniso-Gaussian + fock-reg (este modelo) | 9,04 | 26,6 M | Acotado [-4, 0] |
| MLP | 9,70 | 17,4 M | No acotado |
| SQ3 structured | 10,90 | 18,2 M | No acotado |
| Isotropic Gaussian (hermano) | 16,33 | 18,2 M | Acotado [-4, 0] |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. Con 26,6 M de parametros, en fp32 los pesos ocupan aproximadamente 106 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer reciente y probablemente en CPU.
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU con al menos 1 GB de VRAM libre seria suficiente en precision completa; el modelo es apto para RTX 3060, RTX 4090, A100 o H100 sin restricciones de memoria.
- Cabe en GPU consumer: si, por el reducido numero de parametros (26,6 M) y el tamano del repositorio (0,3 GB).
- Opciones de despliegue: la libreria declarada es PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no transformer personalizada es improbable que estos motores lo soporten sin adaptacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL TinyStories (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-parflm-anisogaussian-vtheta (este) | 26,6 M | No disponible | 9,04 | CC-BY-4.0 | Hugging Face, repo 0,3 GB |
| semsimula-fock-parflm-depthcond-vtheta (isotropico) | 18,2 M | No disponible | 16,33 | No disponible en la informacion | Hugging Face (enlazado en la card) |
| semsimula-fock-parflm-structured-vtheta (SQ3) | 18,2 M | No disponible | 10,90 | No disponible en la informacion | Hugging Face (enlazado en la card) |
| semsimula-fock-parflm (MLP) | 17,4 M | No disponible | 9,70 | No disponible en la informacion | Hugging Face (enlazado en la card) |

Las alternativas son otras variantes de la misma familia; no se dispone de datos de modelos comparables fuera de ella en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se ha entrenado y evaluado en ingles y sobre TinyStories, un corpus de narrativa infantil de vocabulario y sintaxis limitados; no se ha demostrado su generalizacion a otros dominios ni idiomas.
- La metrica de perplejidad declarada (9,04) esta marcada como `verified: false`; procede del propio autor y no ha sido replicada por terceros.
- No se dispone de resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que se desconoce su rendimiento en razonamiento, codigo o matematicas.
- Riesgo de alucinacion: no documentado explicitamente, pero es esperable en un modelo de 26,6 M de parametros entrenado en un corpus reducido y con vocabulario acotado.
- Sesgos conocidos: no se documentan; al entrenarse en TinyStories, heredara los sesgos y limitaciones del corpus.
- No se documenta soporte de tool calling, agentes, vision ni audio; no es un modelo apto para pipelines de produccion que requieran esas capacidades.
- Al ser una arquitectura no transformer personalizada, puede requerir codigo propio del autor para instanciar el modelo y no ser compatible con motores de inferencia estandar.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial y modificaciones con atribucion; no se indican restricciones adicionales, aunque conviene verificar los terminos del marco Semantic Simulation citado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-anisogaussian-vtheta
- Hermano isotropico: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-depthcond-vtheta
- Variante SQ3 estructurada: https://huggingface.co/dimitarpg13/semsimula-fock-parflm-structured-vtheta
- Baseline MLP: https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Marco Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
