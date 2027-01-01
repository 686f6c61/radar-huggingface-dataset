# honghong3/TXT2IMG

## Resumen

TXT2IMG es un modelo experimental de generacion de imagenes a partir de texto (text-to-image) desarrollado por el usuario honghong3 (bajo la marca SAVANA AI) y publicado en Hugging Face con licencia MIT. Se trata de un modelo de difusion con arquitectura MMDiT (Multimodal Diffusion Transformer) de 4.000 millones de parametros, pensado por el autor como validacion temprana de su pipeline de entrenamiento antes de abordar desarrollos multimodales mas ambiciosos (imagen+texto a audio+video y, posteriormente, video+audio a accion).

El modelo emplea un autoencoder DC-AE f32c32 (compresion 32x y 32 canales latentes) y un codificador de texto T5-Large como componentes externos. El repositorio ocupa 79,2 GB y el checkpoint se distribuye en formato safetensors. Segun la model card, el modelo esta congelado y no recibira mas actualizaciones, aunque su roadmap contempla pasos posteriores orientados a video, audio y accion.

Es relevante como pieza de investigacion abierta: documenta un esquema de entrenamiento en tres fases (600K pasos de preentrenamiento con patch size 2 a 1024x1024, afinado de 100K pasos con patch size 1 a 1024x1024 y afinado de 300K pasos con patch size 1 a resolucion maxima 2048x2048) y una pila de inferencia propia con backend FastAPI. No obstante, al ser un experimento con cero descargas y dos likes en el momento de la consulta, su madurez es baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (Multimodal Diffusion Transformer) |
| Parametros totales | 4B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (anteriormente .pt) |

Especificaciones adicionales declaradas en la model card:

| Componente | Detalle |
|---|---|
| Autoencoder | DC-AE f32c32 (compresion 32x, 32 canales latentes) |
| Codificador de texto | T5-Large |
| Tarea | text-to-image |
| Resolucion de entrenamiento maxima | 1024x1024 (etapas 1 y 2), 2048x2048 (etapa 3) |
| Tamano del repositorio | 79,2 GB |
| Pesos enlazados | honghong3/VER9 (en actualizacion a VER10) |

## Arquitectura y entrenamiento

La arquitectura es un MMDiT de 4B parametros, un diseno de difusion basado en transformer que procesa conjuntamente las representaciones latentes de la imagen y los embeddings del texto. En lugar de operar en espacio RGB directo, el modelo trabaja en el espacio latente producido por un autoencoder DC-AE f32c32 con factor de compresion 32x y 32 canales latentes, lo que reduce sustancialmente el coste computacional por token de imagen. El codificador de texto es T5-Large, que convierte el prompt en secuencias de embeddings consumidas por el transformer.

El entrenamiento se estructura en tres etapas documentadas: preentrenamiento de 600K pasos con patch size 2 y resolucion maxima de 1024x1024; afinado de 100K pasos con patch size 1 a 1024x1024; y afinado de 300K pasos con patch size 1 hasta 2048x2048. El modelo card no detalla el volumen total de tokens de imagen-texto, la composicion del dataset ni si se aplicaron tecnicas de ajuste por preferencia (RLHF/DPO) o filtrado de calidad. Tampoco se documentan innovaciones como decodificacion especulativa. Si se menciona el soporte de inpainting en el backend de inferencia.

## Capacidades

