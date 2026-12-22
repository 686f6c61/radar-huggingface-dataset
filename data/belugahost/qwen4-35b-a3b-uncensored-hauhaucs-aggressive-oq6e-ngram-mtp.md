# BelugaHost/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-oQ6e-ngram-mtp

## Resumen

BelugaHost/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-oQ6e-ngram-mtp es una cuantizacion MLX de la familia Qwen4, en concreto una variante derivada de la arquitectura Qwen4-35B-A3B (mixture of experts con 35.000 millones de parametros totales y 3.000 millones activos) que ha sido modificada por HauhauCS para eliminar los filtros de rechazo ("uncensored") y posteriormente cuantizada por BelugaHost para Apple Silicon mediante el cuantizador oQ de oMLX. El modelo se distribuye en formato MLX Safetensors con cuantizacion mixta oQ6e (6/8 bits afina) y un tamano de repositorio de 71,8 GB.

El problema que resuelve es doble: por un lado, ofrecer una version de Qwen4 ejecutable en hardware Apple con memoria unificada (probado en un Apple M5 Max con 128 GB), manteniendo las caracteristicas multimodales (vision) y los componentes nativos de n-gram y MTP (multi-token prediction) de la arquitectura original; por otro, proporcionar una variante sin censura para casos de uso donde los filtros estandar resultan restrictivos. El contexto configurado es de 1.048.576 tokens, heredado del modelo base, aunque el contexto usable depende del runtime y de la memoria disponible.

Su relevancia actual es limitada pero especifica: es una cuantizacion comunitaria reciente (diciembre de 2026) con cero descargas y un solo "like", orientada a un nicho muy concreto de usuarios de Apple Silicon con oMLX que necesitan ejecutar un MoE multimodal de gran contexto sin depender de servidores CUDA. No es una release oficial de Qwen ni ha sido evaluada exhaustivamente frente al checkpoint BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 mixture of experts (MoE) multimodal |
| Parametros totales | 35B (segun nomenclatura del modelo; no verificado en la model card) |
| Parametros activos | 3B (segun nomenclatura del modelo; no verificado en la model card) |
| Longitud de contexto | 1.048.576 tokens configurados (usable segun runtime y memoria) |
| Tipos de cuantizacion | oQ6e, mixta 6/8 bits afina, group size por defecto 64 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-hauhaucs-attribution (con addendum de atribucion comercial y checksum de HauhauCS) |
| Formato de pesos | MLX Safetensors (15 shards, 3.004 tensores indexados) |
| Tamano en disco | Aproximadamente 67 GiB |
| Libreria / runtime | MLX (oMLX) |
| Pipeline | image-text-to-text |
| Hardware de prueba | Apple M5 Max, 128 GB de memoria unificada |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 mixture of experts en su variante 35B-A3B, con componentes multimodales de vision y mecanismos nativos de n-gram y MTP (multi-token prediction). La model card indica que el indice de pesos contiene 131 entradas de tensores relacionadas con n-gram y 76 entradas de MTP, verificadas por el conversor, aunque la aceleracion en runtime no ha sido medida. La cuantizacion se realizo con la metodologia oQ6e de oMLX basada en matrices de importancia, con calibracion adaptativa sobre 384 muestras de 512 tokens cada una y una cobertura del 99,94% de instancias de activacion de expertos. Es importante senalar que esa cobertura mide activacion de expertos, no precision del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original de Qwen ni en la modificacion de HauhauCS. La model card tampoco documenta detalles del proceso de "abliteracion" o modificacion agresiva aplicado por HauhauCS mas alla de la denominacion. El checkpoint BF16 de origen es HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16, y la revision exacta del checkpoint de entrada no ha sido confirmada de forma independiente contra el manifiesto upstream.

## Capacidades

