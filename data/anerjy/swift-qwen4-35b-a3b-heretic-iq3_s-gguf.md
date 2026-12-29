# anerjy/Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF es una cuantizacion de 3 bits en formato GGUF del modelo Swift-Qwen4-35B-A3B en su variante "Heretic" (sin censura), creada por el usuario anerjy de Hugging Face. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, derivado de Qwen4 y ajustado para eliminar restricciones de contenido. La cuantizacion esta disenada especificamente para su ejecucion en Mac con Apple Silicon (M1 o M2) y 16 GB de memoria unificada, con aproximadamente un tercio de los expertos residentes en memoria y el resto leidos del disco segun demanda.

El paquete publicado incluye scripts de instalacion automatizada que descargan el modelo, un modelo draft para decodificacion especulativa, los ficheros de la parte de vision y una version modificada del motor de inferencia Splash 1.9.2. El proyecto es relevante porque permite ejecutar un MoE multimodal de 35B en hardware consumer de 16 GB mediante streaming de expertos desde disco, a costa de velocidad pero con calidad de respuesta equivalente. El repo acumula 4.022 descargas en un dia desde su publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B nominales segun nomenclatura del modelo |
| Parametros activos | ~3.000 millones (A3B) |
| Longitud de contexto | Hasta ~128.000 tokens segun la model card; configurable a 32.768 mediante variable de entorno |
| Tipos de cuantizacion | GGUF 3-bit: mezcla de IQ3_XXS, IQ3_S, Q3_K y otros tipos por capa; generado con imatrix |
| Idiomas soportados | No disponible (la model card no especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE (40 capas segun los datos de la model card) del que se derivan aproximadamente 3B de parametros activos por token sobre un total de 35B. Esta construido sobre Qwen4, un modelo multimodal capaz de procesar imagenes, texto y PDF. La variante "Heretic" es un ajuste que modifica 44 matrices de pesos respecto al modelo original para eliminar comportamientos de rechazo o censura.

La cuantizacion es un trabajo puramente de compresion: partiendo del fichero `Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S.gguf` de ukisai, se re-cuantizaron las 44 matrices modificadas por la version Heretic con el codigo nativo de ggml al tipo correspondiente. Las 40 capas MoE tienen 15 de ellas con expertos en una mezcla heterogenea de tipos (IQ3_XXS, IQ3_S, Q3_K), optimizando el balance entre tamano y fidelidad numerica. No hay informacion sobre datos de entrenamiento, tokens procesados, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagenes (pipeline image-text-to-text): descripcion, analisis y respuesta a preguntas sobre imagenes.
- Lectura de documentos PDF, hasta ~128.000 tokens por documento; pdfs de 4 paginas o menos se procesan con texto e imagen, los mas largos priorizan texto y solo renderizan como imagen las paginas escaneadas.
- Mode thinking (razonamiento extendido) activable o desactivable.
- Decodificacion especulativa mediante draft model ultraligero (`Qwen4-35B-A3B-Dflash2`).
- API compatible con OpenAI bajo ruta `/v1` en el servidor local.
- Ejecucion en confinamiento (sandbox) sin acceso a red ni directorios del usuario.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de PDFs en local: procesar informes, articulos o contratos de hasta ~128.000 tokens en un Mac de 16 GB, extrayendo formulas, figuras y texto con preguntas posteriores sobre el documento cargado en memoria.
- Asistente de visión por computadora en escritorio: subir capturas de pantalla, diagramas o fotos y obtener descripciones tecnicas, transcripciones o resumenes sin enviar datos a la nube.
- Prototipado de agentes conversacionales sin censura: evaluar comportamiento en dominios creativos (ficcion, guiones, roleplay) o tecnicos sensibles donde los modelos con filtros estrictos rechazan peticiones.
- Investigacion sobre MoE eficiente: estudiar estrategias de streaming de expertos desde disco y comparar velocidad con calidad de respuesta, usando los scripts `report.sh` incluidos.
- Sustituto local de API OpenAI: desplegar la ruta `/v1` del servidor en un Mac para alimentar aplicaciones existentes que esperan formato OpenAI, manteniendo privacidad de datos.
- Generacion de codigo y razonamiento asistido en entornos con restricciones de red: ejecutar el modelo en una maquina con sandbox que bloquea conexiones, como en entornos clasificados o de auditoria.
- Evaluacion de cuantizaciones IQ3_S: benchmark de calidad perceptual frente al modelo sin cuantizar, dentro de la comunidad que investiga cuantizacion agresiva con imatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Datos de rendimiento operativo si publicados:
- En un M1 de 16 GB, un PDF de 21.471 tokens se proceso en 1 min 28 s como texto y uno de 48.697 tokens (con imagenes) en 6 min 20 s con la version 1.8 del motor.
- El motor dispone de 10,4 GB de memoria en uso normal y 11-11,5 GB cuando hay poca presion del sistema.
- El primer arranque tras la instalacion compila programas del motor grafico (~10 MB en cache); en una maquina M1 pasó de 15 s a 7 s de tiempo de arranque con la correccion del 27 de diciembre de 2026.
- Con oMLX como servidor, el rendimiento de escritura es equivalente al de `start.sh`, pero oMLX consume ~0,5 GB adicionales.

## Requisitos de hardware

- VRAM/ memoria unificada: ~10,4-11,5 GB en M1/M2 de 16 GB; macOS 26.4 o superior; 37 GB de disco libre.
- GPU recomendadas: Apple Silicon M1 y M2 de 16 GB (diseno objetivo). No hay datos de compatibilidad con GPUs NVIDIA o AMD.
- Cabe en consumer GPU (Apple Silicon): si, en M1/M2 de 16 GB. No hay datos para NVIDIA consumer (RTX 4090, 3090, etc.).
- Opciones de despliegue: motor Splash 1.9.2 con parche propio (`engine/splash-1.9.2-m1-swiftm1.2`), oMLX 0.8.9+, API OpenAI-compatible; tambien sirve para llama.cpp si el fichero GGUF es compatible (no verificado en la informacion).
- Latencia/throughput: depende de cuantos expertos caben en memoria; el resto se leen de disco. Valores concretos no disponibles, solo el tiempo de procesado de PDF citado arriba.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye tablas comparativas con otros modelos, y no es posible presentar datos verificados de modelos comparables sin inventar cifras.

## Limitaciones y advertencias

- Licencia Apache 2.0: sin restricciones de uso comercial declaradas.
- Modelo "uncensored/heretic": la eliminacion de alineacion de seguridad puede producir respuestas no filtradas; requiere supervision en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion; los modelos de 3 bits presentan mayor degradacion perceptual que las cuantizaciones de 4-6 bits, especialmente en tipos IQ3_XXS.
- Rendimiento dependiente del disco: con 16 GB solo ~1/3 de los expertos residen en memoria; el resto se lee de SSD en cada token, lo que limita throughput.
- Compatibilidad restringida a macOS 26.4+ y Apple Silicon M1/M2; no hay datos de soporte en otras plataformas.
- Instalacion previa al 27 de diciembre de 2026 requiere re-ejecutar el script para actualizar el motor y un fichero de modelo de 5,2 GB (necesita 25 GB libres temporalmente).
- No se ejecuta el modelo y oMLX simultaneamente (comparten RAM, oMLX consume 0,5 GB extra).
- Idiomas soportados no especificados por el autor.
- Tambien se advierte de que al cerrar programas grandes conviene hacerlo antes de arrancar; el script reduce expertos en memoria automaticamente si faltan recursos.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/anerjy/Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF
- Modelo base (GGUF): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo base Heretic (safetensors): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Draft model (decodificacion especulativa): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Splash (paperniuk): https://github.com/paperniuk/splash
- oMLX: https://github.com/jundot/omlx/releases
- Script de instalacion: https://huggingface.co/anerjy/Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF/resolve/main/setup.sh
- Script para oMLX: https://huggingface.co/anerjy/Swift-Qwen4-35B-A3B-Heretic-IQ3_S-GGUF/resolve/main/for_omlx.sh
