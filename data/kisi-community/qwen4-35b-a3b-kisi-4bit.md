# kisi-community/Qwen4-35B-A3B-kisi-4bit

## Resumen

Qwen4-35B-A3B-kisi-4bit es una conversión al formato de archivo único KISI 4.3.3 (extensión `.kisi4`) del modelo Qwen4-35B-A3B de Qwen, una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, distribuidos en 256 expertos con enrutado top-8. La conversión la publica la comunidad kisi-community y está destinada a ejecutarse en Apple Silicon mediante el motor bihaba-serve.

El archivo `.kisi4` es una copia byte a byte del checkpoint cuantizado a 4 bits de MLX (`mlx-community/Qwen4-35B-A3B-4bit`): los 2604 tensores de origen, incluidas 333 matrices de la torre de visión, son idénticos byte a byte. El archivo, de 32,2 GB (30,0 GiB), empaqueta pesos, tokenizador, plantilla de chat y tokens de fin de turno en un solo fichero con alineación a 64 bytes para todos los tensores. La relevancia es operativa: permite desplegar un MoE multimodal de 35B en un Mac de 48 GB o más con una sola descarga y sin carpeta de pesos dispersa, manteniendo el rendimiento del checkpoint MLX original (72,5 frente a 72,9 tok/s de decodificación mediana en un M1 Max de 64 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con extensiones Qwen4 (hyper-connections, embeddings n-gram PLE, indexador QSA) y torre de visión ViT |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token; 256 expertos, enrutado top-8 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (affine), grupo 64 (QPACK), heredada del checkpoint MLX; router y tablas n-gram sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.kisi4` (KISI 4.3.3), archivo único de 32,2 GB (30,0 GiB); 2604 tensores, 333 de ellos de visión |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE con 35B de parámetros totales y unos 3B activos por token, 256 expertos y selección top-8. La conversión KISI añade lo que la model card denomina extensiones Qwen4: hyper-connections, embeddings n-gram PLE y un indexador QSA. Esa familia de mecanismos está recogida en el perfil de familia 3 de la especificación KISI 4.3.3. Se incluye la torre de visión completa (ViT), lo que habilita la entrada de imágenes; la model card reporta 183 ms de latencia del ViT, idéntica a la del checkpoint MLX.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO) no están disponibles en la información proporcionada. La model card tampoco documenta innovaciones de decodificación del modelo en sí; lo que sí describe es la conversión: escrita con kisi-convert 0.4.0 aplicando las reglas del escritor KISI 4.3.3 W03 (semilla n-gram 1234) y W04 (nombres de tensores y formas de la tabla n-gram), y verificada tensor a tensor con hash SHA-256 y un `value_root` reproducible. El único componente del checkpoint MLX que no se incluye es la cabeza MTP (carpeta `mtp/`).

## Capacidades

- Generación de texto en el pipeline `image-text-to-text`, con entrada de imágenes mediante la torre ViT incluida.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la información disponible).
- Procesamiento multimodal imagen-texto: misma salida de 48 tokens que el checkpoint MLX con la misma imagen y prompt, según la model card.
- Enrutado MoE con 256 expertos y top-8, que reduce el coste por token a unos 3B de parámetros activos.
- Ejecución en un solo archivo con tokenizador y plantilla de chat embebidos, sin pasos de configuración adicionales.
- Soporte de decodificación especulativa mediante el motor bihaba-serve (modo "greedy with speculation" usado en las mediciones), aunque la cabeza MTP no está incluida en el archivo.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en Mac: ejecución de un MoE de 35B con entrada de imagen en un equipo Apple Silicon de 48 GB o más, cargando un único `.kisi4` con bihaba-serve 1.9.7 o superior y sin gestionar una carpeta de pesos dispersa.
- Servidor de desarrollo y pruebas en estación de trabajo: un solo comando (`bihaba-serve serve --model ... --port 8090`) expone el modelo por HTTP en el puerto 8090, adecuado para prototipar pipelines de visión y lenguaje.
- Despliegue con presupuesto de memoria ajustado: la cuantización de 4 bits en grupo 64 reduce el peso a 30,0 GiB, lo que permite encajar el modelo en Macs de 48 GB donde un checkpoint de mayor precisión no cabría.
- Verificación de integridad en entornos regulados: el `value_root` y el SHA-256 del archivo publicados permiten comprobar con `kisi-convert periksa` que el modelo desplegado es exactamente el publicado, con hash por tensor y de los archivos embebidos.
- Comparación de rutas de inferencia: el modelo sirve para validar paridad entre la carpeta MLX y el formato KISI con el mismo motor, con resultados idénticos en 9 de 9 ejecuciones usando los mismos kernels.
- Flujos de trabajo offline en portátil: el archivo único simplifica la distribución a máquinas sin acceso a Internet, ya que incluye pesos, tokenizador, plantilla de chat y tokens de fin de turno.
- Investigación sobre cuantización y formatos de empaquetado: los datos publicados (paridad de tokens, latencia de carga en frío de 5053 ms, ausencia de copias de tensores al cargar) sirven como referencia para evaluar el coste del formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye mediciones de ingeniería en Apple M1 Max de 64 GB con bihaba-serve 1.9.6, 3 prompts × 3 modos (greedy con especulación, greedy y muestreo con semilla) y 64 tokens:

| Metrica | Carpeta MLX (descargada) | Este `.kisi4` |
|---|---|---|
| Tokens con los mismos kernels | — | Identicos en 9/9 ejecuciones |
| Decodificacion mediana | 72,9 tok/s | 72,5 tok/s (−0,5 %) |
| Carga desde cache fria (`sudo purge`) | 5075 ms | 5053 ms |
| Tensores copiados al cargar | 5 (tensores de router no alineados) | 0 |

Con la configuración por defecto, 8 de 9 ejecuciones producen los mismos tokens: cinco tensores de router de la carpeta MLX no están alineados a 16 bytes y el motor usa para ellos un kernel matriz-vector anterior, mientras que en el `.kisi4` todos los tensores están alineados a 64 bytes. Con los mismos kernels en ambas rutas, todos los tokens coinciden. Latencia del ViT: 183 ms en ambos. No se dispone de resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 30,0 GiB (32,2 GB) para los pesos en 4 bits; la model card recomienda un Mac de 48 GB o más para alojar el modelo con margen.
- GPU o equipo recomendado: Apple Silicon con soporte de bihaba-serve 1.9.6 o superior (imagen a partir de 1.9.7); las mediciones documentadas se hicieron en un Apple M1 Max de 64 GB.
- GPU de consumo no Apple: no disponible; el formato KISI y el motor bihaba-serve que se documentan son específicos de Apple Silicon.
- Opciones de despliegue: bihaba-serve (`bihaba-serve serve --model <ruta>.kisi4 --port 8090`). El checkpoint de origen puede ejecutarse con MLX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación mediana de 72,5 tok/s y carga en frío de 5053 ms en M1 Max de 64 GB; 0 tensores copiados durante la carga; ViT en 183 ms.
- Almacenamiento: 32,2 GB para el archivo único.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento / notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-kisi-4bit | 35B totales, ~3B activos (256 expertos, top-8) | no disponible | `.kisi4`, 32,2 GB | Apache 2.0 | 72,5 tok/s de decodificación en M1 Max; 48 tokens idénticos al checkpoint MLX con entrada de imagen |
| mlx-community/Qwen4-35B-A3B-4bit | 35B totales, ~3B activos | no disponible | Carpeta MLX, cuantización 4 bits | Apache 2.0 (heredada) | 72,9 tok/s; 5 tensores de router no alineados a 16 bytes; incluye cabeza MTP |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Pesos originales | Apache 2.0 | Modelo base sin cuantizar; métricas no disponibles en la información proporcionada |

## Limitaciones y advertencias

- Solo ejecuta en Apple Silicon con bihaba-serve 1.9.6 o superior; la entrada de imagen exige bihaba-serve 1.9.7 o superior. No hay ruta documentada en GPUs NVIDIA o AMD.
- No incluye la cabeza MTP (carpeta `mtp/` del checkpoint MLX), por lo que cualquier función que dependa de ella no estará disponible en este archivo.
- La cuantización de 4 bits afín en grupo 64 introduce pérdida de precisión frente a los pesos originales; no se publican evaluaciones de calidad que cuantifiquen ese impacto.
- Con la configuración por defecto del motor, 1 de cada 9 ejecuciones medidas difirió del checkpoint de origen por la selección de kernel en cinco tensores de router; con kernels iguales los resultados coinciden.
- La model card no documenta sesgos, tasas de alucinación, idiomas soportados ni longitud de contexto; deben verificarse con el modelo base antes de usarlo en producción.
- La licencia Apache 2.0 se hereda del modelo base; hay que consultar los términos completos de Qwen/Qwen4-35B-A3B para obligaciones de atribución y uso.
- El repositorio lleva asociado un `value_root` y un SHA-256 concretos; una re-descarga debe verificarse con `kisi-convert periksa` y `shasum -a 256`, ya que el modelo ha sido modificado respecto al original solo en el formato.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, con creación el 18 de diciembre de 2026: es una conversión comunitaria muy reciente y sin validación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/kisi-community/Qwen4-35B-A3B-kisi-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint MLX de origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Motor bihaba-serve: https://github.com/boybarley/bihaba-serve
- Herramienta kisi-convert: https://github.com/boybarley/kisi-convert (doi:10.5281/zenodo.25386188)
- Especificación KISI: https://github.com/boybarley/kisi-format (doi:10.5281/zenodo.25385822)
