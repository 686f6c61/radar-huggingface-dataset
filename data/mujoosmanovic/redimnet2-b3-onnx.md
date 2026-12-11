# mujoosmanovic/redimnet2-b3-onnx

## Resumen

ReDimNet2-B3 es un modelo de verificación de hablante (speaker verification) desarrollado por Palabra.ai, publicado como parte de la familia ReDimNet2 y presentado en Interspeech 2026. Su función es convertir una señal de audio de voz en un embedding de 192 dimensiones (una "huella vocal" o voiceprint) que permite comparar dos fragmentos de audio mediante similitud coseno para determinar si pertenecen al mismo hablante. No es un modelo generativo ni un LLM: es un extractor de embeddings de audio especializado.

Esta ficha concreta corresponde a una conversión no oficial a ONNX realizada por el usuario mujoosmanovic, que empaqueta los pesos originales de PyTorch del checkpoint `b3-vb2+vox2+cnc2_v0-ptn.pt` (entrenado sobre VoxBlink2, VoxCeleb2 y CN-Celeb2) en un único fichero ONNX con entrada de longitud variable. La conversión no modifica pesos ni arquitectura, e incorpora el cálculo del espectrograma dentro del propio grafo, de modo que el modelo acepta directamente muestras de audio a 16 kHz.

Es relevante para desarrolladores que necesiten diarización o identificación de hablantes en dispositivos locales (edge), ya que elimina la dependencia de PyTorch y permite ejecutar inferencia vía ONNX Runtime. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño declarado es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (red neuronal para speaker verification con remodelado de dimensiones y time-pooling); no disponible el detalle exacto de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada de audio de cualquier longitud N (se recomienda 1 s o más) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos ONNX en float32) |
| Idiomas soportados | no disponible (modelo acústico independiente del idioma) |
| Licencia | MIT (Copyright (c) 2026 Palabra.ai) |
| Formato de pesos | ONNX (opset 17), fichero único; entrada `wav` float32 1×N, salida `emb` float32 1×192 |

## Arquitectura y entrenamiento

ReDimNet2 se describe en el paper "ReDimNet2: Scaling Speaker Verification via Time-Pooled Dimension Reshaping" (Yakovlev y Okhotnikov, Interspeech 2026, arXiv:2603.11841). La información disponible no detalla el número de capas, el mecanismo de atención ni el volumen exacto de datos de entrenamiento. Sabemos que la variante B3 aquí convertida se entrenó con los corpus VoxBlink2, VoxCeleb2 y CN-Celeb2, según el nombre del checkpoint (`b3-vb2+vox2+cnc2_v0-ptn.pt`, release v1.0.0).

La conversión a ONNX traza el modelo PyTorch original con entrada de longitud variable, integra el cálculo del espectrograma dentro del grafo y añade metadatos. El autor verificó la equivalencia numérica frente al modelo PyTorch en clips de 1 a 15 segundos, obteniendo una similitud coseno de 1.000000 entre ambas salidas. No se documentan en la información disponible detalles sobre RLHF, DPO ni técnicas de aumento de datos.

## Capacidades

- Extracción de embeddings de hablante (voiceprints) de 192 dimensiones a partir de audio mono a 16 kHz.
- Comparación de hablantes mediante similitud coseno entre dos embeddings (los vectores no vienen normalizados).
- Acepta audio de duración variable (cualquier N de muestras; se recomienda al menos 1 segundo).
- Cálculo del espectrograma integrado en el modelo: no requiere preprocesado externo de features.
- Ejecución en ONNX Runtime, apta para despliegue en dispositivo (on-device) sin PyTorch.
- No soporta tool calling, agentes, generación de texto, visión ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; al ser un modelo acústico, en principio es independiente del idioma, pero no se aportan datos al respecto.

## Casos de uso

- Diarización de reuniones: el modelo genera un voiceprint por segmento de audio y permite agrupar intervenciones por hablante comparando embeddings con similitud coseno, tal como se usa en la aplicación Sidenote para separar voces en notas de reunión.
- Identificación de hablante en dispositivos edge: al ser un único fichero ONNX ejecutable con ONNX Runtime, puede desplegarse en portátiles o sistemas embebidos sin GPU dedicada ni stack de PyTorch.
- Verificación biométrica de voz en entornos controlados: comparar la voz de un usuario con un voiceprint de referencia para control de acceso de baja seguridad, asumiendo que no resiste ataques de suplantación.
- Indexación y búsqueda de archivos de audio: extraer embeddings de grabaciones y almacenarlos para búsquedas por similitud de hablante en archivos históricos.
- Transcripción con etiquetado de hablante: combinar el modelo con un ASR para atribuir cada fragmento transcrito a un interlocutor concreto en actas o subtítulos.
- Control de calidad de grabaciones: detectar si dos clips pertenecen a la misma persona para validar datasets de voz o verificar la identidad en pipelines de datos.
- Anonimización selectiva: localizar las intervenciones de un hablante concreto en un audio para aplicar filtrado o sustitución de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado es la equivalencia numérica con el modelo PyTorch original (similitud coseno de 1.000000 en clips de 1 a 15 s).

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio se declara como 0.0 GB, por lo que la huella es reducida y probablemente quepa en CPU.
- GPU recomendadas: no disponible; al ser un modelo pequeño de embeddings de audio, es viable en CPU y en GPUs de consumo como RTX 4090 o superiores.
- Cabe en GPU de consumo: previsiblemente sí, aunque no se aportan cifras oficiales.
- Opciones de despliegue: ONNX Runtime (principal), con posibilidad de ejecución en CPU o GPU según el proveedor de ejecución configurado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de speaker verification (por ejemplo, ECAPA-TDNN, x-vector o variantes de ReDimNet de otros tamaños), por lo que no se pueden presentar cifras comparativas fiables.

## Limitaciones y advertencias

- Los voiceprints están pensados para distinguir hablantes en reuniones, no como autenticación biométrica; no resisten ataques de spoofing (suplantación, audio sintético).
- Riesgo de confusión entre hablantes con voces similares o en condiciones acústicas adversas; no se documentan métricas de error (EER) en la información disponible.
- Conversión no oficial: Palabra.ai no ha realizado esta conversión ni respalda el proyecto Sidenote; la garantía de fidelidad se limita a la verificación del autor.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas especificados; no hay evidencia de uso en producción.
- Licencia MIT permite uso comercial, pero debe conservarse el aviso de copyright de Palabra.ai incluido en el fichero `LICENSE`.
- No se especifican cuantizaciones ni versiones optimizadas; el despliegue en hardware muy limitado puede requerir conversión adicional.
- Los embeddings no vienen normalizados: es responsabilidad del integrador normalizar o aplicar similitud coseno correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mujoosmanovic/redimnet2-b3-onnx
- Repositorio original de ReDimNet2 (Palabra.ai): https://github.com/PalabraAI/redimnet2
- Paper: Ivan Yakovlev y Anton Okhotnikov, "ReDimNet2: Scaling Speaker Verification via Time-Pooled Dimension Reshaping", Interspeech 2026, arXiv:2603.11841
- Script de conversión: `spikes/redimnet2-export/export.py` en el repositorio de Sidenote (no se proporciona URL directa en la información disponible)
