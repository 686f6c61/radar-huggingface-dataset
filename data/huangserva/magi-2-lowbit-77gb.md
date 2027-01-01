# huangserva/MAGI-2-LowBit-77GB

## Resumen

MAGI-2-LowBit-77GB es una cuantización mixta no oficial del modelo de generación de vídeo y audio Sand AI MAGI-2, publicada por el usuario huangserva. El objetivo es reducir el coste de almacenamiento y memoria del modelo original: frente a los aproximadamente 134,8 GB de la versión conjunta en 2 bits, esta variante ocupa unos 77,0 GB (71,71 GiB) repartidos en 41 shards de pesos safetensors, con una tasa media de 1,1234 bits por peso en los expertos enrutados.

La optimización se basa en un esquema de precisión mixta por experto: de los 147.456 expertos enrutados, 116.920 usan 1 bit, 24.679 usan 1,5 bits y 5.857 usan 2 bits. No es un modelo de lenguaje, sino un pipeline de text-to-video con salida de vídeo y audio simultáneos, y requiere un motor de inferencia específico (MAGI-2-LowBit, commit `c178c64b`) y un LoRA DMD2 separado para muestreo en 8 pasos.

Su relevancia es práctica: permite ejecutar un modelo de vídeo de gran tamaño en una máquina con 48 GiB de VRAM y unos 70 GiB de memoria del sistema disponibles, con un coste medido de unos 104 segundos por clip de 848×480, 65 fotogramas y 12,5 fps. La licencia comunitaria de MAGI-2 restringe el uso comercial y el entrenamiento de otros modelos con sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Sand AI MAGI-2; mezcla de expertos enrutados según la model card) |
| Parametros totales | 75.452.787.400 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de generación de vídeo, no de texto) |
| Tipos de cuantizacion | Precisión mixta por experto: 1 bit, 1,5 bits y 2 bits (media ponderada de 1,1234 bits/peso en expertos) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | magi-model-community-license (uso no comercial; licencia "other" en el Hub) |
| Formato de pesos | safetensors (41 shards principales, con tablas de bits, ganancias, índices y manifiesto SHA-256) |

## Arquitectura y entrenamiento

No se dispone de detalles del entrenamiento del modelo base en la información proporcionada. La variante es una cuantización post-entrenamiento realizada por un tercero sobre `sand-ai/MAGI-2`, con asignación granular de precisión por experto: la mayoría de los expertos se comprimen a 1 bit y solo una fracción reducida conserva 1,5 o 2 bits. El paquete separa los pesos principales de los ficheros auxiliares (tabla de niveles, tabla de ganancias, índices y lista de verificación SHA-256) y añade una estadística de audio independiente.

El modelo se carga en un motor de inferencia propio, `MAGI-2-LowBit`, con soporte para el perfil `fast`. El muestreo en 8 pasos requiere aplicar un LoRA de destilación DMD2 externo (`magi2_dmd2_v3_4-6step_WIP_g0042.safetensors`, SHA-256 `585b6825aece1ddd41f399cbbce8c6ce0b1e72c09ab2717adb2a31f92e521091`, fuerza 1,0), que no está incluido en el repositorio. Tampoco se incluyen el codificador de texto, el decodificador de audio y vídeo ni el entorno de ejecución.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con salida de audio sincronizada.
- Resolución y duración de referencia: 848×480, 65 fotogramas a 12,5 fps en el perfil `fast`.
- Muestreo acelerado en 8 pasos mediante el LoRA DMD2 externo.
- Ejecución en un único cargador con generación encadenada de varios clips (11 clips seguidos en la prueba publicada).
- Prompts e instrucciones en chino e inglés.
- Verificación de integridad del paquete mediante `sha256sum -c SHA256SUMS`.
- No se documenta soporte de tool calling, agentes, visión sobre imágenes ni modo de razonamiento.

## Casos de uso

- Prototipado de clips publicitarios cortos: el modelo genera tomas de 5,2 segundos (65 fotogramas a 12,5 fps) en 848×480 con audio, adecuado para iterar rápidamente sobre guiones y storyboards sin salir de una estación de trabajo.
- Generación de material de fondo para vídeo social: la combinación de vídeo y audio en una sola pasada reduce el número de herramientas del pipeline y evita el alineado manual de pistas.
- Pruebas de concepto de investigación en generación de vídeo: el paquete permite reproducir un modelo de ~75.000 millones de parámetros con menos de la mitad del almacenamiento de la versión 2 bits, útil para laboratorios con recursos limitados.
- Evaluación comparativa de cuantizaciones: al publicar la asignación exacta de bits por experto (116.920 expertos a 1 bit, 24.679 a 1,5 bits y 5.857 a 2 bits) y los tiempos medidos, sirve como caso de estudio de compromiso entre tamaño y calidad.
- Integración en pipelines de contenido en chino e inglés: los prompts pueden escribirse en cualquiera de los dos idiomas, lo que facilita proyectos con audiencia bilingüe.
- Demostraciones locales en una sola GPU de 48 GiB: con unos 38 GiB de asignación de VRAM del modelo principal y al menos 70 GiB de memoria del sistema disponibles, es viable montar una demo de generación de vídeo en una estación de trabajo con 4090 de 48 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son de rendimiento de inferencia y de tamaño:

| Version | Modelo principal | Memoria principal fijada en la prueba | Tiempo de muestreo en 8 pasos |
|---|---:|---:|---:|
| Conjunto 2 bits | ~134,8 GB | 86 GiB | ~91 s (media de las tareas de cara y tallarines) |
| 77+ | ~77,0 GB | 34 GiB | ~99 s (media de tres de combate, uno de tallarines y uno de cara) |

