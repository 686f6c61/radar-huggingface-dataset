# geoffsym/llmfan46_gemma-4-26B-A4B-it-ultra-uncensored-heretic-basalt

## Resumen

Este repositorio contiene un paquete de pesos cuantizados para el motor de inferencia Basalt, derivado del modelo comunitario `llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic`, a su vez un ajuste del Gemma 4 26B-A4B de Google. El autor, geoffsym, no entrena ni modifica el modelo original: se limita a empaquetarlo en el formato propietario de Basalt con una mezcla de precisiones (expertos enrutados NVFP4, atencion/MLP/cabeza en FP8, torre de vision en BF16) y a incorporar un modelo borrador para decodificacion especulativa. El resultado es un artefacto listo para ejecutarse en GPU NVIDIA Blackwell.

La relevancia de este paquete es practica: permite servir un modelo de mezcla de expertos de 26 000 millones de parametros totales y 4 000 millones activos en una unica GPU de consumo de 16 GB, con contexto de hasta 262 144 tokens y vision integrada. Es, por tanto, una via para desplegar localmente un modelo de gran contexto y capacidades multimodales sin infraestructura de centro de datos.

Conviene subrayar que se trata de una variante "uncensored/heretic", es decir, un ajuste que busca eliminar los mecanismos de rechazo del modelo original. Esto condiciona su uso en produccion: la licencia declarada es Apache 2.0, pero el comportamiento alineado de la base no esta garantizado y las salvaguardas pueden estar degradadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, con torre de vision; empaquetado para el motor Basalt |
| Parametros totales | 26B (segun el nombre del modelo) |
| Parametros activos | 4B (segun el nombre del modelo) |
| Longitud de contexto | Hasta 262 144 tokens (verificado con `--max-context 262144`) |
| Tipos de cuantizacion | Expertos enrutados NVFP4; atencion, MLP y cabeza en FP8; torre de vision en BF16; KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete propietario del motor Basalt), 17,2 GB |
| Modelo base | llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic |
| Modelo borrador | google/gemma-4-26B-A4B-it-assistant |
| Requisito de hardware | Basalt 0.6.0+ sobre NVIDIA Blackwell (`sm_120`) |
| SHA-256 del paquete | `58c97bf06b004f144898fb21c4ebc7da5401f6b710c9811b224521306090b7f1` |
| Version de construccion | Basalt `0.6.2.560.g9c51e137b` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 26B parametros totales y 4B activos por token, al estilo de la familia Gemma 4 26B-A4B de Google, e incluye una torre de vision que en este paquete se conserva en BF16. El autor del paquete no aporta informacion sobre el entrenamiento del modelo base: no se detallan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo unico documentado es el proceso de conversion, realizado con la herramienta `tools/convert/convert.py` de Basalt y los mismos ajustes por defecto que el paquete oficial `jesdga/Gemma-4-Basalt`.

La innovacion tecnica de este artefacto es la cuantizacion mixta combinada con decodificacion especulativa: los expertos enrutados se almacenan en NVFP4 (formato de 4 bits con escalas de punto flotante), mientras que las capas mas sensibles (atencion, MLP y cabeza de salida) se mantienen en FP8 para preservar calidad. Se incorpora el modelo borrador `google/gemma-4-26B-A4B-it-assistant` para acelerar la generacion mediante decodificacion especulativa, con una tasa de aceptacion de borradores del 58,7 % medida por el autor.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Gemma 4 26B-A4B-it.
- Procesamiento de vision: la torre visual se conserva en BF16 y el autor verifica el modo `--vision dynamic`, por lo que admite entradas de imagen.
- Contexto largo de hasta 262 144 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Decodificacion especulativa integrada con modelo borrador, que acelera la generacion de tokens.
- Comportamiento "uncensored/heretic": el ajuste del modelo base busca reducir los rechazos, lo que cambia el perfil de respuestas frente al Gemma original.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades multilingues especificas: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio local de un modelo de gran contexto en una GPU de consumo: con 11,18 GiB de VRAM en una RTX 5060 Ti de 16 GB y contexto de 262 144 tokens, es viable montar un asistente de analisis de documentos largos (contratos, informes, codigo) en una sola maquina.
- Procesamiento de documentacion con imagenes: la torre de vision permite extraer informacion de capturas, diagramas o PDF escaneados combinando entrada visual y texto en la misma ventana de contexto.
- Generacion de texto sin filtros para investigacion sobre alineamiento: al tratarse de una variante "heretic", sirve para estudiar el comportamiento de modelos con salvaguardas reducidas y comparar respuestas frente a la version alineada.
- Prototipado de agentes conversacionales de larga duracion: el contexto de 262 144 tokens permite mantener historiales extensos sin truncar, util para simular sesiones de atencion al cliente o tutoria.
- Evaluacion de cuantizacion mixta NVFP4/FP8: el paquete es un banco de pruebas para medir la perdida de calidad de la cuantizacion de 4 bits en expertos frente al modelo en BF16.
- Despliegue en estaciones de trabajo con GPU Blackwell para tareas de generacion de codigo o redaccion asistida, aprovechando el throughput medido (109,1 t/s de generacion) en una GPU de gama media.
- Benchmarking de decodificacion especulativa: la tasa de aceptacion del 58,7 % con el borrador de Google permite estudiar el rendimiento de esta tecnica en produccion.

