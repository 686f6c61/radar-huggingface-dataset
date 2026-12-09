# EmotionMachine/PyraLM-3M

## Resumen

PyraLM-3M es un modelo de lenguaje causal de tipo investigación desarrollado por EmotionMachine, con 2.974.952 parámetros totales. Se trata del miembro más pequeño de la familia PyraLM, una colección de modelos de lenguaje pequeños (SLM) que va desde este 3M hasta un modelo de 100M. El modelo está diseñado como banco de pruebas para arquitecturas híbridas en el régimen de los millones de parámetros, un terreno donde las decisiones de diseño arquitectónico tienen un impacto desproporcionado en el rendimiento final.

Su propuesta técnica principal es una arquitectura híbrida de dos etapas ("bi-stage"): las tres primeras capas emplean Gated DeltaNet-2 (un mecanismo de atención lineal con estado recurrente) y las cinco restantes usan atención GQA convencional con 4 cabezas de consulta y 2 de clave-valor. A esto se suman innovaciones como FFN con activación ReLU² de dimensiones progresivamente decrecientes, Full Attention Residuals, Token Smear y mezcla local Canon A/C. El modelo tiene un contexto nativo de 1.024 tokens y un tokenizador BPE a nivel de byte con vocabulario de 4.096 entradas.

Es relevante ahora porque la comunidad de modelos ultra pequeños (por debajo de 3M de parámetros) está explorando activamente qué combinaciones de atención lineal, recurrencia y atención completa funcionan mejor con presupuestos computacionales mínimos. PyraLM-3M se publica con licencia MIT tanto para pesos como para código, y se posiciona en dos leaderboards de referencia (Open SLM y BETU SLM) frente a modelos de tamaño comparable como GPT-S3.1-3M, TinyBrainBot-3M-v2, LX6-V0.2-3M o Purrence-3M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida causal de 8 capas en dos etapas: 3 capas Gated DeltaNet-2 + 5 capas GQA; FFN ReLU² con dimensiones progresivamente decrecientes; Full Attention Residuals, Token Smear y Canon A/C |
| Parametros totales | 2.974.952 (655.360 de embeddings atados + 2.319.592 de backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens nativos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (pesos y código) |
| Formato de pesos | safetensors (librería transformers, requiere `custom_code`) |

Detalles adicionales de arquitectura: tamaño oculto 160; capas Gated DeltaNet-2 con 4 cabezas de 40 dimensiones y kernel de convolución local 4; capas GQA con 4 cabezas de consulta y 2 de clave-valor, head_dim=40, QK-Norm, puerta de salida y Value Residual entre capas; dimensiones FFN [656, 624, 592, 560, 528, 496, 464, 448]; Partial RoPE con fracción 0.5; tokenizador BPE a nivel de byte de 4.096 entradas con dígitos individuales, sin BOS, PAD=0 y EOS=1; clase de transformers `PyraLM3Mv3ForCausalLM`.

## Arquitectura y entrenamiento

PyraLM-3M es un transformer causal híbrido de una sola pasada. La innovación estructural es la combinación de dos mecanismos de mezcla de secuencia en un mismo modelo: las tres primeras capas usan Gated DeltaNet-2, un mecanismo de atención lineal con estado recurrente y convolución local (kernel 4) que reduce el coste de modelar dependencias de largo alcance, mientras que las cinco capas finales emplean atención GQA clásica. Esta división "bi-stage" busca combinar la eficiencia de la atención lineal en las capas tempranas con la capacidad expresiva de la atención completa en las profundidades.

El backbone incorpora varias técnicas adicionales: FFN con activación ReLU² y anchuras que disminuyen capa a capa (de 656 a 448), Full Attention Residuals para mejorar el flujo de gradiente, Token Smear y mezcla local Canon A/C con k=4, y Partial RoPE con fracción 0.5. El tokenizador es un BPE a nivel de byte de 4.096 entradas que separa los dígitos individualmente.

No se dispone en la información proporcionada de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de texto causal en inglés, tarea principal del modelo (`text-generation`).
- Razonamiento básico y respuesta a preguntas de conocimiento general a escala de millones de parámetros (resultados en HellaSwag, ARC-Easy, ARC-C, PIQA).
- Modelado de dependencias de hasta 1.024 tokens gracias a la combinación de atención lineal y GQA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Investigación arquitectónica: sirve como referencia reproducible para estudiar mezclas de Gated DeltaNet-2 y GQA en el régimen sub-3M.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo permite experimentar con la proporción de capas de atención lineal frente a atención completa en un presupuesto de 3M de parámetros; es adecuado porque su código y pesos son MIT y su tamaño permite entrenar y evaluar réplicas en hardware modesto.
- Docencia y divulgación: sirve para ilustrar cómo funcionan Gated DeltaNet-2, GQA, ReLU² FFN y Partial RoPE en un modelo que cabe en cualquier GPU consumer; su contexto de 1.024 tokens y su tokenizador sencillo facilitan las demostraciones paso a paso.
- Pruebas de pipelines de inferencia: útil para validar integraciones con transformers y `custom_code` en entornos de CI antes de escalar a modelos mayores de la familia PyraLM.
- Generación de texto de completado corto: puede emplearse para autocompletar frases o generar continuaciones breves en inglés en contextos donde el coste computacional es la restricción principal.
- Evaluación comparativa de SLM: sirve como baseline en estudios que comparen modelos de menos de 3M de parámetros frente a GPT-S3.1-3M, TinyBrainBot-3M-v2 o LX6-V0.2-3M en tareas como HellaSwag, ARC o PIQA.
- Prototipado de aplicaciones embebidas: por su reducido tamaño (menos de 3M de parámetros), es candidato a experimentos de despliegue en dispositivos con memoria muy limitada, siempre que se acepte su limitada calidad lingüística.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes de precisión; protocolo de referencia FP32, TF32 desactivado, sin BOS y contexto 512):

