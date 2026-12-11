# MedMLX/sam3-interactive

## Resumen

MedMLX/sam3-interactive es un conjunto de pesos en formato MLX (float32) que contiene la cabeza interactiva de segmentación de SAM 3, el modelo de Segment Anything de Meta AI. No es un modelo nuevo ni reentrenado: es una conversión de los tensores del *prompt encoder*, el *mask decoder* y el `no_mem_embed` del tracker de `sam3.pt` (facebook/sam3, commit `3c879f39826c281e95690f02c7821c4de09afae7`), renombrados al espacio `inst_interactive_predictor.model.*` y con los kernels de convolución en el layout *channels-last* de MLX. Lo publica MedMLX, un proyecto centrado en inferencia de imagen médica en Apple Silicon.

El problema que resuelve es concreto: los pesos de imagen de SAM 3 en MLX (mlx-community/sam3-image) no incluyen la cabeza interactiva, de modo que no permiten segmentación guiada por punto, caja o máscara al estilo SAM 1. Este repositorio aporta esos tensores para que la librería sam3-mlx pueda construir el modelo con `enable_inst_interactivity=True` y ejecutar `predict_inst` de forma nativa en chips Apple (M-series).

Es relevante ahora por dos motivos: permite flujos de segmentación interactiva totalmente locales en Mac, sin GPU NVIDIA ni servicios en la nube, algo útil en imagen médica por motivos de privacidad; y sirve como referencia de conversión fiel, ya que el autor documenta que cada valor convertido coincide con el tensor correspondiente de `sam3.pt`. El tamaño del checkpoint es de 4.221.841 parámetros, coherente con una cabeza ligera sobre un backbone de imagen que se distribuye por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza interactiva de SAM 3 (prompt encoder + mask decoder + `no_mem_embed` del tracker); transformer de segmentación con backbone ViT distribuido aparte |
| Parametros totales | 4.221.841 (solo la cabeza interactiva; el backbone de imagen no está incluido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantizacion | float32 nativo MLX; no se documentan otras precisiones |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | SAM License (`license: other`, `license_name: sam-license`) |
| Formato de pesos | safetensors en MLX (channels-last para convoluciones) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la cabeza interactiva de SAM 3: un *prompt encoder* que codifica puntos, cajas y máscaras de entrada, y un *mask decoder* que produce máscaras y puntuaciones de IoU predicho, más el `no_mem_embed` del tracker de vídeo. Los tensores se han renombrado al esquema `inst_interactive_predictor.model.*`, igual que hace el constructor de imagen de upstream, y las convoluciones se han transpuesto al layout channels-last que espera MLX. El backbone de imagen (ViT) no forma parte de este repositorio y debe obtenerse de mlx-community/sam3-image.

No hay entrenamiento ni ajuste fino: los pesos "have not been retrained", según la model card. La única validación reportada es de equivalencia numérica: cada valor convertido es igual al tensor correspondiente de `sam3.pt`; sobre tres imágenes médicas con prompts de punto, caja y combinados, la cabeza MLX y el SAM 3 de PyTorch upstream (commit `2814fa6`) con las mismas características de imagen produjeron las mismas puntuaciones de IoU predicho, logits de baja resolución con diferencia máxima de 3e-4 y máscaras que difieren como mucho en un píxel. El autor subraya que es una comprobación de conversión, no una validación clínica.

## Capacidades

- Segmentación interactiva guiada por punto: `predict_inst` con `point_coords` y `point_labels`.
- Segmentación guiada por caja delimitadora.
- Segmentación guiada por máscara de entrada (prompts combinados de punto, caja y máscara).
- Predicción de puntuaciones de IoU junto con las máscaras, útil para filtrar resultados de baja confianza.
- Integración con el tracker de SAM 3 mediante el `no_mem_embed` incluido, aunque la model card no detalla flujos de vídeo.
- Ejecución nativa en Apple Silicon vía MLX, sin CUDA.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para generación de máscaras.

## Casos de uso

- Anotación interactiva de imágenes médicas en local: un radiólogo marca un punto o dibuja una caja sobre una lesión y el modelo devuelve la máscara; al ejecutarse en un Mac con MLX, los datos no salen del equipo, lo que encaja con requisitos de privacidad.
- Preetiquetado para datasets de segmentación: generar máscaras candidatas sobre lotes de imágenes y revisarlas por humanos, reduciendo el coste de anotación manual antes de un ajuste fino supervisado.
- Herramientas de escritorio para investigación en imagen médica: integración en aplicaciones macOS nativas mediante sam3-mlx, con `enable_inst_interactivity=True`, para segmentar estructuras a partir de prompts del usuario.
- Segmentación guiada por caja en pipelines de análisis: delimitar una región de interés con una caja y obtener la máscara precisa para medir áreas o volúmenes en estudios de investigación.
- Refinamiento iterativo de máscaras: usar la máscara previa como prompt de entrada junto con puntos correctivos para mejorar el resultado en varias pasadas, aprovechando la puntuación de IoU para decidir si aceptar.
- Prototipado y docencia: reproducir el comportamiento de SAM 3 en PyTorch sobre Apple Silicon para comparar resultados, dado que la conversión está verificada numéricamente contra upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la equivalencia con PyTorch upstream: logits de baja resolución con diferencia máxima de 3e-4 y máscaras con diferencia máxima de un píxel en tres imágenes médicas. No hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM: no disponible; la cabeza ocupa unos 4,2 M de parámetros en float32 (decenas de MB), pero el consumo real lo determina el backbone de imagen de SAM 3, que se carga aparte.
- Hardware objetivo: Apple Silicon (M-series) mediante MLX; no está pensado para GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; encaja en Mac con memoria unificada, si bien el requisito concreto de memoria unificada para el backbone no está documentado.
- Despliegue: librería sam3-mlx (`uv pip install "sam3-mlx>=0.4.2"`), construcción con `build_sam3_image_model(enable_inst_interactivity=True)` y `Sam3Processor`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MedMLX/sam3-interactive | 4,2 M (solo cabeza) | no aplica | safetensors MLX | SAM License | Cabeza interactiva para Apple Silicon; requiere backbone de mlx-community/sam3-image |
| mlx-community/sam3-image | no disponible | no aplica | MLX | SAM License | Pesos de imagen de SAM 3 en MLX, sin cabeza interactiva |
| facebook/sam3 | no disponible | no aplica | PyTorch | SAM License | Modelo original de Meta AI, referencia upstream |

## Limitaciones y advertencias

- No es un modelo completo: sin el backbone de imagen de mlx-community/sam3-image no produce máscaras.
- Los pesos no se han reentrenado; heredan los sesgos y errores de SAM 3.
- La precisión de SAM 3 en imágenes médicas no está establecida; la validación realizada es de conversión numérica, no clínica.
- Uso declarado solo para investigación y educación; las salidas requieren revisión humana.
- Licencia SAM License: las publicaciones que usen los pesos deben reconocer SAM; conviene revisar el archivo LICENSE para condiciones de uso comercial.
- Sin capacidades de texto, tool calling ni multilingües.
- Proyecto no afiliado a Meta; soporte y mantenimiento dependen de MedMLX.
- Sin datos publicados de latencia, throughput ni consumo de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/sam3-interactive
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/sam3-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/sam3-mlx/
- Pesos base de SAM 3: https://huggingface.co/facebook/sam3
- Repositorio original de SAM 3: https://github.com/facebookresearch/sam3
- Pesos de imagen en MLX: https://huggingface.co/mlx-community/sam3-image
- Artículo MedMLX (medRxiv): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