## Benchmarks y rendimiento

El autor solo publica metricas de rendimiento del motor, no de calidad del modelo. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica (RTX 5060 Ti 16 GB) | Valor |
|---|---|
| Throughput de prefill (PP) | 1732,8 t/s |
| Throughput de generacion (TG) | 109,1 t/s |
| Aceptacion de borradores (especulativa) | 58,7 % |
| VRAM utilizada | 11,18 GiB |
| RAM utilizada | 12,31 GiB |
| Contexto configurado | 262 144 tokens |
| KV cache | FP16 |
| Vision | modo dinamico |

## Requisitos de hardware

- GPU NVIDIA Blackwell (`sm_120`) obligatoria: el paquete requiere Basalt 0.6.0 o superior y no funciona en arquitecturas anteriores (Ampere, Ada, Hopper) segun la informacion del autor.
- VRAM estimada: 11,18 GiB medidos en una RTX 5060 Ti de 16 GB con contexto maximo y vision dinamica; el paquete en disco ocupa 17,2 GB y requiere 12,31 GiB de RAM del sistema.
- Cabe en GPU de consumo Blackwell de 16 GB, como la RTX 5060 Ti; en modelos con menos VRAM no hay datos disponibles.
- Motor de despliegue: exclusivamente Basalt (version 0.6.0+). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.basalt`.
- Throughput medido: 1732,8 t/s en prefill y 109,1 t/s en generacion en la configuracion citada.
- No se dispone de datos de latencia para otras GPU ni para contextos menores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Este paquete (geoffsym) | 26B totales / 4B activos | 262 144 | Apache 2.0 | `.basalt`, solo Blackwell | Cuantizacion NVFP4/FP8, vision, borrador especulativo |
| llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic | 26B totales / 4B activos | no disponible | no disponible | safetensors (presumible) | Modelo base sin cuantizar; requiere mas VRAM |
| jesdga/Gemma-4-Basalt 26B-A4B | 26B totales / 4B activos | no disponible | no disponible | `.basalt` | Paquete oficial de referencia con los mismos ajustes de conversion |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | no disponible | safetensors | Modelo original alineado de Google |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware muy estricta: solo funciona en GPU NVIDIA Blackwell (`sm_120`) con Basalt 0.6.0+, lo que excluye la mayoria del parque instalado.
- Formato propietario `.basalt`: no es portable a otros motores de inferencia, lo que limita su integracion en pipelines estandar.
- Variante "uncensored/heretic": las salvaguardas del Gemma original pueden estar degradadas, con mayor riesgo de generar contenido inapropiado, ofensivo o danino. No es adecuada para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad publicadas para esta variante; al ser un ajuste comunitario sin benchmarks, la fiabilidad factual no esta verificada.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento multilingue mas alla del comportamiento del modelo base.
- Licencia Apache 2.0 declarada, pero el modelo base y el ajuste intermedio tienen condiciones no documentadas en esta ficha; conviene verificar la licencia del modelo base antes de un uso comercial.
- Sin datos de benchmarks de calidad: no hay evidencia publicada de que la cuantizacion NVFP4/FP8 preserve el rendimiento del modelo en BF16.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validacion de la comunidad ni informes independientes de funcionamiento.
- El contexto de 262 144 tokens se verifico en una configuracion concreta; no hay datos sobre la degradacion de calidad a contextos muy largos.

## Enlaces

- Repositorio del paquete: https://huggingface.co/geoffsym/llmfan46_gemma-4-26B-A4B-it-ultra-uncensored-heretic-basalt
- Modelo base: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic
- Paquete oficial de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
- Modelo borrador: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
