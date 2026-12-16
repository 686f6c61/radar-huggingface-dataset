# alexeysakhalin/Homo-Cellularis

## Resumen

Homo-Cellularis (v2.2) es un atlas dinamico neuro-mecanicista de celulas humanas vivas desarrollado por Alexey Petukhov (usuario alexeysakhalin en Hugging Face). No es un modelo de lenguaje: es un prototipo de investigacion en biologia computacional que modela 1.074 tipos celulares humanos y estados fisiologicos o patologicos mediante una arquitectura de red neuronal con 5.360 millones de parametros por linaje celular, sin comparticion de pesos entre linajes.

El modelo integra un kernel matematico de homeostasis contrativa de 24.192 dimensiones, un fosfoproteoma Ser/Thr de 16.384 sitios con resolucion de residuo, mitocondrias de 17 dimensiones en precision binary64, una capa de memoria alostatica bistable con histeresis y un libro de muerte celular regulada de 9 vias (RCD-9). Se calibra exclusivamente con 208 estudios humanos de scRNA-seq y snRNA-seq de acceso abierto, sin lineas celulares inmortalizadas ni sustitucion no humana.

Su relevancia actual radica en la propuesta de "gemelos celulares" virtuales para modelado de perturbaciones in silico, simulacion fisiologica multi-organo y farmacologia computacional. La version 2.2 es estrictamente aditiva sobre v2.1 y v2.0: los 135 tipos celulares base de Tabula Sapiens 2.0 se preservan bit-exactos y se anaden 939 linajes nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal dinamica con kernel de homeostasis contrativa diadica (24.192-D), fosfoproteoma de 16.384 sitios, mitocondrias de 17-D y memoria alostatica bistable; no es un transformer |
| Parametros totales | 5,36 mil millones por linaje celular, sin comparticion de pesos entre linajes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | CC BY-NC 4.0 para pesos y tablas derivadas de AlphaFold Kinome; MIT para codigo Python/C99 |
| Formato de pesos | SafeTensors (10,34 GiB) |
| Tamano del repo | 15,4 GB |
| Numero de linajes celulares | 1.074 |
| Estudios de calibracion | 208 estudios humanos scRNA-seq y snRNA-seq |
| Grafo TF/PTM | 150.154 aristas (TF, AlphaFold Kinome 3D PTM, Human-GEM CSR) |
| Vias de muerte celular | 9 (RCD-9) |
| Estado | Prototipo de investigacion no clinico |

## Arquitectura y entrenamiento

Homo-Cellularis no sigue una arquitectura transformer convencional. Su kernel matematico combina una dinamica de homeostasis contrativa diadica en un espacio de estado de 24.192 dimensiones con un fosfoproteoma de 16.384 sitios Ser/Thr resueltos a nivel de residuo, un modulo mitocondrial de 17 dimensiones en aritmetica binary64, un registro de muerte celular regulada de 9 vias y division mitotica, y una capa de memoria alostatica cubica bistable con histeresis (denominada AllostaticLivingEngineV21 en la version previa). El grafo subyacente tiene 150.154 aristas que integran factores de transcripcion, modificaciones post-traduccionales derivadas de AlphaFold Kinome en 3D y el modelo metabolico Human-GEM en formato CSR.

El entrenamiento se realiza por destilacion de 208 estudios primarios humanos de scRNA-seq y snRNA-seq de acceso abierto, con la restriccion explicita de no usar sustitucion no humana, lineas celulares inmortalizadas, organoides sinteticos ni datos espaciales de tipo puck. La version 2.2 es aditiva: los 135 tipos celulares base de Tabula Sapiens 2.0 en los slots 0 a 134 se conservan con diferencia tensorial 0,0 respecto a v2.1, y se anaden 939 linajes nuevos. La model card reporta verificacion 8/8 en v2.2 y 29/29 gates en v2.1, asi como 208 cohortes humanas verificadas con 0 discrepancias.

## Capacidades

- Modelado de estados celulares humanos en 1.074 linajes a traves de 51 sistemas de organos.
- Simulacion de perturbaciones in silico (perturb-seq) sobre el estado intracelular modelado.
- Fosfoproteomica de kinoma en 3D con 16.384 sitios Ser/Thr resueltos por residuo, derivada de AlphaFold Kinome.
- Dinamica mitocondrial en 17 dimensiones con precision binary64.
- Modelado de muerte celular regulada a traves de 9 vias (RCD-9) y registro de division mitotica.
- Memoria alostatica bistable con histeresis para capturar respuestas dependientes de historia.
- Modelado de estados patologicos: neurodegeneracion (Parkinson, Alzheimer, ELA, esclerosis multiple), autoinmunidad (Crohn, colitis ulcerosa, psoriasis, artritis reumatoide, lupus), fibrosis, metabolopatias y estados cardiovasculares.
- Integracion de verificacion formal en Lean 4 segun los tags del repositorio.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes en el sentido de los modelos de lenguaje.

## Casos de uso

