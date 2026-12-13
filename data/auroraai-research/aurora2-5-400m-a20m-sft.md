# AuroraAI-Research/Aurora2.5-400M-A20M-SFT

## Resumen

Aurora2.5-400M-A20M-SFT es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por AuroraAI-Research. Con aproximadamente 399,3 millones de parámetros totales, activa únicamente unos 19,9 millones por token, lo que lo convierte en un experimento de eficiencia computacional orientado a estudiar arquitecturas MoE de muy baja activación en modelos pequeños.

El modelo fue preentrenado desde cero sobre unos 100.000 millones de tokens y posteriormente ajustado con supervisión (SFT) sobre 10.000 millones de tokens adicionales que cubren conversación, seguimiento de instrucciones, matemáticas, código y texto educativo. La arquitectura es decoder-only con 16 capas, atención de consultas agrupadas (GQA) y 64 expertos enrutados por capa con top-2 más un experto compartido.

Su relevancia radica en que demuestra que es posible entrenar un MoE funcional en una única GPU y con un presupuesto de activación mínimo, lo que lo convierte en una pieza interesante para investigación sobre eficiencia, enrutamiento disperso y ajuste fino de modelos pequeños. No obstante, su capacidad práctica está muy limitada por su escala y por una ventana de contexto de solo 2.048 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only sparse Mixture-of-Experts (MoE) |
| Parámetros totales | ~399,3 M |
| Parámetros activos | ~19,9 M por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar vía herramientas externas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo sustituye el bloque feed-forward convencional de cada una de sus 16 capas por 64 expertos enrutados, de los cuales el router selecciona dos por token y mezcla sus salidas con pesos de enrutamiento normalizados. Un experto compartido se ejecuta en todos los tokens en paralelo. El tamaño oculto es de 192, la dimensión de cabeza 64, con 4 cabezas de consulta y 1 cabeza KV (GQA). Emplea RoPE, RMSNorm, normalización QK, SwiGLU en los expertos, puertas de atención por cabeza, conexiones residuales de valor, balanceo de router sin pérdida auxiliar (auxiliary-loss-free), soft-capping de logits y despacho de expertos sin descarte (dropless). No usa tablas de embeddings de n-gramas con hash.

El preentrenamiento se realizó desde cero sobre ~100.000 millones de tokens en una única GPU, con secuencias de 2.048 tokens y microbatch de 128 secuencias (262.144 tokens). La mezcla principal proviene de ClimbMix y Ultra-FineWeb-L3, complementada con finemath, Wikipedia, NuminaMath-CoT, OpenMathInstruct-2 y smoltalk. Se usó un schedule Warmup-Stable-Decay (1B de warmup, fase estable hasta 80B, decaimiento en los últimos 20B), learning rate pico de 1,5e-3 (multiplicador de router 0,5) y optimizador Muon + AdamW. El SFT posterior cubre 10.000 millones de tokens con mezcla por etapas (más peso a matemáticas, código y opción múltiple al final), enmascaramiento de pérdida solo en el turno del asistente, empaquetado de conversaciones completas, warmup de 150M de tokens, learning rate pico de 2e-4, weight decay 0,1 y optimizador NorMuon + AdamW.

## Capacidades

- Generación de texto conversacional en inglés con formato de turnos `User:` / `Assistant:`.
- Seguimiento de instrucciones básico, entrenado con mezclas tipo Tulu-3, Magpie, OpenHermes y SmolTalk.
- Razonamiento matemático elemental, con datos de NuminaMath-CoT, MetaMathQA y OpenMathInstruct-2.
- Generación de código a pequeña escala, con Magicoder-Evol-Instruct y Magicoder-OSS-Instruct.
- Capacidad de continuación de texto y texto educativo/enciclopédico.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso fiables.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Multilingüismo limitado: solo inglés declarado.

## Casos de uso

