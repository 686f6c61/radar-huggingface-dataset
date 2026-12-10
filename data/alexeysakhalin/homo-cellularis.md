# alexeysakhalin/Homo-Cellularis

## Resumen

Homo-Cellularis es un prototipo de investigacion en biologia computacional que transforma el mapa transcriptomico estatico del cuerpo humano (Tabula Sapiens 2.0, con 1.136.218 celulas individuales de 28 organos) en 135 "gemelos celulares" continuos en el tiempo. Lo desarrolla Alexey Petukhov como extension de su arquitectura previa Virtual Dish 3D, y se distribuye como un motor de ejecucion autonomo (`HomoCellularisLivingEngine`) que permite simular celulas humanas vivas respondiendo en tiempo real a citoquinas, estres metabolico, farmacos de molecula pequena y knockouts genicos.

El modelo no es un LLM al uso: es un sistema dinamico neuro-mecanicista con 673,5 millones de parametros neuronales (4.989.224 por tipo celular, sin comparticion de pesos entre linajes) que combina un espacio de estado intracelular de 24.192 dimensiones (20.032 mRNA codificantes HGNC, 4.096 proteinas PTM y 64 metabolitos) con un motor de bioenergetica mitocondrial en C99 de 17 dimensiones. La innovacion central es la homeostasis de Banach diadica, que garantiza contractividad (norma infinito menor que 1) y evita la deriva fenotipica tipica de los modelos autorregresivos al iterar en el tiempo.

Es relevante ahora porque propone un puente entre los modelos fundacionales de celula unica estaticos (Geneformer, scGPT, GEARS) y la simulacion fisiologica multi-organo, con invariantes matematicos verificados en Lean 4 y una licencia Apache 2.0 permisiva. Su estado es de prototipo de investigacion, no validado para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema dinamico neuro-mecanicista con backbone de grafo dirigido y firmado; operadores contractivos diadicos (Banach) sobre estado intracelular |
| Parametros totales | 673.545.240 (673,5 M) neuronales + 11,71 M en buffers homeostaticos y CSR |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de estado dinamico, no de secuencia) |
| Tipos de cuantizacion | Pesos neuronales en safetensors; operadores diadicos cuantizados a racionales con denominador 2^16; motor mitocondrial en binary64 (float64) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,4 GB), con runtime en PyTorch y C99 |

## Arquitectura y entrenamiento

La arquitectura combina tres capas. En primer lugar, un espacio de estado intracelular de 24.192 dimensiones que integra 20.032 mRNA codificantes canonicos HGNC, 4.096 proteinas activas de senalizacion y modificacion postraduccional (PTM) y 64 metabolitos conservados en 32 pares. En segundo lugar, un motor de bioenergetica mitocondrial de 17 dimensiones implementado en C99 con precision binary64, que modela potencial de membrana, ratios ATP/ADP/AMP, NADH/NAD+, CoQH2/CoQ, la ruta DHODH a UMP, GSH/GSSG y ROS mitocondrial. En tercer lugar, un backbone de grafo mecanistico con 109.640 aristas dirigidas y firmadas: 48.400 de factores de transcripcion a RNA (CollecTRI y DoRothEA), 50.138 de PTM y enzima-sustrato (OmniPath) y estequiometria de Human-GEM y MitoCarta3.0.

El entrenamiento usa como profesor de perturbacion a CellGemma-E4B (google/cellgemma-e4b, BF16) sobre 3.240 perturbaciones especificas de linaje (citoquinas, farmacos, estres metabolico y factores de transcripcion), filtradas por cromatina abierta y aristas fisicas. La innovacion tecnica clave es la homeostasis de Banach diadica: cada fila de los operadores W_RNA (20.032 x 20.032) y W_PTM (4.096 x 4.096) se cuantiza a racionales diadicos con denominador 2^16, garantizando norma infinito acotada (55705/65536 < 1) y por tanto contractividad. Esto asegura homeostasis en reposo exacta, fuga nula de cromatina silenciosa (0,0), techo traduccional (0 <= PTM <= mRNA) y error de conservacion de moieties inferior a 10^-14 en binary64 y a 10^-7 en la capa FP32.

## Capacidades

- Simulacion de 135 tipos celulares humanos (parenquimales, epiteliales, inmunes, hematopoyeticos, vasculares, estromales y neurales) con al menos 200 celulas medidas por linaje.
- Evolucion temporal continua de celulas individuales en respuesta a perturbaciones externas (citoquinas, farmacos, estres metabolico).
- Modelado de knockout genico simple y multiple.
- Seguimiento de estados postraduccionales de proteinas y senalizacion celular.
- Simulacion de bioenergetica mitocondrial con conservacion estequiometrica de metabolitos.
- Prediccion de respuestas a farmacos de molecula pequena en contexto de toxicidad off-tumor.
- Ejecucion en Python, PyTorch o C99 mediante el motor `HomoCellularisLivingEngine`.
- No dispone de tool calling, function calling, capacidades de agente, thinking mode, vision ni audio: no es un modelo de lenguaje.

