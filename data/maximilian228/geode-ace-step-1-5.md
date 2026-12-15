# Maximilian228/Geode-ACE-Step-1.5

## Resumen

Geode-ACE-Step-1.5 es una conversión del modelo de generación musical ACE-Step 1.5 (desarrollado por ACE Studio y StepFun) empaquetada específicamente para Geode, una aplicación Android que ejecuta la inferencia de forma local en el propio teléfono. El modelo genera canciones completas a partir de texto, incluyendo la planificación de la estructura, la difusión acústica y la decodificación de audio, sin enviar datos a servidores externos. La conversión la firma Maximilian228 y redistribuye los checkpoints originales con un formato optimizado para el motor de Geode.

El paquete combina un planificador de 1,7B (basado en ACE-Step 5Hz LM), un codificador de subtítulos Qwen3-Embedding-0.6B, la pila de condicionamiento (codificadores de letra y timbre, detokenizador a 5 Hz, FSQ), un decodificador de audio VAE (latentes a 25 Hz → estéreo 48 kHz) y un DiT (Diffusion Transformer) de 50 pasos con guiado. Todos los pesos se cuantizan a Q4X/Q8 para el planificador y a int8 para el DiT, lo que permite ejecutar la generación musical completa en un dispositivo móvil con presupuesto de memoria de 7 GB.

Su relevancia radica en que demuestra la viabilidad de la generación musical de alta calidad totalmente offline en hardware de consumo (Snapdragon 8 Elite), con licencia MIT que permite uso comercial de las canciones generadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: LM planificador (transformer) + Diffusion Transformer (DiT) + VAE decodificador de audio |
| Parámetros totales | No disponible en la información proporcionada (el planificador es de 1,7B; el DiT y el VAE no especifican su tamaño) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Planificador: Q4X (GPTQ secuencial) y Q8; DiT: int8 r8 (GPTQ) y fp16/bf16; codificador de subtítulos, pila de condición y VAE en 16 bits |
| Idiomas soportados | No disponibles (la calibración de cuantización incluyó inglés, ucraniano y otros 9 idiomas, además de instrumentales) |
| Licencia | MIT (el codificador Qwen3-Embedding-0.6B es Apache 2.0) |
| Formato de pesos | Paquetes binarios propietarios de Geode (`.bin`) con manifiestos `geode.json` / `geode.v2.json` |

## Arquitectura y entrenamiento

El sistema sigue un pipeline de tres etapas. Primero, un LM planificador de 1,7B (ACE-Step 5Hz LM) genera el plan de la canción y los códigos de audio a 5 Hz, con decodificación restringida mediante tablas FSM. Segundo, un codificador de subtítulos Qwen3-Embedding-0.6B y una pila de condicionamiento (codificadores de letra y timbre, proyección de texto, detokenizador a 5 Hz y FSQ) producen las condiciones de entrada. Tercero, un DiT ejecuta difusión de 50 pasos con CFG 7 y APG (shift 3) para la variante sft, o 8 pasos sin CFG para la variante turbo. Finalmente, un VAE decodifica latentes de 25 Hz a audio estéreo de 48 kHz.

El modelo base proviene de ACE-Step 1.5 (arXiv 2602.00744) de ACE Studio y StepFun. La conversión para Geode no reentrena los pesos: los reorganiza para el motor de Geode y los cuantiza. El planificador usa GPTQ secuencial con 30 canciones de calibración (inglés, ucraniano, 9 idiomas más e instrumentales), lo que reduce la KL frente a los pesos de 16 bits de 0,2391 a 0,1944 y eleva el acierto del top token del 82,5% al 83,8%. El DiT int8 se re-cuantizó con GPTQ el 2026-12-02, reduciendo el error por paso a la mitad (de 9,19e-3 a 4,96e-3 en en_30) y mejorando la SNR de las canciones finales de 20,7 a 25,4 dB. El planificador muestrea con temperatura 0,85, CFG 2 y top-p 0,9.

## Capacidades

- Generación de música completa a partir de texto, con planificación de estructura, letra y estilo.
- Generación de instrumentales sin letra.
- Control de timbre y estilo mediante condicionamiento.
- Decodificación restringida (FSM) para la salida del planificador, que garantiza códigos de audio válidos.
- Ejecución local en Android: planificador, codificadores, DiT y decodificador pueden correr en CPU, GPU o NPU (selección automática).
- Integración con el chat de Geode: el modelo de chat puede escribir letra y estilo a partir de una idea, y un agente puede crear una canción bajo petición.
- Soporte multilingüe en la calibración (inglés, ucraniano y otros 9 idiomas), aunque la lista oficial de idiomas soportados no está publicada.
- No dispone de tool calling, visión ni razonamiento multi-paso en el sentido de un LLM de propósito general; su función es exclusivamente text-to-audio.

## Casos de uso