- Generacion de imagenes condicionada por prompt de texto (text-to-image).
- Edicion por inpainting segun el backend de inferencia documentado (trabajos en segundo plano con polling de progreso, vista previa en vivo y cancelacion).
- Resolucion de salida hasta 2048x2048 tras la etapa 3 de entrenamiento.
- Prompts en ingles; el modelo declara unicamente el idioma ingles.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Generacion rapida de ilustraciones y bocetos para prototipos de producto: el modelo acepta prompts en ingles y genera imagenes hasta 2048x2048, suficiente para mockups de baja/media fidelidad en fases tempranas de diseno.
- Experimentacion en investigacion sobre difusion latente: al estar implementado con MMDiT, DC-AE y T5-Large, sirve como banco de pruebas para estudiar el efecto de patch size y resolucion en el entrenamiento, dado que la model card documenta las tres fases con sus pasos y resoluciones.
- Inpainting de regiones concretas: el backend expone inpainting como trabajo en segundo plano, lo que permite rellenar zonas seleccionadas de una imagen manteniendo el resto.
- Benchmark interno de pipelines de inferencia: el proyecto cambia de `.pt` a safetensors y migra el backend a FastAPI, de modo que puede usarse para medir latencia, throughput y gestion de colas de trabajos asincronos antes de trasladar esas decisiones a modelos multimodales mayores.
- Generacion de datos sinteticos para entrenamiento o evaluacion de clasificadores de imagen: se pueden producir lotes de imagenes con prompts controlados para ampliar datasets pequenos, siempre que se revise la calidad y se etiquete el origen sintetico.
- Demos educativas de text-to-image en entornos locales: el repositorio de inferencia (GITHUB link) incluye requisitos y un script `main.py`, util para mostrar el ciclo completo prompt-latente-imagen en talleres o cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; con 4B parametros de difusion y un repositorio de 79,2 GB ocupado principalmente por pesos, la inferencia en precision completa exige GPUs de gama alta (A100, H100 o similares). No se han publicado cifras de cuantizacion ni requisitos minimos.
- GPU recomendadas: no disponibles por parte del autor. Por tamano (4B) y resolucion (hasta 2048x2048), las opciones razonables para ejecucion sin cuantizar son A100 (40/80 GB), H100 (80 GB) o varias RTX 4090 (24 GB) con reparto de memoria; esta recomendacion es inferida, no documentada.
- Compatibilidad con GPU de consumo: no confirmada. Una RTX 4090 de 24 GB puede resultar insuficiente en precision completa a 2048x2048 segun la gestion de memoria del pipeline; no hay datos oficiales.
- Opciones de despliegue: el proyecto proporciona su propio backend en FastAPI (`uvicorn main:app --reload`) con trabajos en segundo plano para sampling e inpainting. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son runners de LLM o de difusion alternativos no documentados para este modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables con los mismos parametros o tarea en la documentacion proporcionada. Como referencia de categoria, este modelo comparte la familia de difusiones MMDiT, pero no se ofrecen datos de rendimiento para contrastar.

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| honghong3/TXT2IMG | 4B | hasta 2048x2048 | MIT | Hugging Face (0 descargas, 2 likes) |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental y congelado: la model card indica explicitamente que no recibira mas actualizaciones; no es adecuado como dependencia estable en produccion.
- Cero descargas y dos likes en el momento de la consulta: no hay evidencia de validacion por la comunidad ni de evaluacion independiente.
- Prompts solo en ingles; el soporte multilingue no esta documentado.
- No hay benchmarks publicados ni comparativas cuantitativas; no es posible estimar la calidad de las imagenes generadas frente a alternativas.
- Sesgos conocidos: no documentados. Al no describirse el dataset de entrenamiento, no se pueden evaluar sesgos de genero, etnicidad u otros.
- Riesgo de alucinacion visual: no cuantificado, pero inherente a los modelos de difusion cuando el prompt es ambiguo o contiene detalles poco frecuentes.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de copyright; sin embargo, los componentes externos (DC-AE f32c32 y T5-Large) tienen sus propias licencias que el revisor debe verificar.
- Los pesos enlazados apuntan a honghong3/VER9 y estan en proceso de actualizacion a VER10; la model card indica consultar `version.py`, por lo que la correspondencia entre el repositorio TXT2IMG y los pesos efectivos puede variar.
- El autoencoder DC-AE f32c32 y el codificador T5-Large son dependencias externas que deben instalarse por separado; fallos de compatibilidad de versiones son un riesgo real.
- No se documentan cuantizaciones oficiales ni requisitos minimos de memoria, lo que dificulta planificar despliegues en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/honghong3/TXT2IMG
- Pesos enlazados (VER9): https://huggingface.co/honghong3/VER9
- Repositorio de inferencia: https://github.com/FREEANIMA/diffusion-inference.git
- Changelog: https://huggingface.co/honghong3/TXT2IMG/blob/main/CHANGELOG.md
- Estado de entrenamiento: https://huggingface.co/honghong3/TXT2IMG/blob/main/docs/training.md
- Arquitectura: https://huggingface.co/honghong3/TXT2IMG/blob/main/docs/architecture.md
- Interfaz de usuario: https://huggingface.co/honghong3/TXT2IMG/blob/main/docs/ui.md
- Arbol del repositorio: https://huggingface.co/honghong3/TXT2IMG/blob/main/docs/tree.md
- Apoyo al proyecto: https://ko-fi.com/savana_ai
