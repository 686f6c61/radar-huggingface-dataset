# 1bit-MONSTER/BlackMamba-1.5B-GGUF

## Resumen

BlackMamba-1.5B-GGUF es la conversión a formato GGUF del modelo base Zyphra/BlackMamba-1.5B, publicada por el usuario 1bit-MONSTER. El modelo original, desarrollado por Zyphra, emplea una arquitectura híbrida Mamba/MoE (Mezcla de Expertos) que combina capas de espacio de estados con capas de mezcla de expertos, lo que lo sitúa en una categoría distinta a los transformers densos convencionales. Cuenta con 1.458.462.072 parámetros totales según los safetensors del modelo base.

La relevancia de esta ficha radica en que el repositorio no solo distribuye los pesos cuantizados, sino que documenta una conversión desde cero y una implementación nueva de la arquitectura (`src/models/blackmamba.cpp`) en un fork de llama.cpp, ya que BlackMamba no estaba soportado previamente por llama.cpp. Además, el autor publica una tabla exhaustiva de 22 cuantizaciones con métricas de divergencia KL, coincidencia top-1 y perplejidad medidas contra el modelo BF16 de referencia, lo que permite elegir el nivel de cuantización con criterio cuantitativo.

El modelo está pensado para ejecutarse en el motor propietario "1bit engine" sobre GPUs HRX, aunque los ficheros GGUF son estándar. La licencia Apache 2.0 del modelo base se mantiene en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba/MoE (según tags y model card del autor de la conversión) |
| Parametros totales | 1.458.462.072 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XXS, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base BlackMamba-1.5B de Zyphra emplea una arquitectura híbrida que combina Mamba (modelo de espacio de estados selectivo) con capas de mezcla de expertos (MoE). La model card de la conversión señala varios detalles no evidentes en la configuración oficial que la conversión tuvo que resolver: la configuración declara `swiglu` pero la activación real es erf-GELU con compuerta (`F.gelu`); el `Linear` del router tiene sesgo; la normalización final es un `LayerNorm` con sesgo, no un RMSNorm; la clave de embeddings en el checkpoint es `embedding.word_embeddings.weight`; y el `config.json` no declara campo `architectures`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. La conversión a GGUF se realizó con un fork propio de llama.cpp (commit `53ddec80`) a partir del checkpoint `116873c0` de Zyphra, y cada cuantización se generó con una importance matrix (`llama-quantize --imatrix`, 64 x 512 tokens de calibración sin solapamiento con el texto de test). La validación reportada es de 96/96 coincidencias de tokens con teacher forcing frente a la implementación de referencia en PyTorch de Zyphra, ejecutada en CPU con los kernels Triton/CUDA desactivados.

## Capacidades

- Generación de texto autoregresiva como modelo base (no ajustado para instrucciones; la model card lo describe como "a base model that does not name the answer in 16 tokens").
- Razonamiento y continuación de texto genérica, limitado por su naturaleza de modelo base sin alineación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo thinking, visión ni audio.
- Ejecución en CPU mediante llama.cpp y en GPU HRX mediante el motor 1bit.

## Casos de uso

