# litert-community/Qwen3.5-2B

## Resumen

Qwen3.5-2B en formato LiteRT-LM es la conversión del modelo Qwen3.5-2B de Alibaba al runtime on-device de Google, LiteRT (el nuevo nombre de TensorFlow Lite), publicada por la comunidad litert-community. El objetivo es permitir inferencia local en dispositivos de borde —móviles Android, placas SBC como Raspberry Pi 5— sin depender de servidores, manteniendo la arquitectura híbrida original del modelo. El checkpoint upstream es multimodal (texto e imagen), y este repositorio distribuye dos variantes: una solo texto y otra que incorpora el ViT de 24 capas del checkpoint original.

La arquitectura Qwen3.5 es híbrida: bloques GatedDeltaNet (atención lineal con regla delta con compuertas) intercalados con un número reducido de bloques de atención completa con compuertas. En esta variante de 2B hay 18 capas de atención lineal y 6 de atención completa. Los bloques lineales mantienen un estado recurrente de tamaño constante por capa en lugar de una caché KV creciente, de modo que el consumo de memoria permanece casi plano respecto a la longitud de contexto; solo las 6 capas de atención conservan KV, con un presupuesto de 4096 tokens.

La relevancia actual radica en que demuestra que un modelo de 2B con capacidades multimodales puede ejecutarse a velocidades interactivas en hardware de consumo: 17,5 tok/s de decodificación en GPU de un Galaxy S26 y 4,2 tok/s en CPU de Raspberry Pi 5 con 4 hilos. El repositorio incluye además notas de revisión y re-cuantización que documentan defectos corregidos, lo que resulta útil para evaluar su madurez para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: GatedDeltaNet (atención lineal con regla delta) + atención completa con compuertas; 18 capas lineales + 6 de atención |
| Parametros totales | no disponible (modelo base de 2B; el repo ocupa 24,4 GB con ambas variantes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens de presupuesto KV en las 6 capas de atención; las capas lineales usan estado recurrente constante |
| Tipos de cuantizacion | int8 dinámico en capas lineales y embedding; convoluciones, regla delta y 36 proyecciones de decaimiento/compuerta (`in_proj_a`/`in_proj_b`) en float; activaciones fp32 declaradas; ViT en fp16 con adaptador int8 |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros: texto 1,97 GB y visión 3,15 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida en la que los bloques GatedDeltaNet sustituyen la mayor parte de la atención clásica por atención lineal con regla delta con compuertas. Cada capa lineal mantiene un estado recurrente y de convolución de tamaño fijo, lo que evita el crecimiento de la caché KV con el contexto. Solo 6 de las 24 capas conservan atención completa con caché KV, limitada a 4096 tokens. La variante con visión añade el ViT de 24 capas del checkpoint original, con encoder fp16 y adaptador int8, entrada estática de 512×512 y seis firmas de prefill.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en la información proporcionada. La conversión a LiteRT-LM se realizó con `litert_torch.convert` sin modificar el modelo, y según la model card una conversión de este tipo igualó al original con un error de 4e-7 en un Galaxy S26. La receta de cuantización mantiene en float las 36 proyecciones de decaimiento y compuerta del GatedDeltaNet, decisión tomada tras detectar bucles de repetición en aritmética multi-paso con el backend CPU en la cuantización anterior.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking desactivable (por defecto desactivado).
- Procesamiento de imagen en la variante VL: entrada estática de 512×512 mediante el ViT de 24 capas del checkpoint.
- Generación de código y tareas de matemáticas, aunque con caveats documentados en el backend CPU para aritmética multi-paso en versiones anteriores.
- Soporte de plantilla de chat actualizada al formato de partes de contenido de litert-lm 0.18 (la forma de cadena permanece sin cambios).
- Tokenización multilingüe con el tokenizer del repositorio, que cubre marcas combinantes (`\p{M}`) en hindi, tailandés, tamil y árabe con harakat.
- Inferencia on-device en Android (GPU y CPU) y en SBC (Raspberry Pi 5).
- No se documenta soporte de tool calling ni de function calling en la información proporcionada.

## Casos de uso

- Asistentes locales en Android: integración mediante `com.google.ai.edge.litert:litert` para respuestas sin conexión, con 17,5 tok/s en GPU de Galaxy S26 y TTFT de 520 ms, adecuado para chat conversacional.
- Descripción de imágenes en el dispositivo: la variante VL procesa imágenes de 512×512 con el ViT incluido, útil para accesibilidad o etiquetado offline sin enviar datos a la nube.
- Procesamiento de documentos en Raspberry Pi 5: con 4,2 tok/s de decodificación y 5,04 s de TTFT, sirve para resúmenes por lotes o extracción de campos en entornos sin GPU.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo, evita la transmisión de texto e imágenes a servidores externos, relevante en sanidad o finanzas.
- Prototipado de agentes de borde: el estado recurrente constante permite mantener conversaciones largas sin crecimiento de memoria, aunque limitado a 4096 tokens en las capas de atención.
- Filtrado y moderación local de contenido: clasificación de texto o imagen en tiempo real en el propio terminal, con latencia de prefill de 450 tok/s en GPU móvil.
- Evaluación de arquitecturas híbridas: útil para investigadores que comparan atención lineal frente a atención completa en regímenes de memoria restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento en dispositivo medidos por el autor son:

| Dispositivo | Backend | Decodificación | Prefill | TTFT |
|---|---|---|---|---|
| Galaxy S26 | GPU (LiteRT-LM 0.16.0) | 17,5 tok/s | 450 tok/s | 520 ms |
| Galaxy S26 | CPU (LiteRT-LM 0.16.0) | 19,0 tok/s | 181 tok/s | 1,20 s |
| Raspberry Pi 5 (4 hilos) | CPU (LiteRT-LM 0.16.1) | 4,2 tok/s | 56 tok/s | 5,04 s |

En el Galaxy S26 con GPU se delegaron las 25.703 operaciones del grafo. Las mediciones corresponden al fichero VL anterior a la re-cuantización del 11 de octubre de 2026.

## Requisitos de hardware

- VRAM/RAM: el fichero solo texto ocupa 1,97 GB y el VL 3,15 GB; se recomienda al menos 3-4 GB de memoria libre para el primero y 4-5 GB para el segundo, considerando estados y activaciones.
- GPU recomendadas: no se especifican GPU de escritorio; las mediciones oficiales usan GPU integrada de Galaxy S26. Para servidor no hay datos publicados.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el formato `.litertlm` está orientado a LiteRT-LM, no a CUDA.
- Despliegue: runtime LiteRT-LM ≥ 0.15 (probado en 0.15.0, 0.16.0 y 0.18.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en Raspberry Pi 5 la decodificación cae a 4,2 tok/s, apta para tareas por lotes pero no para interacción fluida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B (LiteRT-LM) | 2B | 4096 tokens KV | `.litertlm` | Apache 2.0 | Hugging Face, litert-community |
| Qwen3.5-0.8B (LiteRT-LM) | 0,8B | no disponible | `.litertlm` | Apache 2.0 | Hugging Face, litert-community |
| Qwen3.5-4B (LiteRT-LM) | 4B | no disponible | `.litertlm` | Apache 2.0 | Hugging Face, litert-community |
| Qwen/Qwen3.5-2B (original) | 2B | no disponible | safetensors | Apache 2.0 | Hugging Face |

Las tres variantes de litert-community comparten la misma ruta de conversión y el kernel gated-delta delegable en GPU con rango ≤4. No se dispone de datos de benchmarks comparativos entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al ser un modelo derivado de Qwen, cabe esperar los sesgos del corpus original, no evaluados aquí.
- Riesgo de alucinación: no cuantificado; los modelos de 2B presentan mayor propensión a errores factuales que modelos mayores.
- Defecto corregido: las versiones anteriores al 11 de octubre de 2026 (sha256 `8ae50271…` y `f8821e40…`) producían bucles de repetición en aritmética multi-paso con el backend CPU y thinking desactivado; deben descargarse los ficheros re-cuantizados.
- Tokenizer corregido: la sección de tokenizer anterior al 16 de octubre de 2026 dividía incorrectamente texto con marcas combinantes (49 tokens en vez de 36 en hindi, 24 en vez de 12 en tailandés); afecta solo a esos idiomas.
- Contexto limitado: solo 4096 tokens de presupuesto KV en las 6 capas de atención, aunque las capas lineales no crezcan con el contexto.
- Dependencia de runtime: requiere litert-lm ≥ 0.15; no es compatible con ecosistemas como llama.cpp o vLLM.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-2B debe verificarse por separado en su repositorio original.
- Idiomas soportados no declarados: la model card no enumera la cobertura lingüística oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Variante 4B: https://huggingface.co/litert-community/Qwen3.5-4B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen35-2b-vl-int8/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
