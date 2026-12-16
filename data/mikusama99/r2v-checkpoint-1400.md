# mikusama99/r2v-checkpoint-1400

## Resumen

`mikusama99/r2v-checkpoint-1400` es un checkpoint de pesos LoRA publicado en Hugging Face por el usuario mikusama99, pensado para ser usado junto con el modelo base MiniMax-H3 en una tarea de generacion de video con audio a partir de una imagen de referencia y texto (Ref2VA, referencia a video y audio). No es un modelo autonomo: el repositorio contiene unicamente los pesos adaptados (LoRA de rango 384 sobre 312 capas) y el codigo de inferencia necesario para reproducir el resultado publicado, mientras que el transformer, los codificadores de texto e imagen, los tokenizadores y los VAE de audio y video deben obtenerse por separado del modelo base MiniMax-H3.

El checkpoint corresponde al paso 1400 de un entrenamiento y el repositorio incluye tambien un checkpoint de continuacion en el paso 4400 (`checkpoint-4400/`), con 144 shards DCP compatibles en nombres y formas de tensor con el de 1400. El caso de prueba documentado genera 374 frames a 24 fps (aproximadamente 15,583 segundos) a 1344x768 con audio, usando 22 chunks de 17 frames cada uno, y fue ejecutado originalmente sobre ocho GPU A800.

Su relevancia es acotada pero concreta: se trata de un artefacto de investigacion reproducible, con manifiesto de hashes SHA256, entorno observado y scripts de lanzamiento, orientado a quien quiera replicar o continuar el experimento Ref2VA sobre MiniMax-H3. No hay informacion publicada sobre licencia, idiomas, benchmarks ni tamano de parametros del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 384, alpha 384) sobre 312 capas de un transformer de difusion/autoregresivo MiniMax-H3 (detalles de la arquitectura base no disponibles) |
| Parametros totales | No disponible (el repo pesa 29,3 GB e incluye pesos LoRA, codigo y metadatos; los parametros del modelo base no se indican) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en formato DCP, no se mencionan GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (se remite a los terminos de acceso y licencia del modelo base MiniMax-H3) |
| Formato de pesos | DCP (64 shards en `checkpoint-1400/`, 144 shards en `checkpoint-4400/`), con metadatos DCP, configuracion y estado RNG |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura completa del modelo, sino la capa de adaptacion: un LoRA de rango 384 y alpha 384 aplicado sobre 312 capas del modelo base MiniMax-H3. El codigo incluido en `code/fastvideo/` contiene el punto de entrada de inferencia, el modelo H3, el acondicionamiento, el muestreador autoregresivo (AR sampler), las implementaciones de codificadores y VAE, y el runtime distribuido; `code/fastvideo-kernel/` incluye el codigo fuente opcional de kernels (version original 0.3.2). La inferencia usa `TORCH_SDPA` como backend de atencion, segun la configuracion del checkpoint.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el checkpoint conserva rutas de Parquet de entrenamiento en sus metadatos, aunque la inferencia estandar no accede a ellas. Los parametros por defecto del lanzador reflejan el test original: 50 puntos sigma, semilla 42, 10 chunks de historial generado, KV cache activada y `fix_t` desactivado. La generacion es por chunks de 17 frames, con un prompt de texto por chunk en `ref_text.json`.

## Capacidades

