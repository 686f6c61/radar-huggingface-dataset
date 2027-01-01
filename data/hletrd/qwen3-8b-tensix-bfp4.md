# hletrd/Qwen3-8B-Tensix-BFP4

## Resumen
Qwen3-8B-Tensix-BFP4 es una exportación cuantizada de Qwen3-8B realizada por hletrd mediante block floating point (BFP) empaquetado en tiles para las NPU Tensix de Tenstorrent. Utiliza el formato `bfloat4_b` para las capas MLP y `bfloat8_b` para la atención, dejando el resto en BF16, con el objetivo de reducir el tamaño de pesos y maximizar la eficiencia energética en hardware Tenstorrent.

El modelo base Qwen3-8B, desarrollado por Alibaba Qwen, tiene 8.2B parámetros totales (6.95B sin embeddings), 36 capas y 32,768 tokens de contexto nativo, ampliable a 131,072 con YaRN. Incluye un modo de "thinking" integrado para razonamiento complejo, matemáticas y código, además de soporte multilingüe en más de 100 idiomas.

Esta variante es relevante para desarrolladores que despliegan modelos de lenguaje en aceleradores Tensix (Blackhole, Wormhole) con restricciones de memoria y energía, aunque está estrictamente ligada al ecosistema `tensix-runner` v0.4.0 o superior y no es directamente utilizable en GPUs convencionales sin desempaquetado previo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) |
| Parámetros totales | 8.2B (6.95B sin embeddings) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32,768 nativo; 131,072 con YaRN |
| Tipos de cuantización | MLP `bfloat4_b`; atención `bfloat8_b`; resto BF16 (block floating point empaquetado) |
| Idiomas soportados | Más de 100 idiomas y dialectos (capacidades declaradas del modelo base; no se listan en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen3-8B: transformer causal denso con 36 capas y atención GQA (32 cabezas para Q, 8 para KV). El entrenamiento original combina pretraining y post-training con alineación RLHF/DPO, e incluye modos 'thinking' y 'non-thinking' seleccionables.

La cuantización BFP se aplica por capas: las MLP usan bloques `bfloat4_b` (4 bits con exponente compartido por bloque, estilo block floating point), la atención usa `bfloat8_b` (8 bits) y las capas restantes permanecen en BF16. El modelo empaqueta los pesos en tiles compatibles con Tensix (formatos `tt-metal`/`ttnn`). El autor reporta una divergencia KL media de 0.0342 para la variante BFP4 y 0.0010 para BFP8 sobre 16,240 posiciones en inglés y coreano (WikiText-2 y Wikipedia coreana), lo que cuantifica la degradación respecto al modelo original.

## Capacidades
- Generación de texto causal en inglés, coreano y más de 100 idiomas (capacidad heredada de Qwen3-8B).
- Razonamiento en modo 'thinking' mediante etiquetas think, útil para matemáticas, lógica y programación.
- Generación y depuración de código.
- Soporte de tool calling / function calling y flujos de agente multi-paso.
- Capacidad de contexto largo hasta 131,072 tokens con YaRN.
- Inferencia optimizada para NPU Tenstorrent Tensix con decodificación trazada (`--trace --kernels`).
- No incluye visión ni audio (modelo únicamente de texto).

## Casos de uso
- Inferencia en NPU Tenstorrent: despliegue de Qwen3-8B en Blackhole p300c o Wormhole mediante `tensix-runner`, reduciendo el consumo energético (~80 W por chip a batch 1) y aprovechando el formato BFP4 para encajar el modelo en memoria on-chip.
- Atención al cliente multi-turno: gracias a los 32K-131K tokens de contexto, se pueden mantener conversaciones largas con historial y documentos adjuntos, con el modo non-thinking para baja latencia.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE desplegados sobre aceleradores Tensix.
- Traducción multilingüe: la cobertura de más de 100 idiomas permite servir traducción automática en entornos con restricciones de energía.
- Razonamiento matemático y análisis: el modo thinking del modelo base facilita tareas de cálculo simbólico y resolución de problemas paso a paso.
- Investigación en cuantización: sirve como referencia para evaluar el impacto de block floating point de 4 y 8 bits frente a BF16 con las métricas KL publicadas.
- Asistentes de agentes autónomos: el soporte de function calling permite integrarlo en orquestadores que requieran ejecución local en hardware Tenstorrent.

## Benchmarks y rendimiento
El autor publica métricas de rendimiento en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación trazada, 32/32 paridad greedy verificado en 1 chip, TP2 y BFP8 TP4):