## Casos de uso

- Toxicologia off-tumor in silico: simular la respuesta de los 135 linajes celulares a un farmaco candidato para identificar tejidos en riesgo antes de ensayos preclinicos, aprovechando el modelado de perturbaciones farmacologicas por linaje.
- Estudio de estres metabolico y disfuncion mitocondrial: usar el motor de bioenergetica de 17 dimensiones para explorar como variaciones en NADH/NAD+, ROS o el ratio GSH/GSSG afectan a la viabilidad celular en distintos organos.
- Interrogacion de mecanismos de knockout: evaluar el efecto de eliminar uno o varios genes sobre el estado transcriptomico y proteico simulado, con garantia de conservacion de masa bioquimica.
- Modelado de microambiente tumoral: extender el atlas como base para simulaciones de tejido que combinen linajes estromales, vasculares e inmunes en el entorno del tumor.
- Simulacion de respuesta a citoquinas en contextos inflamatorios: estudiar como distintas poblaciones inmunes reaccionan a senales pro- y antiinflamatorias de forma temporalmente coherente.
- Investigacion en biologia de sistemas: usar el grafo mecanistico de 109.640 aristas como banco de pruebas para hipotesis de regulacion transcripcional y senalizacion.
- Docencia y prototipado de modelos de celula virtual: el runtime autonomo en Python permite experimentar con homeostasis contractiva y dinamicas celulares sin infraestructura especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta invariantes matematicos (contractividad de Banach, error de moieties inferior a 10^-14 en binary64, fuga de cromatina nula) pero no compara con Geneformer, scGPT, GEARS ni CellGemma en metricas estandar de prediccion de perturbaciones.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,4 GB en safetensors; con 673,5 M de parametros neuronales, la inferencia en FP32 requiere aproximadamente 2,7 GB solo para pesos, mas el estado intracelular de 24.192 dimensiones por celula simulada.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para un numero reducido de celulas; para simulaciones de poblaciones grandes se recomiendan A100 o H100 por memoria y ancho de banda.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes.
- Opciones de despliegue: ejecucion directa en Python y PyTorch mediante `HomoCellularisLivingEngine`; el motor mitocondrial puede compilarse en C99. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Homo-Cellularis | 673,5 M neuronales | Dinamica celular continua con invariantes fisicos | No aplica | Apache 2.0 | Hugging Face |
| Geneformer | No disponible | Encoder estatico de celula unica | No disponible | No disponible | Hugging Face |
| scGPT | No disponible | Modelo fundacional generativo de celula unica | No disponible | No disponible | Hugging Face |
| GEARS | No disponible | Prediccion de perturbaciones unicas | No disponible | No disponible | GitHub |

La diferencia principal frente a Geneformer, scGPT y GEARS es que estos son codificadores de instantaneas o predictores de punto final, mientras que Homo-Cellularis define un eje temporal continuo con conservacion bioquimica y estados postraduccionales explicitos. No se dispone de comparaciones cuantitativas de rendimiento entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo de investigacion activo: no validado, no autorizado ni destinado a diagnostico clinico, estratificacion de pacientes ni decision medica.
- No es un modelo de lenguaje: carece de generacion de texto, razonamiento general, codigo, vision o audio.
- Los resultados dependen de la calidad y cobertura de Tabula Sapiens 2.0 y de los grafos previos (CollecTRI, DoRothEA, OmniPath, Human-GEM, MitoCarta3.0); sesgos en estas fuentes se propagan al modelo.
- El profesor de perturbacion es CellGemma-E4B, por lo que las respuestas aprendidas heredan las limitaciones de ese modelo en las 3.240 perturbaciones cubiertas.
- Solo cubre 135 linajes con al menos 200 celulas medidas; tipos celulares raros o mal representados en el atlas quedan fuera.
- La validacion experimental es exclusivamente in silico; no se reportan comparaciones con datos de validacion wet-lab en la model card.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el estado de prototipo no clínico desaconseja cualquier aplicacion en produccion sanitaria.
- No se documentan idiomas ni capacidades multilingues por no aplicar a su dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexeysakhalin/Homo-Cellularis
- Arquitectura padre Virtual Dish 3D: https://huggingface.co/alexeysakhalin/Virtual-Dish-3D
- CellGemma-E4B (profesor de perturbacion): https://huggingface.co/google/cellgemma-e4b
