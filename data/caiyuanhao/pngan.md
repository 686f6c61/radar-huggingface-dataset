# CaiYuanhao/PNGAN

## Resumen

PNGAN es un conjunto de tres modelos de eliminación de ruido de imagen (denoising) publicados junto al artículo "Learning to Generate Realistic Noisy Images via Pixel-level Noise-aware Adversarial Training", presentado en NeurIPS 2021 por Cai Yuanhao y colaboradores. El repositorio de Hugging Face no contiene un modelo generativo único, sino los pesos de inferencia de tres denoisers concretos: dos instancias de MIRNet (entrenadas sobre los benchmarks SIDD y PolyU) y una instancia de RIDNet (entrenada sobre el benchmark Nam).

El problema que resuelve es la restauración de imágenes RGB con ruido real, es decir, ruido procedente de sensores de cámara en condiciones de baja iluminación, no ruido gaussiano sintético. El método PNGAN propone generar pares ruido-limpio realistas mediante entrenamiento adversario con conciencia de ruido a nivel de píxel, de modo que los denoisers aprendan a tratar distribuciones de ruido complejas y correlacionadas.

La relevancia actual es acotada pero concreta: se trata de checkpoints pequeños (repositorio de 0,3 GB en total), en formato SafeTensors, con licencia MIT, pensados para tareas de restauración fotográfica y pipelines de imagen-a-imagen. No es un modelo de lenguaje ni un transformer multimodal, por lo que las métricas de contexto, parámetros lingüísticos o tool calling no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales de restauracion de imagen: MIRNet (dos checkpoints) y RIDNet (un checkpoint) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision original SafeTensors) |
| Idiomas soportados | no aplica (procesa imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (`.safetensors`); los `.pth` originales estan enlazados desde el repositorio de GitHub |
| Entrada | tensores RGB en rango `[0, 1]`; MIRNet requiere padding a multiplo de cuatro en ambos ejes y recorte posterior |
| Tamano del repositorio | 0,3 GB |
| Libreria | PyTorch |
| Pipeline declarado | image-to-image |

## Arquitectura y entrenamiento

Los tres checkpoints son denoisers convolucionales. MIRNet es una arquitectura multi-escala con mecanismos de atencion y fusión de características que opera sobre representaciones a varias resoluciones; RIDNet es una red de denoising residual más ligera basada en módulos de atención. Ambos se cargan como `state_dict` en las arquitecturas correspondientes del repositorio PNGAN.

El entrenamiento se describe en el artículo de NeurIPS 2021: en lugar de entrenar el denoiser con ruido sintético, PNGAN aprende a generar imágenes ruidosas realistas mediante un esquema adversario con conciencia de ruido a nivel de píxel, y usa esos pares generados para supervisar el denoiser. Los checkpoints publicados aquí son los denoisers resultantes, entrenados por separado sobre los conjuntos SIDD, PolyU y Nam. No se dispone en la información proporcionada de detalles sobre número de tokens, composición exacta del dataset, ni de si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Eliminación de ruido en imágenes RGB reales (ruido de sensor), no solo ruido gaussiano sintético.
- Restauración de imagen en pipelines image-to-image.
- Tres variantes especializadas por dominio de ruido: MIRNet-SIDD, MIRNet-PolyU y RIDNet-Nam.
- Entrada en rango `[0, 1]`; MIRNet admite imágenes de cualquier tamaño tras padding a múltiplo de cuatro.
- Carga directa de pesos en SafeTensors mediante `safetensors.torch.load_file`.
- Demo interactiva en Hugging Face Space para comparar entrada ruidosa y salida restaurada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Restauración de fotografía nocturna: aplicar MIRNet-SIDD a imágenes tomadas con ISO alto para reducir ruido de sensor manteniendo detalle, usando el padding a múltiplo de cuatro y el recorte posterior documentado.
- Preprocesado en pipelines de visión por computador: limpiar imágenes antes de pasarlas a un detector o clasificador, ya que el ruido de sensor degrada la precisión de etapas posteriores.
- Fotografía computacional en dispositivos: RIDNet-Nam es la variante más ligera y puede integrarse en flujos de post-procesado de cámaras o apps móviles donde el coste por imagen es crítico.
- Restauración de archivos fotográficos: recuperar imágenes históricas o de baja calidad con ruido real usando el checkpoint cuyo dominio de entrenamiento (SIDD, PolyU o Nam) se ajuste mejor al tipo de ruido.
- Investigación en denoising: servir como baseline reproducible con pesos en SafeTensors y script de inferencia de referencia para comparar nuevos métodos.
- Evaluación comparativa de denoisers: al incluir tres modelos en un mismo repositorio con la misma interfaz de carga, permite comparar MIRNet frente a RIDNet sobre una misma imagen de entrada.
- Docencia y demos: el Space de Hugging Face permite mostrar el efecto del denoising sin escribir código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los conjuntos de evaluación asociados a cada checkpoint (SIDD, PolyU, Nam) pero no incluye cifras de PSNR, SSIM ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 0,3 GB, por lo que cada checkpoint individual es previsiblemente pequeño y cabe en GPUs de consumo.
- GPU recomendadas: no disponible de forma explícita; al ser modelos convolucionales pequeños, cualquier GPU con soporte PyTorch (incluidas RTX de gama media) debería poder ejecutarlos.
- Cabe en GPU de consumo: muy probablemente sí, dado el tamaño del repositorio; no se confirma con cifras oficiales.
- Opciones de despliegue: PyTorch nativo con `safetensors`, script de referencia `test_denoiser.py` del repositorio PNGAN y el Space de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PNGAN (MIRNet/RIDNet) | Denoiser convolucional | no disponible | no aplica | MIT | Hugging Face + GitHub |
| Alternativas de denoising | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas concretas de la misma categoría (por ejemplo, otros denoisers publicados para SIDD o PolyU). Se indica "no disponible" en lugar de estimar cifras.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Cada checkpoint está especializado en el dominio de ruido de su conjunto de entrenamiento (SIDD, PolyU o Nam); su rendimiento puede degradarse fuera de ese dominio.
- Requiere cargar el `state_dict` en la arquitectura MIRNet o RIDNet correspondiente del repositorio PNGAN; no es un modelo autónomo con `from_pretrained` estándar de Transformers.
- MIRNet exige padding a múltiplo de cuatro en ambos ejes y recorte de la salida; omitir este paso produce resultados incorrectos.
- Entrada limitada a tensores RGB en `[0, 1]`; no se documenta soporte para otros espacios de color o rangos.
- Riesgo de artefactos o suavizado excesivo en imágenes con texturas finas, habitual en denoisers convolucionales; no cuantificado en la información disponible.
- Sesgos: no disponible; no se documentan sesgos específicos, aunque al ser modelos visuales pueden heredar sesgos de los datasets de entrenamiento.
- Licencia MIT: permite uso comercial con atribución, pero conviene revisar las condiciones de los datasets originales (SIDD, PolyU, Nam) si se redistribuyen datos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/PNGAN
- Space de demostración: https://huggingface.co/spaces/CaiYuanhao/PNGAN
- Repositorio GitHub: https://github.com/caiyuanhao1998/PNGAN
- Script de inferencia de referencia: https://github.com/caiyuanhao1998/PNGAN/blob/66415eda5ec16fd9515b4e43cf34990c6f931772/test_denoiser.py
- Sección de eliminación de ruido del repositorio: https://github.com/caiyuanhao1998/PNGAN#noise-removal
- Artículo (arXiv): https://arxiv.org/abs/2204.02844