| Modelo | Params | II (AM4) | HS | ARC-E | ARC-C | PIQA | AM4 | AM3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PyraLM-3M | 2,97M | — | 27,72 | 37,58 | 22,01 | 58,27 | — | 34,90 |
| GPT-S3.1-3M | 2,97M | 7,83 | 28,25 | 38,09 | 22,61 | 59,19 | 24,53 | 37,60 |
| TinyBrainBot-3M-v2 | 2,94M | 6,73 | 27,38 | 37,21 | 25,00 | 56,58 | 25,76 | 44,60 |
| GPT-S3-3M | 2,97M | 6,19 | 27,68 | 34,76 | 23,12 | 57,02 | 25,34 | 39,10 |
| Purrence-3M | 2,99M | 5,86 | 27,81 | 34,55 | 23,63 | 56,64 | 24,50 | 34,80 |
| pulvis-v2 | 2,96M | 5,40 | 27,93 | 31,86 | 22,78 | 56,86 | 24,53 | 37,40 |
| Tokle-3M | 2,91M | 5,34 | 27,20 | 34,85 | 23,98 | 55,01 | 26,19 | 40,80 |
| Supra2.6-Pico | 2,97M | 5,24 | 26,40 | 33,54 | 23,21 | 56,09 | 26,12 | 38,10 |
| LX6-V0.2-3M | 2,99M | 4,77 | 27,53 | 32,66 | 22,95 | 54,03 | 27,72 | 81,50 |

Resultados en el leaderboard BETU SLM (mismo cohorte de 1M–3M parámetros):

| Modelo | Params | Overall | Quality | HS | ARC-E | PIQA | AM3 | ToM | BMB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PyraLM-3M | 2,97M | 14,59 | 13,58 | 27,72 | 37,58 | 58,27 | 34,90 | 32,60 | 41,71 |
| LX6-V0.2-3M | 2,99M | 21,97 | 19,49 | 27,53 | 32,66 | 54,03 | 81,40 | 31,75 | 36,86 |
| LX6-3M | 2,99M | 16,57 | 15,16 | 27,53 | 32,15 | 53,54 | 63,20 | 31,65 | 35,71 |
| GPT-S3-3M | 2,97M | 13,54 | 12,74 | 27,68 | 34,76 | 57,02 | 38,90 | 33,65 | 38,00 |

