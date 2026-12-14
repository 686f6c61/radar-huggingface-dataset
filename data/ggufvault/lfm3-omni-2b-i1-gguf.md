# ggufvault/LFM3-Omni-2B-i1-GGUF

## Resumen

LFM3-Omni-2B-i1-GGUF es la versión cuantizada en formato GGUF del modelo LiquidAI/LFM3-Omni-2B, un modelo multimodal de 2,17 mil millones de parámetros desarrollado originalmente por Liquid AI. Esta variante concreta la publica el usuario ggufvault bajo la edición "i1", que aplica cuantización no lineal con calibración mediante imatrix (matriz de importancia) para preservar la precisión en pesos sensibles. El modelo base emplea la arquitectura Lfm3OmniForConditionalGeneration, orientada a generación condicional multimodal con capacidades de audio, visión y speech-to-speech, y está diseñado explícitamente para despliegue en el borde (edge).

La relevancia de esta ficha reside en que ofrece un paquete de pesos optimizado para ejecución local en hardware modesto: los ficheros van desde 0,93 GB (IQ3_M) hasta 1,12 GB (IQ4_NL), con requisitos mínimos de RAM/VRAM de entre 1,5 y 1,7 GB. Esto permite ejecutar un modelo multimodal de casi 2B parámetros en GPUs de consumo, portátiles y dispositivos de borde mediante llama.cpp, Ollama, LM Studio o Jan, sin depender de infraestructura en la nube.

