# frankmorales2020/new-sarvam-30b-topo-governed-cbp-multi

## Resumen

Este repositorio contiene un checkpoint derivado de `sarvamai/sarvam-30b`, un modelo de lenguaje de 30.000 millones de parametros, sobre el que el autor (frankmorales2020) ha aplicado una capa de gobernanza denominada Topological Continual Backpropagation (Topo-CBP). El objetivo declarado es eliminar el olvido catastrofico durante adaptaciones secuenciales a distintos dominios, preservando los pesos del modelo base mediante anclajes de coordenadas primas y constantes de atenuacion de Euler. El artefacto publicado es un fichero `certified_topological_best.pt` de aproximadamente 19,8 GB, no un conjunto de pesos en formato estandar.

La relevancia de la ficha es doble. Por un lado, documenta una propuesta metodologica de aprendizaje continuo (continual learning) aplicada a un modelo de gran tamano. Por otro, conviene advertir que el repositorio no incluye pesos en safetensors ni GGUF, no publica evaluaciones de benchmarks y la model card mezcla el modelo base con una capa de cabezas de clasificacion de tres tareas (A, B y C). Todo ello limita seriamente su uso directo en produccion.

La informacion disponible es escasa: cero descargas, cero likes, sin idiomas declarados y sin datos de rendimiento. Esta ficha se limita a reflejar lo que el autor publica, marcando como "no disponible" todo aquello que no aparece en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `sarvamai/sarvam-30b`); capa de gobernanza topologica y cabezas de clasificacion por tarea |
| Parametros totales | 30.000 millones (modelo base); parametros de la capa de gobernanza no disponibles |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion y computo en bfloat16 (segun el codigo de inferencia de la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `certified_topological_best.pt` (PyTorch); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `sarvamai/sarvam-30b`, cargado en cuantizacion 4-bit NF4 con computo en bfloat16. Sobre esa base se anade una "capa de gobernanza" que, segun el autor, protege los embeddings mediante anclajes de coordenadas primas y constantes de atenuacion de Euler (Lambda aproximado de 0,9785). El pipeline se enmarca en lo que el autor llama Topological Continual Backpropagation (Topo-CBP), dentro de una linea de trabajo sobre teoria espectral aritmetica y equilibrio estabilidad-plasticidad.

La estructura de tareas es multi-cabeza: se anaden tres clasificadores lineales (`classifier_A`, `classifier_B`, `classifier_C`) de 4096 dimensiones de entrada a 2 salidas, en bfloat16, que se activan segun la tarea seleccionada. El autor declara una verificacion de integridad con deriva maxima de pesos de 0,000000000000 y un hash certificado `f0e8a92d0309c066`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla si la capa de gobernanza modifica los pesos del transformer o solo anade cabezas.

## Capacidades

- Generacion de texto mediante el modelo base `sarvamai/sarvam-30b` (la model card no detalla capacidades especificas del base).
- Clasificacion binaria por tarea mediante tres cabezas especializadas (A, B y C) sobre el ultimo estado oculto.
- Conmutacion explicita de tarea en inferencia mediante `switch_task('A' | 'B' | 'C')`.
- Verificacion de la cabeza activa mediante `verify_active_head(expected_task)`.
- Aprendizaje continuo secuencial con preservacion declarada de los pesos previos (deriva cero certificada).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en aprendizaje continuo: el checkpoint sirve como referencia reproducible para estudiar como se comporta una capa de gobernanza topologica al adaptar secuencialmente un modelo de 30.000 millones de parametros a dominios A, B y C.
- Clasificacion binaria de dominio especifico: las cabezas A, B y C permiten tareas de si/no sobre el ultimo estado oculto, utiles para filtrado o enrutamiento dentro de un pipeline mayor.
- Experimentos de estabilidad-plasticidad: comparar la deriva de pesos declarada (cero) frente a fine-tuning convencional para medir olvido catastrofico en entornos controlados.
- Reproduccion academica: el notebook enlazado en GitHub permite replicar el pipeline de entrenamiento y verificacion en un entorno Colab con GPU de 22 GB.
- Prototipado de gobernanza de modelos base: la metodologia de anclajes primos puede probarse sobre otros modelos abiertos antes de llevarla a produccion.
- Docencia y divulgacion: los dos articulos de Medium enlazados acompanan al codigo y sirven para explicar el concepto de aprendizaje continuo con un caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta dos metricas de integridad internas (deriva maxima de pesos y hash certificado), no comparables con MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el codigo de la model card fija `max_memory={0: "22GB", "cpu": "30GB"}` con carga 4-bit NF4, lo que sugiere que el modelo base cuantizado cabe en una GPU de 22-24 GB con desbordamiento a CPU.
- GPU recomendadas: no disponibles de forma explicita; por el limite de memoria del ejemplo, una RTX 3090 o RTX 4090 (24 GB) seria el minimo practico para el base en 4 bits. Para precision completa se requeririan A100 80 GB o H100.
- Cabe en GPU de consumo: si, en 4-bit NF4 sobre GPU de 24 GB, segun la configuracion del ejemplo.
- Opciones de despliegue: el ejemplo usa `transformers` con `BitsAndBytesConfig`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El formato `.pt` dificulta el uso directo con servidores de inferencia estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato de pesos | Benchmarks publicados |
|---|---|---|---|---|---|
| new-sarvam-30b-topo-governed-cbp-multi | 30.000 M | no disponible | Apache 2.0 | `.pt` | no |
| sarvamai/sarvam-30b (base) | 30.000 M | no disponible | no disponible en esta ficha | safetensors (habitual) | no disponible en esta ficha |
| Alternativas de 30B abiertas (p. ej. familia Qwen o Llama) | ~30.000 M | variable | variable | safetensors, GGUF | si, habitualmente |

La comparativa con alternativas de la misma categoria no puede completarse con rigor porque la informacion proporcionada no incluye datos del modelo base ni de terceros. Se indica "no disponible" para los campos que no constan.

## Limitaciones y advertencias

- No se publican pesos en safetensors ni GGUF; el unico artefacto es un `.pt` que requiere cargar el modelo base por separado, lo que complica la reproducibilidad y el despliegue.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.
- No hay benchmarks publicados; las afirmaciones de "eliminacion completa del olvido catastrofico" no estan respaldadas por evaluaciones independientes en la informacion disponible.
- La model card mezcla generacion de texto con cabezas de clasificacion binaria; el pipeline declarado como `text-generation` no coincide con la arquitectura `TaskAwareModel` del ejemplo, que devuelve logits de clasificacion.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar la licencia del modelo base `sarvamai/sarvam-30b` antes de un uso comercial.
- No se declaran idiomas soportados, sesgos conocidos ni riesgos de alucinacion; al ser un derivado de un modelo base, hereda los sesgos de este, que no se documentan.
- El uso de `trust_remote_code=True` en el ejemplo implica ejecutar codigo del repositorio; debe auditarse antes de usarlo en produccion.
- La fecha de creacion del repositorio (2026-10-20) es posterior a la fecha actual de referencia habitual; conviene verificar la vigencia del artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/frankmorales2020/new-sarvam-30b-topo-governed-cbp-multi
- Modelo base: https://huggingface.co/sarvamai/sarvam-30b
- Codigo (notebook): https://github.com/frank-morales2020/AST/blob/main/new_topo_cbp_sarvam_30b.ipynb
- Articulo 1 (Medium): https://medium.com/ai-simplified-in-plain-english/the-architecture-of-permanence-a-technical-report-on-the-topo-cbp-training-and-deployment-pipeline-ba3dadf5551e
- Articulo 2 (Medium): https://medium.com/@frankmorales_91352/engineering-the-architecture-of-permanence-a-hands-on-tutorial-on-topological-continual-b3f22f99b24c
