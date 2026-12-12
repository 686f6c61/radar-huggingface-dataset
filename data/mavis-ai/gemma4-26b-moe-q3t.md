# mavis-ai/Gemma4-26B-MoE-Q3T

## Resumen

Gemma4-26B-MoE-Q3T es una compilación cuantizada del modelo multimodal Gemma 4 26B A4B de Google DeepMind, publicada por mavis-ai para su ejecución en el sistema cognitivo local R.E.V.I.S. sobre Apple Silicon. No es un fine-tune ni un modelo entrenado desde cero: se trata de un derivado cuantizado sin datos de calibración del checkpoint oficial, con los expertos enrutados almacenados en un formato propietario de trellis coding (Q3T) que requiere kernels específicos del motor de inferencia de R.E.V.I.S. v1.3.4 o superior.

El modelo base es un transformer MoE multimodal con 30 capas, tamaño oculto de 2816, 128 expertos enrutados con 8 activos y una longitud de contexto de 262 144 tokens. Acepta texto, imágenes y vídeo como entrada. La cuantización reduce el peso de los pesos a 12,53 GB (11,7 GiB), con expertos en 3 bits y el resto de proyecciones lineales en 6 bits.

La relevancia de esta ficha radica en que ilustra una tendencia creciente: derivados cuantizados de modelos abiertos de gran tamaño empaquetados con drafters de decodificación especulativa (MTP y DFlash) para su despliegue local en hardware de consumo. No obstante, su compatibilidad está restringida al runtime propietario de mavis-ai, lo que limita su portabilidad frente a otras alternativas de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), 30 capas, hidden size 2816, 128 expertos enrutados con 8 activos |
| Parámetros totales | 7 680 644 686 (según safetensors del repo cuantizado; el modelo base se denomina 26B A4B) |
| Parámetros activos | 8 expertos de 128 por token (A4B en el nombre del base) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantización | Q3T: expertos enrutados a 3 bits (trellis K3), MLP denso/atención/embeddings a 6 bits afín (g64), routers y visión en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (con tensores trellis `.trellis`, `.suh`, `.svh` para expertos); drafters en safetensors 8-bit |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de Google DeepMind con 30 capas, dimensión oculta de 2816 y 128 expertos enrutados de los cuales se activan 8 por token. Incorpora una torre de visión y proyección multimodal para entradas de imagen y vídeo, y mantiene routers, normas y escalares en BF16 para preservar la decisión discreta de top-k en la selección de expertos.

Esta compilación concreta no aplica entrenamiento alguno: es una cuantización data-free. Los expertos enrutados se codifican con trellis de 16x16 tiles a 3 bits por peso, con rotación Hadamard de 128 puntos y vectores de signo por canal, minimizando el MSE sobre pesos rotados sin conjunto de calibración, sin redondeo Hessiano, sin matriz de importancia y sin QAT. El resto de proyecciones lineales (atención, MLP denso y embeddings con LM head atado) se cuantizan a 6 bits afín con grupo 64 mediante `mx.quantize`. El paquete incluye dos drafters de decodificación especulativa: un MTP Draft-Q8 con ProposalHead y un DFlash-Q8 de bloques, que suman 1,11 GB. El tokenizer añade 70 piezas de etiquetas HTML del SentencePiece de referencia de Google que el fichero publicado originalmente no generaba.

## Capacidades