- Investigación sobre MoE disperso: sirve como banco de pruebas para estudiar enrutamiento top-2, balanceo sin pérdida auxiliar y el efecto de la activación mínima (~20M parámetros) en la calidad, dado su bajo coste de entrenamiento e inferencia.
- Experimentos de eficiencia de entrenamiento: su preentrenamiento en una sola GPU y su schedule Warmup-Stable-Decay lo hacen útil para reproducir curvas de escalado y comparar optimizadores (Muon/NorMuon frente a AdamW).
- Punto de partida para ajuste fino: al ser Apache 2.0 y de tamaño reducido, es adecuado como base para SFT o LoRA en dominios concretos en inglés, con requisitos de hardware mínimos.
- Chatbot de demostración y prototipado: permite validar pipelines de conversación multi-turno y formato de prompt antes de migrar a modelos mayores.
- Generación de texto educativo breve: puede producir explicaciones sencillas y resúmenes de conceptos básicos en inglés para entornos de prueba.
- Evaluación comparativa de tokenizadores y formatos: su tokenizador BPE byte-level de 16.384 tokens con dígitos individuales resulta útil para estudiar el impacto del tokenizador en tareas aritméticas y de código.
- Pruebas de cuantización y despliegue ligero: su reducido número de parámetros activos permite experimentar con cuantizaciones y motores de inferencia en hardware de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~399M de parámetros totales, los pesos en fp16 ocupan aproximadamente 0,8 GB; en cuantización de 8 bits, unos 0,4 GB; en 4 bits, unos 0,2 GB (estimación a partir del recuento de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede alojarlo con holgura. Para entrenamiento o ajuste fino se recomienda al menos una RTX 4090 o una A100/H100 si se busca throughput alto.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (soporte oficial); al usar `custom_code`, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está garantizada y requeriría portar la arquitectura.
- Latencia y throughput estimados: no disponibles. El bajo número de parámetros activos (~20M) sugiere una latencia muy baja por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aurora2.5-400M-A20M-SFT | ~399M / ~20M (MoE) | 2.048 | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360M (denso) | 8.192 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M (denso) | 32.768 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1.100M (denso) | 2.048 | Apache 2.0 | Hugging Face |

Los modelos comparables son densos y de tamaño similar, pero ofrecen ventanas de contexto notablemente mayores (hasta 32.768 tokens en Qwen2.5-0.5B) y, en el caso de TinyLlama, más parámetros. Aurora2.5 destaca por su activación extremadamente baja (~20M), lo que reduce el coste por token, pero su contexto de 2.048 tokens y su escala limitan la comparación directa en capacidades. No se dispone de datos de benchmarks para comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Escala muy reducida: con ~19,9M de parámetros activos, su capacidad es muy inferior a la de modelos mayores; el propio autor lo señala.
- Razonamiento inconsistente en matemáticas, lógica y tareas multi-paso.
- Riesgo de alucinación y de afirmar hechos incorrectos; las salidas deben verificarse siempre.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo inglés declarado; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- No apto para decisiones de alto impacto (salud, legal, financiero) según la model card.
- Requiere `trust_remote_code=True` por el uso de código personalizado, lo que implica ejecutar código del autor; conviene revisarlo antes de usarlo en producción.
- Compatibilidad limitada con motores de inferencia estándar (vLLM, llama.cpp, TGI) al no ser una arquitectura estándar de transformers.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AuroraAI-Research/Aurora2.5-400M-A20M-SFT
- Perfil del autor: https://huggingface.co/AuroraAI-Research
- Dataset de preentrenamiento principal (ClimbMix): https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset Tulu-3 SFT mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset Magpie Ultra: https://huggingface.co/datasets/argilla/magpie-ultra-v1.0
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset Magicoder-Evol-Instruct: https://huggingface.co/datasets/ise-uiuc/Magicoder-Evol-Instruct-Code-80K
- Dataset Magicoder-OSS-Instruct: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
