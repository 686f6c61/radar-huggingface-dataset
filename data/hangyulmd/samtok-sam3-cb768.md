# hangyulmd/samtok-sam3-cb768

## Resumen

SAMTok mask tokenizers on SAM3 (codebook 768 x 2) es un conjunto de checkpoints de investigación publicados por el usuario hangyulmd que implementan tokenizadores de máscaras al estilo de SAMTok ("Representing Any Mask with Two Words") sobre el backbone SAM3 de Meta (Perception-Encoder ViT-L/14 a 1008 px). El modelo codifica una máscara de región junto con su caja envolvente en 2 códigos discretos mediante cuantización vectorial residual con dos libros de 768 entradas, y la reconstruye con un decoder del tracker SAM3 ajustado.

Resuelve un problema concreto: representar máscaras arbitrarias de forma compacta y discreta, lo que permite tratar la segmentación como una tarea de generación de tokens y encadenarla con modelos de lenguaje multimodal. Es relevante para quienes investigan tokenización de máscaras, segmentación guiada por prompts y pipelines de grounding visual.

El repositorio pesa 11,6 GB e incluye siete archivos (checkpoints de entrenamiento mmengine y una inicialización de codebook por k-means++). No hay pipeline declarado ni idiomas especificados. La licencia "other" remite a la licencia SAM de facebook/sam3, con código derivado de Sa2VA/SAMTok.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (Perception-Encoder, 1008 px) como backbone SAM3 + encoder de máscara + decoder del tracker SAM3; cuantización vectorial residual (2 libros x 768) |
| Parametros totales | no disponible (tamaño del repo: 11,6 GB con pesos congelados de SAM3 y copias del teacher) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto) |
| Tipos de cuantizacion | no disponible (checkpoints .pth en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de visión/segmentación) |
| Licencia | other (sujeta a la licencia SAM de facebook/sam3) |
| Formato de pesos | .pth (checkpoints mmengine de PyTorch) y .pt para la inicialización del codebook |

## Arquitectura y entrenamiento

El sistema es un tokenizador de máscaras de dos etapas: un encoder de máscara de inicialización aleatoria (o, en la fase A destilada, un encoder inicializado desde los tokens del decoder) transforma la máscara y su caja en 2 códigos discretos mediante cuantización vectorial residual con 2 libros de 768 entradas; un decoder de SAM3 ajustado reconstruye la máscara a partir de esos códigos. En inferencia se desactiva el módulo de memoria (`mem_enable=False`).

El entrenamiento sigue varias fases documentadas en la model card: receta raw (encoder y codebooks aleatorios, solo segmentación y cuantización, media SA-1B repetida 5 veces más COCO 15 veces); fase A con inicialización k-means++ del codebook y destilación de características y KL desde el teacher de memoria congelado de SAM3; y fase B, un ajuste fino solo de segmentación sobre la fase A. Existen además dos variantes de arquitectura: 8 bloques bilaterales extra delante del decoder (sin condicionamiento y con MLPs de parche de bajo rango condicionados por código, `cmlp3`, rank 128, delta rank 8, hidden 256), con EMA de codebook 0.995. Los resultados reportados provienen de una única semilla y el propio autor advierte que diferencias menores de ~0,3 puntos en EntitySeg y ~0,5 en COCO son ruido.

## Capacidades

- Codificación y reconstrucción de máscaras de región arbitrarias a partir de una caja envolvente, con solo 2 códigos discretos por máscara.
- Segmentación guiada por caja (box prompt) con el decoder de SAM3 ajustado.
- Tokenización discreta de máscaras para integración en modelos multimodales basados en tokens.
- Resultados cuantificados de reconstrucción (IoU) en EntitySeg val y COCO val2017.
- Variantes de arquitectura con bloques previos al decoder y condicionamiento por código (`cmlp3`).
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un módulo de visión.

## Casos de uso

- Segmentación guiada por caja en producción: dado un detector que devuelva bounding boxes, el tokenizador genera 2 códigos por región y el decoder reconstruye la máscara, con un IoU reportado de hasta 0,8977 en COCO val2017 con la variante cmlp3.
- Integración de máscaras en LLMs multimodales: al reducir cada máscara a 2 tokens discretos, se pueden intercalar en una secuencia de texto y preguntar por regiones concretas sin añadir mapas de píxeles.
- Anotación asistida de datasets: reconstruir máscaras de anotaciones manuales para control de calidad y expansión de anotaciones a partir de cajas en EntitySeg o COCO.
- Compresión de salidas de segmentación: almacenar resultados de segmentación como pares de enteros (libro, índice) en lugar de máscaras binarias completas, reduciendo el coste de almacenamiento en pipelines de vídeo o imagen masiva.
- Investigación en tokenización discreta de máscaras: reproducir las fases documentadas (raw, phase A, phase B, preblk8, cmlp3) con los comandos del repositorio `samtok-sam3` para estudios comparativos de cuantización VQ residual.
- Extracción de regiones para clasificación posterior: tokenizar las máscaras detectadas, decodificarlas y recortar regiones para alimentar clasificadores o modelos de captioning.

