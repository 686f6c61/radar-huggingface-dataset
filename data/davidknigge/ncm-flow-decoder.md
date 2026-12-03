# davidknigge/ncm-flow-decoder

## Resumen

Flow decoders for NCM's intermediate levels es un conjunto de decodificadores experimentales publicados por David Knigge (davidknigge) que acompañan a una entrada de blog sobre el contenido de los niveles intermedios del modelo NCM (Neural Context Model). No se trata de un modelo de lenguaje generativo autocontenido, sino de un paquete de cabezas decodificadoras entrenadas para leer el latente acumulado de un tokenizador NCM congelado (hazyresearch/ncm-checkpoints) tras cualquier nivel de la jerarquía. El repositorio incluye ocho variantes organizadas por conjunto de datos y por estrategia de decodificación.

Cada variante se entrena sobre un corpus distinto (TinyStories, LM1B, XSum, WMT14 De-En y Sudoku difícil) y con una estrategia de decodificación diferente: difusión enmascarada o autorregresiva, y con códigos de entrada limpios o corrompidos durante el entrenamiento. Esta matriz de configuraciones permite estudiar cómo la información del latente jerárquico se puede reconstruir en texto bajo distintas condiciones de ruido y de tarea.

La relevancia del artefacto es fundamentalmente de investigación: sirve para analizar la interpretabilidad y la estructura de representaciones de NCM, no para desplegar un asistente conversacional. El tamaño del repositorio (3,1 GB) corresponde a los pesos `final.pt` de las ocho variantes, en formato PyTorch nativo, no en safetensors ni GGUF, y requiere el código del repositorio de GitHub y los checkpoints del tokenizador original para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificadores de flujo (masked diffusion y autoregressive) sobre latente de un tokenizador NCM congelado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `final.pt`, sin versiones cuantizadas) |
| Idiomas soportados | no disponible en la model card; los datasets de entrenamiento incluyen ingles (TinyStories, LM1B, XSum) y aleman-ingles (WMT14 De-En) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (EMA de pesos, paso de entrenamiento y argumentos de entrenamiento en `final.pt`) |

## Arquitectura y entrenamiento

El artefacto no es un transformer monolítico, sino un conjunto de decodificadores que operan sobre el latente acumulado producido por un tokenizador NCM congelado (hazyresearch/ncm-checkpoints). Cada decodificador lee ese latente tras cualquier nivel de la jerarquía y lo transforma en texto. Se incluyen dos familias de decodificación: difusión enmascarada (masked diffusion) y autorregresiva (autoregressive). La variante `ts-ar` es la única autorregresiva; el resto son de difusión enmascarada.

El entrenamiento varía en dos ejes. El primero es el corpus: TinyStories (50k pasos), LM1B (100k pasos), XSum (50k pasos), WMT14 De-En (50k pasos) y Sudoku difícil (40k pasos). El segundo es el régimen de entrada: en las variantes "clean" los códigos de entrada son limpios, mientras que en las variantes "corrupted" una fracción de los códigos se sustituye por códigos aleatorios, con una tasa que decae desde 0,9 en el primer nivel hasta 0,1 en el último. Este esquema de corrupción progresiva es la innovación técnica central: obliga al decodificador a reconstruir información a partir de representaciones parcialmente degradadas en distintos niveles de la jerarquía.

## Capacidades

- Reconstrucción de texto a partir del latente acumulado de un tokenizador NCM congelado, en cualquier nivel de la jerarquía.
- Decodificación mediante difusión enmascarada (siete variantes) y autorregresiva (una variante, `ts-ar`).
- Robustez a códigos de entrada corrompidos en las variantes entrenadas con corrupción progresiva (0,9 a 0,1).
- Generación de texto narrativo simple (TinyStories), modelado de lenguaje general (LM1B), resumen (XSum) y traducción alemán-inglés (WMT14 De-En).
- Resolución de Sudoku difícil como tarea de razonamiento estructurado.
- No soporta tool calling, function calling, agentes ni multi-step reasoning en el sentido de un LLM conversacional.
- No se documentan capacidades multilingües generales ni modo thinking, visión o audio.