- Simulacion de perturbaciones geneticas in silico: el modelo permite evaluar el efecto de perturbaciones sobre el estado de 24.192 dimensiones de un linaje celular concreto sin experimentacion wet-lab, gracias a la calibracion sobre 208 estudios humanos y al grafo de 150.154 aristas TF/PTM.
- Farmacologia computacional y priorizacion de dianas: la integracion de fosfoproteomica de kinoma con 16.384 sitios permite modelar el efecto de inhibidores de kinasas sobre el estado fosforilado de linajes especificos.
- Modelado de enfermedades autoinmunes: los estados patologicos incluidos (Crohn, colitis ulcerosa, artritis reumatoide, lupus, psoriasis) permiten comparar el estado modelado de un linaje sano frente al patologico en el mismo espacio de 24.192 dimensiones.
- Investigacion en neurodegeneracion: los linajes de Parkinson, Alzheimer, ELA, esclerosis multiple y epilepsia del lobulo temporal permiten simular trayectorias de degeneracion en neuronas dopaminergicas SNpc, corteza motora y sustancia blanca.
- Simulacion de dinamica mitocondrial y muerte celular: el modulo de 17 dimensiones y las 9 vias RCD-9 permiten estudiar transiciones hacia apoptosis, necroptosis u otras vias bajo estres modelado.
- Analisis de memoria alostatica: la capa bistable con histeresis permite modelar respuestas celulares que dependen de la historia de estimulos previos, util en estudios de tolerancia y adaptacion.
- Verificacion formal de propiedades dinamicas: los tags de Lean 4 sugieren la posibilidad de verificar propiedades del kernel de homeostasis de forma asistida por demostrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card reporta unicamente metricas de verificacion interna: 8/8 en v2.2, 29/29 gates en v2.1, 208 cohortes humanas verificadas con 0 discrepancias y diferencia tensorial 0,0 en los 135 linajes base preservados. No se proporcionan metricas comparativas frente a otros modelos en tareas estandar.

## Requisitos de hardware

- El repositorio ocupa 15,4 GB; los pesos SafeTensors suman 10,34 GiB. La VRAM estimada para inferencia es de al menos 12 GB en precision nativa, aunque la model card no especifica el regimen de inferencia ni si los 5,36 mil millones de parametros se evaluan simultaneamente para los 1.074 linajes o por linaje.
- No se especifican GPU recomendadas por el autor. Por tamano de pesos, cabria en GPUs consumer de 16 GB o mas (RTX 4080, RTX 4090, RTX 5080) y en GPUs de datacenter (A100, H100, L40S).
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI; el modelo usa la libreria safetensors y codigo Python/C99 propio, por lo que el despliegue seria mediante scripts del autor.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. Homo-Cellularis no es un modelo de lenguaje ni un modelo generativo estandar, y la informacion proporcionada no incluye modelos comparables de la misma categoria (atlas celulares dinamicos con fosfoproteomica y memoria alostatica). Los modelos de single-cell mas habituales (scGPT, Geneformer, scFoundation) no aparecen mencionados en la model card ni se aportan metricas comparativas.

## Limitaciones y advertencias

- Estado de prototipo de investigacion no clinico: el autor indica explicitamente que no esta validado, autorizado ni destinado a diagnostico clinico, estratificacion de pacientes ni toma de decisiones medicas.
- Licencia CC BY-NC 4.0 en pesos y tablas derivadas de AlphaFold Kinome: prohibido el uso comercial sin autorizacion. El codigo Python/C99 es MIT, pero los pesos no.
- La restriccion no comercial deriva de los requisitos de AlphaFold Kinome (Google DeepMind y EMBL-EBI), por lo que no es negociable mientras se usen esas tablas.
- El modelo no es un LLM: no genera texto, codigo ni responde instrucciones; cualquier expectativa de uso como asistente conversacional es erronea.
- La calibracion se limita a 208 estudios humanos de scRNA-seq y snRNA-seq; no cubre sustitucion no humana, lineas inmortalizadas ni organoides, lo que restringe su aplicabilidad a esos contextos.
- No se documentan sesgos, tasas de alucinacion ni evaluacion de calibracion probabilistica; al tratarse de un simulador biologico, el riesgo de extrapolacion excesiva a contextos no calibrados es alto.
- No se especifican requisitos de hardware, regimen de inferencia ni opciones de despliegue estandar, lo que dificulta la reproducibilidad.
- El recuento de parametros no esta verificado en el Hub y no debe inferirse tamano de pesos ni VRAM a partir de el.
- La documentacion mezcla afirmaciones de verificacion formal (Lean 4) sin detallar que propiedades se verifican ni con que alcance.

## Enlaces

- Hugging Face: https://huggingface.co/alexeysakhalin/Homo-Cellularis
- Arquitectura padre Virtual Dish 3D: https://huggingface.co/alexeysakhalin/Virtual-Dish-3D
- Dataset Tabula Sapiens 2.0: https://huggingface.co/datasets/tabula-sapiens-2.0 (referenciado en los tags del modelo; no se proporciona URL directa verificada)
- AlphaFold Kinome (Google DeepMind y EMBL-EBI): no se proporciona URL directa en la informacion disponible
- Repositorio de codigo: no disponible
- Paper o blog tecnico: no disponible
