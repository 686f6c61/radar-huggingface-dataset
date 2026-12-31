# divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit

## Resumen

Nemotron-3.5 Bolt 74B-A9B en formato MLX 8-bit es una conversion del checkpoint BF16 de NVIDIA (`nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`) para ejecucion en Apple Silicon. La conversion la mantiene el usuario divinetribe y preserva la totalidad de los 28.725 tensores del checkpoint original, incluyendo la torre de vision RADIO y el soporte de video. El modelo es multimodal (image-text-to-text) y combina texto, imagen y video en una unica pila.

La arquitectura es un hibrido Nemotron H Omni que mezcla capas Mamba2, capas de atencion y capas MoE con un numero de expertos distinto por capa; solo 8 de las 88 capas son de atencion, lo que reduce drasticamente el coste de la cache KV. El nombre 74B-A9B indica un modelo MoE de 74.000 millones de parametros totales y aproximadamente 9.000 millones activos por token. La cuantizacion a 8 bits afines con grupo de 64 reduce el peso en disco a unos 81 GB, mientras que la torre de vision, el proyector y la cabeza de salida permanecen en bf16.

Su relevancia es practica: permite ejecutar un MoE multimodal de gran tamano en un Mac con 128 GB de memoria unificada a 37-41 tokens/s de generacion, con soporte de tool calling, modo de razonamiento conmutabe y contexto verificado hasta 128K tokens. La licencia es OpenMDW 1.1, heredada de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Nemotron H Omni: Mamba2 + atencion + MoE (Puzzle-searched), con codificador de vision RADIO |
| Parametros totales | 74B (segun el identificador del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | 9B (segun el identificador del modelo; recuento no verificado) |
| Longitud de contexto | 128K tokens (verificado en pruebas del autor de la conversion) |
| Tipos de cuantizacion | 8-bit afines, group size 64; torre de vision, proyector y cabeza de salida en bf16 |
| Idiomas soportados | No disponible (la model card menciona respuestas correctas en espanol, japones y chino, sin listado oficial) |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | MLX safetensors (1.863 tensores en disco) |

## Arquitectura y entrenamiento

El modelo base es un hibrido denominado Nemotron H Omni: capas Mamba2 para modelado de secuencia con estado recurrente, capas de atencion (solo 8 de 88) y capas MoE con diferente numero de expertos por capa, una configuracion descrita como "Puzzle-searched". El codificador visual es RADIO y existe un modulo de proyeccion que mapea embeddings visuales al espacio del modelo de lenguaje. La pila completa tiene 88 capas, detalle confirmado por las verificaciones numericas de la conversion.

La model card de la conversion no detalla el corpus de entrenamiento, el numero de tokens, ni si se aplico RLHF o DPO; esos datos remiten a la model card del modelo base de NVIDIA. Si se documenta el proceso de verificacion de la conversion: todos los tensores del checkpoint mapean por nombre y forma en ambos sentidos, el procesador reproduce exactamente la plantilla de chat y los pixel values, la torre de vision alcanza coseno 0.99998 frente a referencia fp32 y el modelo de lenguaje mantiene coseno >= 0.9993 capa a capa, con logits finales a coseno 0.999997 y KL 0.00075. El modelo soporta modo de razonamiento mediante la variable `enable_thinking` de la plantilla de chat.

## Capacidades

- Generacion de texto multimodal: entrada de texto, imagen y video (pipeline image-text-to-text).
- Procesamiento de multiples imagenes en un mismo prompt (conteo de circulos, triangulos y cuadrados por imagen verificado).
- Descripcion de fotos con conteo de objetos (dos gatos atigrados, dos mandos a distancia).
- OCR y lectura de documentos: extraccion de los siete campos de una factura de prueba.
- Lectura de graficos: valores de cinco barras, maximo, minimo y suma.
- Video: seguimiento de movimiento, lectura de tarjetas numeradas de color y clips de 90 s / 180 fotogramas.
- Tool calling / function calling: emite llamadas bien formadas, usa el resultado de la herramienta, omite herramientas innecesarias y funciona con thinking activado y desactivado.
- Salida JSON valida sin vallado de codigo, en el primer intento y con todos los campos correctos.
- Multi-turno con imagen: recuerda el contenido visual dos turnos despues.
- Contexto largo: localiza un numero oculto a 32K y a 128K tokens.
- Razonamiento: acierta el problema del bat y la pelota (0,05 dolares) con thinking activado y desactivado.
- Multilingue: responde correctamente a preguntas en espanol, japones y chino.
- Modo thinking conmutable mediante la plantilla de chat (`enable_thinking`).
- Sin torre de audio: no procesa entradas de audio.

## Casos de uso

- Agente local de codigo en Apple Silicon: con tool calling verificado y salida JSON limpia, puede integrarse en un servidor local compatible con la API de Anthropic (el autor lo incluye en el proyecto Claude Code Local) para ejecutar tareas de edicion y ejecucion de comandos sin salir del equipo.
- Extraccion estructurada de documentos: la lectura exacta de los campos de una factura lo hace adecuado para pipelines de digitalizacion que devuelven JSON con datos contables, sin necesidad de OCR externo.
- Inspeccion de video en local: con 180 fotogramas y 90 s verificados, puede analizar clips para contar eventos, leer marcadores numericos o detectar apariciones concretas (por ejemplo, el fotograma con un circulo amarillo).
- Automatizacion de analisis de graficos: lectura de valores de barras, maximo, minimo y suma en un paso, util para informes periodicos que llegan como imagen.
- Atencion al cliente multimodal multi-turno: el modelo mantiene referencias a una imagen dos turnos despues y soporta contexto de 128K, lo que permite hilos largos con adjuntos sin perder el hilo.
- Analisis de imagenes por lotes en un mismo prompt: varios productos, diagramas o capturas a la vez con referencias numeradas ("Imagen 1, Imagen 2, Imagen 3"), util para control de calidad o catalogacion.
- Asistente de razonamiento con thinking desactivable: para tareas de un solo turno donde la latencia importa, se puede desactivar el modo thinking y obtener respuestas directas como en el problema del bat y la pelota.
- Recuperacion en contexto largo: localizar datos concretos en 128K tokens con una cache KV de aproximadamente 1 GB, viables en portatiles de 128 GB para volcados de logs o expedientes extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones de fidelidad de la conversion frente a la referencia fp32 de NVIDIA y un conjunto de 16 pruebas funcionales.

| Verificacion | Resultado |
|---|---|
| Coseno de la torre de vision frente a fp32 | 0,99998 |
| Coseno del proyector frente a fp32 | 0,99995 |
| Coseno del modelo de lenguaje por capa (88 capas) | >= 0,9993 |
| Coseno de logits finales / KL | 0,999997 / 0,00075 |
| Coseno de embeddings de video | 0,99981 |
| Coincidencia de mascara de pruning de video | 100 % de tokens |
| Pruebas funcionales superadas | 16 de 16 |

## Requisitos de hardware

- Memoria unificada: unos 81 GB para cargar el modelo; picos de 89 GB con 90 s de video y de 91 GB a 128K de contexto. El autor indica que se necesita un Mac de 128 GB.
- GPU recomendada: Apple Silicon con 128 GB de memoria unificada (medido en un M5 Max de 128 GB). No es compatible con CUDA; no se documentan opciones de despliegue en GPU NVIDIA, AMD ni en CPU generica.
- Cabe en GPU de consumo: solo en configuraciones Apple Silicon de 128 GB; no cabe en tarjetas de 24 GB o 48 GB en este formato.
- Despliegue: `mlx-vlm` 0.7.8 o superior, con el script `install_port.py` incluido en el repositorio que copia el modelo `nemotron_h_omni` a la instalacion de mlx-vlm y registra su formato de chat. Requiere `torch` y `torchvision`. La model card advierte que mlx-vlm estandar aun no carga este modelo de forma nativa.
- Generacion: 37 a 41 tokens/s.
- Procesamiento de prompt: 550 a 950 tokens/s con imagenes; aproximadamente 755 tokens/s a 128K.
- Cache KV: aproximadamente 1 GB a 128K, gracias a que solo 8 de 88 capas son de atencion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA Nemotron-3.5 Bolt 74B-A9B (MLX 8-bit, esta ficha) | 74B totales / 9B activos | 128K | OpenMDW 1.1 | Apple Silicon via mlx-vlm con `install_port.py` |
| NVIDIA Nemotron-3.5 Bolt 74B-A9B BF16 (modelo base) | 74B totales / 9B activos | No disponible | OpenMDW 1.1 | Checkpoint BF16 de NVIDIA, sin cuantizar |
| Otras conversiones del mismo modelo base | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre modelos comparables de terceros (mismos parametros, misma tarea o mismo formato de despliegue) en la informacion proporcionada. La comparativa con el checkpoint BF16 base es la unica referenciable: esta conversion reduce el peso en disco a unos 81 GB mediante cuantizacion de 8 bits manteniendo la fidelidad numerica reportada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce desviacion frente al BF16 original (KL 0.00075 en logits finales); no es un reemplazo exacto del modelo base.
- Requiere hardware Apple Silicon con 128 GB de memoria unificada; no hay soporte documentado para GPU NVIDIA, AMD, CPU ni entornos Linux.
- La model card recomienda instalar `install_port.py` sobre una version concreta de mlx-vlm (0.7.8); cambios de version pueden romper la carga del modelo `nemotron_h_omni`.
- Limitacion de modalidad: un prompt admite imagenes o video, no ambos; clips de mas de 180 fotogramas no fueron probados y no existe torre de audio.
- El video usa un pruning de tokens de 0.7 por defecto, configurable con `video_pruning_rate=`; valores agresivos pueden descartar informacion visual.
- No se documentan sesgos ni riesgos de alucinacion especificos de esta conversion; la model card remite a las notas de sesgo, seguridad y uso previsto de NVIDIA.
- Listado oficial de idiomas no disponible; el multilingue se ha evaluado solo con ejemplos en espanol, japones y chino.
- Restricciones de licencia: OpenMDW 1.1 regula pesos y parametros; quien la reciba, use o redistribuya debe revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- La conversion no altera el comportamiento ni la alineacion del modelo base; cualquier problema de seguridad de NVIDIA persiste.
- La cifra de parametros (74B totales / 9B activos) procede del identificador y no esta verificada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio GitHub del autor (Claude Code Local): https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub: https://github.com/nicedreamzapp
- Perfil Hugging Face: https://huggingface.co/divinetribe
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