- Generación musical offline en móvil: un usuario crea canciones completas en su teléfono sin conexión, con privacidad total al no enviarse datos a servidores. Adecuado por su empaquetado específico para el motor de Geode y su presupuesto de memoria de 7 GB.
- Prototipado rápido de ideas musicales: con la variante turbo (8 pasos), se genera una canción de 30 segundos en unos 50 segundos en un Snapdragon 8 Elite, lo que permite iterar sobre letra y estilo con el chat integrado.
- Producción de música de fondo para vídeo o podcasts: la licencia MIT permite usar comercialmente las canciones generadas, lo que facilita su empleo en contenido monetizado.
- Aplicaciones de karaoke o educación musical: el modelo genera letra y estructura planificada, útil para crear pistas de práctica o ejercicios de composición.
- Generación de jingles y sintonías personalizadas: la planificación de estructura y el control de estilo permiten adaptar la duración (hasta 150 segundos medidos) y el timbre a necesidades concretas.
- Investigación en generación musical on-device: el paquete documenta cuantizaciones GPTQ, calibración multilingüe y métricas de error por paso, lo que lo convierte en una referencia reproducible para estudiar la degradación por cuantización en pipelines de difusión de audio.
- Integración en apps de creación de contenido para Android: mediante el agente de Geode, una app puede solicitar la creación de una canción desde una conversación, sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas internas de cuantización y tiempos de inferencia en dispositivo:

| Métrica | Valor |
|---|---|
| Error por paso del DiT int8 vs fp32 (en_30) | 9,19e-3 → 4,96e-3 tras re-cuantización GPTQ |
| SNR de canciones finales vs DiT fp32 (en_30) | 20,7 → 25,4 dB |
| KL del planificador Q4X vs 16 bits | 0,2391 → 0,1944 |
| Acierto top token del planificador Q4X | 82,5% → 83,8% |
| Tiempo de generación, 30 s de canción (turbo) | ~50 s en RedMagic 10 Pro (Snapdragon 8 Elite) |
| Tiempo de generación, 30 s de canción (sft) | ~78 s |
| Tiempo de generación, 150 s de canción (turbo / sft) | 150 s / 283 s |

## Requisitos de hardware

- VRAM/RAM estimada: el paquete compartido ocupa 4,99 GiB, el DiT sft 1,71 GiB y los extras opcionales 1,84 GiB (planificador Q8) y 2,62 GiB (DiT fp16). El presupuesto de memoria medido en dispositivo es de 7 GB.
- GPU recomendadas: Snapdragon 8 Elite (RedMagic 10 Pro) es el dispositivo de referencia medido. No se proporcionan datos para GPUs de escritorio (A100, H100, RTX 4090).
- Cabe en consumer GPU: no hay datos; el diseño está orientado a móviles Android, no a GPU de escritorio.
- Opciones de despliegue: exclusivamente la app Geode (Google Play, versión 0.10.8 o superior para ACE-Step 1.5; 0.10.13+ para actualizaciones incrementales; 0.10.15+ para actualización in-place). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 30 s de audio en ~50 s (turbo) o ~78 s (sft); 150 s de audio en 150 s (turbo) o 283 s (sft), con selección automática de CPU/GPU/NPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Geode-ACE-Step-1.5 (este) | Planificador 1,7B + DiT + VAE (totales no disponibles) | No disponible | MIT | Hugging Face + app Geode | Conversión on-device para Android |
| ACE-Step 1.5 (original) | No disponible | No disponible | MIT | Hugging Face (ACE-Step) | Modelo base; no optimizado para móvil |
| Geode-ACE-Step-1.5-turbo | Comparte el paquete base + DiT turbo | No disponible | MIT | Hugging Face (Maximilian228) | Variante de 8 pasos, más rápida |
| Qwen3-Embedding-0.6B | 0,6B | No disponible | Apache 2.0 | Hugging Face (Qwen) | Solo codificador de subtítulos, no genera audio |

No se dispone de comparativas con otros modelos de generación musical (por ejemplo, MusicGen o Stable Audio) en la información proporcionada.

## Limitaciones y advertencias

- La lista oficial de idiomas soportados no está publicada; la calibración cubrió inglés, ucraniano y otros 9 idiomas, pero no se garantiza cobertura completa.
- Los pesos están cuantizados (Q4X/Q8 en el planificador, int8 en el DiT), lo que introduce degradación frente a los checkpoints originales en fp32/bf16, aunque las métricas internas muestran una reducción del error tras la re-cuantización GPTQ.
- El despliegue está atado a la app Geode y a su formato binario propietario; no hay pesos en safetensors ni GGUF para usar con otros motores.
- El rendimiento medido corresponde a un único dispositivo (Snapdragon 8 Elite con 7 GB de presupuesto); en móviles de gama inferior los tiempos pueden ser mucho mayores o inviables.
- No hay datos de benchmarks estandarizados ni evaluación cualitativa independiente de la calidad musical.
- La licencia MIT permite uso comercial de las canciones, pero el codificador Qwen3-Embedding-0.6B está bajo Apache 2.0 y debe respetarse su NOTICE.
- El modelo base ACE-Step 1.5 referencia un arXiv (2602.00744) cuyos detalles no se han podido verificar en esta ficha.
- Riesgo de alucinación y sesgos: no hay información publicada sobre sesgos en letras o estilos generados.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-ACE-Step-1.5
- Variante turbo: https://huggingface.co/Maximilian228/Geode-ACE-Step-1.5-turbo
- Repositorio ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
- Organización ACE-Step en Hugging Face: https://huggingface.co/ACE-Step
- App Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- Sitio de Geode: https://geode.tifu.xyz
- Paper ACE-Step 1.5: arXiv 2602.00744 (referenciado en la model card)
