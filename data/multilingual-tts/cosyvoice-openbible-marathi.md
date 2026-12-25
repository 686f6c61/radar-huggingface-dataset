# multilingual-tts/CosyVoice-OpenBible-Marathi

## Resumen

CosyVoice-OpenBible-Marathi es un modelo de texto a voz (TTS) derivado de Fun-CosyVoice3-0.5B-2512 (FunAudioLLM), especializado mediante ajuste fino en el subconjunto de marathi del corpus OpenBibleTTS. Lo publica la organizacion multilingual-tts y su proposito es ampliar la cobertura linguistica de CosyVoice hacia el marathi, un idioma con recursos limitados y escasa representacion en sistemas TTS de codigo abierto.

El modelo parte de una base de 0,5B parametros con arquitectura basada en LLM (tokenizacion de texto a tokens de habla, seguida de decodificacion a audio) y anade un ajuste especifico sobre datos de lectura biblica en marathi (3 epochs, learning rate 1e-5, weight decay 0.01, 2500 pasos de warmup, 8192 tokens por lote, entrenado en una unica GPU L40S). El autor reporta un WER medio del 17,7% y un UTMOSv2 de 2,69 sobre el conjunto de validacion de la fina-ajuste.

Es relevante ahora porque demuestra que un modelo TTS multilingue de 0,5B puede adaptarse a un idioma de bajos recursos con una sola GPU y datos limitados, y porque el repositorio incluye pesos en safetensors y ONNX, lo que facilita su integracion en pipelines de produccion y en entornos sin GPU de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM-based TTS (tokenizacion texto->tokens de habla + decoder de audio), derivada de Fun-CosyVoice3-0.5B-2512 |
| Parametros totales | 0,5B (heredados del modelo base, segun el nombre de Fun-CosyVoice3-0.5B-2512) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos cuantizados/ONNX; no se detallan formatos) |
| Idiomas soportados | marathi (idioma objetivo del ajuste fino); el base declara zh, en, fr, es, ja, ko, it, ru, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

CosyVoice 3 es un sistema TTS de tipo LLM: convierte texto en tokens de habla discretos mediante un modelo de lenguaje y posteriormente sintetiza la onda de audio con un decoder neuronal. La variante Fun-CosyVoice3-0.5B-2512 actua como base, con aproximadamente 0,5B parametros, y el presente modelo la adapta al marathi.

El ajuste se realizo sobre el subconjunto de marathi del corpus OpenBibleTTS (lecturas biblicas), con 3 epochs, learning rate generativo de 1e-5, weight decay 0.01, 2500 pasos de warmup, 8192 tokens por lote y una unica GPU NVIDIA L40S. El autor enlaza el repositorio McGill-NLP/adapting-llm-based-tts como marco de experimentacion. No se informa del numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF/DPO.

## Capacidades

- Sintesis de voz (texto a voz) en marathi.
- Capacidad de sintetizar voz a partir de texto sin necesidad de un sistema de reglas probabilistico.
- Hereda del modelo base el soporte de los idiomas declarados en su tarjeta (zh, en, fr, es, ja, ko, it, ru, de), aunque el ajuste fino especifico solo cubre marathi.
- No se documentan capacidades de clonacion de voz, control de emocion, tool calling, agentes ni vision.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Narracion de contenido religioso y bibliotecario: el modelo esta entrenado especificamente sobre OpenBibleTTS, por lo que sintetiza lecturas en marathi con la prosodia propia de ese genero; ideal para audiolibros y audios de capillas o servicios.
- Accesibilidad en dispositivos: convertir articulos, noticias o documentacion a audio en marathi para lectores con discapacidad visual.
- Aprendizaje de idiomas: generar audios de practica en marathi con vocabulario controlado mediante prompts de texto.
- Sistemas de aviso publico: locuciones en marathi para transporte, salud o emergencias, integrando el modelo en un servidor TTS con OCR/entrada de texto.
- Contenido de播 podcast y radio comunitaria: produccion de boletines en marathi sin locutores humanos, aprovechando la licencia Apache-2.0 para publicar el audio.
- Integracion en aplicaciones moviles o web: el repo incluye formato ONNX, lo que permite desplegar en entornos con recursos limitados o sin GPU dedicada.
- Prototipado en investigacion TTS multilingue: servir como punto de partida para otros idiomas de bajos recursos mediante ajustes finos similares.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| WER medio | 17,7% | Subconjunto de marathi de OpenBibleTTS (validacion del ajuste) |
| UTMOSv2 | 2,69 | Subconjunto de marathi de OpenBibleTTS (validacion del ajuste) |

No se han publicado resultados de benchmarks en la informacion disponible. No hay comparativas con otros sistemas TTS en la tarjeta del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un modelo de 0,5B en precision completa (FP32) ocuparia aproximadamente 2 GB de pesos; en FP16/BF16, alrededor de 1 GB, mas el consumo del decoder de audio y del vocoder, no detallados.
- GPU de entrenamiento: 1 GPU NVIDIA L40S (48 GB), segun la tarjeta del modelo.
- GPU recomendadas para inferencia: cualquier GPU con al menos 4-6 GB de VRAM (RTX 3060, RTX 4070, RTX 4090, A10, L4, L40S, A100, H100); no se especifican minimos exactos.
- Cabe en GPU consumer: si, en principio, en tarjetas con >= 6 GB dada la escala de 0,5B, aunque el consumo exacto depende del decoder y del vocoder.
- Opciones de despliegue: formatos safetensors (PyTorch) y ONNX incluidos en el repo; no se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CosyVoice-OpenBible-Marathi | 0,5B | no disponible | WER 17,7%; UTMOSv2 2,69 | apache-2.0 | Hugging Face |
| Fun-CosyVoice3-0.5B-2512 | 0,5B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros TTS multilingue (p. ej. XTTS, Bark) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion suministrada, por lo que la comparativa numerica queda pendiente.

## Limitaciones y advertencias

- Sesgos y dominio: el ajuste se hizo sobre texto biblico en marathi; el modelo puede presentar prosodia, vocabulario o cobertura fonetica suboptima fuera de ese dominio (noticias, conversacion, terminologia tecnica).
- Lengua: el ajuste especifico es solo para marathi. Aunque el modelo base soporta otros idiomas declarados (zh, en, fr, es, ja, ko, it, ru, de), el rendimiento tras el ajuste en esos idiomas no esta medido y podria haberse degradado.
- Alucinacion y artefactos: los sistemas TTS basados en LLM pueden generar ruido, pausas anormales o pronunciaciones incorrectas en entradas fuera de distribucion; el WER del 17,7% indica una tasa de error de transcripcion de reconocimiento automatico no despreciable.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del dataset OpenBibleTTS y del modelo base por si imponen restricciones adicionales.
- Datos no disponibles: contexto, cuantizaciones concretas, latencia, throughput y requisitos exactos de VRAM no estan documentados en la informacion proporcionada.
- En produccion: al no haber benchmarks comparativos ni evaluacion fuera de dominio, se recomienda validar con un conjunto propio en marathi antes del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multilingual-tts/CosyVoice-OpenBible-Marathi
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Dataset OpenBibleTTS: https://huggingface.co/datasets/davidguzmanr/open-bible-resources
- Repositorio de referencia (ajuste de TTS basado en LLM): https://github.com/McGill-NLP/adapting-llm-based-tts
