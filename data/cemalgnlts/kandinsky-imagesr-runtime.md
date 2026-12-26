# cemalgnlts/kandinsky-imagesr-runtime

## Resumen

Kandinsky Imagesr Runtime es un repositorio de empaquetado creado por el usuario cemalgnlts que reúne en un único lugar todos los ficheros necesarios para ejecutar el modelo de superresolución Kandinsky-ImageSR-2.0-Flash en su variante cuantizada a INT8. No es un modelo original: agrupa copias sin modificar de los pesos INT8 ConvRot del modelo base de kandinskylab, el encoder VAE procedente de FLUX.1-schnell y el decodificador ligero TAEF1 de madebyollin, junto con el runtime Python oficial de kandinsky-image-sr.

El modelo base resuelve el problema de ampliación de imágenes (superresolución) con factores x1, x2 y x4, y esta variante INT8 reduce el requisito de memoria y acelera la inferencia sobre GPU. El decodificador TAEF1 opcional sustituye al VAE de FLUX para reducir el tiempo de decodificación en aproximadamente un 34 % en ampliación x2 y un 36 % en x4 sobre una NVIDIA A10.

Es relevante para desarrolladores porque permite ejecutar un pipeline de superresolución de alta calidad con pesos cuantizados a 8 bits en un repositorio de 2,3 GB, con licencia MIT y código de ejemplo listo para usar con diffusers y PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para superresolucion de imagenes (pipeline KandinskyImageSRPipeline con transformer, encoder VAE de FLUX y decodificador TAEF1 opcional) |
| Parametros totales | No disponible (el repositorio pesa 2,3 GB con pesos INT8) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | INT8 con cuantizacion ConvRot (fichero Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot.safetensors); VAE y TAEF1 en punto flotante |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | MIT (el VAE procedente de FLUX.1-schnell es Apache 2.0; el resto MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El pipeline combina un transformer de difusion cuantizado a INT8 mediante la técnica ConvRot, que es la versión cuantizada oficial publicada por kandinskylab, con el encoder VAE de FLUX.1-schnell para codificar la imagen de entrada en latentes y un decodificador. El decodificador por defecto es el VAE de FLUX, pero el repositorio incluye también TAEF1 (de madebyollin), un decodificador compacto que reduce considerablemente el tiempo de decodificación. El código del runtime (kandinsky-image-sr) gestiona la carga de los pesos cuantizados, la aceleración y el parámetro `upscale_factor` con opciones de creatividad y solapamiento.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, ni sobre si se aplicaron etapas de RLHF o DPO. Tampoco se detalla el procedimiento de cuantización más allá de la referencia a ConvRot. La innovación técnica destacable de este repositorio es el uso del decodificador TAEF1 como alternativa al VAE de FLUX: el código aplica manualmente el desplazamiento (shift) de 0,1159 y la escala 0,3611 esperados por TAEF1 en los latentes antes de decodificar.

## Capacidades

- Superresolución de imágenes con factores de ampliación x1, x2 y x4.
- Procesamiento imagen a imagen (pipeline image-to-image).
- Control del nivel de creatividad del upscaler mediante el parámetro `creativity` (valor por defecto 4; se recomienda 2 en retratos para reducir aspereza en la textura de la piel).
- Gestión de solapamiento entre parches mediante el parámetro `overlap`.
- Elección de decodificador: VAE de FLUX o TAEF1 (este último más rápido).
- Cuantización INT8 ConvRot para menor huella de memoria y aceleración.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo amplía imágenes x2 o x4 manteniendo fidelidad en dibujos, texto y fotos, según la model card.
- Escalado previo a impresión o publicación: se puede aplicar x2 o x4 a imágenes de 1024x1024 en menos de 3 segundos (x2) o 12 segundos (x4) con TAEF1 en una NVIDIA A10.
- Mejora de miniaturas y capturas en aplicaciones web: la cuantización INT8 permite desplegar el pipeline en GPUs con menos VRAM y tiempos de respuesta bajos.
- Procesamiento por lotes en pipelines de medios: el runtime ofrece un pipeline cargado una sola vez y reutilizable, adecuado para automatizar el escalado de grandes volúmenes de imágenes.
- Restauración de ilustraciones y dibujos lineales: la model card indica que TAEF1 y FLUX obtenían resultados equivalentes en dibujos y texto.
- Retrato fotográfico con control de textura: ajustando `creativity=2` se reduce la aspereza de la piel en retratos de 320 a 960 px.
- Evaluación de cuantización INT8 frente al modelo base: útil para mediciones comparativas de rendimiento y calidad en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos de calidad (PSNR, SSIM, etc.) en la informacion disponible. La model card incluye únicamente datos de tiempo por imagen en una NVIDIA A10 con entrada de 1024x1024, sin contar la carga del modelo:

| Decodificador | x2 | x4 |
|---|---|---|
| TAEF1 | 2,9 s | 11,8 s |
| FLUX | 4,4 s | 18,4 s |

## Requisitos de hardware

- VRAM estimada: no disponible numéricamente. Los pesos INT8 ocupan parte del repositorio de 2,3 GB, pero el pico de VRAM depende de la resolución de entrada y del decodificador usado.
- GPU recomendadas: NVIDIA A10 (medición oficial de tiempos), y por extensión GPUs con al menos capacidad similar; no se especifican otras.
- Compatibilidad con GPU de consumo: no disponible; no se confirma si cabe en RTX 4090, 3090 u otras.
- Opciones de despliegue: runtime oficial `kandinsky-image-sr[convrot]` instalado desde GitHub, con PyTorch 2.14.1 y CUDA 13.0 (índice cu130) y librería `diffusers` (AutoencoderTiny para TAEF1, `KandinskyImageSRPipeline`). No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia: 2,9 s (x2) y 11,8 s (x4) con TAEF1 en A10; 4,4 s (x2) y 18,4 s (x4) con VAE de FLUX.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Licencia | Disponibilidad | Rendimiento | Notas |
|---|---|---|---|---|---|
| cemalgnlts/kandinsky-imagesr-runtime | INT8 ConvRot + VAE/TAEF1 en float | MIT (VAE Apache 2.0) | HF, diffusers + runtime kandinsky-image-sr | 2,9 s (x2) / 11,8 s (x4) en A10 con TAEF1 | Repo empaquetado, no modelo original |
| kandinskylab/Kandinsky-ImageSR-2.0-Flash | Pesos completos | MIT | HF | No disponible | Modelo base oficial |
| kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot | INT8 ConvRot | MIT | HF | No disponible | Solo pesos cuantizados |
| madebyollin/taef1 | Float | MIT | HF | No disponible | Decodificador alternativo, no upscaler completo |

No hay datos de rendimiento de calidad (métricas de imagen) para establecer una comparativa cuantitativa con otros upscalers.

## Limitaciones y advertencias

- Este repositorio es un empaquetado de terceros, no afiliado a los autores originales; conviene revisar los checksums (SHA256SUMS) y las licencias incluidas en `licenses/`.
- Las letras de unos 10 px o menos pueden fusionarse, tanto con TAEF1 como con FLUX.
- En retratos de 320 a 960 px el decodificador TAEF1 hace más áspera la textura de la piel; mitigable con `creativity=2`.
- El encoder de TAEF1 no se utiliza porque añade grano visible a los colores planos.
- La licencia del VAE procedente de FLUX.1-schnell es Apache 2.0, distinta de la MIT del resto; hay que cumplir ambas en uso comercial.
- La cuantización INT8 puede introducir pérdidas de calidad frente al modelo base; no hay datos publicados que lo cuantifiquen.
- El repositorio tiene 0 descargas y 0 likes y se creó el 26 de diciembre de 2026; no hay evidencia de validación por la comunidad.
- No se especifican requisitos máximos de resolución de entrada ni límites de memoria.
- Al ser un modelo de imagen, no tiene capacidades de texto, razonamiento lingüístico ni multilingüismo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cemalgnlts/kandinsky-imagesr-runtime
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Pesos cuantizados oficiales: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot
- Decodificador TAEF1: https://huggingface.co/madebyollin/taef1
- VAE de FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Runtime Python: https://github.com/kandinskylab/kandinsky-image-sr
