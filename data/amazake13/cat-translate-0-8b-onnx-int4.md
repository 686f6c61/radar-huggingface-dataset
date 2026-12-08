# amazake13/CAT-Translate-0.8b-onnx-int4

## Resumen

CAT-Translate-0.8b-onnx-int4 es una exportación no oficial a formato ONNX del modelo de traducción japonés-inglés cyberagent/CAT-Translate-0.8b, publicada por el usuario amazake13. El objetivo es permitir la inferencia en CPU sin necesidad de PyTorch ni de GPU, mediante la librería onnxruntime-genai. Los pesos de las capas lineales se han cuantizado a 4 bits (con algunas capas sensibles en 8 bits), mientras que los embeddings se mantienen en float32.

El modelo base, desarrollado por CyberAgent AI Lab sobre la arquitectura sarashina2.2 de SB Intuitions, está especializado en traducción bidireccional japonés-inglés. Esta versión cuantizada reduce el tamaño del repositorio a 1,1 GB, lo que la hace adecuada para entornos con recursos limitados, aplicaciones de escritorio o despliegues en servidores sin aceleración por hardware.

La relevancia de esta ficha radica en que documenta una alternativa práctica para traducción local en CPU con una calidad razonable (chrF de 53,58 en ja→en y 39,81 en en→ja sobre FLEURS dev), aunque con una fidelidad limitada respecto al modelo original en transformers (5 de 12 frases idénticas en la comprobación realizada por el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: sarashina2.2 de SB Intuitions) |
| Parametros totales | 0,8 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 k-quant (block size 32) con capas sensibles y LM head en 8 bits; embeddings en float32; activaciones float32 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx + model.onnx.data) para onnxruntime-genai |

## Arquitectura y entrenamiento

El modelo base CAT-Translate-0.8b es un transformer decoder-only de aproximadamente 0,8 mil millones de parámetros, construido por CyberAgent sobre la arquitectura sarashina2.2 de SB Intuitions. Está especializado en traducción japonés-inglés y inglés-japonés. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta exportación concreta no reentrena el modelo: aplica una cuantización k-quant de 4 bits (block size 32) a los pesos de las capas lineales, manteniendo el LM head y las capas más sensibles en 8 bits, siguiendo el esquema de llama.cpp Q4_K_M. Los embeddings permanecen en float32 y las activaciones también son float32; las multiplicaciones de matrices de 4 bits usan activaciones int8 en CPU (nivel de precisión 4). El proceso se realizó con onnxruntime-genai 0.20.0, onnxruntime 1.32.0, transformers 5.26.0 y torch 2.15.0 sobre CPU, mediante el comando del builder de onnxruntime-genai con la opción `algo_config=k_quant_mixed`.

## Capacidades

- Traducción bidireccional japonés-inglés e inglés-japonés.
- Generación de texto condicionada por prompt de traducción con plantilla de chat `<|user|>{prompt}</s><|assistant|>`.
- Decodificación greedy (sin muestreo) según la configuración del modelo original.
- Inferencia en CPU sin PyTorch ni GPU, gracias al runtime onnxruntime-genai.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada a los dos idiomas indicados (ja, en).

## Casos de uso

- Traducción local en aplicaciones de escritorio: integración del modelo ONNX en herramientas ofimáticas o clientes de correo que necesiten traducir texto japonés-inglés sin conexión a servicios en la nube, aprovechando que funciona en CPU.
- Procesamiento por lotes en servidores sin GPU: traducción de grandes volúmenes de documentos o registros con un throughput estimado de 0,43-0,63 segundos por frase en CPU Mac M1, adecuado para pipelines nocturnos.
- Traducción en dispositivos de borde: despliegue en equipos con recursos limitados (1,1 GB de pesos) donde no es viable cargar un modelo en fp16 o fp32.
- Preprocesamiento de datos multilingües: normalización de corpus japonés-inglés antes de tareas de NLP posteriores, como análisis de sentimiento o extracción de entidades.
- Atención al cliente bilingüe: traducción de mensajes entrantes en japonés a inglés (o viceversa) en sistemas de soporte con requisitos de privacidad que impidan enviar datos a APIs externas.
- Prototipado e investigación: evaluación rápida de traducción neuronal en entornos de desarrollo sin acceso a GPU, con la posibilidad de comparar contra el modelo original en transformers.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor de la exportación y se midieron sobre FLEURS dev (60 frases por dirección, emparejadas por `sent_id`), con chrF de sacrebleu:

