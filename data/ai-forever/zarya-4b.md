# ai-forever/Zarya-4B

## Resumen

Zarya-4B es un prototipo de investigación desarrollado por ai-forever (el equipo de IA de Yandex) que combina en un único modelo un objetivo autorregresivo (AR) clásico con un objetivo de difusión enmascarada (MDM, masked-diffusion language modeling). La arquitectura se construye sobre el backbone de Qwen3, con un envoltorio propio denominado Zarya que permite alternar entre ambos modos de generación mediante una sola llamada a `model.generate(...)`. Con 4.022 millones de parámetros, 36 capas, un tamaño oculto de 2560 y un contexto de 2048 tokens, se posiciona como un experimento académico más que como un modelo listo para producción.

La relevancia de Zarya radica en su doble modo de inferencia: por un lado, muestreo MDM iterativo con un sampler de "first-hitting"; por otro, decodificación especulativa paralela a nivel de slot, que combina generación paralela de slots con selección basada en difusión entre slots y generación autorregresiva intra-slot. Ambos modos aprovechan plenamente la caché KV con máscaras de atención causal, lo que lo convierte en un banco de pruebas interesante para investigar alternativas a la decodificación autorregresiva tradicional.

El modelo está pensado para generación de texto y ajuste conversacional (SFT), soporta ruso e inglés, y se distribuye bajo licencia MIT. Su naturaleza de prototipo de investigación implica que no debe usarse en decisiones de producción ni en aplicaciones críticas para la seguridad sin una evaluación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido autorregresivo + difusión enmascarada (DLLM), backbone Qwen3, wrapper Zarya |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | no disponible (pesos en bfloat16 en la model card; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 8,1 GB) |

Detalles internos del backbone: hidden_size 2560, 36 capas ocultas, 32 cabezas de atención, intermediate_size 9728.

## Arquitectura y entrenamiento

Zarya-4B emplea una arquitectura híbrida que integra un objetivo autorregresivo clásico con un objetivo de difusión enmascarada dentro de un mismo modelo. El backbone es Qwen3, sobre el que se añade un envoltorio (Zarya) que gestiona los dos modos de generación. Ambos modos utilizan caché KV completa con máscaras de atención causal, lo que permite mantener la coherencia con la inferencia autorregresiva estándar mientras se explora la decodificación paralela.

El modelo soporta dos rutas de inferencia a través de la misma interfaz `generate()`: muestreo MDM (`slotted_generation=false`), que realiza denoising iterativo de difusión enmascarada con un sampler de first-hitting; y decodificación especulativa por slots (`slotted_generation=true`), que genera slots en paralelo con selección basada en difusión entre slots y generación autorregresiva intra-slot para acelerar la decodificación. El comportamiento depende de hiperparámetros como `slot_size`, `serial_num_blocks`, `slot_threshold` y `token_threshold`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y continuación de prompts, incluyendo formato conversacional mediante plantilla de chat.
- Dos modos de decodificación: muestreo MDM iterativo y decodificación especulativa paralela por slots.
- Ajuste conversacional (SFT) y preentrenamiento autorregresivo clásico.
- Soporte multilingüe limitado a ruso e inglés.
- Integración con el ecosistema Hugging Face Transformers mediante `trust_remote_code=True`.
- Evaluación con `lm-eval` en tareas como GSM8K, IFEval, ARC-Challenge, MATH500, HumanEval, MBPP, MBPP-Plus y HellaSwag.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Investigación en decodificación paralela: el modo de decodificación especulativa por slots permite experimentar con aceleración de inferencia sin abandonar la caché KV causal, útil en laboratorios que estudian alternativas a la generación token a token.
- Experimentación con modelos de difusión de lenguaje: el modo MDM sirve como banco de pruebas para comparar denoising iterativo frente a generación autorregresiva en tareas controladas.
- Generación de texto en ruso e inglés: adecuado para prototipos de continuación de texto y chat en ambos idiomas, con la cautela de que es un prototipo de investigación.
- Fine-tuning conversacional: al soportar SFT sobre el backbone Qwen3, puede adaptarse a dominios concretos en entornos de investigación.
- Evaluación comparativa de objetivos de entrenamiento: útil para estudiar cómo interactúan los objetivos AR y MDM en un mismo modelo y cómo afectan a tareas de razonamiento y matemáticas.
- Reproducción de resultados académicos: el repositorio incluye código de entrenamiento y comandos de `lm-eval`, lo que facilita replicar los experimentos del preprint en entornos con A100.

