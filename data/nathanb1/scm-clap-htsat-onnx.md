# nathanb1/scm-clap-htsat-onnx

## Resumen

scm-clap-htsat-onnx es una exportación a formato ONNX de la torre de audio y la proyección del modelo laion/clap-htsat-unfused, desarrollado originalmente por LAION. No se trata de un modelo de lenguaje generativo, sino de un codificador audio-texto contrastivo (CLAP: Contrastive Language-Audio Pretraining) que proyecta representaciones de audio y de texto a un espacio latente compartido, permitiendo tareas de recuperación y clasificación multimodal audio-texto.

La exportación la firma el usuario nathanb1 y se deriva de la revisión 8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a del modelo base. El artefacto acepta un tensor `input_features` de forma [batch, 1, 1001, 64] y devuelve `audio_embeds` de forma [batch, 512], es decir, el embedding de audio antes de la normalización L2. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja que solo se ha exportado la parte de audio del modelo original.

Su relevancia es práctica: permite ejecutar la torre de audio de CLAP en entornos que no disponen de PyTorch, como runtimes ONNX Runtime, aplicaciones de escritorio, navegador o servicios ligeros. No obstante, la información publicada es muy escasa: no hay pipeline declarado, no se especifican idiomas, no hay benchmarks y el modelo no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTSAT (Hierarchical Token-Semantic Audio Transformer) para la torre de audio, con proyección a espacio compartido CLAP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada fija: 1001 x 64 mel-espectrograma) |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (junto con manifest.json de verificación) |

## Arquitectura y entrenamiento

El modelo base laion/clap-htsat-unfused emplea una arquitectura CLAP con fusión de características: una torre de audio basada en HTSAT (un transformer jerárquico con atención sobre tokens semánticos) y una torre de texto, entrenadas de forma contrastiva para alinear audio y descripciones textuales en un espacio común. La variante "unfused" indica que la fusión de modalidades no se realiza mediante un mecanismo de atención cruzada fusionada, sino mediante similitud en el espacio latente.

La exportación aquí publicada contiene únicamente la torre de audio y la capa de proyección. La entrada es un espectrograma mel de 1001 marcos por 64 bandas, y la salida es un vector de 512 dimensiones por muestra, antes de normalizar. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con preferencias (RLHF/DPO). La model card remite a manifest.json para los detalles de exportación y verificación, pero su contenido no se ha incluido en la información proporcionada.

## Capacidades

- Extracción de embeddings de audio de 512 dimensiones a partir de espectrogramas mel.
- Recuperación audio-texto (audio-to-text y text-to-audio) usando el espacio latente compartido de CLAP, siempre que se disponga también de la torre de texto del modelo base.
- Clasificación zero-shot de eventos sonoros mediante comparación de embeddings con descripciones textuales.
- Búsqueda por similitud en bases de datos de audio (deduplicación, indexación semántica).
- Integración en pipelines sin PyTorch gracias al formato ONNX.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No incluye visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda semántica de audio: indexar una fonoteca calculando embeddings de 512 dimensiones con este ONNX y recuperar fragmentos por consultas textuales mediante similitud coseno contra la torre de texto de CLAP.
- Etiquetado automático de archivos de sonido: clasificación zero-shot de eventos acústicos (pasos, lluvia, tráfico) comparando el embedding de audio con embeddings de etiquetas textuales, útil en pipelines de catalogación.
- Moderación y detección de contenido: identificación de segmentos de audio similares a patrones conocidos (música con derechos, locuciones) mediante búsqueda por vecino más cercano en el espacio de embeddings.
- Deduplicación de datasets de audio: calcular embeddings de grandes colecciones y agrupar por similitud para eliminar grabaciones repetidas antes del entrenamiento de otros modelos.
- Aplicaciones de escritorio o edge: al ser ONNX y ocupar 0,1 GB, puede desplegarse en runtimes ligeros (ONNX Runtime, aplicaciones nativas) sin dependencia de PyTorch ni GPU dedicada.
- Investigación en recuperación multimodal: servir como extractor de características de audio congelado en experimentos de recuperación audio-texto, combinándolo con la torre de texto del modelo base.
- Preprocesado en pipelines MLOps: integrar la extracción de embeddings en servicios de inferencia existentes basados en ONNX Runtime para enriquecer metadatos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB, por lo que la inferencia en CPU es viable para lotes pequeños.
- GPU recomendadas: no disponible; al tratarse de un transformer de audio de tamaño moderado, cabría esperar ejecución en GPUs consumer (RTX 3060 en adelante) y en CPU, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del artefacto, aunque no se documenta.
- Opciones de despliegue: ONNX Runtime (principal), y potencialmente otros runtimes compatibles con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| scm-clap-htsat-onnx | Codificador audio-texto (ONNX) | no disponible | ventana fija 1001x64 | Apache-2.0 | ONNX | Solo torre de audio + proyección |
| laion/clap-htsat-unfused | Codificador audio-texto (PyTorch) | no disponible | ventana fija 1001x64 | Apache-2.0 | safetensors/PyTorch | Modelo base completo (audio + texto) |
| laion/clap-htsat-fused | Codificador audio-texto (PyTorch) | no disponible | ventana fija 1001x64 | Apache-2.0 | safetensors/PyTorch | Variante con fusión por atención |
| OpenCLIP (audio adaptado) | Codificador multimodal | no disponible | no disponible | varía | PyTorch | Referencia conceptual, no directamente comparable |

## Limitaciones y advertencias

- Solo se exporta la torre de audio y la proyección; sin la torre de texto no es posible realizar recuperación audio-texto por sí solo.
- La salida es el embedding antes de la normalización L2; el consumidor debe normalizar si va a usar similitud coseno.
- No hay información sobre sesgos del modelo base ni sobre el dataset de entrenamiento en la documentación proporcionada.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos en clasificación zero-shot por etiquetas ambiguas.
- No se documentan idiomas soportados ni cobertura multilingüe.
- No se publican benchmarks ni métricas de calidad de la exportación; la verificación queda delegada a manifest.json, cuyo contenido no está disponible.
- El repositorio no registra descargas ni interacciones, lo que reduce la evidencia de uso en producción.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El tamaño de entrada está fijado a 1001x64; audios más largos requieren segmentación o padding según el procedimiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/nathanb1/scm-clap-htsat-onnx
- Modelo base: https://huggingface.co/laion/clap-htsat-unfused
- Paper de referencia: https://arxiv.org/abs/2211.06687
- Repositorio del modelo base (LAION): no disponible en la información proporcionada
