# 1bit-MONSTER/BlackMamba-1.5B-GGUF

## Resumen

BlackMamba-1.5B-GGUF es una conversión a formato GGUF del modelo BlackMamba-1.5B de Zyphra, publicada por 1bit-MONSTER. El modelo original emplea una arquitectura híbrida Mamba/MoE (mezcla de expertos con capas de espacio de estado), una alternativa a los transformers puros que reduce el coste computacional en secuencias largas. Con 1.458 millones de parámetros, está orientado a despliegue en entornos con recursos limitados.

La relevancia de esta publicación radica en que BlackMamba no estaba soportado previamente en llama.cpp. El autor añadió soporte desde cero mediante un nuevo fichero `src/models/blackmamba.cpp` en su fork de llama.cpp, y ofrece 21 cuantizaciones distintas con métricas de degradación (KLD, same top-1, PPL) medidas frente al modelo BF16 de referencia. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba / MoE (mezcla de expertos) |
| Parametros totales | 1.458.462.072 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XXS, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base BlackMamba-1.5B de Zyphra combina capas Mamba (espacio de estado estructurado, de complejidad lineal en la longitud de secuencia) con bloques de mezcla de expertos. La conversión de 1bit-MONSTER documenta detalles no triviales del checkpoint original: la activación es en realidad erf-GELU con compuerta (no SwiGLU como indica el config), el router tiene sesgo en su capa lineal, la normalización final es LayerNorm con sesgo (no RMSNorm) y el `config.json` no declara el campo `architectures`.

El proceso de conversión partió del checkpoint `Zyphra/BlackMamba-1.5B` (commit `116873c0`) mediante el convertidor del fork de llama.cpp del autor. Cada cuantización se generó desde el BF16 con matriz de importancia (`llama-quantize --imatrix`, 64 x 512 tokens de calibración sin solapamiento con el texto de test). La validación reporta 96/96 coincidencias de token en modo teacher-forced frente a la implementación de referencia en PyTorch de Zyphra, ejecutada en CPU con los kernels Triton/CUDA anulados.

## Capacidades

- Generación de texto autoregresiva en arquitectura Mamba/MoE.
- Razonamiento y generación de código: no hay evaluación publicada en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Inferencia en CPU y GPU mediante llama.cpp (fork con soporte BlackMamba) y en GPU HRX a través del motor 1bit.

## Casos de uso

- Inferencia en equipos con poca memoria: las cuantizaciones Q6_K (1,34 GiB) y Q8_0 (1,45 GiB) mantienen más del 96 % de coincidencia top-1 con el BF16, lo que permite ejecutar el modelo en portátiles o mini-PC sin GPU dedicada.
- Prototipado de arquitecturas de espacio de estado: al ser uno de los pocos modelos Mamba disponibles en GGUF, sirve para experimentar con llama.cpp en pipelines de investigación sobre modelos no-transformer.
- Despliegue en entornos embebidos o edge: con ficheros de 0,66 a 0,84 GiB en cuantizaciones de 2 y 3 bits, cabe en dispositivos con menos de 1 GB de RAM, aceptando la pérdida de precisión documentada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KLD y PPL por fichero, útil para estudiar el impacto de la cuantización en modelos MoE pequeños.
- Generación de texto en CPU: el autor reporta 4.474 tok/s de prefill y 241 tok/s de decode con Q8_0 en un AMD Ryzen AI Max+ 395 (Radeon 8060S), lo que permite uso interactivo sin GPU dedicada.
- Integración en el motor 1bit: el modelo está incluido en la vitrina de arquitecturas del motor 1bit, pensado para ejecución en GPU HRX mediante la ruta GGUF de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente al BF16 de referencia (wikitext-2 test, 16 x 512 tokens, CPU):

| Fichero | Tamano (GiB) | KLD medio vs BF16 | Same top-1 | PPL |
|---|---|---|---|---|
| BF16 (referencia) | 2,72 | — | — | 18,26 |
| Q8_0 | 1,45 | 0,0049 | 97,5 % | 18,31 |
| Q6_K | 1,34 | 0,0084 | 96,4 % | 18,31 |
| Q5_K_M | 1,04 | 0,0131 | 94,2 % | 18,43 |
| Q4_K_M | 0,95 | 0,0259 | 90,9 % | 18,56 |
| Q4_0 | 0,80 | 0,0556 | 86,8 % | 19,07 |
| Q3_K_M | 0,79 | 0,0801 | 84,5 % | 19,52 |
| Q2_K | 0,74 | 0,1660 | 78,2 % | 20,56 |
| IQ2_XXS | 0,67 | 0,3962 | 66,3 % | 25,68 |

Rendimiento en AMD Ryzen AI Max+ 395 (Radeon 8060S) con Q8_0 y `llama-bench -p 512 -n 128 -r 3`:

| Test | Resultado |
|---|---|
| Prefill pp512 | 4.474 ± 534 tok/s |
| Decode tg128 | 241 ± 15,4 tok/s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GiB (IQ2_XXS) a 2,7 GiB (BF16), según la cuantización elegida.
- GPU recomendadas: cualquier GPU con 3 GB o más de VRAM para BF16; para Q6_K o Q8_0 basta con 2 GB. El autor ha medido en una Radeon 8060S integrada (AMD Ryzen AI Max+ 395).
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2 GB de VRAM; también en CPU.
- Opciones de despliegue: llama.cpp (requiere el fork de 1bit-MONSTER con soporte BlackMamba), motor 1bit (ruta GGUF), y cualquier runtime compatible con GGUF que incorpore la arquitectura Mamba/MoE.
- Latencia y throughput: 4.474 tok/s de prefill y 241 tok/s de decode con Q8_0 en Radeon 8060S. El resto de cuantizaciones no se ha medido en GPU según la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| BlackMamba-1.5B (este GGUF) | 1,46 B | no disponible | Mamba/MoE híbrida | Apache 2.0 | GGUF |
| Zyphra/BlackMamba-1.5B | 1,46 B | no disponible | Mamba/MoE híbrida | Apache 2.0 | PyTorch/safetensors (original) |
| Mamba-1.4B (referencia) | ~1,4 B | no disponible | Mamba puro | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La degradación por cuantización es más pronunciada que en modelos de mayor tamaño: desde Q5_K_M hacia abajo, la coincidencia top-1 cae por debajo del 95 %, y desde Q4_1 el KLD medio supera 0,03. Las cuantizaciones de 2 y 3 bits predicen el siguiente token de forma distinta al BF16 entre el 15 y el 34 % de las veces.
- El fichero IQ1_M no se publicó porque falló la comprobación de respuestas conocidas.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación en la documentación disponible.
- Requiere un fork específico de llama.cpp con soporte BlackMamba; el llama.cpp oficial no soporta esta arquitectura según la model card.
- El config original no declara el campo `architectures`, lo que puede complicar la carga en herramientas genéricas.
- No se han publicado benchmarks estándar, por lo que no es posible evaluar su calidad frente a otros modelos de tamaño similar más allá de las métricas de cuantización.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/BlackMamba-1.5B-GGUF
- Modelo base: https://huggingface.co/Zyphra/BlackMamba-1.5B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familia de modelos 1bit: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada 1bit: https://huggingface.co/1bit-MONSTER#start-here
