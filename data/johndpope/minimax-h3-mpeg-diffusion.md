# johndpope/MiniMax-H3-MPEG-Diffusion

## Resumen

MiniMax-H3-MPEG-Diffusion es un conjunto de pesos adaptadores (no un modelo completo) para el modelo de generación de vídeo MiniMax H3, desarrollado por el usuario independiente johndpope. Implementa la técnica MPEG-Diffusion, descrita en el artículo arXiv 2611.12069 de investigadores de UT Austin y Roblox, que combina dos pistas de resolución mixta en el muestreo del transformer de difusión (DiT): el fotograma completo se renderiza a media resolución y una región concreta (por ejemplo, el rostro) recibe tokens a resolución completa mediante atención de doble resolución.

El repositorio no contiene pesos completos del modelo base, sino mapas K/V ajustados (`kv_maps/`), cabezas de región (`region_head/` y `region_head_v3/`) y una LoRA de rango 16 que, según el autor, no está publicada. El objetivo es acelerar la generación de vídeo de alta resolución sin reentrenar el DiT: el autor reporta 1,94× de velocidad frente a resolución completa en vídeo de 22 fotogramas a 1344×768 en una RTX 5090.

Es relevante ahora porque demuestra una vía de eficiencia para modelos de vídeo de gran tamaño mediante adaptadores ligeros, aunque su estatus es de investigación (cero descargas, pesos parciales y licencia restrictiva por territorio). No es un modelo listo para producción: es un port independiente, no la publicación oficial de los autores del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con atención de doble resolución; adaptadores sobre MiniMax H3 |
| Parametros totales | no disponible (depende del modelo base MiniMax H3) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generación de vídeo de 22 fotogramas a 1344×768) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (uso solo fuera de UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | no disponible (repo de 0.0 GB; carpetas `kv_maps/`, `region_head/`, `region_head_v3/`) |

## Arquitectura y entrenamiento

El método MPEG-Diffusion parte del DiT de MiniMax H3 sin modificar: el fotograma completo se genera a media resolución y una región seleccionada (el sujeto) recibe tokens a resolución completa. La atención de doble resolución permite que cada query lea claves y valores a su propia resolución. El paper original ajusta el modelo para que la pista de resolución completa pueda empezar antes y redibujar detalle; este repositorio reproduce ese ajuste de forma económica como una LoRA de rango 16 más mapas K/V ascendentes (`f_up`, rango 128, 50 bloques) y dos vectores de resolución.

Los componentes publicados incluyen los mapas K/V ajustados, que eliminan el moteado en rejilla de diamante de las claves copiadas en la región de resolución completa, y una cabeza de región (`region_head`) consistente en una capa lineal sobre el bloque 25 del DiT congelado, entrenada con 2.354 imágenes y etiquetas de sujeto YOLOE, con mIoU de 0,468 en validación. La LoRA se entrenó con 2.346 pares en una RTX 5090 y se detuvo en el paso 500 con una reducción de pérdida del 21 % (media resolución) y del 26 % (resolución completa) en validación, pero no se ha publicado.

## Capacidades

- Generación de vídeo con resolución mixta: renderiza el fotograma completo a media resolución y una región a resolución completa.
- Aceleración del muestreo: 1,94× de velocidad frente a resolución completa en 22 fotogramas a 1344×768 (RTX 5090, según el autor).
- Selección automática de región mediante la cabeza de región (capa lineal sobre el bloque 25 del DiT).
- Integración con ComfyUI mediante un nodo con entrada `maps`.
- Presets de renderizado (`render --preset quality`).
- Soporte de LoRA (rank 16) para adelantar el inicio de la pista de resolución completa, aunque los pesos no están publicados.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni audio.

## Casos de uso

- Investigación en eficiencia de difusión para vídeo: reproducir el experimento de resolución mixta sobre H3 para medir la ganancia de velocidad y calidad en distintos contenidos.
- Retrato y contenido con sujeto central: usar la cabeza de región para dar detalle al rostro mientras el fondo se genera a media resolución, útil en vídeo corporativo o publicitario.
- Prototipado en ComfyUI: integrar el nodo con la entrada `maps` para comparar visualmente el resultado con y sin mapas K/V ajustados.
- Estudio de atención de doble resolución: analizar cómo afecta cada resolución de query a la coherencia temporal en 22 fotogramas.
- Generación de vídeo de bajo coste en GPUs de consumo: aprovechar la aceleración de 1,94× para iterar más rápido en una RTX 5090.
- Base para fine-tuning posterior: partir de los mapas K/V y la cabeza de región para entrenar adaptadores propios con el pipeline `lot/train_tt_all.sh`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la aceleración de 1,94× frente a resolución completa en 22 fotogramas a 1344×768 sobre RTX 5090, junto con la mIoU de 0,468 en validación de la cabeza de región.

## Requisitos de hardware

- VRAM estimada: no disponible (depende del modelo base MiniMax H3, que no se detalla).
- GPU recomendada por el autor: RTX 5090 para el entrenamiento y la inferencia reportada.
- Cabe en GPU de consumo: sí, según la prueba del autor en RTX 5090; no se documentan otros modelos.
- Opciones de despliegue: ComfyUI (nodo con entrada `maps`) y el sampler propio del repositorio `scrya-com/mpeg-diffusion` (`lot/two_track_h3.py`).
- Latencia y throughput: solo se conoce la relación de 1,94× frente a resolución completa; no hay valores absolutos.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de modelos comparables de resolución mixta o adaptadores equivalentes para vídeo.

## Limitaciones y advertencias

- Licencia restrictiva: uso y redistribución solo permitidos fuera de la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos.
- Uso comercial por encima de 20 millones de dólares de ingresos anuales requiere autorización escrita de MiniMax.
- Prohibido usar los pesos para suplantar identidad; debe divulgarse que la salida es generada por máquina.
- Pesos incompletos: la LoRA no está publicada y el repositorio pesa 0.0 GB, por lo que no es autosuficiente.
- Estatus de investigación: cero descargas y aviso explícito de "help wanted"; no es un artefacto estable para producción.
- La cabeza de región favorece el centro del fotograma, lo que sesga la selección hacia sujetos centrados.
- Solo se documentan pruebas con 22 fotogramas a 1344×768; no hay datos de vídeos más largos ni de otras resoluciones.
- No se documentan sesgos demográficos, idiomas ni tasas de alucinación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johndpope/MiniMax-H3-MPEG-Diffusion
- Paper MPEG-Diffusion: https://arxiv.org/abs/2611.12069
- Código, sampler y pipeline: https://github.com/scrya-com/mpeg-diffusion
- Issue de resultados y ayuda: https://github.com/scrya-com/mpeg-diffusion/issues/2
- Artículo divulgativo: https://scrya.com/mpeg_diffusion
- Embeddings de caption del dataset Pexels: https://huggingface.co/datasets/johndpope/MiniMax-H3-pexels-people-text
- Adaptadores Level-of-Token previos: https://huggingface.co/johndpope/MiniMax-H3-LoT
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