- Generación de texto conversacional multimodal: acepta texto, imágenes y vídeo como entrada (pipeline image-text-to-text).
- Razonamiento y comprensión de imágenes y vídeo gracias a la torre de visión conservada en BF16.
- Decodificación especulativa integrada mediante drafters MTP y DFlash para acelerar la generación.
- Soporte de contexto largo de hasta 262 144 tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a uso en R.E.V.I.S., un "Cognitive OS for Multi-Agentic AI", aunque no se detallan capacidades específicas de agente en la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente local multimodal en Mac: el modelo puede gestionar conversaciones con texto, imágenes y vídeo en un entorno 100 % local sobre Apple Silicon, aprovechando su contexto de 262 144 tokens para mantener historial extenso sin salir del dispositivo.
- Análisis de documentos con imágenes: al aceptar image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales en un mismo prompt.
- Procesamiento de vídeo para resumen o descripción: la entrada de vídeo permite generar descripciones o extraer información de clips dentro de flujos locales.
- Agentes multi-paso en R.E.V.I.S.: el modelo está empaquetado con drafters de decodificación especulativa pensados para reducir latencia en bucles de agente con muchas llamadas cortas.
- Desarrollo y prototipado en Apple Silicon: sirve para experimentar con un MoE multimodal de gran contexto sin GPU dedicada, siempre que se use el runtime R.E.V.I.S. v1.3.4 o superior.
- Investigación sobre cuantización trellis: el paquete incluye manifiestos (`q4t_manifest.json`, `q4t-split-lineage.json`) que documentan el proceso de conversión, útil para estudiar recetas de cuantización data-free.
- Despliegue de bajo footprint en estaciones de trabajo Mac: con 12,53 GB de pesos y KV cache de 8 bits, cabe en equipos con memoria unificada moderada, aunque la compatibilidad está limitada al runtime propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección "Benchmarks" cuyo contenido está truncado en el material proporcionado, por lo que no se pueden citar cifras.

## Requisitos de hardware

- VRAM/memoria estimada: pesos de 12,53 GB (11,7 GiB) más drafters de 1,11 GB; con KV cache de 8 bits el consumo crece con la longitud de contexto hasta 262 144 tokens.
- Hardware objetivo: Apple Silicon (Mac), según los tags `apple-silicon` y el enfoque del runtime R.E.V.I.S.
- GPU dedicadas (A100, H100, RTX 4090): no soportado, ya que el modelo no funciona en vLLM, transformers, mlx-lm ni mlx-vlm.
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual: requiere el motor de inferencia de R.E.V.I.S. v1.3.4+ sobre Mac; no se documenta soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior; llama.cpp, Ollama, TGI y vLLM no están soportados.
- Latencia y throughput: no disponibles; la presencia de drafters MTP y DFlash sugiere optimización mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| Gemma4-26B-MoE-Q3T (esta ficha) | 7,68 B en safetensors (base 26B A4B) | 262 144 | Texto, imagen, vídeo | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ en Apple Silicon |
| Gemma 4 26B A4B (base, google/gemma-4-26B-A4B-it) | 26B A4B | 262 144 | Texto, imagen, vídeo | Licencia Gemma 4 | transformers, vLLM, etc. (formato estándar) |
| Otras cuantizaciones del mismo base (GGUF, MLX) | Variable | 262 144 | Texto, imagen, vídeo | Según derivado | llama.cpp, Ollama, mlx-lm |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo checkpoint, ya que no se dispone de datos de rendimiento de alternativas de la misma categoría en la información proporcionada. La diferencia clave frente a cuantizaciones estándar es el formato trellis propietario, que impide su uso fuera de R.E.V.I.S.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.4 o superior, lo que limita la portabilidad y la integración en pipelines existentes.
- Formato propietario: los expertos enrutados usan tensores trellis (`.trellis`, `.suh`, `.svh`) que necesitan kernels específicos del motor de R.E.V.I.S.
- Cuantización agresiva a 3 bits en expertos: aunque es data-free y minimiza MSE sobre pesos rotados, no se han publicado evaluaciones de calidad que cuantifiquen la degradación frente al BF16 original.
- Sin calibración: la receta no usa conjunto de calibración, Hessian rounding ni QAT, lo que puede afectar a la fidelidad en dominios específicos.
- `runtime_forward_verified: false` en el manifiesto del conversor: la verificación se realizó sobre los pesos efectivos, no sobre un forward pass completo del motor.
- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Gemma 4, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe.
- Licencia: Apache 2.0 según el repo, con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de la licencia del modelo base para uso comercial.
- Tokenizer modificado: se añadieron 70 piezas de etiquetas HTML como tokens especiales no marcados, lo que puede alterar la tokenización respecto al fichero original de Google.
- Drafters incluidos: su uso requiere el runtime adecuado y no se documentan tasas de aceptación de la decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q3T
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arxiv:2602.06036): https://arxiv.org/abs/2602.06036
- Paper referenciado (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
