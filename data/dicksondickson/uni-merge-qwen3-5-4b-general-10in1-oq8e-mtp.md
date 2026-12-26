# dicksondickson/Uni-Merge-Qwen3.5-4B-General-10in1-oQ8e-mtp

## Resumen

Uni-Merge-Qwen3.5-4B-General-10in1-oQ8e-mtp es una cuantizacion de 8 bits del modelo inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1, publicada por el usuario dicksondickson. El checkpoint original se enmarca en la familia Qwen 3.5 y tiene aproximadamente 4.000 millones de parametros, segun indica su denominacion. El problema que resuelve esta variante concreta es el de ofrecer un artefacto listo para inferencia en Apple Silicon con pesos reducidos y compatibles con el runtime oMLX.

La cuantizacion se ha generado con oMLX 0.8.9 aplicando imatrix, un metodo que calibra el error de cuantizacion por capas. Ademas, los tensores mas sensibles se han dejado en bf16, lo que limita la perdida de calidad pero restringe su uso a chips Apple M3 o posteriores. El repositorio ocupa 5,3 GB y no registra descargas ni mas de un like en el momento de redactar esta ficha.

Es relevante ahora porque permite ejecutar un modelo de la familia Qwen 3.5 en portatiles y equipos de sobremesa con chip Apple M3 o superior mediante un runtime nativo (oMLX), sin necesidad de GPU dedicada y con un formato pensado para el ecosistema MLX. La ficha describe el checkpoint cuantizado; los detalles de entrenamiento, arquitectura interna y benchmarks del modelo base no se han publicado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (segun nombre y tags del modelo base); detalles internos no disponibles |
| Parametros totales | Aproximadamente 4.000 millones, segun la denominacion "4B" del modelo base; recuento exacto no verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (oQ8e) con imatrix; tensores sensibles en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX); bf16 en tensores sensibles; tamano del repo 5,3 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1, cuyo nombre sugiere un proceso de model merging "10in1" sobre una base Qwen 3.5 de 4.000 millones de parametros. La model card no documenta la arquitectura interna (posible uso de atencion lineal, decodificacion especulativa o variantes hibridas), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplico RLHF o DPO.

El proceso de cuantizacion concreto ha sido: oMLX 0.8.9 con imatrix activado para calcular el impacto de cuantizacion por capa, manteniendo en bf16 los tensores identificados como importantes. La etiqueta "mtp" del nombre sugiere soporte de multi-token prediction, pero la model card no lo documenta; no se confirma como innovacion tecnica del checkpoint.

## Capacidades

No se documentan capacidades especificas en la model card; las capacidades se infieren del modelo base Qwen 3.5 e inclusionAI, citadas en los tags, sin confirmacion publicada en el repositorio:

- Generacion de texto y razonamiento general (segun familia Qwen 3.5; no verificado)
- Generacion de codigo y matematicas (segun familia Qwen 3.5; no verificado)
- Soporte multilingue (idiomas no disponibles)
- Soporte de tool calling y agentes (no disponible)
- Modo de razonamiento con etiquetas think (no disponible)
- Capacidades de vision, audio u otras modalidades (no disponible)

## Casos de uso

- Asistente local en equipo Apple Silicon: el checkpoint se ejecuta via oMLX en chips M3 o superiores, lo que permite un asistente de texto en local sin GPU dedicada, aunque el rendimiento real no esta publicado.
- Prototipado de aplicaciones LLM en macOS: el formato MLX y safetensors reduce la configuracion necesaria para integraciones en Swift o Python con MLX.
- Evaluacion comparativa de cuantizacion: util para estudiar la perdida de calidad de una cuantizacion 8 bits con imatrix frente al modelo base bf16, midiendo en tareas concretas.
- Generacion de texto y resumenes de documentos en local: el modelo de 4.000 millones encaja en memoria unificada de 16 GB o mas, segun la cuantizacion, aunque no se publican mediciones.
- Laboratorio de investigacion de model merging: permite reproducir el resultado del merge "10in1" sobre Qwen 3.5 y comparar variantes con herramientas de evaluacion local.
- Inferencia offline en entornos con restricciones de red: al ejecutarse en local, sirve para tareas de asistencia de escritura o programacion sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se documenta comparativa de calidad frente al modelo base bf16 ni latencia o throughput de oMLX para este checkpoint.

## Requisitos de hardware

- VRAM o memoria unificada: no disponible de forma oficial; el repo ocupa 5,3 GB en disco. Como el checkpoint esta en 8 bits con tensores bf16, se espera que quepa en memoria unificada de 16 GB en Apple Silicon, pero no se publica medicion.
- GPU recomendadas: chips Apple M3 o posteriores, segun indica la model card ("tensores importantes en bf16 para Apple M3 y posteriores"). No se soportan M1 ni M2 segun esa restriccion.
- Compatibilidad con consumer GPU: orientado al ecosistema Apple; no se documenta soporte para GPU NVIDIA ni AMD.
- Opciones de despliegue: oMLX (referencia oficial en la model card); otros runtimes MLX compatibles no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dicksondickson/Uni-Merge-Qwen3.5-4B-General-10in1-oQ8e-mtp | Aprox. 4B (no verificado) | No disponible | MIT | Hugging Face, MLX | Cuantizacion 8 bits con imatrix; restriccion Apple M3+ |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | Aprox. 4B segun nombre | No disponible | No disponible | Hugging Face | Modelo base bf16; arquitectura interna no documentada |
| Modelos Qwen 3.5 de 4B de otros autores | No disponible | No disponible | No disponible | No disponible | No se dispone de datos para comparar en esta informacion |

No hay datos de benchmarks que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Sesgos: no documentados; como derivado de Qwen 3.5 y de un proceso de merge, puede heredar sesgos del modelo base, pero no hay analisis publicado.
- Alucinacion: no hay evaluacion publicada de tasas de alucinacion ni de latencia de decodificacion.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no se han publicado; no conviene asumir capacidades multilingues o de contexto largo sin validacion.
- Cuantizacion: la perdida de calidad frente al bf16 no se ha medido; la cuantizacion con imatrix reduce, pero no elimina, el error.
- Restriccion de hardware: los tensores bf16 impiden su uso en Apple M1 y M2 segun la model card, y no se documenta ejecucion en GPU NVIDIA o AMD.
- Licencia MIT: permite uso comercial y modificaciones siempre que se incluya el aviso de copyright y la licencia; al ser una cuantizacion de un modelo base, debe comprobarse la licencia del original (no disponible en la informacion proporcionada).
- Madurez del repo: 0 descargas y 1 like; no hay evidencia de pruebas en produccion ni de soporte del autor.
- Parametros no verificados: el tamano de 4.000 millones proviene del nombre del repositorio, no de un recuento oficial.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/dicksondickson/Uni-Merge-Qwen3.5-4B-General-10in1-oQ8e-mtp
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Repositorio oMLX: https://github.com/jundot/omlx
