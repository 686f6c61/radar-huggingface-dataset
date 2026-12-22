# DuchPanhathun/voxpocket-khmer-best

## Resumen

VoxPocket-Khmer FT es un ajuste fino comunitario (fine-tune) del modelo de síntesis de voz VoxPocket-TTS-Khmer v5 (step 30.000), desarrollado por el usuario DuchPanhathun sobre el trabajo original de Ing Muyleang (VoxPocket). Se trata de un modelo text-to-speech de 0,89B parámetros totales (0,80B de pesos LM más 0,09B de AudioVAE congelado) construido sobre la arquitectura VoxCPM 1.5 de OpenBMB, con salida de audio a 44,1 kHz.

El modelo resuelve la síntesis de voz en jemer (khmer) y en inglés, incluyendo mezcla de idiomas (code-mixing), clonación de voz zero-shot con clips de referencia de 4 a 9 segundos y control de estilo o emoción mediante etiquetas descriptivas entre paréntesis. Su relevancia radica en que el jemer es un idioma de bajos recursos con una tokenización muy ineficiente (aproximadamente 2,33 tokens por carácter, unas tres veces más que el inglés), lo que dificulta el entrenamiento con secuencias largas; este fine-tune demuestra que es posible mejorar la robustez en pronunciación con recursos modestos (una única GPU NVIDIA L4 de 24 GB).

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para experimentación e investigación en TTS de jemer; no es una versión oficial de VoxPocket.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM 1.5 (modelo de lenguaje para TTS con AudioVAE congelado) |
| Parametros totales | 801.729.856 (0,89B: 0,80B LM + 0,09B AudioVAE) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (límite de 1.536 tokens por muestra durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km), inglés (en), mezcla jemer-inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería voxcpm) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura VoxCPM 1.5, un sistema de síntesis de voz que combina un modelo de lenguaje (LM) de 0,80B parámetros con un AudioVAE congelado de 0,09B que genera audio a 44,1 kHz. La inferencia acepta tres entradas: texto (jemer, inglés o mixto), un clip de referencia opcional de 4 a 9 segundos para clonación de voz zero-shot y una descripción opcional de estilo o voz entre paréntesis.

El ajuste fino se realizó en tres rondas disjuntas que cubren los 38 shards del conjunto de datos, partiendo de VoxPocket-TTS-Khmer step 30.000, con un optimizador AdamW nuevo y una tasa de aprendizaje coseno decreciente (1e-5, 5e-6 y 2,5e-6), warmup de 300 pasos, grad clip de 1,0 y autocast bf16 sobre pesos fp32. La ronda 1 procesó 13 shards (242.050 clips, 377,0 horas, 11.410 pasos) y la ronda 2 otros 13 shards (230.673 clips, 359,0 horas, 9.000 pasos). Para evitar el OOM con secuencias largas de jemer se envolvió cada capa del decoder en `torch.utils.checkpoint`, logrando un batch efectivo de 18 (batch 3 x acumulación 6) con un límite de 1.536 tokens por muestra y un pico de VRAM de 19,6/22,5 GiB en una NVIDIA L4 de 24 GB, a aproximadamente 8,0 s por paso (172,7 CU totales). El conjunto de datos de entrenamiento completo es privado y no se redistribuye.

## Capacidades

- Síntesis de voz (text-to-speech) en jemer, inglés y mezcla de ambos idiomas en una misma frase.
- Clonación de voz zero-shot a partir de un clip de referencia de 4 a 9 segundos.
- Control de estilo y emoción mediante descripciones textuales entre paréntesis (por ejemplo, voz joven, susurro, tono emocionado).
- Manejo de números escritos como palabras en jemer.
- Generación de párrafos largos (se muestra un ejemplo de 12,3 segundos con 0% CER).
- Salida de audio a 44,1 kHz.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, al ser un modelo de TTS.

## Casos de uso

