# galilai-group/platonic-captioner-photo

## Resumen

Platonic captioner: photographs es un modelo de generación de descripciones (image captioning) desarrollado por galilai-group que implementa la configuración más potente descrita en el artículo "Platonic Reasoning: Open-World Multimodal Reasoning Without Training on Paired Data" (Balestriero y LeCun, 2026). Su particularidad es que ninguno de sus componentes ha sido entrenado con pares imagen-texto: los codificadores visuales son autocontenidos y congelados, la proyección entre modalidades es una única rotación ajustada sobre pares de COCO, y el decodificador es un modelo de lenguaje afinado únicamente con textos de descripciones.

El sistema combina tres codificadores de imagen congelados (DINOv2 ViT-g/14, DINOv3 ViT-L/16 y DINOv3 ViT-7B/16) que extraen características visuales, una rotación que las proyecta al espacio de un JEPA de texto entrenado solo con Wikipedia, y un Qwen2.5-7B afinado para escribir descripciones a partir de un soft prompt de 10 tokens. La decodificación se realiza por consenso sobre múltiples muestras.

El modelo es relevante porque demuestra que es posible obtener descripciones de imágenes competitivas sin entrenamiento supervisado en pares imagen-texto, alcanzando un CIDEr de 93,0 en COCO Karpathy test. El repositorio ocupa 16,5 GB y la licencia del decodificador es Apache 2.0, aunque los codificadores DINOv3 tienen su propia licencia restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: codificadores de imagen congelados (DINOv2 ViT-g/14, DINOv3 ViT-L/16, DINOv3 ViT-7B/16) + rotación de alineamiento + JEPA de texto (BertModel) + decodificador Qwen2.5-7B |
| Parametros totales | Decodificador: 7,62B; MLP de soft prompt: 131M; codificadores de imagen: no disponible (congelados, no redistribuidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (soft prompt de 10 tokens; decodificación con max_len configurable, por defecto 64) |
| Tipos de cuantizacion | Pesos del decodificador en bf16 (aproximadamente 15 GB); evaluación realizada con fp32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (decodificador); MIT (rotación, text JEPA y corpus); DINOv3 License para los codificadores DINOv3 |
| Formato de pesos | safetensors (rotation.safetensors, decoder/ con lm/ y prefix.safetensors, text_jepa/) |

## Arquitectura y entrenamiento

El sistema se compone de tres etapas. Primero, tres codificadores visuales congelados (DINOv2 ViT-g/14, DINOv3 ViT-L/16 y DINOv3 ViT-7B/16), que nunca han sido entrenados con texto, leen la imagen en el token [CLS] y su token medio de parches. Segundo, una única rotación (rotation.safetensors) proyecta el espacio de anclaje de 13.312 dimensiones al espacio de 768 dimensiones de un JEPA de texto entrenado solo con texto de Wikipedia; esta rotación se ajusta sobre los 82.783 pares de entrenamiento de COCO y es el único parámetro que ve pares imagen-texto. Tercero, un decodificador Qwen2.5-7B afinado únicamente con descripciones de Flickr30k y COCO tratadas como texto, que escribe la descripción a partir de un embedding del JEPA.

La decodificación se realiza por consenso: 3 beams y 128 muestras, seleccionando el candidato más similar al resto. El decodificador lee un soft prompt de 10 tokens generado por un MLP (768 → 3584 → 10 × 3584, 131M parámetros). El JEPA de texto se distribuye como un BertModel de transformers. El modelo base del decodificador es Qwen2.5-7B, afinado sobre descripciones como texto puro, sin pares imagen-texto en el decodificador.

## Capacidades

- Generación de descripciones de fotografías en estilo COCO: frases cortas de aproximadamente 10 palabras.
- Procesamiento de imágenes mediante tres codificadores visuales autocontenidos y congelados.
- Alineamiento entre modalidades mediante una rotación ajustada sobre pares de COCO.
- Decodificación por consenso con múltiples muestras para mejorar la calidad de la descripción.
- Funcionamiento con cualquier modalidad que pueda proyectarse al espacio del JEPA de texto.
- Posibilidad de reajustar la rotación sobre pares propios para adaptar el sistema a otros dominios.
- El decodificador (decoder/lm/) es un checkpoint estándar de Qwen2 cargable con transformers.
- Soporte de lectura por parte de cualquier modelo de lenguaje (modo "Any LLM" del demo) usando las cinco hipótesis más cercanas del corpus.

## Casos de uso

- Generación automática de descripciones para bancos de imágenes: el modelo produce descripciones breves en estilo COCO adecuadas para metadatos y alt-text de fotografías, con la ventaja de no requerir entrenamiento supervisado en pares imagen-texto.
- Etiquetado de imágenes a escala en pipelines de datos: al usar codificadores congelados y una rotación ligera, se puede procesar grandes volúmenes de imágenes con un coste de entrenamiento mínimo.
- Investigación en representaciones multimodales: el modelo sirve como banco de pruebas para estudiar la hipótesis de representación platónica y el alineamiento entre espacios de imagen y texto sin pares.
- Adaptación a dominios específicos con pocos pares: la rotación puede reajustarse con tan solo 10 pares para obtener un CIDEr de 43,0, o con 1.000 pares para alcanzar 79,0, lo que permite adaptar el sistema a dominios con datos escasos.
- Generación de descripciones en aplicaciones de accesibilidad: producción de texto alternativo para imágenes en inglés, con la limitación de que las descripciones son cortas y el color es débil.
- Experimentación con decodificación por consenso: el sistema permite comparar configuraciones de muestreo (3+32 frente a 3+128) y evaluar su impacto en métricas como CIDEr.
- Integración en entornos de investigación que requieran licencias permisivas: el decodificador es Apache 2.0 y la rotación, el JEPA y el corpus son MIT, lo que facilita su uso en proyectos académicos y comerciales (sujeto a la licencia DINOv3 para los codificadores).

## Benchmarks y rendimiento

COCO Karpathy test, 4.700 imágenes no utilizadas para ninguna elección:

| Captioner | Pares | CIDEr | BLEU-4 | METEOR |
|---|---|---|---|---|
| Este modelo: rotación sobre pares de entrenamiento COCO, consenso 3+128 | 82.783 (solo rotación) | 93,0 | 27,0 | 25,3 |
| El mismo, 3+32 muestras | 82.783 | 92,0 | no disponible | no disponible |
| El mismo decodificador, rotación sobre pares Flickr30k desde DINOv2-g + DINOv3-L, 3+32 muestras | 29.000 | 66,4 | no disponible | no disponible |
| Feng et al. 2019, sin pares (usa un detector etiquetado) | ninguno | 54,9 | no disponible | no disponible |
| DeCap / CapDec, solo texto sobre CLIP | 400M | 91,2 / 91,8 | no disponible | no disponible |

Con menos pares (mapas no distribuidos; 3+32 muestras): 10 pares → 43,0; 100 pares → 69,1; 1.000 pares → 79,0; 10.000 pares → 87,9. Los modelos visión-lenguaje entrenados con pares imagen-texto describen COCO mejor: LLaVA-OneVision-7B alcanza 136,1 zero-shot y Qwen2.5-VL-7B afinado con 10 pares alcanza 130,7.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 65 GB de memoria GPU en la configuración por defecto (decodificador en fp32, unos 31 GB, más los tres codificadores de imagen, unos 33 GB, principalmente DINOv3-7B).
- GPU recomendadas: GPU de 80 GB, como A100 80GB o H100 80GB.
- El decodificador solo, en bf16, ocupa aproximadamente 15 GB, pero el loader ejecuta el decodificador en fp32 junto a los codificadores.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) en la configuración completa; se requeriría una implementación parcial o cuantización no documentada.
- Opciones de despliegue: paquete platonic_reasoning (pip install "platonic-reasoning[captioners]"), con PlatonicCaptioner.from_pretrained; el decodificador decoder/lm/ es un checkpoint Qwen2 estándar cargable con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CIDEr (COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Platonic captioner: photographs | Decodificador 7,62B + 131M MLP + codificadores congelados | No disponible | 93,0 | Apache 2.0 (decodificador); MIT (rotación/JEPA); DINOv3 License (codificadores) | Hugging Face (galilai-group/platonic-captioner-photo) |
| DeCap / CapDec (solo texto sobre CLIP) | No disponible | No disponible | 91,2 / 91,8 | No disponible | No disponible |
| LLaVA-OneVision-7B | 7B | No disponible | 136,1 (zero-shot) | No disponible | No disponible |
| Qwen2.5-VL-7B (afinado con 10 pares) | 7B | No disponible | 130,7 | No disponible | No disponible |

## Limitaciones y advertencias

- Las descripciones son de estilo COCO: cortas, de aproximadamente 10 palabras.
- El color es débil porque los codificadores DINO están entrenados para ignorarlo.
- La decodificación por consenso muestrea, por lo que las salidas varían según la semilla; el loader fija la semilla 0 en cada petición.
- Los pesos del decodificador se distribuyen en bf16 (aproximadamente 15 GB), pero las puntuaciones se midieron con pesos fp32.
- El loader ejecuta el decodificador en fp32 (aproximadamente 31 GB) junto a los tres codificadores de imagen (aproximadamente 33 GB), requiriendo unos 65 GB de memoria GPU, es decir, una GPU de 80 GB.
- Los codificadores DINOv3 no se redistribuyen y están sujetos a la DINOv3 License, que exige reconocimiento en publicaciones; ejecutar la rotación requiere DINOv3 bajo sus propios términos.
- Los textos de entrenamiento del decodificador y corpus-coco usan descripciones de COCO (CC BY 4.0) y Flickr30k (términos de uso: investigación no comercial), tratadas solo como texto.
- El modelo solo soporta inglés.
- No se han documentado sesgos específicos, pero al entrenarse con descripciones de COCO y Flickr30k puede heredar sesgos de esos corpus.
- Riesgo de alucinación: no documentado explícitamente, pero al ser un decodificador de lenguaje puede generar descripciones plausibles no fieles a la imagen.
- La licencia Apache 2.0 del decodificador permite uso comercial, pero la licencia DINOv3 de los codificadores puede restringir el uso comercial del sistema completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galilai-group/platonic-captioner-photo
- Código: https://github.com/galilai-group/platonic-reasoning
- Demo: https://huggingface.co/spaces/galilai-group/platonic-reasoning
- Colección de modelos: https://huggingface.co/collections/galilai-group/platonic-reasoning-6b0b044858bd6cabd5247b07
- Artículo (arXiv:2611.41696): https://arxiv.org/abs/2611.41696
