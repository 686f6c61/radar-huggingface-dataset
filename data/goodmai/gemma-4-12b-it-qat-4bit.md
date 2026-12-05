# goodmai/gemma-4-12B-it-qat-4bit

## Resumen

Gemma 4 12B IT QAT 4-bit es una conversión a 4 bits del modelo multimodal Gemma 4 de 12.000 millones de parámetros en su variante instruction-tuned, publicada por el usuario goodmai a partir del repositorio original `mlx-community/gemma-4-12B-it-qat-4bit`. El modelo procesa entradas de imagen y texto y genera texto, lo que lo sitúa en la categoría image-text-to-text. La conversión emplea cuantización consciente del entrenamiento (QAT, quantization-aware training) a 4 bits, lo que permite reducir el peso del modelo hasta unos 11 GB de repositorio manteniendo una calidad cercana a la del modelo en precisión completa.

El interés de esta ficha radica en que se trata de un artefacto listo para ejecutarse en Apple Silicon mediante MLX, la librería de Apple para cómputo en GPU unificada. No es un modelo entrenado desde cero por el autor, sino una redistribución optimizada para inferencia local en macOS. El pipeline declarado es image-text-to-text, con etiquetas que confirman soporte conversacional y cuantización de 4 bits.

La información pública disponible es limitada: la model card es esencialmente un conjunto de instrucciones de uso con MLX y un enlace a la herramienta Basalt, sin datos sobre arquitectura interna, datos de entrenamiento, benchmarks ni licencia explícita. Los parámetros totales confirmados por los safetensors son 11.959.730.224, es decir, aproximadamente 12.000 millones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 11.959.730.224 (aprox. 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (QAT, quantization-aware training) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |
| Libreria de inferencia | mlx, mlx-vlm |
| Tamano del repositorio | 11,0 GB |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-11-15 |
| Fecha de actualizacion | 2026-11-17 |
| Descargas | 173 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Por el nombre y las etiquetas se deduce que se trata de un transformer multimodal de la familia Gemma 4, en su variante instruction-tuned (sufijo "it"), capaz de recibir imagenes y texto y producir texto. La cuantizacion es de 4 bits y se realizo con QAT (quantization-aware training), una tecnica que simula la cuantizacion durante el entrenamiento para reducir la perdida de calidad respecto a una cuantizacion post-entrenamiento convencional.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El autor del repositorio no es el entrenador del modelo base: se limita a redistribuir la conversion MLX de `mlx-community/gemma-4-12B-it-qat-4bit` y a anadir un boton de lanzamiento para su herramienta Basalt.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de turnos multiples.
- Comprension de imagenes y respuesta en texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas de vision-lenguaje.
- Modo instruction-tuned: sigue instrucciones y responde en formato conversacional.
- Ejecucion local en Apple Silicon mediante MLX y mlx-vlm, sin dependencia de Python en el flujo Basalt.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documentan modos especiales como thinking mode, audio o vision avanzada mas alla del pipeline declarado.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede recibir una imagen y generar una descripcion textual en ingles, util para catalogar fotos o generar alt-text en un Mac sin enviar datos a la nube.
- Asistente conversacional en macOS: mediante Basalt o mlx-vlm se puede desplegar un chat local que mantiene conversaciones multi-turno, adecuado para prototipos y uso personal en Apple Silicon.
- Respuesta a preguntas sobre documentos visuales: al aceptar imagen y texto, sirve para extraer informacion de capturas, diagramas o formularios en flujos de trabajo locales.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran validar una interfaz image-text-to-text antes de invertir en infraestructura GPU pueden usar esta conversion de 4 bits en un portatil Apple.
- Evaluacion de cuantizacion QAT: investigadores pueden comparar la calidad de esta version de 4 bits frente al modelo en precision completa para estudiar el impacto de la cuantizacion en tareas de vision-lenguaje.
- Inferencia offline y privada: al ejecutarse con MLX en local, es adecuado para escenarios donde no se permite enviar imagenes a servicios externos, como datos medicos o material confidencial.
- Integracion en pipelines de escritorio: la CLI de Basalt (`basalt serve --model ... --rest`) permite exponer el modelo como servicio REST local para otras aplicaciones del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de una cuantizacion de 4 bits de un modelo de ~12B, el peso ronda los 6-7 GB en memoria; el repositorio ocupa 11,0 GB por incluir posiblemente pesos adicionales o metadatos. La memoria unificada necesaria para inferencia se estima en torno a 8-12 GB, aunque no se confirma en la documentacion.
- GPU recomendadas: el modelo esta disenado para Apple Silicon (M1, M2, M3, M4 y posteriores) mediante MLX. No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta conversion concreta.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (se estima 16 GB o mas para margen comodo).
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`), Basalt v0.11.0 (macOS 27+, Swift 6.4, sin Python) con `basalt serve --model ... --rest`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| goodmai/gemma-4-12B-it-qat-4bit | ~12B | no disponible | 4-bit QAT | no disponible | Apple Silicon (MLX) |
| mlx-community/gemma-4-12B-it-qat-4bit (upstream) | ~12B | no disponible | 4-bit QAT | no disponible | Apple Silicon (MLX) |
| Gemma 4 12B IT (precision completa) | ~12B | no disponible | ninguna | no disponible | Multiples |

La comparativa se limita al modelo upstream del que deriva y a la variante sin cuantizar de la misma familia, ya que no se dispone de datos de rendimiento ni de especificaciones de contexto que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un modelo entrenado con datos web, es previsible que herede sesgos de esos datos, pero no hay informacion oficial.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir descripciones de imagenes o respuestas inexactas.
- Limitaciones de idioma: la etiqueta declara unicamente ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Limitaciones de contexto: no se publica la longitud de contexto, lo que impide planificar casos de uso con entradas largas.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial. Es imprescindible verificar la licencia del modelo base Gemma 4 antes de cualquier despliegue en produccion.
- La model card no documenta el proceso de cuantizacion ni ofrece garantias de calidad frente al modelo original.
- El repositorio tiene muy poca traccion (173 descargas, 0 likes) y fue creado y actualizado en noviembre de 2026, por lo que carece de validacion comunitaria.
- La model card esta parcialmente en ruso y contiene botones promocionales de la herramienta Basalt, lo que reduce su valor como documentacion tecnica.
- Dependencia de la plataforma Apple Silicon y de MLX: no es portable a entornos GPU convencionales sin reconversion.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/gemma-4-12B-it-qat-4bit
- Modelo upstream: https://huggingface.co/mlx-community/gemma-4-12B-it-qat-4bit
- Basalt (repositorio): https://github.com/goodmai/basalt
- Basalt v0.11.0 (release): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (sitio web): https://bas-alt.vercel.app
- Demo de lanzamiento: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2Fgemma-4-12B-it-qat-4bit&role=chat