- Generacion de texto y razonamiento en el marco de un MoE de 35B con 3B activos.
- Capacidad multimodal de vision: inferencia de imagen probada localmente por el autor de la cuantizacion.
- Pipeline image-text-to-text, lo que permite entrada combinada de imagen y texto.
- Componentes nativos de n-gram y MTP presentes en los pesos (131 y 76 entradas indexadas respectivamente), aunque sin benchmark de aceleracion en runtime.
- Contexto configurado de hasta 1.048.576 tokens, sujeto a la memoria y al runtime.
- Variante "uncensored" / "abliterated": los filtros de rechazo del modelo base han sido modificados por HauhauCS.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Procesamiento de documentos largos en local sobre Apple Silicon: con un contexto configurado de 1.048.576 tokens, el modelo puede ingerir libros tecnicos, expedientes o repositorios completos en una sola pasada, siempre que la memoria unificada del equipo lo permita. Es adecuado para flujos de trabajo offline donde no se quiere enviar datos a la nube.
- Analisis de imagenes con descripcion textual: al soportar image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados y generar resumenes o respuestas en texto, integrado en un runtime oMLX compatible con Qwen4 multimodal.
- Investigacion sobre alineacion y censura: la variante "uncensored" permite estudiar el comportamiento de un MoE grande sin filtros de rechazo, comparando respuestas frente al modelo base Qwen4-35B-A3B en tareas sensibles o creativas.
- Prototipado de asistentes conversacionales en macOS: al ejecutarse en MLX sobre memoria unificada, puede integrarse en aplicaciones nativas de macOS para pruebas de concepto de chat multimodal sin GPU dedicada.
- Evaluacion de cuantizacion oQ6e: el repositorio incluye un informe de calibracion (oq_imatrix_report.json) que permite a investigadores comparar la fidelidad de la cuantizacion mixta 6/8 bits frente al checkpoint BF16 en tareas de generacion y vision.
- Generacion creativa sin restricciones de contenido: para escritura de ficcion, guiones o roleplay donde los filtros estandar limitan la salida, la variante agresiva ofrece respuestas sin rechazos, con la advertencia de que no hay evaluacion de calidad publicada.
- Pruebas de inferencia multimodal en entornos de desarrollo con oMLX: util para validar que un runtime concreto soporta Qwen4 multimodal y el formato oQ6e antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la calidad, el contexto y el rendimiento observados son "sustancialmente similares" al Qwen4 35B Aggressive original de HauhauCS, pero no aporta cifras de MMLU, HumanEval, GSM8K ni de ningun otro benchmark, ni comparaciones numericas frente al checkpoint BF16.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa aproximadamente 67 GiB en disco; en memoria unificada de Apple se necesita al menos esa cantidad mas overhead de runtime, cache KV y contexto. El autor lo probo en un Apple M5 Max con 128 GB de memoria unificada.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M). No es directamente ejecutable en GPU NVIDIA sin conversion previa a otro formato.
- Cabe en GPU consumer: si, en equipos Apple Silicon de gama alta con memoria unificada de 96 GB o superior; en configuraciones de 64 GB el margen es muy ajustado y el contexto usable sera limitado.
- Opciones de despliegue: runtime oMLX (requiere una version compatible con Qwen4 multimodal y el formato oQ6e). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato MLX concreto.
- Latencia y throughput: no disponibles. La aceleracion de n-gram y MTP no ha sido medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BelugaHost/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-oQ6e-ngram-mtp | 35B totales / 3B activos (segun nomenclatura) | 1.048.576 tokens configurados | MLX Safetensors oQ6e (~67 GiB) | apache-2.0-with-hauhaucs-attribution | Hugging Face, 0 descargas |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B totales / 3B activos (segun nomenclatura) | no disponible en la informacion | BF16 (safetensors) | apache-2.0-with-hauhaucs-attribution | Hugging Face, checkpoint upstream |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (segun nomenclatura) | no disponible en la informacion | safetensors | licencia Qwen (no detallada) | Hugging Face, modelo oficial |

La comparativa se limita a los tres modelos referenciados en la model card. No hay datos de rendimiento ni de contexto para los dos primeros mas alla del valor configurado, y no se dispone de informacion sobre modelos de terceros equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no evaluado. La modificacion "uncensored" puede aumentar la probabilidad de respuestas no verificadas o inapropiadas en dominios sensibles.
- Limitaciones de contexto e idioma: el contexto configurado es de 1.048.576 tokens, pero el contexto usable depende del runtime y de la memoria; no se especifican idiomas soportados.
- Restricciones de licencia: la licencia apache-2.0-with-hauhaucs-attribution incluye un addendum de atribucion comercial y checksum de HauhauCS; es obligatorio revisar LICENSE y NOTICE antes de uso comercial. El manifiesto upstream registra SHA-256 de los artefactos originales, no de los pesos MLX convertidos.
- La revision exacta del checkpoint de entrada no ha sido confirmada de forma independiente contra el manifiesto upstream.
- El modelo no ha sido evaluado exhaustivamente frente al checkpoint BF16; la afirmacion de calidad "sustancialmente similar" es del autor y no esta respaldada por benchmarks publicados.
- La cobertura del 99,94% en la calibracion mide activacion de expertos, no precision del modelo.
- Es una release comunitaria no oficial, con cero descargas y un solo "like" en el momento de la consulta; no hay garantia de mantenimiento ni de soporte.
- El formato MLX limita el despliegue a Apple Silicon y runtimes compatibles con oQ6e y Qwen4 multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/BelugaHost/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-oQ6e-ngram-mtp
- Modelo base (HauhauCS BF16): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de calibracion: oq_imatrix_report.json (incluido en el repositorio)
- Licencia y aviso: LICENSE y NOTICE (incluidos en el repositorio)
- Manifiesto upstream: upstream/HauhauCS-RELEASE-MANIFEST.json (incluido en el repositorio)