## Benchmarks y rendimiento

Resultados en MERA Text 2.0 (A100, bfloat16, sdpa, plantilla de chat, `slotted_generation=true, slot_size=16, serial_num_blocks=4, slot_threshold=0.9, token_threshold=0.4`). Para `ifhardbench` y `sobhard` se aplicó `max_gen_toks=4096`. Entorno: Torch 2.9.0+cu128, Transformers 5.18.0, CUDA 13.2.

| Modelo | Resultado | Reasoning | Human Centric | Agentic | Culture Specific |
|---|---:|---:|---:|---:|---:|
| Zarya-4B | 0.079 | 0.126 | 0.07 | 0.025 | no disponible |

No se han publicado en la información disponible resultados completos de MMLU, HumanEval, GSM8K u otros benchmarks estándar, ni comparaciones numéricas con modelos similares. Los propios autores advierten que las mediciones se recogieron con parámetros de inferencia variables y en distintas GPU, por lo que el rendimiento es sensible a la configuración y al hardware.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo para pesos, más overhead de caché KV y activaciones; en la práctica se recomienda al menos 16 GB para contexto completo de 2048 tokens.
- GPU recomendadas: A100 (configuración usada en los benchmarks), H100 para mayor throughput; tarjetas consumer de gama alta como RTX 4090 (24 GB) deberían poder alojar el modelo en bfloat16.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB o más en bfloat16; en cuantizaciones de 8 bits o 4 bits (no documentadas oficialmente) cabría en GPUs de 8-12 GB.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` (probado con Transformers 5.12.1 y PyTorch 2.9.0); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; dependen de los hiperparámetros de decodificación (`slotted_generation`, `slot_size`, `serial_num_blocks`, `slot_threshold`, `token_threshold`) y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zarya-4B | 4,02 B | 2048 | Híbrido AR + MDM (backbone Qwen3) | MIT | Hugging Face |
| Qwen3 (backbone base) | no disponible en la información | no disponible en la información | Transformer autorregresivo | no disponible en la información | Hugging Face |
| Modelos DLLM comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de alternativas comparables que permitan una comparación cuantitativa fiable. La comparación más directa es con el backbone Qwen3 subyacente, pero no se aportan sus métricas en esta ficha.

## Limitaciones y advertencias

- Es un prototipo de investigación: no debe usarse en decisiones de producción, aplicaciones críticas para la seguridad ni casos donde la precisión y fiabilidad sean esenciales sin evaluación y salvaguardas adicionales.
- El rendimiento y la estabilidad de la inferencia dependen fuertemente de los hiperparámetros de decodificación elegidos.
- Contexto limitado a 2048 tokens, inferior al de muchos modelos actuales, lo que restringe casos de uso con documentos largos o conversaciones extensas.
- Cobertura lingüística reducida a ruso e inglés; no se documenta soporte de español ni de otros idiomas.
- Dependencia de APIs de Hugging Face Transformers: al actualizar versiones hay que comprobar la compatibilidad (probado con Transformers 5.12.1 y PyTorch 2.9.0).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos de sesgos en la información disponible.
- Los resultados de benchmarks son sensibles a la configuración y al hardware, por lo que no deben interpretarse como valores absolutos.
- Licencia MIT: permite uso comercial, pero al ser un prototipo sin garantías, el uso en producción queda bajo responsabilidad del integrador.

## Enlaces

- Hugging Face: https://huggingface.co/ai-forever/Zarya-4B
- Preprint (arXiv): https://arxiv.org/abs/2609.19868
- Repositorio con código de entrenamiento: https://github.com/ai-forever/zarya
