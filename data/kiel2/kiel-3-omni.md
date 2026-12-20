# kiel2/kiel-3-Omni

## Resumen

kiel-3-Omni es un modelo conversacional multimodal desarrollado por KielTech, publicado en Hugging Face bajo el identificador `kiel2/kiel-3-Omni`. Se construye sobre `deepseek-ai/Janus-Pro-1B` mediante una tubería de entrenamiento modular en cinco fases que integra adaptadores de voz, ajuste supervisado de texto (SFT), comprensión visual, generación nativa de imágenes y razonamiento con cadena de pensamiento (CoT). El repositorio contiene la release unificada de las cinco fases, con los adaptadores fusionados sin pérdida en los pesos principales para inferencia sin sobrecoste.

La propuesta técnica principal es la expansión nativa del vocabulario con 2048 tokens de audio EnCodec (índices 102400 a 104448) incrustados en los embeddings base, lo que permite procesar voz y texto en un mismo espacio de tokens. El modelo se distribuye bajo licencia MIT, con pesos en formato safetensors y una arquitectura compatible con la librería `transformers` a través de `MultiModalityCausalLM` y `VLChatProcessor` del ecosistema Janus.

Es relevante ahora porque combina en un único backbone de aproximadamente 1B de parámetros (heredado de Janus-Pro-1B) capacidades que habitualmente requieren varios modelos especializados: conversación multi-turno, VQA, análisis de gráficos, síntesis texto-a-imagen autorregresiva y razonamiento interno. No obstante, el modelo tiene un despliegue muy limitado (194 descargas, 0 likes en el momento de la consulta) y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal causal (MultiModalityCausalLM, ecosistema Janus) con encoders visuales SigLIP/ViT y codebooks VQ discretos |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado; el modelo base Janus-Pro-1B sugiere del orden de 1B, pero no se confirma en la información proporcionada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (la model card solo muestra carga en float16; se menciona QLoRA/PEFT durante el entrenamiento, no cuantizaciones de inferencia publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 16,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/Janus-Pro-1B` y de la iteración previa `kiel2/Kiel-2.1-Omni`, manteniendo la arquitectura `MultiModalityCausalLM` con un procesador `VLChatProcessor` que gestiona la tokenización multimodal. La expansión del vocabulario añade 2048 tokens de códec de audio EnCodec directamente en la matriz de embeddings, lo que permite unificar voz y texto en el mismo espacio de tokens sin módulos externos de proyección. Para visión se conectan encoders SigLIP/ViT que alimentan el espacio de embeddings unificado mediante `prepare_inputs_embeds`. La generación de imágenes se realiza de forma autorregresiva sobre codebooks VQ discretos con Classifier-Free Guidance (CFG).

El entrenamiento se organiza en cinco fases declaradas como completadas y fusionadas: (1) adaptación de voz y expansión de tokens; (2) SFT de texto sobre `ultrachat_200k` para alineamiento conversacional e instrucciones; (3) comprensión visual; (4) generación nativa de imágenes; y (5) razonamiento CoT interno con enrutamiento multimodal unificado. Los adaptadores se entrenaron con QLoRA/PEFT por modalidad y se fusionaron sin pérdida en los pesos principales, de modo que la inferencia no requiere cargar adaptadores adicionales. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición completa de los datasets ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con alineamiento de identidad como asistente de KielTech.
- Seguimiento de instrucciones (instruction following) tras SFT sobre `ultrachat_200k`.
- Comprensión visual (VQA): ingestión de imágenes, análisis de gráficos y parseo de documentos.
- Generación nativa de imágenes texto-a-imagen mediante muestreo autorregresivo de tokens visuales con CFG.
- Procesamiento de voz a través de 2048 tokens EnCodec integrados en el vocabulario nativo.
- Razonamiento con cadena de pensamiento (CoT) interno y enrutamiento cross-modal.
- Capacidades multilingües: limitadas al inglés según la metadata del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, mediante el modo CoT interno; no se documenta integración con frameworks de agentes.

## Casos de uso

- Asistente conversacional multimodal en inglés: el modelo puede mantener diálogos multi-turno combinando texto e imágenes de entrada, adecuado para prototipos de asistencia técnica donde el usuario adjunta capturas o diagramas.
- Análisis de gráficos y documentos: la conexión con encoders SigLIP/ViT permite extraer información de charts y documentos escaneados, útil en pipelines de extracción de datos estructurados a partir de informes.
- Generación de activos visuales en prototipado: la síntesis texto-a-imagen autorregresiva con CFG permite crear ilustraciones o mockups dentro del mismo modelo que gestiona la conversación, simplificando el despliegue en entornos con recursos limitados.
- Investigación en modelos multimodales unificados: el modelo sirve como base experimental para estudiar la fusión de adaptadores QLoRA/PEFT sin pérdida y la expansión de vocabulario con tokens de audio, gracias a su licencia MIT y a los pesos abiertos.
- Experimentación con voz en espacio de tokens: los 2048 tokens EnCodec integrados permiten probar pipelines de voz-a-texto y text-a-voz dentro del mismo backbone, aunque la model card no documenta un pipeline completo de síntesis de voz.
- Educación e I+D en razonamiento CoT multimodal: el modo de cadena de pensamiento interno permite estudiar cómo un modelo de ~1B gestiona razonamiento paso a paso con entradas visuales y textuales.
- Despliegue en entornos con GPU de gama media: al partir de Janus-Pro-1B y cargarse en float16, el modelo es candidato para pruebas en GPUs consumer con suficiente VRAM, aunque no se publican requisitos oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repo ocupa 16,8 GB en safetensors y la model card carga el modelo en float16, lo que sugiere que la inferencia en float16 requiere del orden de varios GB de VRAM, pero no se confirma la cifra exacta ni el desglose por componente (language model, encoders visuales, codebooks VQ).
- GPU recomendadas: no disponible. No se especifican A100, H100 ni RTX 4090 en la documentación.
- Compatibilidad con GPU consumer: no confirmada; el tamaño del repo (16,8 GB) y la carga en float16 hacen plausible su ejecución en GPUs con 16-24 GB de VRAM, pero es una estimación no verificada.
- Opciones de despliegue: la model card solo documenta carga mediante `transformers` con `trust_remote_code=True` y las clases `MultiModalityCausalLM` y `VLChatProcessor` del ecosistema Janus. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiel-3-Omni | No disponible (base Janus-Pro-1B) | No disponible | Texto, voz (tokens EnCodec), visión, generación de imagen | MIT | Hugging Face (`kiel2/kiel-3-Omni`) |
| deepseek-ai/Janus-Pro-1B | ~1B (modelo base declarado) | No disponible en esta ficha | Texto, visión, generación de imagen | No disponible en esta ficha | Hugging Face |
| kiel2/Kiel-2.1-Omni | No disponible | No disponible | Multimodal (iteración previa) | No disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos referenciados en la información proporcionada; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés (`en`); no hay evidencia de soporte multilingüe.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre `ultrachat_200k` y datasets no detallados, es esperable heredar sesgos de esas fuentes, pero no se cuantifican.
- Riesgo de alucinación: no evaluado; no se publican benchmarks ni evaluaciones de fidelidad.
- Longitud de contexto: no disponible, lo que impide garantizar el comportamiento en conversaciones largas o documentos extensos.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base (`deepseek-ai/Janus-Pro-1B`) tiene su propia licencia que debe verificarse antes de producción.
- Caveats de producción: el modelo tiene un despliegue muy limitado (194 descargas, 0 likes), no se han publicado benchmarks y la carga requiere `trust_remote_code=True` con parches de compatibilidad para PEFT/torchao (`is_torchao_available`), lo que implica revisar el código remoto antes de usarlo en entornos sensibles.
- La model card incluye instrucciones de truncado de la salida (`Question:`, `User:`, `<|User|>`) para evitar bucles de QA secundarios, lo que indica inestabilidad conocida en la generación.
- No se documenta soporte de tool calling ni de integración con frameworks de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/kiel-3-Omni
- Modelo base: https://huggingface.co/deepseek-ai/Janus-Pro-1B
- Iteración previa: https://huggingface.co/kiel2/Kiel-2.1-Omni
