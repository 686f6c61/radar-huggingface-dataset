# hellmans/ernie-image-turbo-mflux-q3

## Resumen

hellmans/ernie-image-turbo-mflux-q3 es una conversion cuantizada a Q3 del modelo de difusion texto-a-imagen ERNIE-Image-Turbo de Baidu, realizada con MFlux, el runtime de inferencia en MLX nativo para Apple Silicon. El modelo resuelve un problema concreto: ejecutar un generador de imagenes de ultima generacion de forma local en un Mac sin depender de API externas, reduciendo el peso del unico checkpoint BF16 de 23,1 GB a unicamente 5,2 GB.

La cuantizacion es de 3 bits y se aplica con MLX affine quantization sobre los tres componentes del pipeline: el text encoder, el transformer de difusion y el VAE. El nivel de cuantizacion queda almacenado en los propios pesos, de modo que no hace falta pasar ningun flag de cuantizacion al invocar MFlux. Es una conversion comunitaria de hellmans, no un lanzamiento oficial de Baidu, y hereda la licencia Apache 2.0 del modelo original.

En el momento de redactar esta ficha, el repositorio no registra descargas ni valoraciones, y no se documentan benchmarks ni evaluaciones de calidad perceptual respecto al BF16 original, por lo que la valoracion debe hacerse a partir de su tamano, su compatibilidad con MLX y su licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen con text encoder, transformer y VAE (arquitectura interna exacta no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3 (MLX affine quantization de 3 bits); el repo incluye tambien variantes BF16, Q8, Q6, Q5 y Q4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; tamano del repo 5,2 GB |
| Pipeline | text-to-image |
| Libreria | mflux |
| Modelo base | baidu/ERNIE-Image-Turbo |
| Hardware objetivo | Apple Silicon (MLX) |

## Arquitectura y entrenamiento

El repositorio contiene una conversion, no un entrenamiento. El modelo base baidu/ERNIE-Image-Turbo, de Baidu, es un generador de imagenes a partir de texto; la conversion con MFlux adapta el pipeline completo (text encoder, transformer de difusion y VAE) a MLX y aplica cuantizacion afin de 3 bits a esos tres componentes. La cuantizacion es estandar de MLX, sin tecnicas adicionales documentadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, ya que la model card solo describe el proceso de conversion.

La innovacion relevante de esta ficha no esta en el modelo en si, sino en la escalera de cuantizaciones que acompaña al repo: BF16 (23,1 GB), Q8 (12,4 GB), Q6 (9,5 GB), Q5 (8,1 GB), Q4 (6,6 GB) y Q3 (5,2 GB). Esta ficha corresponde al nivel Q3, el mas agresivo de la serie, pensado para Macs con menos memoria unificada. El nivel de cuantizacion esta embebido en los pesos, por lo que la inferencia no requiere configuracion adicional.

## Capacidades

- Generacion de imagenes a partir de prompts de texto en local, con resolucion configurable (el ejemplo de la model card usa 1024x1024) y semilla fija para reproducibilidad.
- Ejecucion nativa en MLX sobre Apple Silicon, sin necesidad de GPU NVIDIA ni de servicios en la nube.
- Inferencia offline una vez descargados los pesos, con cache local opcional.
- Cuantizacion a 3 bits que reduce el huella de disco y de memoria en comparacion con BF16.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion de imagenes de prueba en desarrollo: con 5,2 GB de pesos y un comando de una linea (`mflux-generate-ernie-image-turbo`), es adecuado para prototipar pipelines de generacion de imagen en un Mac sin depender de API externas.
- Prototipado de productos de diseño en equipos con Apple Silicon: la cuantizacion Q3 permite cargar el modelo en Macs con memoria unificada limitada, util para iterar prompts y revisar composiciones antes de pasar a una version Q4/Q5 o al BF16 para la version final.
- Investigacion academica y experimentos de difusion: el checkpoint local y la semilla configurable permiten reproducir experimentos y comparar variantes de cuantizacion sobre el mismo modelo base.
- Evaluacion de calidad de cuantizacion: al estar disponibles todos los niveles (BF16, Q8, Q6, Q5, Q4 y Q3) en repositorios hermanos, permite medir la degradacion perceptual a 3 bits frente al modelo original.
- Integracion en scripts y pipelines de generacion de imagenes offline: la instalacion con `uv` y el uso por linea de comandos facilitan su encadenamiento con herramientas de procesado de imagen.
- Fine-tuning o adaptaciones posteriores sobre MLX: el formato safetensors-compatible con MLX permite cargar los pesos en herramientas del ecosistema Apple para experimentos de adaptacion (con las limitaciones propias de un checkpoint Q3).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se documentan metricas de calidad perceptual (FID, CLIP score) ni comparativas entre los niveles Q3 a BF16.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 5,2 GB en disco; con el overhead de inferencia en MLX es razonable esperar un consumo de memoria unificada superior al tamano de los pesos, cifra exacta no documentada.
- GPU recomendadas: Apple Silicon exclusivamente (MLX no funciona en GPU NVIDIA ni AMD). Cualquier Mac con memoria unificada suficiente para cargar un modelo de ~5,2 GB mas el overhead de inferencia.
- GPU de consumo: disenado para Apple Silicon; no aplica el concepto de GPU de consumo NVIDIA/AMD para este formato.
- Opciones de despliegue: MFlux (libre, open source), via `mflux-generate-ernie-image-turbo`. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano weights | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|
| hellmans/ernie-image-turbo-mflux-q3 | 5,2 GB (Q3) | Apple Silicon (MLX) | Apache 2.0 | Repo publico, 0 descargas |
| mflux-community/ernie-image-turbo-mflux-bf16 | 23,1 GB | Apple Silicon (MLX) | Apache 2.0 | Repo publico |
| mflux-community/ernie-image-turbo-mflux-q8 | 12,4 GB | Apple Silicon (MLX) | Apache 2.0 | Repo publico |
| mflux-community/ernie-image-turbo-mflux-q6 | 9,5 GB | Apple Silicon (MLX) | Apache 2.0 | Repo publico |
| mflux-community/ernie-image-turbo-mflux-q5 | 8,1 GB | Apple Silicon (MLX) | Apache 2.0 | Repo publico |
| mflux-community/ernie-image-turbo-mflux-q4 | 6,6 GB | Apple Silicon (MLX) | Apache 2.0 | Repo publico |
| baidu/ERNIE-Image-Turbo | No disponible | No disponible en la informacion | Apache 2.0 | Repo original |

Las comparatorias mas directas son las otras cuantizaciones del mismo modelo. La comparativa con otros modelos de difusion texto-a-imagen (Stable Diffusion, FLUX, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion comunitaria, no un lanzamiento oficial de Baidu; en caso de problemas de calidad o comportamiento, el mantenedor de la conversion es hellmans y el equipo de MFlux-Community, no Baidu.
- La cuantizacion a 3 bits es la mas agresiva de la serie y no hay benchmarks ni evaluaciones de calidad perceptual que documenten la degradacion frente a Q4/Q5/BF16; en generacion de imagenes, la cuantizacion agresiva puede afectar a detalles finos y fidelidad al prompt.
- No hay informacion sobre sesgos conocidos, alucinacion (en el sentido de fidelidad al prompt) ni limitaciones de idioma del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene consultar la model card del modelo original (baidu/ERNIE-Image-Turbo) por si incluye terminos o restricciones adicionales.
- La conversión se hizo el 2026-08-03 y el repositorio no registra descargas ni likes; no hay evidencia de uso en produccion.
- La cuantizacion esta embebida en los pesos y no se debe pasar `--quantize`; pasarlo puede provocar errores o re-cuantizacion no deseada.
- Solo es compatible con MLX y Apple Silicon; no es un formato utilizable en CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hellmans/ernie-image-turbo-mflux-q3
- Modelo base original: https://huggingface.co/baidu/ERNIE-Image-Turbo
- MFlux (runtime MLX): https://github.com/filipstrand/mflux
- Comunidad MFlux en Hugging Face: https://huggingface.co/mflux-community
- Variante BF16: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-bf16
- Variante Q8: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q8
- Variante Q6: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q6
- Variante Q5: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q5
- Variante Q4: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q4
