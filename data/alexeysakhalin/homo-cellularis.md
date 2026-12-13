# alexeysakhalin/Homo-Cellularis

## Resumen

Homo-Cellularis es un prototipo de investigacion de "celula virtual" desarrollado por Alexey Petukhov (usuario alexeysakhalin). No es un modelo de lenguaje: es un atlas dinamico neuro-mecanicista que representa 135 tipos celulares humanos vivos distribuidos en 28 organos, combinando transcriptomica de celula unica (Tabula Sapiens 2.0), fosfoproteomica del kinoma humano derivada de AlphaFold y un modulo de muerte celular regulada de 9 vias. El estado intracelular modelado es de alta dimension: 24.192 dimensiones mas 16.384 de sitios pS/T fosforilados mas 17 dimensiones mitocondriales.

La version 2.1 (Allostatic Memory, CD4+ T-Cell Teacher and Certified Bounds) se construye sobre la 2.0 (AlphaFold Kinome Edition) y anade tres capas: una memoria alostatica con cuatro programas biestables y histeresis, un "teacher" de perturbacion basado en scLDM.CD4 entrenado con Perturb-seq CRISPRi a escala genomica de celulas T CD4+ primarias, y un sistema de cotas certificadas con aritmetica entera de 128 bits, auditorias de punto flotante y 36 teoremas verificados en Lean 4.

El modelo contiene 688.664.041 parametros en formato safetensors (674,2M neuronales segun la model card) y se distribuye con licencia CC BY-NC 4.0 para los pesos, lo que restringe su uso a investigacion academica no comercial. Su interes actual reside en la combinacion de dinamica de sistemas, datos de celula unica y verificacion formal, un enfoque poco habitual frente a los modelos de lenguaje aplicados a biologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Atlas dinamico neuro-mecanicista (motor de sistema dinamico con capa neuronal de 674,2M de parametros y operadores de contraccion Banach) |
| Parametros totales | 688.664.041 (safetensors); 674,2M neuronales segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; el estado simulado es de 24.192-D + 16.384 pS/T + 17D mitocondrial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC BY-NC 4.0 (pesos y tablas derivadas de AlphaFold Kinome); codigo Python/C99 bajo MIT |
| Formato de pesos | safetensors |
| Dimension del estado intracelular | 24.192 + 16.384 pS/T + 17D mitocondrial |
| Tipos celulares | 135 linajes en 28 organos |
| Vias de muerte celular regulada | 9 |
| Version | 2.1 (aditiva sobre 2.0) |
| Release gates | 29/29 |
| Tamano del repo | 4,3 GB |

## Arquitectura y entrenamiento

El modelo no sigue la arquitectura transformer convencional. Se describe como un atlas dinamico neuro-mecanicista con un motor de sistema dinamico que modela la homeostasia celular mediante contraccion de Banach en un unico atractor de reposo. Sobre esa base, la version 2.1 introduce una capa de memoria alostatica con cuatro programas biestables dotados de histeresis (transicion melanocitica a mesenquimal, memoria post-hipoxica, inmunidad innata entrenada y estado estable de agotamiento de celulas T), con un reloj circadiano opcional que anade variabilidad ritmica. El motor v2.1 sin entradas nuevas es bit-identico al v2.0 (diferencia absoluta maxima de 0.0 sobre 12 horas simuladas para los 135 tipos celulares).

Los datos de entrenamiento combinan Tabula Sapiens 2.0 (transcriptomica de celula unica), fosfoproteomica del kinoma derivada de AlphaFold (sitios pS/T), y para el teacher de perturbacion, scLDM.CD4, un modelo de difusion latente entrenado con Perturb-seq CRISPRi a escala genomica de celulas T CD4+ primarias humanas. La innovacion tecnica mas destacable es el sistema de cotas certificadas: certificados enteros exactos de 128 bits de contraccion multi-paso, analisis de no-normalidad del operador de senalizacion, auditoria de frontera de pools conservados, sonda de entorno de punto flotante y 36 teoremas en Lean 4 sin `sorry` (axiomas: Quot.sound, propext). El operador de senalizacion W_ptm_v2 contrae en norma infinito (0,8378 por paso, 0,2633 en siete pasos) pero es fuertemente no normal (radio espectral 0,697, norma euclidea 4,657, desviacion de Henrici 0,980).

## Capacidades

- Simulacion de dinamica celular de 135 tipos celulares humanos en 28 organos a lo largo del tiempo simulado.
- Modelado de homeostasia y alostasia con memoria e histeresis (estados adaptados persistentes tras retirada del estimulo).
- Modelado de muerte celular regulada a traves de 9 vias.
- Fosfoproteomica del kinoma: representacion de 16.384 sitios pS/T fosforilados derivados de AlphaFold.
- Modelado mitocondrial en 17 dimensiones.
- Perturbacion in silico: knockdown contrafactual de reguladores mediante el teacher scLDM.CD4 (53 reguladores x 12 contextos de donante/tiempo, 31.104 celulas generadas).
- Verificacion formal de propiedades dinamicas mediante cotas certificadas y teoremas Lean 4.
- Simulacion multi-organo con acoplamiento a traves de Virtual Dish 3D (arquitectura padre).
- No soporta tool calling, function calling, agentes ni capacidades multilingues en el sentido de los modelos de lenguaje.

## Casos de uso