| Modelo / carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3,864 | 68.86 | 60.61 | 80.8 | 1.109 |
| bfp4-packed | 2 (TP2) | 5,554 | 109.79 | 94.84 | 147.9 | 1.266 |
| bfp4-packed | 4 (TP4) | 7,859 | 86.46 | 93.51 | 207.8 | 2.106 |
| bfp8-packed | 1 | 3,594 | 53.64 | 48.27 | 81.9 | 1.503 |
| bfp8-packed | 2 (TP2) | 4,992 | 84.28 | 75.05 | 147.8 | 1.646 |
| bfp8-packed | 4 (TP4) | 6,974 | 95.41 | 85.83 | 239.1 | 2.343 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM/memoria: la carpeta `bfp4-packed` ocupa 7.164 GB y `bfp8-packed` 9.881 GB; el repo completo pesa 14.5 GB. El modelo no está pensado para GPU, sino para NPU Tensix de Tenstorrent.
- Hardware objetivo: Tenstorrent Blackhole p300c (medido), Wormhole (mencionado) y TT-QuietBox 2; requiere `tensix-runner` v0.4.0 o superior y kernels `tensix-kernels` v0.4.0.
- Configuraciones medidas: 1 chip, 2 chips (TP2) y 4 chips (TP4); el throughput pico observado es de ~110 tok/s en tg128 con TP2 en BFP4.
- Consumo: entre 80.8 W (1 chip, BFP4) y 239.1 W (4 chips, BFP8).
- En consumer GPU no es directamente desplegable; requiere desempaquetar a BF16 (`python -m tensix_bfp.packed unpack`) para usar con Transformers, lo que implica ~16 GB de pesos en BF16 y una GPU con al menos 24 GB de VRAM para inferencia cómoda.
- Opciones de despliegue: `tensix-runner`, oTensix (nombre corto `qwen3:8b`) y Transformers tras desempaquetado; no se documentan soportes para vLLM, llama.cpp ni Ollama.
- La primera ejecución compila los kernels y tarda más; no se especifican tiempos exactos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Tensix-BFP4 (este) | 8.2B | 32K / 131K YaRN | Apache 2.0 | Tensix (Blackhole/Wormhole) | HF hletrd, 0 descargas |
| Qwen3-8B original | 8.2B | 32K / 131K YaRN | Apache 2.0 | GPU/CPU genéricos | HF Qwen/Qwen3-8B |
| Qwen3-8B-Tenstorrent-Tensix (Xylolabs) | 8.2B | 32K / 131K YaRN | Apache 2.0 | Tensix | HF Xylolabs (referenciado en la model card) |
| Qwen3-8B BFP8 (carpeta `bfp8-packed`) | 8.2B | 32K / 131K YaRN | Apache 2.0 | Tensix | Misma ficha, 9.881 GB |

La diferencia frente al original está en el empaquetado BFP y la dependencia de `tensix-runner`; frente a la versión de Xylolabs, esta ficha corresponde a la réplica del usuario `hletrd` con 0 descargas y esquema de versiones del ecosistema Xylolabs.

## Limitaciones y advertencias
- La cuantización BFP4 introduce una divergencia KL media de 0.0342, sensiblemente mayor que BFP8 (0.0010); puede degradar tareas de razonamiento fino o código complejo.
- El formato es específico de Tenstorrent Tensix; no se puede cargar directamente en GPUs sin desempaquetado previo a BF16.
- Depende de versiones concretas de software (`tensix-runner` v0.4.0, `tensix-kernels` v0.4.0, `ttnn 0.83.0`); cambios de versión pueden romper la compatibilidad.
- La model card cifra la validación KL con datos en inglés y coreano; el rendimiento en otros idiomas no está verificado para esta cuantización.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Como cualquier modelo de lenguaje, existe riesgo de alucinación; el modo thinking puede aumentar la latencia y no está garantizado en todas las tareas.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) específicos para esta cuantización.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guía del model zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Artículo BFP (arXiv 2309.00071): https://arxiv.org/abs/2309.00071
- Artículo Qwen3 (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