## Casos de uso

- Investigación en interpretabilidad de tokenizadores jerárquicos: permite medir cuánta información textual se recupera del latente de NCM en cada nivel, comparando variantes clean frente a corrupted.
- Análisis de robustez frente a ruido en representaciones: las variantes con corrupción progresiva (0,9 a 0,1) sirven para estudiar la degradación de la reconstrucción a medida que se sustituyen códigos por aleatorios.
- Estudio comparativo de paradigmas de decodificación: la pareja `ts` (difusión enmascarada) y `ts-ar` (autorregresiva) sobre el mismo corpus permite comparar ambas estrategias con el mismo tokenizador congelado.
- Evaluación de resumen abstractivo sobre XSum: las variantes `xsum` y `xsum-clean` permiten analizar la calidad del resumen cuando el latente llega limpio o degradado.
- Traducción automática de alemán a inglés en entorno de investigación: las variantes `wmt14` y `wmt14-clean` sirven para estudiar la traducción desde representaciones latentes jerárquicas.
- Razonamiento estructurado sobre Sudoku difícil: la variante `sudoku-hard` permite evaluar si el decodificador reconstruye soluciones correctas a partir de latentes parcialmente corruptos.
- Reproducción de experimentos del blog: el comando de evaluación documentado (`python -m flow_decoder.evaluate --run runs/ts ...`) facilita replicar los resultados del autor con 512 muestras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 3,1 GB, pero corresponde a los ocho `final.pt` conjuntos, no a un único modelo en inferencia.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; al no publicarse el número de parámetros por variante, no se puede estimar si cabe en una RTX 4090 u otras GPU consumer.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI. El único camino soportado es el código del repositorio `github.com/david-knigge/ncm` (rama `flow-decoder`) mediante `python -m flow_decoder.evaluate`, que requiere descargar además el tokenizador (`hazyresearch/ncm-checkpoints`) y los datasets (`hazyresearch/ncm-datasets`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidknigge/ncm-flow-decoder | Decodificadores de flujo sobre latente NCM | no disponible | no disponible | MIT | Hugging Face (0 descargas) |
| hazyresearch/ncm-checkpoints | Tokenizador NCM congelado (dependencia) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Modelos de difusión de texto tipo masked diffusion | Generación por difusión | variable | variable | variable | no disponible |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: depende del tokenizador NCM congelado y del código del repositorio para funcionar; no se puede cargar con `transformers` de forma estándar.
- Los pesos están en formato PyTorch `.pt` con un layout específico que solo `flow_decoder` interpreta; no hay versiones en safetensors, GGUF ni cuantizaciones.
- El repositorio registra 0 descargas, por lo que no hay evidencia de uso comunitario ni de validación externa.
- La model card no documenta sesgos, tasas de alucinación ni evaluación de seguridad.
- Los idiomas soportados no se declaran explícitamente; el rendimiento fuera de los dominios de entrenamiento (TinyStories, LM1B, XSum, WMT14, Sudoku) es desconocido.
- El uso comercial está permitido por la licencia MIT, pero la dependencia del tokenizador `hazyresearch/ncm-checkpoints` puede tener su propia licencia, no verificada en la información disponible.
- Los datasets de entrenamiento son de investigación y de tamaño limitado (TinyStories, LM1B, XSum, WMT14), lo que restringe la generalización.
- No apto para producción conversacional, agentes ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/davidknigge/ncm-flow-decoder
- Blog del autor: https://davidmknigge.nl/blog/ncm-intermediate-levels/
- Código (rama flow-decoder): https://github.com/david-knigge/ncm/tree/flow-decoder/flow_decoder
- Tokenizador NCM: https://huggingface.co/hazyresearch/ncm-checkpoints
- Datasets NCM: https://huggingface.co/datasets/hazyresearch/ncm-datasets