- Generacion de video condicionada por imagen de referencia y texto (Ref2VA: referencia a video y audio).
- Generacion de audio conjuntamente con el video en la salida (el resultado se guarda en `output.mp4`).
- Generacion autoregresiva por chunks: 22 chunks de 17 frames producen 374 frames a 24 fps (aproximadamente 15,583 segundos) a 1344x768.
- Muestreo con parametros configurables (puntos sigma, semilla, historial de chunks, KV cache).
- Ejecucion distribuida multi-GPU mediante `torchrun` (el caso original uso 8 GPU A800).
- Validacion previa de entradas en CPU con `--validate-only`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Reproduccion de experimentos de investigacion: el repositorio incluye `SOURCE_MANIFEST.json`, `SHA256SUMS` y `environment-observed.json`, lo que permite verificar la integridad de los pesos y el codigo y replicar el test de 15 segundos del caso 003 en un entorno CUDA equivalente.
- Generacion de clips cortos a partir de una imagen: usar `ref_image.png` como referencia visual y un prompt de texto por chunk para producir videos de unos 15 segundos a 1344x768 con audio, util en prototipado de contenido audiovisual.
- Continuacion de entrenamiento o evaluacion de checkpoints: el checkpoint 4400 incluido permite comparar la evolucion entre pasos 1400 y 4400 manteniendo compatibilidad de nombres y formas de tensor.
- Integracion en pipelines de video generativo sobre MiniMax-H3: el codigo `fastvideo` incluido expone el sampler AR, el acondicionamiento y los VAE, lo que facilita adaptar la inferencia a otros flujos de generacion condicionada.
- Validacion de entornos de despliegue: el script `run_inference.sh` permite comprobar en CPU (`--validate-only`) que las entradas y rutas son correctas antes de lanzar una ejecucion multi-GPU costosa.
- Estudio de adaptaciones LoRA de rango alto: el LoRA de rango 384 sobre 312 capas es un caso concreto para analizar el efecto de adaptaciones de baja jerarquia en modelos generativos de video y audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de rendimiento es cualitativa: el checkpoint original produjo correctamente el lote de prueba del caso 003, con 374 frames a 24 fps a 1344x768 con audio en ocho GPU A800.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 29,3 GB y la ejecucion de referencia uso 8 GPU A800, por lo que se requiere un entorno multi-GPU de gama alta.
- GPU recomendadas: ocho NVIDIA A800 fueron las usadas en el test original; no se documentan otras configuraciones validadas.
- Cabe en GPU de consumo: no hay informacion que lo confirme; la model card indica que otros numeros de GPU y capacidades de memoria requieren ser probados.
- Opciones de despliegue: el repositorio proporciona `run_inference.sh` con `torchrun` (`NPROC_PER_NODE=8`), `PYTHONPATH` para seleccionar el codigo incluido y `PYTHON_BIN` para elegir el interprete. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Entorno software: Linux, GPU NVIDIA con CUDA, Python 3.12, Torch 2.12.0+cu126, torchvision 0.27.0+cu126, torchaudio 2.11.0+cu126, transformers 5.15.0 y diffusers 0.39.0 (versiones registradas en `environment-observed.json`).
- Latencia y throughput: no disponibles.
- Nota de verificacion: la comprobacion completa de importacion del modelo en la maquina de origen fallo con un `UnicodeDecodeError` al leer metadatos RECORD de paquetes instalados; la validacion de entradas en CPU paso, pero la ejecucion completa en GPU en la maquina destino queda pendiente de probar.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas. Como referencia estructural, el modelo depende del base MiniMax-H3, cuyos terminos de acceso y licencia se aplican de forma separada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar por separado el modelo base MiniMax-H3 (transformer, codificadores de texto e imagen, tokenizadores y VAE de audio y video) y respetar su licencia y condiciones de acceso.
- Licencia del checkpoint no disponible; el uso comercial queda sujeto a los terminos del modelo base.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion.
- La generacion esta limitada por el esquema de chunks de 17 frames y el numero de chunks configurado (22 chunks para unos 15,583 segundos); el historial de chunks por defecto es de 10.
- La ejecucion solo esta documentada y probada en el entorno de origen con 8 GPU A800; otros numeros de GPU y capacidades de memoria no han sido validados.
- La instalacion limpia de dependencias y la inferencia en GPU en una maquina destino quedan sin probar segun la propia model card.
- Se detecto un `UnicodeDecodeError` en la comprobacion completa de importacion del modelo en el entorno de origen, lo que anade riesgo a la puesta en marcha.
- El checkpoint conserva rutas de Parquet de entrenamiento en sus metadatos; la inferencia estandar no las usa, pero conviene revisar los metadatos antes de redistribuir el artefacto.
- El repositorio mezcla pesos, codigo y metadatos en 29,3 GB; no se ofrecen versiones cuantizadas ni formatos ligeros.

## Enlaces

- Hugging Face: https://huggingface.co/mikusama99/r2v-checkpoint-1400
- README del checkpoint 4400 (referenciado en la model card): `README-4400.md` dentro del repositorio
- Manifiesto de codigo fuente: `SOURCE_MANIFEST.json` dentro del repositorio
- Entorno observado: `environment-observed.json` dentro del repositorio
- Dependencias de inferencia: `requirements-inference.txt` y `constraints-runtime.txt` dentro del repositorio
- Script de lanzamiento: `run_inference.sh` dentro del repositorio
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos externos.