Condiciones de la prueba: GPU 4090 de 48 GiB de VRAM, 848×480, 65 fotogramas, 12,5 fps, 11 clips encadenados. Para el perfil 77+ el muestreo en 8 pasos promedió 104,1 s (mínimo 99,1 s, máximo 111,7 s), con solo el muestreo contabilizado y excluyendo carga, precalentamiento y empaquetado de audio y vídeo. El autor advierte que las dos series usan tareas y semillas distintas, por lo que la tabla no permite una comparación exacta de velocidad.

## Requisitos de hardware

- VRAM estimada: la asignación real del modelo principal se midió cerca de 38 GiB en la prueba publicada. No se ha probado en una GPU de 24 GB.
- GPU recomendada: RTX 4090 de 48 GiB, la única configuración validada en la documentación.
- Memoria del sistema: al menos 70 GiB disponibles antes de arrancar; en la prueba se fijaron 34 GiB de memoria principal (frente a 86 GiB de la versión 2 bits).
- Almacenamiento: alrededor de 77,0 GB (71,71 GiB) para los 41 shards principales, más el codificador de texto, el decodificador de audio y vídeo, el LoRA DMD2 y el entorno.
- Despliegue: motor propio `MAGI-2-LowBit` en la versión correspondiente al commit `c178c64b2484fa22e65d6f715929d4a6541a1cf8`, con entorno virtual y ficheros `runtime/` y `components/` separados. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Procedimiento de verificación: dos llamadas a Python solo con CPU (`test_mixed.py` y `run.py --plan`) y, después, renderizado con GPU mediante `render.sh`.
- Latencia y rendimiento: 104,1 s de media por clip de 848×480 y 65 fotogramas en 8 pasos (muestreo aislado).
- Requiere parche de destilación externo `magi2_dmd2_v3_4-6step_WIP_g0042.safetensors` para el modo de 8 pasos; sin él, el comportamiento no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-LowBit-77GB | 75.452.787.400 | ~77,0 GB | 65 fotogramas, 12,5 fps en perfil fast | Comunitaria MAGI-2, no comercial | HF y ModelScope; motor propio |
| MAGI-2 conjunto 2 bits | No disponible | ~134,8 GB | 65 fotogramas, 12,5 fps | Comunitaria MAGI-2, no comercial | Referenciado en la model card |
| MAGI-2 original (sand-ai/MAGI-2) | No disponible | No disponible | No disponible | Comunitaria MAGI-2, no comercial | HF (modelo base) |
| Q1.5 antiguo | No disponible | No disponible | No disponible | Comunitaria MAGI-2, no comercial | Solo verificado en CPU con este motor, sin ejecución completa en máquina real |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Calidad inferior a la versión conjunta en 2 bits en la muestra evaluada: el sonido de las peleas entre dos personajes es más bajo, los contornos de los pies se emborronan en movimientos rápidos y la oclusión entre puño y cara no siempre es clara.
- Artefactos observados: en la secuencia del mar con la barca, los fotogramas 30 y 31 (índice desde 0) muestran una vela roja partida momentáneamente; en la secuencia de los tallarines, la cuchara del cocinero se convierte en palillos; en un corte de monopatín apareció un fotograma con dos imágenes superpuestas.
- La licencia MAGI-Model-Community exige leer el acuerdo completo y el NOTICE: prohíbe el uso comercial, la inferencia alojada para terceros y el entrenamiento o mejora de otros modelos de IA con el modelo, sus salidas o datos intermedios sin autorización escrita expresa; se aplican además la política de uso aceptable del anexo 1, las limitaciones de la cláusula 3 y las exenciones de responsabilidad.
- La redistribución debe conservar la licencia, los derechos de autor, la descripción de cambios y el NOTICE, e informar a los destinatarios de las mismas restricciones.
- Paquete incompleto por sí solo: hacen falta el LoRA DMD2, el codificador de texto, el decodificador de audio y vídeo y el motor de inferencia en la versión exacta.
- Todos los ficheros del mismo corte deben usarse juntos; las tablas de niveles, de ganancias y los shards deben corresponder entre sí (verificación con `sha256sum -c SHA256SUMS`).
- La tarea `serve` del conjunto de 12 pruebas no se llegó a probar (11 de 12); la variante Q1.5 solo se verificó en CPU y no se ejecutó un vídeo completo en máquina real.
- La tasa de 1,1234 bits/peso es una media de los expertos enrutados y no incluye escalas, tablas de códigos, índices ni las partes no expertas; 77+ es el nombre del esquema y no debe tratarse como una cuantización pura de 1 bit.
- El repositorio registra 0 descargas y 0 me gusta en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/huangserva/MAGI-2-LowBit-77GB
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Espejo en ModelScope: https://modelscope.cn/models/servasyy/MAGI-2-LowBit-77GB
- Motor de inferencia: https://github.com/huangserva/MAGI-2-LowBit
- Commit del motor: https://github.com/huangserva/MAGI-2-LowBit/commit/c178c64b2484fa22e65d6f715929d4a6541a1cf8
- Instrucciones 1bit del motor: https://github.com/huangserva/MAGI-2-LowBit/blob/c178c64b2484fa22e65d6f715929d4a6541a1cf8/1bit/README.md
- LoRA DMD2 v3 g0042: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI/blob/main/DISTILL_LORAS.md
