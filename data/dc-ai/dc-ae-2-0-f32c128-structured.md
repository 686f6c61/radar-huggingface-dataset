# dc-ai/dc-ae-2.0-f32c128-structured

## Resumen

DC-AE 2.0 f32c128-structured es un autoencoder de imagenes distribuido por dc-ai como componente del ecosistema DC-Gen 2.0. Su funcion es comprimir y reconstruir imagenes en un espacio latente de 128 canales, actuando como codificador y decodificador dentro de pipelines de generacion de imagenes texto-a-imagen. Se publica en formato nativo PyTorch (`.pt`) con pesos FP32, y se debe descargar desde la raiz del checkout de DC-Gen.

El modelo se integra con el generador dc-ai/DC-Gen-2.0-AnyFlow-FLUX.2-dev-f32c128-structured, donde se configura con un factor de escala de 0,6936. El repositorio ocupa 1,9 GB, lo que es coherente con un autoencoder convolucional de 128 canales en precision completa. No se dispone de informacion sobre arquitectura interna, parametros, licencia ni idiomas.

Es relevante porque los autoencoders de alta compresion (128 canales) permiten a los modelos de difusion operar en espacios latentes mas ricos que los VAE clasicos de 4 u 8 canales, a costa de mayor coste computacional en el codificador y decodificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de imagenes (codificador/decodificador), detalle interno no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`.pt`), FP32 |

## Arquitectura y entrenamiento

La model card indica que se trata de un autoencoder de imagenes con 128 canales latentes (`f32c128`) en formato nativo PyTorch de DC-Gen 2.0. El nombre sugiere precision FP32 y 128 canales en el espacio latente, pero no se detalla la arquitectura interna (tipos de capas, profundidad, uso de atencion o convoluciones, funcion de perdida).

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens o imagenes, procesos de regularizacion, ni innovaciones tecnicas especificas. Tampoco se documenta si el entrenamiento empleo reconstruccion perceptual, adversarial o combinaciones de perdidas.

## Capacidades

- Codificacion de imagenes a un espacio latente de 128 canales.
- Decodificacion de latentes de vuelta a imagenes RGB.
- Integracion como componente de pipelines de difusion texto-a-imagen (DC-Gen 2.0).
- Configuracion mediante el parametro `autoencoder.scaling_factor=0.6936`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, multilingue, vision de alto nivel, audio ni modo de pensamiento.

## Casos de uso

- Generacion de imagenes texto-a-imagen: el autoencoder se empareja con DC-Gen-2.0-AnyFlow-FLUX.2-dev-f32c128-structured para codificar y decodificar imagenes durante la difusion en el espacio latente.
- Edicion de imagenes basada en latentes: al disponer de codificador y decodificador separados, puede usarse para invertir imagenes a latentes, aplicar transformaciones y reconstruir el resultado.
- Compresion de imagenes para almacenamiento o transmision: el espacio latente de 128 canales ofrece una representacion compacta que puede almacenarse y decodificarse posteriormente.
- Investigacion en espacios latentes: permite estudiar propiedades de representaciones de 128 canales frente a VAE de 4 u 8 canales en tareas de reconstruccion.
- Fine-tuning de modelos de difusion: sirve como autoencoder fijo para entrenar o adaptar modelos generativos sobre su espacio latente.
- Integracion en demos de DC-Gen 2.0: se descarga mediante `hf download` y se referencia en `projects/DC-Gen-2.0/DC-AE-2.0.md` para ejecutar el pipeline completo.
- Evaluacion de reconstruccion: util para medir fidelidad de reconstruccion (PSNR, SSIM, LPIPS) en comparacion con otros autoencoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio pesa 1,9 GB en FP32, lo que sugiere un requisito de memoria en torno a 2-4 GB para cargar los pesos, mas el espacio de activaciones segun la resolucion de imagen.
- GPU recomendadas: no disponibles; al ser un autoencoder convolucional, deberia ejecutarse en GPUs consumer con suficiente VRAM, aunque no se especifica.
- Compatibilidad con GPU consumer: probablemente si, dado el tamano del repositorio, pero no confirmado por el autor.
- Opciones de despliegue: formato nativo PyTorch de DC-Gen 2.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Canales latentes | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DC-AE 2.0 f32c128-structured | Autoencoder de imagenes | 128 | PyTorch (.pt) | no disponible | Hugging Face (dc-ai) |
| FLUX.1 VAE | Autoencoder de imagenes | 16 | safetensors | no disponible en esta ficha | Hugging Face |
| SDXL VAE | Autoencoder de imagenes | 4 | safetensors | no disponible en esta ficha | Hugging Face |

La comparativa se basa en caracteristicas generales conocidas de autoencoders de difusion; no se dispone de datos de rendimiento ni de licencias verificadas para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo.
- Riesgo de alucinacion no aplica directamente (no es un modelo de lenguaje), pero la reconstruccion puede introducir artefactos o perdida de detalle.
- No se documentan limitaciones de resolucion, dominio de imagenes ni idiomas.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- El modelo requiere el ecosistema DC-Gen 2.0 y un formato nativo PyTorch, lo que limita su portabilidad a otros frameworks.
- El factor de escala (`0.6936`) debe configurarse correctamente para evitar desviaciones en la generacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dc-ai/dc-ae-2.0-f32c128-structured
- Modelo generador asociado: https://huggingface.co/dc-ai/DC-Gen-2.0-AnyFlow-FLUX.2-dev-f32c128-structured