- Modelado de perturbacion in silico en celulas T CD4+: permite simular knockdown de 53 reguladores en 12 contextos de donante y tiempo para priorizar hipotesis antes de experimentos de Perturb-seq reales, con fidelidad de perfil control medida de 0,996-0,997.
- Investigacion en memoria alostatica y plasticidad celular: la capa de memoria con histeresis permite estudiar transiciones melanociticas a mesenquimales (AXL 0,003 a 0,255, MITF 0,141 a 0,117 tras 48 h de TGF-beta y 72 h de lavado) sin necesidad de repetir el cultivo.
- Farmacologia computacional: simulacion de respuestas a perturbaciones sostenidas y su persistencia tras retirada del farmaco, util para estudiar resistencia adaptativa.
- Sistemas de biologia de muerte celular regulada: exploracion de las 9 vias para identificar puntos de intervencion en modelos de enfermedad.
- Estudio de inmunidad innata entrenada y agotamiento de celulas T: los programas biestables permiten simular estados estables de agotamiento relevantes para inmunoterapia.
- Docencia e investigacion en sistemas biologicos dinamicos: el motor con cotas certificadas y pruebas Lean 4 sirve como material verificable para cursos de biologia de sistemas y verificacion formal.
- Simulacion multi-organo en Virtual Dish 3D: integracion de los 135 linajes en un entorno 3D para estudiar interacciones entre tejidos y organos a nivel de senalizacion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Fidelidad de perfil control Rest | 0,996 |
| Fidelidad de perfil control Stim48hr | 0,997 |
| Fidelidad de perfil control Stim8hr | 0,995 |
| Knockdown on-target | 21/25 |
| Memoria variable (melanocito, 48 h TGF-beta + 72 h lavado) | 1,00000 |
| Histeresis en caja de parametros +/-25 % | 128/128 esquinas |
| Max row sums de abs(N) (exacto) | 54.860 / 54.903 / 54.871 (tope 55.705) |
| Norma infinito de W_ptm^7 (exacta) | <= 0,2633 |
| Teoremas Lean 4 | 36, 0 sorry |
| Release gates | 29/29 |
| Diferencia maxima v2.1 vs v2.0 sin entrada nueva | 0.0 sobre 12 h en 135 tipos |

No se han publicado resultados de benchmarks comparables a MMLU, HumanEval o GSM8K en la informacion disponible, por tratarse de un modelo de biologia computacional y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 4,3 GB en safetensors, por lo que en fp32 los pesos rondarian 2,7 GB y en fp16 unos 1,4 GB, mas el estado dinamico de alta dimension (24.192 + 16.384 + 17 dimensiones) que domina el coste de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, una GPU consumer con 8 GB o mas seria suficiente para los pesos, pero el coste real depende del motor dinamico y del estado simulado.
- Cabe en GPU consumer: probablemente si para los pesos, pero no confirmado para el motor completo con 135 tipos celulares simulados en paralelo.
- Opciones de despliegue: el autor proporciona motores Python y C99 (`c99_engine/`), no vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / estado | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Homo-Cellularis 2.1 | 688,7M | Estado 24.192-D + 16.384 pS/T + 17D mito | Atlas dinamico celular con verificacion formal | CC BY-NC 4.0 (pesos) | Hugging Face |
| Virtual Dish 3D | no disponible | no disponible | Arquitectura padre de simulacion 3D | no disponible | Hugging Face (alexeysakhalin) |
| scLDM.CD4 | no disponible | no disponible | Modelo de difusion latente para Perturb-seq CD4+ | no disponible | Referenciado como teacher |
| CellGemma-E4B | no disponible | no disponible | Teacher pan-tejido | no disponible | Referenciado en model card |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion no validado clinicamente: no debe usarse para diagnostico, estratificacion de pacientes ni decisiones medicas.
- Licencia CC BY-NC 4.0 en pesos y tablas derivadas de AlphaFold Kinome: prohibido el uso comercial sin autorizacion; el codigo es MIT pero los pesos no.
- Estado de prototipo en desarrollo continuo: la model card lo declara explicitamente como research prototype.
- Sesgos y fidelidad biologica: la simulacion se apoya en Tabula Sapiens 2.0 y en un teacher de celulas T CD4+; la cobertura de tipos celulares y contextos de donante es limitada (53 reguladores x 12 contextos), lo que puede introducir sesgos de representacion.
- Riesgo de extrapolacion: las cotas certificadas garantizan estabilidad numerica del operador, no validez biologica fuera del rango de parametros auditado (caja +/-25 %).
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni agentes; su uso requiere el motor Python/C99 y conocimientos de biologia de sistemas.
- Idiomas no aplicables; la documentacion esta en ingles.
- Dependencia de datos externos (AlphaFold Kinome, Tabula Sapiens 2.0) con sus propias restricciones de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/alexeysakhalin/Homo-Cellularis
- Arquitectura padre Virtual Dish 3D: https://huggingface.co/alexeysakhalin/Virtual-Dish-3D
- Dataset Tabula Sapiens 2.0: https://huggingface.co/datasets/tabula-sapiens-2.0
- AlphaFold Kinome (Google DeepMind & EMBL-EBI): no disponible como enlace directo en la informacion proporcionada
- Repositorio de codigo: no disponible como enlace directo; el autor referencia `allostatic_living_engine_v21.py`, `scldm_cd4_tcell_teacher_v21.py`, `certified_bounds_v21.py`, `c99_engine/` y `lean/` dentro del repo
- Paper o blog: no disponible en la informacion proporcionada
