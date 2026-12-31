# MedMLX/sam3-interactive

## Resumen

MedMLX/sam3-interactive es un repositorio de pesos en formato MLX (safetensors, float32 nativo) que empaqueta la cabeza interactiva de SAM 3 de Meta AI: el codificador de prompts, el decodificador de máscaras y el tensor `no_mem_embed` del tracker. El modelo original es facebook/sam3, desarrollado por el equipo Segment Anything de Meta AI; MedMLX no lo ha reentrenado, solo convierte y renombra los tensores a la convención `inst_interactive_predictor.model.*` con kernels convolucionales en layout channels-last de MLX.

Su función es habilitar segmentación interactiva al estilo de SAM 1 (prompts de punto, caja y máscara) sobre Apple Silicon, mediante la librería sam3-mlx. Los pesos son complementarios a mlx-community/sam3-image, que no incluye esta cabeza interactiva. Los metadatos del Hub registran 4.221.841 parámetros en los pesos del repositorio, correspondientes únicamente a esta cabeza interactiva y no al modelo completo; el tamaño del repo aparece como 0.0 GB y no se dispone de datos sobre longitud de contexto ni idiomas.

La relevancia actual radica en que permite ejecutar localmente en hardware de Apple la segmentación con prompts de SAM 3, orientada a imagen médica (se muestran ejemplos de máscaras de hígado y riñón sobre TC abdominal), aunque el propio autor advierte de que no existe validación clínica y de que el uso es solo para investigación y educación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de prompts y decodificador de máscaras de SAM 3 (transformer sobre features de imagen); conversión a MLX de la cabeza interactiva |
| Parametros totales | 4.221.841 en los pesos del repositorio (solo cabeza interactiva; no incluye el backbone de imagen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32 nativo) |
| Idiomas soportados | No disponible (modelo de segmentación de imagen, no de texto) |
| Licencia | sam-license (SAM License, licencia "other" con nombre sam-license) |
| Formato de pesos | safetensors en formato MLX (float32), librería mlx |

## Arquitectura y entrenamiento

La cabeza interactiva corresponde a los módulos de prompt encoder y mask decoder de SAM 3, más el tensor `no_mem_embed` del tracker, extraídos de `sam3.pt` de facebook/sam3 (commit `3c879f39826c281e95690f02c7821c4de09afae7`). Los tensores se han renombrado a `inst_interactive_predictor.model.*` siguiendo la convención del builder de imagen de upstream, y los kernels convolucionales se han dispuesto en el layout channels-last propio de MLX.

No ha habido reentrenamiento ni fine-tuning: es una conversión de pesos. Según la model card, cada valor convertido coincide con el tensor correspondiente de `sam3.pt`. El modelo de imagen base (backbone) se obtiene aparte desde mlx-community/sam3-image. No se detalla en la información disponible el volumen ni la composición de los datos de entrenamiento de SAM 3, ni el uso de RLHF o DPO, por tratarse de un modelo de segmentación y no de generación de texto.

## Capacidades

- Segmentación interactiva de imágenes mediante prompts de punto, caja y máscara, con predicción de máscaras y puntuaciones de IoU.
- Compatibilidad de API con el flujo de predicción interactiva al estilo SAM 1 (`predict_inst` con `point_coords` y `point_labels`).
- Ejecución nativa en Apple Silicon mediante MLX, con la librería sam3-mlx (versión ≥ 0.5.2) y `enable_inst_interactivity=True`.
- Complemento a los pesos de imagen de mlx-community/sam3-image para tareas de grounding que no requieren esta cabeza.
- Uso orientado a imagen médica en la documentación del autor (ejemplos con TC abdominal), como caso de aplicación y no como validación.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Segmentación asistida de órganos en TC abdominal: el modelo recibe un punto o una caja sobre el hígado o el riñón y devuelve la máscara correspondiente, útil como primer paso de un flujo de delineación que después revisa un especialista.
- Herramienta de anotación interactiva para investigación: en un visor sobre Apple Silicon, el anotador coloca puntos o cajas y la cabeza interactiva propone máscaras, acelerando la creación de datasets de imagen médica.
- Prototipado local sin GPU dedicada: investigadores con un Mac pueden probar segmentación con prompts sin enviar imágenes a servicios externos, gracias al soporte MLX.
- Extracción de regiones de interés en pipelines de análisis de imagen: usar la máscara como entrada para medición de áreas o volúmenes en fases posteriores, siempre con revisión humana.
- Evaluación comparativa de la conversión MLX frente a PyTorch: la model card documenta una comprobación de equivalencia (puntuaciones de IoU idénticas, logits de baja resolución dentro de 3e-4, máscaras con diferencia máxima de un píxel) útil para validar portes a Apple Silicon.
- Educación y demostraciones: ilustrar el funcionamiento de SAM 3 con prompts interactivos en charlas o material docente sobre segmentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comprobación de conversión: en tres imágenes médicas con prompts de punto, caja y combinados, la cabeza MLX y el SAM 3 de PyTorch upstream (commit `2814fa6`) con las mismas features de imagen produjeron las mismas puntuaciones de IoU predichas, logits de baja resolución con diferencia inferior a 3e-4 y máscaras que difieren como máximo en un píxel. El autor indica explícitamente que esto es una comprobación de conversión y no una validación clínica.