El modelo soporta ocho idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés y coreano) y utiliza un formato de prompt ChatML con soporte de tool calling. La licencia es "other", lo que exige revisar los términos del modelo base antes de cualquier uso comercial. Esta ficha documenta exclusivamente la información disponible en la model card y los metadatos del repositorio; los detalles no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (`lfm3_omni`), generación condicional multimodal |
| Parametros totales | 2,17B (1.728.801.600 pesos según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecución usan `-c 8192` |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Lfm3OmniForConditionalGeneration, una variante multimodal de la familia LFM3 de Liquid AI diseñada para generación condicional que combina procesamiento de texto, audio e imagen. La model card no detalla la composición interna de la arquitectura (número de capas, dimensiones ocultas, mecanismos de atención ni el diseño del encoder multimodal), por lo que estos datos deben considerarse no disponibles en la información proporcionada.

Respecto al entrenamiento, la información disponible no especifica el volumen de tokens, la composición del dataset ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La innovación técnica destacable de esta publicación concreta es el proceso de cuantización: la edición i1 utiliza cuantización no lineal IQ con protección de tensores de salida y embeddings en Q8_0, calibrada con una matriz de importancia (imatrix) sobre el corpus de referencia bartowski_v6. Según la model card, este perfil permite que IQ4_NL supere a Q4_K_S con un tamaño similar y que IQ3_M supere a Q3_K_M gracias a la calibración por importancia.

## Capacidades

- Generación de texto conversacional multi-turno con formato de prompt ChatML.
- Procesamiento multimodal: la model card etiqueta el modelo con audio, visión y speech-to-speech, lo que indica soporte de entrada/salida de audio y entrada de imagen en el modelo base.
- Tool calling / function calling: el formato de prompt documentado incluye una sección `# Tools` con JSON de herramientas y bloques `<tool_call>` para invocar funciones.
- Capacidades multilingües en ocho idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés y coreano.
- Orientación a despliegue en el borde (edge): tamaño reducido y cuantizaciones compactas para ejecución local.
- Compatibilidad con endpoints OpenAI a través de llama-server, lo que habilita integración con Open WebUI y otras interfaces.
- No se documentan en la información disponible capacidades específicas de razonamiento extendido, modo thinking ni decodificación especulativa.

## Casos de uso

- Asistente conversacional local en portátil: con la cuantización IQ4_XS (1,07 GB) el modelo cabe en GPUs de consumo con 2 GB o más de VRAM, permitiendo un chatbot privado sin conexión a internet para tareas de atención al usuario en escritorio.
- Procesamiento de voz en dispositivos de borde: las etiquetas speech-to-speech y audio sugieren uso en asistentes por voz embebidos (altavoces inteligentes, wearables) donde el modelo transcribe y responde en el mismo dispositivo, reduciendo la latencia de red y la exposición de datos.
- Automatización con herramientas en pipelines internos: el soporte de tool calling con bloques `<tool_call>` permite integrar el modelo en flujos que consulten APIs internas, bases de datos o sistemas de ticketing mediante llama-server con `--jinja` para function calling nativo.
- Descripción de imágenes en aplicaciones de accesibilidad: la capacidad de visión del modelo base permite generar descripciones de contenido visual en aplicaciones móviles o de escritorio, ejecutándose localmente para preservar la privacidad del usuario.
- Prototipado rápido de agentes multimodales: investigadores pueden desplegar el modelo en Ollama o LM Studio en minutos y validar flujos de agente con entrada de audio e imagen antes de escalar a modelos mayores.
- Traducción y atención multilingüe: con soporte para ocho idiomas, el modelo sirve para clasificación y respuesta de consultas en centros de soporte que atienden mercados en inglés, árabe, chino, francés, alemán, italiano, japonés y coreano, en local y sin coste por token.
- Evaluación comparativa de cuantizaciones: el repositorio incluye tres niveles IQ, lo que permite a equipos de ingeniería medir el impacto de la cuantización en la calidad de salida para su caso concreto antes de fijar una configuración de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente incluye comparaciones cualitativas entre cuantizaciones (IQ4_NL frente a Q4_K_S, IQ3_M frente a Q3_K_M), sin cifras de MMLU, HumanEval, GSM8K ni métricas multimodales.

## Requisitos de hardware

- VRAM/RAM mínima por cuantización según la model card: IQ4_NL ~1,7 GB, IQ4_XS ~1,7 GB, IQ3_M ~1,5 GB.
- Tamaño de fichero: IQ4_NL 1,12 GB, IQ4_XS 1,07 GB, IQ3_M 0,93 GB.
- Cabe en GPUs de consumo: cualquier GPU con 2 GB o más de VRAM puede alojar las cuantizaciones IQ4; con IQ3_M el umbral baja a ~1,5 GB. No se especifican modelos concretos de GPU (RTX 4090, A100, H100) en la información disponible.
- Despliegue: llama.cpp (CLI y llama-server), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante endpoint compatible con OpenAI. Los ejemplos usan `-ngl 99` para descarga completa en GPU y `-c 8192` como contexto.
- Aceleración: se recomienda activar Flash Attention y offload completo de capas (NGL) cuando la plataforma lo soporte.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A continuación se comparan únicamente los aspectos documentados de las distintas cuantizaciones de este mismo repositorio:

| Variante | Bits por peso | Tamaño | RAM/VRAM mínima | Nota de la model card |
|---|---|---|---|---|
| IQ4_NL | ~4,50 bpw | 1,12 GB | ~1,7 GB | Supera a Q4_K_S a tamaño similar; recomendada |
| IQ4_XS | ~4,25 bpw | 1,07 GB | ~1,7 GB | Mejor equilibrio calidad/tamaño; recomendada |
| IQ3_M | ~3,66 bpw | 0,93 GB | ~1,5 GB | Supera a Q3_K_M mediante calibración por importancia |

Para comparar con modelos de otros autores de la misma categoría (2B multimodales orientados a edge) sería necesario consultar benchmarks publicados del modelo base LiquidAI/LFM3-Omni-2B, que no están incluidos en la información disponible.

## Limitaciones y advertencias

- La licencia es "other": es imprescindible revisar los términos del modelo base LiquidAI/LFM3-Omni-2B antes de cualquier uso comercial o redistribución; la model card no aclara las condiciones.
- La cuantización introduce pérdida de precisión respecto al modelo original; IQ3_M, con ~3,66 bpw, es la opción con mayor riesgo de degradación en tareas sensibles (matemáticas, código, audio).
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible; se recomienda auditoría propia antes de producción.
- Riesgo de alucinación inherente a modelos de 2B parámetros: la capacidad de razonamiento y la fidelidad factual son limitadas en comparación con modelos de mayor tamaño.
- La longitud de contexto no está especificada en la model card; los 8192 tokens de los ejemplos son una configuración de ejecución, no una garantía del máximo soportado.
- El soporte multimodal (audio, visión, speech-to-speech) proviene de las etiquetas del repositorio; no se detalla en la model card qué componentes multimodales se conservan tras la cuantización GGUF ni su fidelidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada sobre su calidad.
- El autor de la cuantización es un tercero (ggufvault), no Liquid AI; la responsabilidad sobre la fidelidad de los pesos cuantizados recae en el publicador de la edición i1.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio de K-quants estándar del mismo autor: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa IQ4_XS: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF/resolve/main/LFM3-Omni-2B.i1-IQ4_XS.gguf