Nota: los resultados de PyraLM-3M son autodeclarados por el autor; los de los pares son registros del leaderboard. La métrica II queda incompleta porque falta el resultado oficial de AM4. El resto de la tabla BETU se trunca en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,97M de parámetros, los pesos en FP32 ocupan aproximadamente 12 MB, en FP16 unos 6 MB y en cuantización de 8 bits unos 3 MB; el consumo real vendrá dominado por el runtime y el contexto (1.024 tokens).
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de memoria libre es suficiente; el modelo cabe holgadamente en tarjetas consumer como GTX 1650, RTX 3060, RTX 4090 o superiores, así como en Apple Silicon mediante MPS.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` por la `custom_code` y la clase `PyraLM3Mv3ForCausalLM`); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | BETU Overall | Open SLM II | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PyraLM-3M | 2,97M | 1.024 | 14,59 | — | MIT | Hugging Face, ModelScope |
| GPT-S3.1-3M | 2,97M | no disponible | no disponible | 7,83 | no disponible | Hugging Face |
| TinyBrainBot-3M-v2 | 2,94M | no disponible | no disponible | 6,73 | no disponible | Hugging Face |
| LX6-V0.2-3M | 2,99M | no disponible | 21,97 | 4,77 | no disponible | Hugging Face |

En el leaderboard Open SLM, PyraLM-3M no tiene aún resultado oficial de II (AM4), por lo que no puede compararse directamente en esa métrica agregada; en las métricas individuales queda ligeramente por debajo de GPT-S3.1-3M en HellaSwag, ARC-E, ARC-C y PIQA, y por encima de LX6-V0.2-3M en ARC-E y PIQA. En BETU, LX6-V0.2-3M supera a PyraLM-3M en Overall (21,97 frente a 14,59) gracias a su AM3 (81,40 frente a 34,90), mientras que PyraLM-3M obtiene mejor ARC-E y PIQA. La licencia MIT de PyraLM-3M es una ventaja frente a pares cuya licencia no se detalla en la información disponible.

## Limitaciones y advertencias

- Escala mínima: con menos de 3M de parámetros, la calidad lingüística y el conocimiento factual son muy limitados; los resultados en HellaSwag (27,72) y ARC-C (22,01) están cerca del azar en tareas de razonamiento.
- Riesgo elevado de alucinación y de generar texto incoherente en secuencias largas o temas especializados.
- Contexto nativo de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés declarado; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- No se documentan datos de entrenamiento, composición del dataset ni procesos de alineación (RLHF/DPO), lo que impide evaluar sesgos y riesgos de contenido.
- Requiere `trust_remote_code=True` en transformers por el uso de arquitectura y código personalizados, lo que implica ejecutar código del autor.
- Aunque la licencia MIT permite uso comercial de pesos y código, la calidad del modelo hace desaconsejable su uso en producción real; está pensado para investigación.
- Los resultados de PyraLM-3M en los leaderboards son autodeclarados y no han sido verificados de forma independiente, a diferencia de algunos pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-3M
- Colección de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm-6b19157f5cf447a70addb1a0
- PyraLM-100M: https://huggingface.co/EmotionMachine/PyraLM-100M
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-10M: https://huggingface.co/EmotionMachine/PyraLM-10M
- Modelo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-3M
- Leaderboard Open SLM (fuente fijada): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/tree/206a6b168d943e5cfc2d409f70aff65c69beb6d6
- GPT-S3.1-3M: https://huggingface.co/AxiomicLabs/GPT-S3.1-3M
- TinyBrainBot-3M-v2: https://huggingface.co/nkthebass/tinybrainbot-3m-v2-base
- GPT-S3-3M: https://huggingface.co/AxiomicLabs/GPT-S3-3M
- Purrence-3M: https://huggingface.co/Jonnester/Purrence-3M
- pulvis-v2: https://huggingface.co/bench-labs/pulvis-v2
- pulvis-v1: https://huggingface.co/bench-labs/pulvis-v1
- Tokle-3M: https://huggingface.co/techdotus/Tokle-3M
- Supra2.6-Pico: https://huggingface.co/SupraLabs/Supra2.6-Pico
- LX6-V0.2-3M: https://huggingface.co/lix543/LX6-V0.2-3M
- LX6-3M: https://huggingface.co/lix543/LX6-3M