- Evaluación de arquitecturas híbridas Mamba/MoE: el modelo permite experimentar con una arquitectura no transformer en un tamaño de 1.5B, útil para investigación comparativa frente a transformers densos de tamaño similar.
- Pruebas de cuantización extrema: la tabla de 22 cuantizaciones con KLD y coincidencia top-1 permite estudiar el impacto de la reducción de bits en modelos pequeños, un caso de interés para investigación en compresión.
- Prototipado en hardware de gama baja: los ficheros de 0.67 a 2.72 GiB caben en CPU y en GPUs de consumo, lo que facilita experimentos sin infraestructura dedicada.
- Generación de texto de continuación en pipelines de investigación: al ser un modelo base, encaja en tareas de continuación y evaluación de perplejidad sobre corpus como wikitext-2.
- Validación de implementaciones de llama.cpp: la conversión incluye una nueva implementación de arquitectura en un fork, útil como referencia para quien quiera portar BlackMamba a otras herramientas.
- Benchmarking de motores de inferencia: las métricas de pp512 y tg128 publicadas sobre Strix Halo permiten comparar el rendimiento de distintos backends (CPU frente a HRX).
- Educación y divulgación: el modelo y su documentación detallada sirven para explicar diferencias entre SSM, MoE y transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de calidad de cuantización y de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Perplejidad BF16 (wikitext-2 test, 16 x 512 tokens) | 18.26 |
| Perplejidad Q8_0 | 18.31 |
| Perplejidad Q6_K | 18.31 |
| Perplejidad Q4_K_M | 18.56 |
| Perplejidad IQ2_XXS | 25.68 |
| KLD media Q8_0 vs BF16 | 0.0049 |
| KLD media Q6_K vs BF16 | 0.0084 |
| KLD media Q4_K_M vs BF16 | 0.0259 |
| Coincidencia top-1 Q8_0 | 97.5 % |
| Coincidencia top-1 Q6_K | 96.4 % |
| Coincidencia top-1 Q4_K_M | 90.9 % |
| Coincidencia top-1 IQ2_XXS | 66.3 % |
| pp512 en Strix Halo (HRX, Q8_0) | 4.474 ± 534 tok/s |
| tg128 en Strix Halo (HRX, Q8_0) | 241 ± 15,4 tok/s |
| pp512 con backend Vulkan (2026-09, retirado) | 12.890 tok/s |
| tg128 con backend Vulkan (2026-09, retirado) | 378 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más overhead. BF16 requiere unos 2.72 GiB; Q8_0 unos 1.45 GiB; Q4_K_M unos 0.95 GiB; IQ2_XXS unos 0.67 GiB.
- GPU recomendadas: el autor reporta mediciones en AMD Ryzen AI Max+ 395 (Radeon 8060S) con el backend HRX. No se publican datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 3 GiB de VRAM puede ejecutar las cuantizaciones de 4 bits o superiores; las de 2 y 3 bits caben en menos de 1 GiB.
- Opciones de despliegue: motor 1bit (`1bit serve -m BlackMamba-1.5B-Q8_0.gguf --device hrx`), fork propio de llama.cpp. No se confirma compatibilidad con vLLM, Ollama ni TGI, dado que la arquitectura no estaba soportada por llama.cpp upstream.
- Latencia y throughput: pp512 de 4.474 tok/s y tg128 de 241 tok/s en HRX con Q8_0; el resto de ficheros no se han probado en GPU según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlackMamba-1.5B (este) | 1.458 M | Híbrida Mamba/MoE | no disponible | Apache 2.0 | GGUF en HF |
| Zyphra/BlackMamba-1.5B | 1.458 M | Híbrida Mamba/MoE | no disponible | Apache 2.0 | Pesos originales en HF |
| Zyphra/Zamba-1.5B | no disponible en la informacion | Híbrida Mamba/MoE | no disponible | no disponible | HF |
| Transformers densos de ~1.5B (p. ej. Qwen2.5-1.5B) | ~1.5B | Transformer denso | 32k (tipico) | Apache 2.0 (segun variante) | Amplia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni está alineado para seguridad.
- No se documentan idiomas soportados; el rendimiento en castellano es desconocido.
- Riesgo de alucinación inherente a modelos base de 1.5B, sin datos de evaluación que lo cuantifiquen.
- La cuantización por debajo de Q6_K degrada notablemente la fidelidad: desde Q5_K_M la coincidencia top-1 cae por debajo del 95 % y desde Q4_1 la KLD media supera 0.03; los ficheros de 2 y 3 bits difieren del BF16 entre el 15 % y el 34 % en el siguiente token.
- El fichero IQ1_M no pasó la comprobación de respuesta conocida y no se publica como válido.
- La ejecución está validada principalmente en el motor 1bit y su fork de llama.cpp; el soporte en herramientas estándar no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base carece de garantías y de evaluación de sesgos.
- El repositorio ocupa 21.6 GB por incluir las 22 cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/BlackMamba-1.5B-GGUF
- Modelo base: https://huggingface.co/Zyphra/BlackMamba-1.5B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