- Audiolibros y narración en jemer: el modelo genera párrafos largos con baja tasa de error de caracteres (1,18% CER en el checkpoint Clean Script sobre datos limpios), lo que lo hace adecuado para leer textos extensos con entonación natural.
- Asistentes de voz para aplicaciones locales: puede integrarse en pipelines de TTS para interfaces de voz en jemer, con control de estilo para adaptar el tono según el contexto.
- Locución publicitaria y contenido multimedia: las etiquetas de estilo (emocionado, susurro, etc.) permiten generar variaciones de una misma frase sin necesidad de grabaciones adicionales.
- Clonación de voz para doblaje o accesibilidad: con un clip de referencia de 4 a 9 segundos se puede replicar una voz concreta, útil para doblar contenido o generar voces personalizadas.
- Contenido educativo bilingüe: la mezcla jemer-inglés permite leer frases que combinan ambos idiomas, frecuentes en material didáctico y tecnológico.
- Prototipado de productos de voz en mercados de bajos recursos: al ser un modelo de 0,89B que cabe en una GPU de 8 GB, es viable para experimentación en entornos con hardware limitado.
- Investigación en TTS para idiomas de bajos recursos: sirve como base para estudiar tokenización ineficiente y técnicas de entrenamiento con secuencias largas en jemer.

## Benchmarks y rendimiento

Los resultados publicados comparan el checkpoint R3 step_0005000 (Main) y R3 step_0004000 (Clean Script) con la base VoxPocket v5 (step 30k), medidos con semillas idénticas (cfg=2.0, 10 pasos):

| Metrica | VoxPocket v5 Base | R3 step_0005000 (Main) | R3 step_0004000 (Clean Script) |
|---|---|---|---|
| CER en held-out limpio (n=150) | 1,23% (98,77% acc) | 1,35% (98,65% acc) | 1,18% (98,82% acc) |
| CER en hardest-10% limpio (p90) | 4,08% | 3,53% (-13,5% rel.) | 3,85% (-5,6% rel.) |
| CER en YouTube no visto (7 vídeos, n=105) | 7,59% (92,41% acc) | 7,20% (92,80% acc) | 7,98% (92,02% acc) |
| Vídeos de YouTube que superan a la base | (referencia) | 5/7 | 4/7 |
| CER con etiquetas de estilo (n=288) | 5,39% (10 con fallos) | 3,26% (4 con fallos, -2,13 pp) | no evaluado |
| Velocidad (1x L4) | 1,19x RTF, GPU de 8 GB | 1,19x RTF, GPU de 8 GB | 1,19x RTF, GPU de 8 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB según la model card (1,19x RTF en una NVIDIA L4).
- GPU recomendadas: NVIDIA L4 (24 GB) para entrenamiento; para inferencia basta una GPU de 8 GB.
- Cabe en GPU de consumo: sí, en GPUs con al menos 8 GB de VRAM.
- Opciones de despliegue: librería `voxcpm` (indicada en la model card); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 1,19x RTF (real-time factor) en una L4, es decir, ligeramente más lento que tiempo real en ese hardware.
- Entrenamiento: una única NVIDIA L4 de 24 GB con pico de 19,6/22,5 GiB y ~8,0 s por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxPocket-Khmer FT (este) | 0,89B | jemer, inglés | Sí (zero-shot, 4-9 s) | Apache 2.0 | Hugging Face (comunidad) |
| VoxPocket-TTS-Khmer v5 (base) | 0,89B | jemer, inglés | Sí | no disponible en la información | Hugging Face (oficial) |
| VoxPocket-v6 | no disponible | jemer, inglés | no disponible | no disponible | Hugging Face (oficial) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo los de la base v5 incluidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Es un fine-tune comunitario no oficial; el autor recomienda usar VoxPocket-v6 para la última versión oficial con mejor manejo de textos largos.
- El conjunto de datos de entrenamiento es privado y no se redistribuye, lo que limita la reproducibilidad completa.
- La tokenización del jemer (aproximadamente 2,33 tokens por carácter) limita la longitud efectiva de las secuencias y puede afectar a textos muy largos.
- En el conjunto de YouTube no visto el CER sube hasta el 7,20-7,98%, indicando degradación en audio real y ruidoso frente a texto limpio.
- El CER con etiquetas de estilo sigue siendo de 3,26% en el mejor caso, con 4 casos con fallos de 288.
- Riesgo de alucinación o pronunciación incorrecta en nombres propios y palabras poco frecuentes; el p90 de error en casos difíciles es del 3,53%.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo comunitario no oficial conviene verificar los términos del modelo base.
- No se documentan sesgos específicos ni tipos de cuantización disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuchPanhathun/voxpocket-khmer-best
- Modelo base: https://huggingface.co/muyleanging/VoxPocket-TTS-Khmer
- Versión oficial v6: https://huggingface.co/muyleanging/VoxPocket-v6
- VoxCPM 1.5 (arquitectura base): https://huggingface.co/openbmb/VoxCPM1.5
- Dataset de referencia: https://huggingface.co/datasets/muyleanging/VoxPocket-TTS-Khmer-Data-Preview