## Requisitos de hardware

- Ejecución orientada a Apple Silicon (MLX); no se indican requisitos de VRAM.
- Los pesos del repositorio son solo la cabeza interactiva (4,2 M de parámetros en float32, unos 17 MB teóricos); el consumo real depende del backbone de imagen, que se descarga desde mlx-community/sam3-image y cuyo tamaño no se detalla en la información disponible.
- No se especifican GPU recomendadas ni si cabe en GPU consumer; el objetivo declarado es hardware de Apple con MLX.
- Despliegue mediante la librería sam3-mlx (instalación con uv y Python 3.13), con descarga automática de esta cabeza en el primer uso.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/sam3-interactive | Cabeza interactiva SAM 3 en MLX | 4,2 M (solo cabeza) | No disponible | sam-license | Hugging Face, librería mlx |
| mlx-community/sam3-image | Pesos de imagen SAM 3 en MLX | No disponible | No disponible | No disponible | Hugging Face |
| facebook/sam3 | SAM 3 original (PyTorch) | No disponible | No disponible | SAM License | Hugging Face y GitHub |

Los tres comparten el mismo linaje (SAM 3 de Meta AI); la diferencia es el formato (MLX frente a PyTorch) y el componente empaquetado (cabeza interactiva frente a modelo de imagen completo). No se dispone de datos comparativos de rendimiento entre ellos.

## Limitaciones y advertencias

- No es un modelo clínico validado: el autor indica que la precisión de SAM 3 en imagen médica no está establecida, que el uso es solo para investigación y educación y que las salidas requieren revisión humana.
- La comprobación de equivalencia es una verificación de conversión, no un benchmark de calidad.
- Los pesos son un derivado de SAM Materials bajo la SAM License: las publicaciones que los usen deben reconocer SAM y existen restricciones de uso comercial según esa licencia.
- No está afiliado a Meta.
- No incluye el backbone de imagen; sin mlx-community/sam3-image el repositorio no es funcional por sí solo.
- No se dispone de datos sobre sesgos, idiomas, contexto ni comportamiento fuera de imagen médica o natural.
- Metadatos incompletos: tamaño de repo indicado como 0.0 GB, sin datos de cuantización ni de latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/sam3-interactive
- Archivos del repo: https://huggingface.co/MedMLX/sam3-interactive/tree/main
- Modelo base: https://huggingface.co/facebook/sam3 (commit `3c879f39826c281e95690f02c7821c4de09afae7`: https://huggingface.co/facebook/sam3/tree/3c879f39826c281e95690f02c7821c4de09afae7)
- Repositorio original de SAM 3: https://github.com/facebookresearch/sam3
- Librería sam3-mlx: https://github.com/MedMLX/sam3-mlx
- Pesos de imagen MLX: https://huggingface.co/mlx-community/sam3-image
- Página del modelo en MedMLX: https://medmlx.org/models/sam3-mlx/
- Guía de inicio: https://medmlx.org/get-started/
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1 (DOI: https://doi.org/10.64898/2026.10.28.26366762)
