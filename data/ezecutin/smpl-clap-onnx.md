# ezecutin/smpl-clap-onnx

## Resumen

smpl-clap-onnx es una exportación a formato ONNX del modelo CLAP (Contrastive Language-Audio Pretraining) `laion/clap-htsat-unfused`, desarrollado originalmente por LAION. El autor de esta conversión es ezecutin, y el artefacto está pensado para alimentar la herramienta "smpl", orientada a la búsqueda semántica local de samples de audio y a la construcción de drum kits. CLAP es un modelo de recuperación audio-texto: proyecta audio y texto a un mismo espacio latente de 512 dimensiones, de modo que se puede buscar un clip de audio mediante una descripción textual y viceversa.

La relevancia de esta ficha no está en el modelo base (que data de 2023, presentado en ICASSP 2023), sino en el empaquetado: dos torres ONNX (audio y texto) con tensores externos, tokenizer en un único fichero y preprocesador, todo con licencia Apache-2.0 y checksums SHA-256 publicados. Esto permite ejecutar búsqueda audio-texto sin PyTorch y sin conexión a red, algo útil en herramientas de producción musical de escritorio.

El tamaño del repositorio es de 0,9 GB. La torre de audio mantiene pesos float32 y la torre de texto se ha convertido a float16 (con entradas, salidas y operaciones sensibles en float32), reduciendo la descarga en torno a un 40 % según la model card, con una similitud coseno media de 0,999998 frente a float32 en las pruebas del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLAP: dos torres (audio HTSAT + texto transformer) con proyección a espacio conjunto de 512 dimensiones |
| Parámetros totales | no disponible (repo de 0,9 GB; pesos de audio en float32 y de texto en float16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencia de texto dinámica; entrada de audio como espectrograma mel `[1, 1, frames, 64]`) |
| Tipos de cuantización | float32 (torre de audio), float16 en pesos de la torre de texto con E/S float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18) con tensores externos `.onnx.data`, más `tokenizer.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento

El modelo base `laion/clap-htsat-unfused` es un sistema de preentrenamiento contrastivo lenguaje-audio. La torre de audio emplea HTSAT (Hierarchical Token-Semantic Audio Transformer) y la torre de texto un transformer; ambas se proyectan a un espacio compartido de 512 dimensiones donde se optimiza una pérdida contrastiva entre pares audio-texto. El artículo de referencia es "Large-Scale Contrastive Language-Audio Pretraining with Feature Fusion and Keyword-to-Caption Augmentation" (Wu et al., ICASSP 2023), que describe el uso de fusión de características y aumento keyword-to-caption durante el entrenamiento.

Esta exportación no reentrena, afina ni poda pesos: la model card indica explícitamente que no hubo modificación de los pesos más allá de la conversión de la torre de texto a float16. La conversión se generó con `torch.onnx.export` (opset 18) mediante los scripts `reference_pipeline.py` y `convert_text_tower_fp16.py` del repositorio smpl. Se separan dos grafos: `audio_tower.onnx` (audio_model + audio_projection, salida `audio_embed` sin normalizar) y `text_tower.onnx` (text_model + text_projection, entradas dinámicas `input_ids` y `attention_mask`, salida `text_embed` sin normalizar). La normalización L2 queda, por tanto, del lado del consumidor.

## Capacidades

- Recuperación audio-texto: genera embeddings de audio y de texto en un espacio común de 512 dimensiones para búsqueda cruzada.
- Búsqueda semántica de samples: dado un prompt textual, ordenar por similitud coseno un banco de clips de audio.
- Etiquetado y clasificación zero-shot de audio mediante prompts de texto (por ejemplo, "bombo de kick", "charles cerrado").
- Construcción de drum kits: agrupar y filtrar samples por descripción semántica.
- Ejecución local sin dependencias de PyTorch, gracias a los grafos ONNX y al tokenizer en un único fichero.
- Extracción de embeddings reutilizables para indexación vectorial (FAISS, sqlite-vec, etc.).
- No soporta generación de texto, tool calling, agentes, visión ni audio-audio generation: es un modelo de representación, no generativo.

## Casos de uso

- Búsqueda semántica en librerías de samples: indexar los embeddings de audio de una biblioteca local y consultar con texto libre ("snare con reverb larga") usando similitud coseno sobre los vectores de 512 dimensiones.
- Construcción automática de drum kits: agrupar samples por similitud de embedding y etiquetar clústeres con prompts de texto para generar kits coherentes.
- Etiquetado zero-shot de audio: clasificar clips entrantes comparando su embedding contra un conjunto de descripciones textuales candidatas, sin entrenamiento adicional.
- Organización de bibliotecas de sonido en herramientas de escritorio: al ejecutarse en ONNX, se integra en aplicaciones locales sin depender de Python ni de servicios en la nube.
- Deduplicación y detección de samples similares: comparar embeddings de audio entre sí para encontrar duplicados o variantes cercanas en una colección.
- Filtrado por lenguaje natural en DAWs o plugins: permitir que el usuario describa el sonido que busca y recuperar candidatos ordenados por relevancia semántica.
- Preprocesado para pipelines de ML musical: generar embeddings de audio como características de entrada para modelos posteriores de clasificación o recomendación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una métrica de fidelidad de la conversión: similitud coseno media de 0,999998 entre los embeddings float16 de la torre de texto y los de float32 en los prompts de prueba. No hay datos de MMLU, HumanEval, GSM8K ni de métricas de recuperación (R@1, mAP) para este artefacto.

## Requisitos de hardware

- VRAM estimada: los tensores suman aproximadamente 370 MB en disco (117 MB de audio en float32 y 250 MB de texto en float16); en memoria, la inferencia requiere del orden de 0,5-1 GB incluyendo buffers intermedios, aunque no hay cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100. Una RTX 3060 o superior es sobrada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: ONNX Runtime (recomendado, con ejecución en CPU o CUDA), o cualquier runtime compatible con ONNX opset 18. No aplica vLLM, llama.cpp ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles. La extracción de embeddings de audio es una pasada por la torre HTSAT; el coste dominante es el preprocesado del espectrograma mel.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones del embedding | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| smpl-clap-onnx (este) | CLAP exportado a ONNX | 512 | Apache-2.0 | ONNX | Sin PyTorch; torre de texto en fp16 |
| laion/clap-htsat-unfused | CLAP original | 512 | Apache-2.0 | PyTorch (safetensors/bin) | Modelo base; requiere transformers |
| laion/clap-htsat-fused | CLAP original | 512 | Apache-2.0 | PyTorch | Variante con fusión de características |
| Otros modelos audio-texto (p. ej. variantes de CLAP de otros autores) | CLAP | variable | variable | variable | no disponible en detalle |

## Limitaciones y advertencias

- Sesgos: al ser un modelo de representación entrenado por LAION, puede heredar sesgos de los datos de pares audio-texto; no se documentan análisis de sesgo específicos para este artefacto.
- Alucinación: no aplica en el sentido generativo, pero la recuperación puede devolver resultados poco relevantes si los prompts de texto se alejan de la distribución de entrenamiento.
- Idiomas: la model card no especifica qué idiomas soporta la torre de texto; no se garantiza un buen rendimiento en castellano.
- Contexto: la longitud de audio y de texto no está documentada en la información disponible; la entrada de audio es un espectrograma mel con frames variables.
- Licencia: Apache-2.0 permite uso comercial, pero conviene conservar la atribución a LAION y el aviso de licencia incluido en el repositorio.
- Producción: el autor reporta 0 descargas y 0 likes; el artefacto es reciente y sin validación externa. Verificar los checksums SHA-256 antes de desplegar.
- Normalización: las salidas `audio_embed` y `text_embed` son embeddings sin normalizar; es responsabilidad del consumidor aplicar normalización L2 antes de calcular similitud coseno.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ezecutin/smpl-clap-onnx
- Modelo base: https://huggingface.co/laion/clap-htsat-unfused
- Artículo de referencia (ICASSP 2023): Wu, Chen, Zhang, Hui, Berg-Kirkpatrick, Dubnov, "Large-Scale Contrastive Language-Audio Pretraining with Feature Fusion and Keyword-to-Caption Augmentation".
- Licencia Apache-2.0: incluida en el fichero `LICENSE` del repositorio.
