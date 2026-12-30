# grandiflorum/CPW-SMO

## Resumen

CPW-SMO es un modelo generativo de un solo paso para optimización conjunta de fuente y máscara (source-mask optimization, SMO) en litografía computacional, publicado por el autor grandiflorum en Hugging Face y con código disponible en GitHub. El problema que aborda es el de la corrección de patrones litográficos en fabricación de semiconductores: dado un patrón objetivo, el modelo genera de forma directa (single-step) la máscara y la fuente de iluminación comunes, sustituyendo los bucles iterativos clásicos de optimización inversa (ILT/SMO) por una inferencia generativa.

El repositorio ocupa aproximadamente 0,1 GB y el modelo se distribuye como un fichero de pesos PyTorch (`results/CPW-SMO-single-step.pt`). No se dispone de información sobre arquitectura, número de parámetros, longitud de contexto, cuantizaciones, idiomas ni licencia, ya que la model card no los documenta. Es relevante ahora porque propone una aproximación generativa de un paso a un problema históricamente costoso en tiempo de cómputo dentro del flujo de diseño de circuitos integrados.

La evaluación publicada se centra en métricas específicas del dominio litográfico (EPE y CPW) sobre los conjuntos ICCAD-M, ICCAD-L y CHIP-1 a CHIP-4, sin benchmarks de NLP ni de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | fichero PyTorch `.pt` (`results/CPW-SMO-single-step.pt`) |
| Tamano del repositorio | 0,1 GB |
| Pipeline de Hugging Face | no disponible |
| Dominio | litografia computacional, source-mask optimization (CPW-SMO) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un modelo generativo de "un solo paso" (single-step) para CPW-SMO. La model card no detalla el tipo de red (transformer, U-Net, modelo de difusión u otro), el número de parámetros, los datos de entrenamiento ni si se emplearon técnicas de ajuste como RLHF o DPO.

Tampoco se documentan innovaciones técnicas concretas más allá de la propia formulación de un solo paso: el modelo genera conjuntamente la fuente común y las máscaras a partir del objetivo, lo que evita la optimización iterativa tradicional. Los resultados se presentan mediante métricas de error de colocación de borde (EPE) y de proceso de ventana común (CPW).

## Capacidades

- Generación de máscaras litográficas a partir de un patrón objetivo en un único paso de inferencia.
- Generación de una fuente de iluminación común (common source) asociada al conjunto de patrones.
- Evaluación sobre patrones curvilíneos (CurvILT) y patrones de tipo CHIP.
- Producción de resistes simulados como salida intermedia para la evaluación.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni multilingüismo.
- No se documenta soporte de tool calling, agentes ni modo thinking.

## Casos de uso

- Optimización de máscaras en flujo de litografía computacional: el modelo genera la máscara corregida en un solo paso a partir del patrón objetivo, reduciendo el número de iteraciones respecto a los métodos iterativos de ILT/SMO.
- Co-optimización de fuente y máscara: produce una fuente de iluminación común y las máscaras asociadas de forma conjunta, lo que resulta útil cuando se procesa un conjunto de patrones con la misma fuente.
- Prototipado rápido en investigación de litografía: con un repositorio de 0,1 GB y pesos en `.pt`, permite evaluar hipótesis sobre SMO generativo sin infraestructura de optimización iterativa.
- Evaluación comparativa sobre ICCAD-M, ICCAD-L y CHIP-1 a CHIP-4: los resultados publicados (EPE y CPW) permiten usar el modelo como referencia en experimentos de reproducción.
- Análisis de patrones curvilíneos: la model card muestra máscaras para objetivos CurvILT, por lo que es aplicable a la corrección de patrones curvilíneos.
- Generación de resistes simulados para inspección visual: las visualizaciones de resistes permiten validar cualitativamente el resultado antes de pasar a simulación física completa.

## Benchmarks y rendimiento

Resultados publicados en la model card (métricas de dominio litográfico):

| Grupo | EPE_mean_norm | EPE_mean_worst | CPW |
|---|---:|---:|---:|
| ICCAD-M | 1.275 | 2.000 | 41/49 |
| ICCAD-L | 1.375 | 2.225 | 43/49 |
| CHIP-1 | 1.325 | 2.075 | 43/49 |
| CHIP-2 | 1.225 | 1.775 | 41/49 |
| CHIP-3 | 1.275 | 1.675 | 39/49 |
| CHIP-4 | 1.500 | 1.925 | 39/49 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se incluyen comparaciones numéricas con métodos de referencia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de pesos ocupa 0,1 GB, pero no se especifica el consumo en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos se distribuyen en formato PyTorch `.pt`, por lo que la inferencia se realizaría con PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CPW-SMO (grandiflorum) | no disponible | no disponible | EPE y CPW en ICCAD y CHIP (ver tabla) | no disponible | Hugging Face y GitHub |
| Alternativas SMO/ILT | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni procedencia de los datasets, por lo que no es posible evaluar sesgos de dominio.
- No hay información sobre la tasa de alucinación ni sobre la fidelidad de las máscaras generadas fuera de los conjuntos evaluados.
- Los resultados publicados se limitan a ICCAD-M, ICCAD-L y CHIP-1 a CHIP-4; no hay evidencia de generalización a otros nodos tecnológicos o patrones.
- La licencia no está especificada, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de integrarlo en producción.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no es de lenguaje.
- Al ser un modelo de un solo paso, no se reporta comparación con métodos iterativos; conviene validar el EPE y el CPW en el flujo de producción concreto antes de sustituir herramientas establecidas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/grandiflorum/CPW-SMO
- GitHub: https://github.com/grandiflorum/CPW-SMO
- Pesos: `results/CPW-SMO-single-step.pt` (referenciado en la model card)
- Visualizaciones: `assets/CHIP-2_illustration.png`, `assets/CHIP-2_common_source.png`, `assets/CHIP-2_masks.png`, `assets/CHIP-2_resists.png`, `assets/ICCAD-M_illustration.png`, `assets/ICCAD-M_common_source.png`, `assets/ICCAD-M_masks.png`, `assets/ICCAD-M_resists.png`