| Metrica | ja → en | en → ja |
|---|---|---|
| chrF | 53,58 | 39,81 |
| Segundos por frase (mediana, CPU Mac M1) | 0,63 | 0,43 |

El autor advierte que estas cifras solo demuestran que la exportación funciona en CPU y no son comparables con las puntuaciones BLEU de la model card original, que proceden de otros conjuntos de test. En la comprobación contra el modelo original en transformers sobre 12 frases conversacionales cortas (6 por dirección, decodificación greedy), los tokens de prompt coinciden en las 12 y la exportación INT4 produce el mismo texto en 5 de las 12 (similitud media de caracteres 0,81). La exportación en float32 del mismo grafo (no publicada) coincidió en 12 de 12.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU.
- RAM estimada: en torno a 1,1 GB para los pesos más el overhead del runtime y las activaciones en float32.
- GPU recomendadas: no necesarias; el autor indica que no requiere GPU.
- Compatibilidad con GPU de consumo: no aplica para esta exportación (orientada a CPU).
- Opciones de despliegue: onnxruntime-genai (versión 0.20 o superior), con la librería `tokenizers` para la tokenización.
- Latencia estimada: 0,63 s/frase en ja→en y 0,43 s/frase en en→ja (mediana) en CPU Mac M1.
- Nota importante: se debe tokenizar con el `tokenizer.json` original mediante la librería `tokenizers`; `og.Tokenizer` de onnxruntime-genai 0.20 divide el texto en más piezas (58 frente a 24 en el primer ejemplo) y degrada las traducciones. `AutoTokenizer` de transformers 5.26 también tokeniza mal (un fragmento por carácter).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| CAT-Translate-0.8b-onnx-int4 (este) | 0,8 B | no disponible | ja, en | MIT | ONNX INT4 | Inferencia en CPU, sin GPU |
| cyberagent/CAT-Translate-0.8b (original) | 0,8 B | no disponible | ja, en | MIT | safetensors (transformers) | Requiere PyTorch; mayor fidelidad |
| Exportacion float32 del mismo grafo (no publicada) | 0,8 B | no disponible | ja, en | MIT | ONNX | Coincide 12/12 con transformers; mayor tamano |

No se dispone en la información proporcionada de datos sobre otros modelos de traducción ja-en comparables (por ejemplo, de la familia NLLB o Marian) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Exportación no oficial: no está afiliada ni respaldada por CyberAgent; la calidad puede diferir del modelo original.
- Pérdida de fidelidad por cuantización: solo 5 de 12 frases coinciden exactamente con el modelo en transformers (similitud media 0,81); el resto difiere en redacción.
- Tokenización delicada: usar `og.Tokenizer` o `AutoTokenizer` de transformers 5.26 degrada gravemente la traducción; es obligatorio usar `tokenizers` con el `tokenizer.json` original o SentencePiece.
- Idiomas limitados a japonés e inglés; no se documenta soporte para otras lenguas.
- Longitud de contexto no disponible en la información proporcionada.
- Riesgo de alucinación y errores en frases largas o dominios especializados, inherente a un modelo de 0,8 B.
- Sesgos: no se documentan sesgos específicos, pero al derivar de un modelo entrenado con corpus web pueden persistir sesgos de género, culturales o de dominio.
- Uso comercial permitido por la licencia MIT, pero conviene verificar los términos del modelo base y de sarashina2.2 (también MIT).
- Rendimiento en CPU: latencias de 0,43-0,63 s por frase en Mac M1; no apto para traducción en tiempo real de flujos de audio o vídeo sin optimizaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazake13/CAT-Translate-0.8b-onnx-int4
- Modelo base: https://huggingface.co/cyberagent/CAT-Translate-0.8b
- Repositorio del flujo de exportación: https://github.com/amazake13/perapera
- Documentación de onnxruntime-genai: https://onnxruntime.ai/docs/genai/
- Paper o blog del modelo base: no disponible en la información proporcionada.
