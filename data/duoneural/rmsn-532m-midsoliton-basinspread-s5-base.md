# DuoNeural/RMSN-532M-MidSoliton-BasinSpread-s5-Base

## Resumen

RMSN-532M-MidSoliton-BasinSpread-s5-Base es un modelo de lenguaje de 532,2 millones de parametros desarrollado por DuoNeural Lab, construido sobre una arquitectura propietaria denominada Recurrent Momentum Soliton Network (RMSN). A diferencia de los transformers convencionales, RMSN es una red recurrente de tipo port-hamiltoniano con topologia de solitones discretos, en la que el exponente de Lyapunov se utiliza para monitorizar la fase topologica del sistema durante el entrenamiento.

Esta variante concreta forma parte de la documentacion de la wave107, un estudio sobre la estabilidad de las cuencas de atraccion (basins) en funcion del ancho de la capa oculta. La seed 5 documenta el comportamiento para D=1664, un regimen que el autor describe como de "cuenca globalmente atractiva": la mayoria de inicializaciones aleatorias convergen a una topologia cercana a la optima, con una dispersion de 1,3 puntos de Chain-of-Thought entre 5 seeds. En anchos superiores, como D=2048, el autor reporta cuencas "riddled" con dispersion de 2,87 puntos.

El modelo se publica como semilla de documentacion cientifica mas que como artefacto listo para produccion: no se especifican idiomas soportados, no hay pipeline declarado y el repositorio no incluye resultados de benchmarks estandar. Su interes actual radica en explorar alternativas recurrentes a la atencion cuadratica y en el estudio empirico de la estabilidad del entrenamiento en funcion de la anchura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrent Momentum Soliton Network (RMSN), recurrente port-hamiltoniana con topologia de solitones discretos |
| Parametros totales | 532,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch nativo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repositorio de 1,8 GB) |
| Dimension del modelo | D=1664, profundidad 16, 64 slots |
| Pasos de entrenamiento | 100.000 |
| Val loss | 4,5539 (perplejidad aproximada 95,0) |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

RMSN sustituye el bloque transformer por una recurrencia de momentum con formulacion port-hamiltoniana. En lugar de mantener un estado KV que crece con la secuencia, el modelo propaga un estado dinamico a traves de 16 capas con 64 slots y una dimension oculta de 1664. La topologia de solitones discretos actua como mecanismo de retencion de informacion, y el exponente de Lyapunov se emplea como diagnostico de la fase topologica del sistema. El autor remite a las publicaciones de DuoNeural para el detalle matematico, que no se incluye en la model card.

El entrenamiento se realizo durante 100.000 pasos, con una perdida de validacion final de 4,5539, equivalente a una perplejidad de aproximadamente 95,0. No se especifican el volumen de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La contribucion principal de esta publicacion no es el modelo en si, sino la documentacion de la dispersion entre seeds: para D=1664 el autor reporta una dispersion de 1,3 puntos de CoT a traves de 5 seeds, frente a 2,87 en D=2048, lo que sugiere un regimen de anchura con cuencas de atraccion mas amplias y entrenamiento mas reproducible.

## Capacidades

- Generacion de texto autoregresiva, segun la formulacion de modelo de lenguaje recurrente descrita en la model card.
- Razonamiento de tipo Chain-of-Thought: la metrica de dispersion entre seeds se mide en "CoT pts", lo que indica que el modelo se evalua en tareas de razonamiento encadenado.
- Modelado de secuencias con estado recurrente, potencialmente con coste de memoria constante respecto a la longitud de la secuencia.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Investigacion sobre arquitecturas recurrentes alternativas al transformer: el modelo sirve como punto de partida para reproducir el regimen D=1664 y comparar estabilidad de entrenamiento frente a anchos mayores como D=2048.
- Estudio de estabilidad de inicializacion: con 5 seeds documentadas y una dispersion de 1,3 puntos de CoT, es util para analizar la sensibilidad del entrenamiento a la semilla en arquitecturas port-hamiltonianas.
- Experimentos de modelado de lenguaje a escala media: con 532 M de parametros y una perplejidad de validacion de 95,0, permite prototipar tecnicas de evaluacion en entornos con recursos limitados.
- Analisis de dinamica topologica: el seguimiento del exponente de Lyapunov durante el entrenamiento puede emplearse para estudiar transiciones de fase en redes recurrentes.
- Baseline para comparativas de eficiencia: su naturaleza recurrente permite medir coste de memoria y latencia frente a transformers de tamano similar en secuencias largas.
- Reproduccion cientifica: al estar liberado bajo Apache 2.0 y con pesos PyTorch, facilita la verificacion de los resultados de la wave107 por parte de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion de 4,5539 (perplejidad aproximada 95,0) tras 100.000 pasos de entrenamiento, junto con la dispersion de 1,3 puntos de CoT entre 5 seeds para D=1664.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 2,1 GB solo para pesos, mas estado recurrente y activaciones.
- VRAM estimada en FP16/BF16: en torno a 1,1 GB para pesos, con margen adicional para el estado de 64 slots y las activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; una RTX 3060, RTX 4060 o superior es suficiente para inferencia en precision media.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna con 6 GB o mas.
- Opciones de despliegue: al ser una arquitectura propietaria fuera de las librerias estandar, no hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI; el despliegue requiere cargar los pesos con PyTorch y el codigo del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Benchmarks publicos |
|---|---|---|---|---|---|
| RMSN-532M-MidSoliton-BasinSpread-s5-Base | 532,2 M | no disponible | RMSN recurrente port-hamiltoniana | Apache 2.0 | no disponibles |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Transformer denso | Apache 2.0 | si (MMLU, GSM8K, HumanEval) |
| SmolLM2-360M | 362 M | 8.192 tokens | Transformer denso | Apache 2.0 | si |
| Amber-558M | 558 M | 2.048 tokens | Transformer denso | Apache 2.0 | si |

La comparativa es estructural: los tres modelos transformer de referencia cuentan con ecosistema de despliegue maduro (llama.cpp, vLLM, Ollama) y evaluaciones publicas, mientras que RMSN carece de ambos. La ventaja teorica de RMSN reside en el coste de memoria constante de su estado recurrente frente al crecimiento cuadratico de la atencion, pero no hay mediciones publicadas que lo cuantifiquen.

## Limitaciones y advertencias

- Perplejidad de validacion elevada (aproximadamente 95,0), muy por encima de lo esperable en modelos transformer de tamano similar entrenados con corpus extensos; su calidad de generacion es probablemente limitada.
- Ausencia total de benchmarks estandar (MMLU, HumanEval, GSM8K), lo que impide evaluar su utilidad real frente a alternativas.
- Idiomas soportados no declarados: no hay garantia de competencia en castellano ni en ningun otro idioma concreto.
- Longitud de contexto no especificada, lo que impide planificar su uso en tareas de contexto largo.
- Sin soporte conocido en frameworks de inferencia estandar; el despliegue exige codigo propio y conocimiento de la arquitectura RMSN.
- Riesgo de alucinacion no evaluado por el autor.
- Sesgos conocidos no documentados.
- El modelo se presenta como semilla de documentacion cientifica (seed 5 de un estudio de cuencas), no como artefacto orientado a produccion.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion hace desaconsejable su uso en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-532M-MidSoliton-BasinSpread-s5-Base
- Papers de DuoNeural sobre RMSN: no disponible (la model card remite a ellos sin enlace)
- Repositorio de codigo: no disponible
- Demo: no disponible
