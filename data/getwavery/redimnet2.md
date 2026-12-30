# getwavery/redimnet2

## Resumen

ReDimNet2-B6 es un modelo de embeddings de hablante (speaker embedding) desarrollado originalmente por Palabra.ai y distribuido por el usuario getwavery en formato GGUF para su uso con audio.cpp. Resuelve la tarea de verificación e identificación de hablantes: a partir de un fragmento de voz mono a 16 kHz, produce un vector de 192 dimensiones que permite comparar dos voces mediante similitud coseno y decidir si pertenecen a la misma persona.

El repositorio contiene una conversión directa de los pesos originales (`b6-vox2-lm.pt`, entrenados sobre VoxCeleb2) a GGUF, sin reentrenamiento ni cuantización posterior, con los tensores renombrados para ser compatibles con el runtime audio.cpp. El modelo cuenta con aproximadamente 12,6 millones de parámetros en precisión F32 y ocupa 0,1 GB en el Hub, lo que lo convierte en una pieza muy ligera para pipelines de audio en local o en producción.

Su relevancia actual radica en que facilita la integración de modelos de huella de voz de código abierto en flujos de trabajo que ya utilicen audio.cpp, evitando dependencias de frameworks de Python pesados. La licencia MIT y el reducido tamaño del repositorio lo hacen apto para incrustarse en aplicaciones de autenticación, diarización o moderación de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para embeddings de hablante (ReDimNet2-B6, familia ResNet con reducción de dimensión); detalles internos de capas no disponibles |
| Parametros totales | 12.604.450 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo no autoregresivo; opera sobre segmentos de audio, duración máxima no especificada) |
| Tipos de cuantizacion | F32 (los pesos no fueron cuantizados por el conversor) |
| Idiomas soportados | No disponible (modelo acústico independiente del idioma; entrenado sobre VoxCeleb2, mayoritariamente inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (`redimnet2-b6-v1.gguf`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como ReDimNet2-B6 de Palabra.ai. Se trata de un extractor de embeddings de hablante de tipo red residual con reducción progresiva de dimensión (la nomenclatura "B6" corresponde a una variante concreta dentro de la familia ReDimNet2). El modelo procesa audio mono muestreado a 16 kHz y devuelve un vector de 192 valores en coma flotante que actúan como huella de voz.

Los pesos originales (`b6-vox2-lm.pt`) fueron entrenados sobre el corpus VoxCeleb2. No se indica en la información disponible el número de horas de entrenamiento, la función de pérdida (habitualmente métricas del tipo arcface o margin-based para verificación de hablante), la composición exacta del dataset ni si se aplicaron etapas de ajuste fino o aumento de datos. La conversión a GGUF realizada por getwavery consistió en renombrar tensores sin reentrenar ni modificar la precisión (se mantiene F32).

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio mono de 16 kHz.
- Verificación de hablante: comparar dos fragmentos de audio mediante similitud coseno para decidir si pertenecen al mismo locutor.
- Identificación de hablante: comparar un fragmento contra una base de embeddings precalculados para localizar la coincidencia más próxima.
- Soporte de pipelines de diarización (asociación de segmentos a locutores) al integrarse dentro de sistemas de segmentación temporal.
- Inferencia en audio.cpp, lo que permite ejecución en C++ y despliegue fuera de entornos Python.
- No dispone de capacidades de generación de texto, razonamiento, visión, tool calling ni agentes, al no ser un modelo generativo.

## Casos de uso

- Verificación biométrica de voz en aplicaciones de acceso: el modelo genera el embedding del usuario y lo compara con la huella almacenada por similitud coseno, con un umbral ajustable, para autorizar el acceso.
- Diarización en transcripciones de reuniones: cada segmento producido por un detector de actividad de voz se convierte en embedding y se agrupa por similitud para etiquetar los turnos de cada participante antes de pasarlos a un sistema ASR.
- Moderación de audio en comunidades: detectar suplantación de identidad comparando la voz entrante con embeddings registrados de los usuarios legítimos.
- Enriquecimiento de archivos de podcast o medios: agrupar fragmentos de audio de un mismo locutor a lo largo de horas de grabación para análisis posteriores o subtitulado consistente.
- Control de calidad en centros de atención telefónica: comprobar si la voz del agente en una grabación coincide con la firma de voz registrada, o medir repetición de locutores en llamadas.
- Deduplicación de archivos de audio: agrupar grabaciones de la misma persona en un corpus interno sin necesidad de etiquetas manuales.
- Despliegue embebido en dispositivos con audio.cpp: al tratarse de un GGUF de 12,6 millones de parámetros y 0,1 GB, es viable ejecutarlo en dispositivos de borde o entornos sin Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 0,1 GB en disco en F32; la inferencia requiere menos de 1 GB de VRAM, incluyendo buffers de audio y embeddings.
- GPU recomendadas: cualquier GPU con soporte de audio.cpp; no se requieren aceleradores de gama alta. Una RTX 4090, A100 o H100 lo ejecutan sobradamente, pero no son necesarias.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en GPUs de entrada; también puede ejecutarse en CPU.
- Opciones de despliegue: audio.cpp (runtime para el que está empaquetado). No se informa de soporte en vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Salida de embedding | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ReDimNet2-B6 (este) | 12.604.450 | 192 dims | No disponible | MIT | GGUF | Hugging Face, vía getwavery |
| No se dispone de datos comparativos de alternativas en la información proporcionada | — | — | — | — | — | — |

No se han encontrado en la información disponible otros modelos comparables con datos verificables de parámetros, licencia y rendimiento para esta tabla.

## Limitaciones y advertencias

- Realiza únicamente extracción de embeddings de hablante; no genera texto, etiquetas ni decisiones de coincidencia: el umbral de similitud coseno debe definirse en la aplicación.
- El modelo se distribuye en F32 sin cuantización; la huella de voz pesa más que si se hubiera convertido a formatos reducidos, aunque el tamaño total sigue siendo pequeño.
- No se dispone de datos sobre sesgos de idioma o género; el entrenamiento según la model card se basa en VoxCeleb2, que está mayoritariamente en inglés, por lo que el rendimiento fuera de ese dominio no está documentado.
- Al ser un modelo acústico, su comportamiento en audio con ruido, música, reverberación o canales telefónicos no está validado en la información disponible.
- No se han publicado benchmarks de EER ni de precisión de verificación; cualquier decisión de producción debería incluir una evaluación propia.
- La licencia MIT permite uso comercial, pero conviene verificar que el uso de los pesos originales de Palabra.ai esté sujeto a las condiciones del repositorio upstream.
- La conversión a GGUF fue realizada por un tercero (getwavery) y solo consistió en renombrado de tensores; no hay garantía de equivalencia numérica exacta frente al modelo original en PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/getwavery/redimnet2
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Pesos originales (b6-vox2-lm.pt): https://github.com/PalabraAI/redimnet2/releases/download/v1.0.0/b6-vox2-lm.pt
- Repositorio PalabraAI/redimnet2: https://github.com/PalabraAI/redimnet2
