# mflux-community/kandinsky-imagesr-2.0-mflux-q3

## Resumen

`mflux-community/kandinsky-imagesr-2.0-mflux-q3` es una conversión cuantizada a 3 bits (Q3) del modelo de superresolución de imágenes Kandinsky-ImageSR-2.0, publicada por la comunidad MFlux-Community. No es un modelo de lenguaje, sino un modelo de imagen a imagen (image-to-image) especializado en reescalado y mejora de resolución, ejecutable localmente en Apple Silicon mediante MLX a través de la herramienta MFlux.

La relevancia de esta versión radica en el tamaño: el repositorio ocupa 2,0 GB, frente a los 8,1 GB de la versión BF16 del mismo modelo, lo que permite ejecutar el pipeline de superresolución en equipos Mac con memoria unificada moderada. La cuantización se aplica tanto al transformer como al VAE usando cuantización afín de MLX a 3 bits, y el nivel de cuantización queda almacenado en los pesos, de modo que no se necesita ningún flag adicional al invocar la herramienta.

Se trata de una conversión no oficial: los pesos originales pertenecen a kandinskylab y la licencia MIT del modelo base se mantiene sin cambios. El VAE incluido procede de black-forest-labs/FLUX.1-schnell y está licenciado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para superresolucion; transformer + VAE, segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | Q3 (cuantizacion afin de MLX a 3 bits en transformer y VAE); el repo ofrece tambien BF16, Q8, Q6, Q5 y Q4 |
| Idiomas soportados | no aplica (modelo de imagen); no disponibles en metadatos |
| Licencia | MIT (modelo base); VAE bajo Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 2,0 GB |
| Libreria | mflux |
| Pipeline | image-to-image |
| Modelo base | kandinskylab/Kandinsky-ImageSR-2.0 |
| Version de conversion | MFlux 0.25.0 (2026-12-23) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo original ni sus datos de entrenamiento. Lo que sí se indica es que la conversión emplea cuantización afín de MLX a 3 bits aplicada de forma uniforme al transformer y al VAE, y que el nivel de cuantización se almacena en los propios pesos. El VAE proviene de FLUX.1-schnell (Apache 2.0), lo que sugiere un pipeline de difusión latente con un autoencoder compartido con la familia FLUX.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo original. Los pesos de este repositorio solo difieren de la versión original por la conversión a MLX y la cuantización.

## Capacidades

- Superresolución de imágenes (upscaling) mediante el pipeline image-to-image, con factor de reescalado configurable (el ejemplo de la model card usa `--upscale-factor 4`).
- Mejora de detalle y reconstrucción de imágenes de baja resolución.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- Integración con la CLI `mflux-upscale-kandinsky-imagesr` de MFlux.
- No es un modelo de texto: no tiene capacidades de generación de lenguaje, razonamiento, código, tool calling, agentes ni multilingüismo.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Restauración de fotografías antiguas o escaneos de baja resolución: el modelo reescala la imagen con un factor configurable (por ejemplo, 4x) para recuperar detalle antes de archivarla o imprimirla, aprovechando su tamaño reducido de 2,0 GB para ejecutarlo en un Mac portátil.
- Preparación de assets para impresión: ampliar ilustraciones o imágenes de producto a resolución de impresión sin depender de servicios en la nube, manteniendo los datos en local.
- Mejora de miniaturas y capturas en pipelines de publicación: integrar la CLI de MFlux en un script que procese por lotes imágenes de baja resolución antes de subirlas a una web o catálogo.
- Prototipado de pipelines de visión por computador: generar versiones ampliadas de imágenes de entrenamiento o validación para modelos de detección y segmentación, con coste cero de API.
- Flujos de trabajo offline en entornos con restricciones de privacidad: al ejecutarse íntegramente en local con MLX, es adecuado para material médico, forense o confidencial que no puede enviarse a servicios externos.
- Evaluación de cuantización en producción: comparar la calidad de Q3 frente a Q4, Q5, Q6, Q8 y BF16 (todos publicados por MFlux-Community) para elegir el equilibrio entre tamaño y fidelidad en un Mac con memoria unificada limitada.
- Educación y demos: ejecutar un modelo de superresolución de última generación en un aula o portátil Apple sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (PSNR, SSIM, LPIPS) ni comparativas cuantitativas entre los distintos niveles de cuantización.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 2,0 GB en disco; en inferencia hay que sumar las activaciones y el estado del pipeline, por lo que se recomienda al menos 4-6 GB de memoria unificada libre para el factor 4x. No se proporcionan cifras oficiales.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX. No está pensado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Mac con memoria unificada; no aplica a GPU de consumo NVIDIA/AMD porque la librería es MLX.
- Opciones de despliegue: MFlux (`uv tool install --upgrade mflux`), con el comando `mflux-upscale-kandinsky-imagesr`; descarga previa con `hf download` para uso local. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Licencia | Notas |
|---|---|---|---|---|
| mflux-community/kandinsky-imagesr-2.0-mflux-q3 (este) | 2,0 GB | MLX safetensors Q3 | MIT (VAE Apache 2.0) | Conversion comunitaria para Apple Silicon |
| mflux-community/kandinsky-imagesr-2.0-mflux-q4 | 2,4 GB | MLX safetensors Q4 | MIT (VAE Apache 2.0) | Misma familia, mayor fidelidad |
| mflux-community/kandinsky-imagesr-2.0-mflux-q8 | 4,4 GB | MLX safetensors Q8 | MIT (VAE Apache 2.0) | Misma familia, cuantizacion de 8 bits |
| mflux-community/kandinsky-imagesr-2.0-mflux-bf16 | 8,1 GB | MLX safetensors BF16 | MIT (VAE Apache 2.0) | Version sin cuantizar de referencia |
| kandinskylab/Kandinsky-ImageSR-2.0 | no disponible | no disponible | MIT | Modelo original, no optimizado para MLX |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad entre estas variantes ni frente a otros modelos de superresolución.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial: no cuenta con el respaldo de los autores del modelo original y puede presentar diferencias de comportamiento frente a la versión oficial.
- La cuantización a 3 bits puede degradar la fidelidad de la reconstrucción en texturas finas, texto en la imagen o detalles de alta frecuencia; no hay métricas publicadas que cuantifiquen esta pérdida.
- Riesgo de artefactos y alucinación visual: como todo modelo generativo de imagen, puede inventar detalle inexistente al ampliar.
- Restricciones de licencia: el modelo base es MIT, pero el VAE incluido es Apache 2.0 (FLUX.1-schnell); hay que revisar la model card original para términos completos y posibles restricciones de uso.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a CPU convencional sin reconversión.
- La model card no documenta límites de resolución de entrada, número máximo de pasos ni parámetros de muestreo recomendados.
- No hay información sobre sesgos del modelo ni sobre su comportamiento con dominios específicos (rostros, documentos, imágenes médicas).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q3
- Modelo base original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Repositorio MFlux: https://github.com/filipstrand/mflux
- Organización MFlux-Community: https://huggingface.co/mflux-community
- Variante BF16: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-bf16
- Variante Q8: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q8
- Variante Q6: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q6
- Variante Q5: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q5
- Variante Q4: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q4
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