## Benchmarks y rendimiento

Datos de IoU de reconstrucción con caja GT como prompt (EntitySeg val: 23.754 máscaras; COCO val2017: 8.467 máscaras):

| Checkpoint | EntitySeg val IoU (all / clean) | COCO val2017 IoU |
|---|---|---|
| raw_r5_iter_57359.pth | 0,7054 / 0,7171 | 0,8680 |
| distill_phaseA_iter_11472.pth | 0,7150 / 0,7273 | 0,8727 |
| distill_phaseB_r5_iter_57359.pth | 0,7347 / 0,7466 | 0,8863 |
| distill_phaseB_full_r5_iter_111251.pth | 0,7373 / 0,7492 | 0,8858 |
| distill_preblk8_phaseB_r5_iter_114718.pth | 0,7346 / 0,7469 | 0,8870 |
| distill_preblk8_cmlp3_phaseB_r5_iter_114718.pth | 0,7444 / 0,7571 | 0,8977 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo es de segmentación y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 11,6 GB y los checkpoints incluyen los pesos congelados de SAM3 y, en los destilados, copias del teacher, por lo que el consumo real es menor que el tamaño del repositorio.
- GPU recomendadas: no disponible; por el backbone ViT-L/14 a 1008 px, se espera que requiera GPU de clase profesional (A100/H100) para entrenamiento y evaluación a gran escala, aunque no hay cifras confirmadas.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: checkpoints mmengine de PyTorch cargados con el código y las configuraciones del repositorio `samtok-sam3`; requiere además el checkpoint original `facebook/sam3` (con acceso restringido) para construir el modelo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Precaución de configuración: en la variante cmlp3 hay que pasar todos los kwargs (`dec_pre_mlp_enable`, `dec_pre_mlp_hidden`, `dec_pre_mlp_rank`, `dec_pre_mlp_cond_token`, `dec_pre_mlp_mode`, `dec_pre_mlp_cond_hidden`, `dec_pre_mlp_delta_rank`), o esa parte del modelo queda desactivada silenciosamente.

## Comparativa con modelos similares

No se dispone de comparativas con otros tokenizadores de máscaras en la información proporcionada. Como referencia cualitativa, el propio autor cita SAMTok (artículo arXiv 2601.16093) y Sa2VA (bytedance/Sa2VA) como base del código, y SAM3 (`facebook/sam3`) como backbone. No hay datos numéricos de esos modelos para comparar en la ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samtok-sam3-cb768 (este) | no disponible | no disponible | IoU COCO hasta 0,8977 | other (SAM) | Hugging Face, acceso libre |
| SAM3 (facebook/sam3) | no disponible | no disponible | no disponible | SAM | Hugging Face, acceso restringido |
| SAMTok (referencia) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Sa2VA (bytedance/Sa2VA) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos del dataset (SA-1B, COCO) ni de las máscaras reconstruidas.
- Riesgo de alucinación: en sentido estricto no aplica, pero la reconstrucción puede producir máscaras incorrectas o incompletas; el propio autor advierte que diferencias de ~0,3 puntos en EntitySeg y ~0,5 en COCO entre checkpoints son ruido de una única semilla.
- Limitaciones de contexto o idioma: no disponibles; no es un modelo de texto.
- Restricciones de licencia: licencia "other" sujeta a la licencia SAM de facebook/sam3; el código se basa en Sa2VA/SAMTok. Revisar los términos de uso comercial de la licencia SAM antes de desplegar.
- Dependencia externa: se necesita el checkpoint original `facebook/sam3` (con acceso restringido) para construir el modelo, además de los archivos de este repositorio.
- Configuración sensible: en las variantes con bloques previos o `cmlp3`, omitir cualquier kwarg deja esa parte del modelo desactivada sin aviso.
- Repositorio reciente y sin tracción: 0 descargas y 0 likes, creado el 29 de diciembre de 2026; no hay pipeline ni idiomas declarados, y la documentación de inferencia está en el repositorio companion `samtok-sam3`.
- Los checkpoints son de entrenamiento (mmengine) e incluyen pesos congelados y copias del teacher, lo que aumenta el tamaño del repositorio a 11,6 GB.

## Enlaces

- Hugging Face: https://huggingface.co/hangyulmd/samtok-sam3-cb768
- Repositorio companion GitHub `samtok-sam3`: citado en la model card sin URL explícita, no disponible
- SAMTok, artículo arXiv 2601.16093: citado en la model card sin URL explícita, no disponible
- SAM3 (facebook/sam3, acceso restringido): https://huggingface.co/facebook/sam3
- Sa2VA (bytedance/Sa2VA): https://huggingface.co/bytedance/Sa2VA
