# grandiflorum/CPW-SMO

## Resumen

CPW-SMO es un checkpoint generativo para optimización de fuente y máscara (Source-Mask Optimization, SMO) en litografía computacional, publicado por el usuario grandiflorum en Hugging Face. No es un modelo de lenguaje: se trata de un generador de fuente común (*common source*) y máscaras condicionado por el objetivo (*target*), diseñado para el flujo de litografía óptica en fabricación de semiconductores.

El checkpoint incluye dos componentes empaquetados: un generador común de fuente y máscara, y un postprocesador de máscara denominado punto-refiner v2, junto con una configuración de refinamiento de máscara segura para SRAF (*SRAF-safe mask refinement*), que aplica guardas de densidad y de impresión sobre las ayudas de resolución sub-longitud de onda. La fuente común se genera en una representación suave de elemento óptico difractivo (DOE), lo que produce fuentes más suaves que una fuente de píxeles sin restricciones.

El paquete pesa 0,2 GB y contiene el fichero `results/CPW-SMO.pt` con pesos, configuración y métricas de evaluación. El propio autor publica resultados de test sobre seis grupos de evaluación (ICCAD-M, ICCAD-L y CHIP-1 a CHIP-4) con métricas EPE y CPW, lo que permite comparar su comportamiento en distintos conjuntos de diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador generativo condicionado por objetivo (target-conditioned) con cabeza de fuente prior y postprocesador de máscara embebido; arquitectura concreta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo multilingue; el modelo opera sobre máscaras y fuentes litográficas) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch `.pt` (`results/CPW-SMO.pt`) con `state_dict`, `config` y postprocesador embebido |

## Arquitectura y entrenamiento

La model card describe un generador generativo de fuente común y máscara condicionado por el objetivo. La fuente común se representa en el dominio de un elemento óptico difractivo suavizado (DOE), lo que impone regularidad espacial sobre la fuente y evita las fuentes de píxeles sin restricciones. La cabeza de fuente emplea un prior de fuente condicionado por el objetivo con una ganancia residual de 0,5.

El checkpoint incorpora además un postprocesador de máscara llamado punto-refiner v2 y una configuración de refinamiento de máscara segura para SRAF, que controla la densidad de las ayudas sub-resolución y actúa como guarda de impresión. No se han publicado detalles sobre el número de tokens, la composición del dataset, el número de parámetros ni si se empleó entrenamiento con refuerzo o preferencias. Tampoco se especifica el tipo de red (transformer, U-Net, difusión u otro).

## Capacidades

- Generación de fuente común condicionada por el objetivo de diseño, en representación DOE suavizada.
- Generación de máscaras a partir del objetivo, con ayudas SRAF.
- Postprocesado de máscara mediante el punto-refiner v2 embebido en el checkpoint.
- Refinamiento de máscara con guardas de seguridad SRAF (densidad y riesgo de impresión).
- Evaluación integrada: el checkpoint incluye métricas de evaluación estricta y de último objetivo en el campo `metrics`.
- Inferencia en un único paso (*single-infer checkpoint*), según la descripción del autor.
- No se documentan capacidades de tool calling, agentes, visión, audio ni generación de texto; no aplican a este dominio.

## Casos de uso

- Optimización de iluminación en un nodo litográfico: el modelo genera una fuente común suavizada en representación DOE a partir de un conjunto de objetivos, lo que permite sustituir una búsqueda manual de pupilas por una fuente generada y regularizada.
- Generación de máscaras con SRAF para un layout dado: el generador produce la máscara principal y las ayudas sub-resolución, y el refinamiento SRAF-safe controla la densidad de estas últimas, reduciendo el riesgo de impresión no deseada.
- Postprocesado de máscaras existentes: el punto-refiner v2 embebido permite refinar máscaras ya generadas sin reentrenar, integrándose como etapa final del flujo de corrección de proximidad óptica (OPC).
- Validación rápida de un flujo SMO en I+D: el checkpoint incluye métricas de evaluación EPE y CPW sobre los grupos ICCAD-M, ICCAD-L y CHIP-1 a CHIP-4, lo que facilita reproducir la comparativa del autor frente a otros métodos.
- Estudio comparativo de representaciones de fuente: al generar la fuente en el dominio DOE suavizado frente a una fuente de píxeles, el modelo sirve para analizar el compromiso entre suavidad de la fuente y fidelidad de la imagen simulada.
- Integración en pipelines de prototipado de litografía: el checkpoint único en formato `.pt` con configuración y postprocesador embebidos permite cargarlo en un script de evaluación y ejecutar inferencia de un solo paso sin dependencias de varios ficheros.
- Análisis de puntos críticos: las métricas EPE_mean_norm y EPE_mean_worst por grupo permiten identificar diseños donde el error de colocación de borde empeora y priorizar revisiones manuales.

## Benchmarks y rendimiento

Resultados de test publicados por el autor en la model card (métricas EPE normalizado medio, EPE normalizado en el peor caso y CPW, que se interpreta como número de casos aprobados sobre el total del conjunto):

| Grupo | EPE_mean_norm | EPE_mean_worst | CPW |
|---|---:|---:|---:|
| ICCAD-M | 1.475 | 1.925 | 41/49 |
| ICCAD-L | 1.650 | 2.700 | 43/49 |
| CHIP-1 | 1.425 | 2.250 | 38/49 |
| CHIP-2 | 1.350 | 2.600 | 37/49 |
| CHIP-3 | 1.575 | 2.150 | 39/49 |
| CHIP-4 | 1.275 | 2.325 | 37/49 |

No se han publicado resultados de benchmarks comparativos con otros modelos SMO en la información disponible, por lo que no es posible tabular una comparativa numérica con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,2 GB y el checkpoint único `results/CPW-SMO.pt` es el único artefacto pesado, lo que sugiere que el modelo puede cargarse en GPU de consumo, pero no se especifica el consumo real de memoria en la model card.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no confirmado por el autor; el tamaño del fichero (0,2 GB) indica que cabría en GPUs con 4-8 GB de VRAM, pero es una estimación no verificada.
- Opciones de despliegue: el formato es un checkpoint PyTorch `.pt`, por lo que la carga se realiza con PyTorch directamente. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores de inferencia (no aplican a este dominio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El repositorio no incluye referencias a métodos SMO alternativos con los que comparar parámetros, contexto, rendimiento o licencia, y la model card solo publica las métricas propias sobre los grupos ICCAD y CHIP.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CPW-SMO | No disponible | No aplica | EPE_mean_norm 1.275-1.650; CPW 37/49-43/49 | No disponible | Hugging Face y GitHub |
| Alternativas SMO | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se especifica la licencia del modelo ni de los pesos, por lo que no se puede determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue industrial.
- No se publican datos sobre sesgos, origen de los datasets de entrenamiento, número de parámetros ni proceso de entrenamiento.
- El autor advierte de que la fuente común se genera en representación DOE suavizada, por lo que no puede alcanzar la expresividad de una fuente de píxeles sin restricciones; en diseños que requieran fuentes muy localizadas esta restricción puede penalizar.
- El modelo está especializado en litografía computacional; no es un modelo de lenguaje y no debe emplearse para tareas de texto, código o razonamiento.
- Los resultados EPE_mean_worst en ICCAD-L (2.700) y CHIP-2 (2.600) son sensiblemente mayores que la media, lo que indica que el error en los peores casos empeora respecto a los valores medios de ICCAD-M o CHIP-4; conviene revisar esos diseños manualmente.
- El número de descargas (0) y de likes (1) en el momento de la consulta sugiere una validación comunitaria muy limitada del checkpoint.
- No se documentan requisitos de versiones de PyTorch, dependencias del postprocesador ni instrucciones de uso, lo que incrementa el riesgo de problemas de reproducción.
- No hay evidencia publicada de uso en producción ni de validación en nodos de fabricación comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/grandiflorum/CPW-SMO
- Repositorio GitHub citado en la model card: https://github.com/dw-hongquan/src
- Aviso: en la model card se hace referencia a ficheros de visualización (`assets/CHIP-2_illustration.png`, `assets/CHIP-2_common_source.png`, `assets/CHIP-2_masks.png`, `assets/CHIP-2_resists.png`, `assets/ICCAD-M_illustration.png`, `assets/ICCAD-M_common_source.png`, `assets/ICCAD-M_masks.png`, `assets/ICCAD-M_resists.png`) que están disponibles en el propio repositorio de Hugging Face.
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
