# Haverbex/Alpina-Micro-2.0-15K-P150

## Resumen

Alpina-Micro-2.0-15K-P150 es un port para la arquitectura Tenstorrent Blackhole P150 del pequeño modelo Alpina-Micro-2.0-15K, desarrollado por Convergent y adaptado por Haverbex. Se trata de un modelo de lenguaje de un solo bloque decodificador, carácter a carácter y entrenado en inglés, con tan solo 15.008 parámetros y un vocabulario de 128 tokens. Su propósito es servir como referencia mínima para validar la pila TT-NN y TT-SIM sobre la configuración Blackhole P150 de Tenstorrent.

El repositorio incorpora el checkpoint original, el tokenizador, un runtime TT-NN (`p150.py`) y pruebas reproducibles (`verify.py`). La verificación se ha realizado únicamente en el simulador de Blackhole (ttsim), no en silicio físico, por lo que latencia, throughput y consumo energético siguen sin medirse. El modelo es un juguete de demostración que sobreajusta preguntas de identidad y genera continuaciones muy limitadas.

Es relevante ahora porque ofrece un caso de extremo a extremo verificable numéricamente (correlación de Pearson mínima de 0,99999763 entre CPU y simulador) para desarrolladores que quieran probar el flujo de compilación y empaquetado de pesos en TT-NN antes de invertir en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 bloque decodificador, atencion causal, SwiGLU |
| Parametros totales | 15.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (limite del runner, incluyendo la continuacion solicitada) |
| Tipos de cuantizacion | No disponible (checkpoint en FP32; el runtime usa BF16 alto + residual BF16) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (61.144 bytes en el checkpoint original) |

## Arquitectura y entrenamiento

El modelo consta de un único bloque decodificador con 4 cabezas de consulta, 4 cabezas KV, anchura de cabeza 8, dimensión oculta 32 y capa feed-forward de anchura 70. El vocabulario es de 128 tokens y opera a nivel de carácter en inglés. La atención es causal y el bloque utiliza SwiGLU y RMSNorm. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO.

En el port a P150, el runtime empaqueta Q, K y V en un solo grupo y combina las proyecciones gate y up, reduciendo los grupos de proyección por bloque de siete a cuatro y las multiplicaciones matriciales TT-NN de 40 a 28 por pasada hacia delante. Los pesos FP32 se representan con una parte BF16 alta más un residual de redondeo BF16; las multiplicaciones usan acumulación en FP32 con HiFi4. La evaluación completa el prefijo sin caché KV y copia los logits al host una vez por pasada.

## Capacidades

- Generación de texto carácter a carácter en inglés con vocabulario de 128 tokens.
- Decodificación greedy e introducción de prompts como cadenas o listas de IDs de token.
- Ejecución verificada en el simulador Blackhole P150 de ttsim con TT-NN 0.85.0.
- Correspondencia numérica con la referencia CPU: correlación de Pearson mínima 0,99999763 y error relativo L2 máximo 0,19048 % sobre 67.200 logits en 19 pasadas fijas.
- Modo de ejecución con opción explícita `--hardware` para dispositivos físicos no verificados.
- No soporta tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Validación de la pila TT-NN/TT-SIM: sirve como caso de referencia mínimo para comprobar que una compilación y un empaquetado de pesos en Blackhole producen los logits esperados frente a la referencia CPU.
- Pruebas de regresión numérica en CI: los scripts `verify.py reference`, `simulate` y `compare` permiten automatizar comparaciones de top-1 y error relativo L2 en cada cambio de versión de TT-NN.
- Desarrollo de runners TT-NN: su reducido tamaño permite iterar sobre el empaquetado de proyecciones (QKV combinado, gate+up) sin coste de cómputo elevado.
- Demostración educativa de inferencia en acelerador: ilustra el flujo completo de tokenización, embeddings, RMSNorm, RoPE, atención causal y proyección de vocabulario en TT-NN.
- Benchmark de infraestructura de simulación: útil para medir tiempos de compilación y de ejecución del simulador con una rejilla de cómputo de 12×10 y 8 bancos DRAM.
- Experimentos de reconstrucción de embeddings en FP32 usando partes BF16 y residual, aplicables a modelos mayores que no caben en BF16 puro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son de verificación de equivalencia entre CPU y simulador:

| Comparación con CPU | Entradas fijas | Incluyendo pasos de generación |
|---|---:|---:|
| Pasadas hacia delante | 19 | 40 |
| Logits comparados | 67.200 | 155.008 |
| Coincidencia top-1 | 525 / 525 | 1.211 / 1.211 |
| Correlación de Pearson mínima | 0,99999763 | 0,99999763 |
| Error relativo L2 máximo | 0,19048 % | 0,19048 % |
| Error absoluto de logit máximo | 0,133603 | 0,133603 |

Además, los dos diseños de proyección (separado y empaquetado) produjeron logits FP32 idénticos en los 19.584 valores de 4 ejecuciones emparejadas. La demo grabada con el prompt "Hello" devuelve los IDs `[49, 8, 73, 85, 8, 41, 84, 88]`, que decodifican como "I am Alp".

## Requisitos de hardware

- VRAM estimada: no disponible; el checkpoint original ocupa 61.144 bytes y el modelo no está pensado para ejecución en GPU convencional.
- Hardware objetivo: Tenstorrent Blackhole P150, por ahora solo sobre el simulador ttsim (`libttsim_bh.so`).
- Cabe en GPU de consumo: sí por tamaño (15.008 parámetros), pero el uso previsto es TT-NN; la carga con Transformers estándar ejecuta la ruta de framework original en CPU.
- Despliegue: TT-NN 0.85.0 con PyTorch y NumPy sobre Linux; el runner `p150.py` requiere `--hardware` explícito para silicio físico no verificado y rechaza esa opción si hay simulador activo.
- Latencia y throughput: no medidos en silicio físico; solo disponibles tiempos de simulación no publicados en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han encontrado modelos comparables de 15.008 parámetros orientados a verificación de simuladores Tenstorrent en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de juguete que sobreajusta preguntas de identidad y a menudo comienza respuestas con su propio nombre.
- La demo corta termina a mitad de palabra y las continuaciones son muy limitadas.
- Longitud máxima de 64 tokens incluyendo la continuación solicitada, sin caché KV.
- Solo inglés y vocabulario de 128 tokens; no sirve para tareas reales de generación.
- No hay mediciones en hardware físico de latencia, throughput ni consumo; la verificación es exclusivamente sobre simulador.
- Los tests numéricos validan la fidelidad al modelo fuente, no la calidad de las respuestas.
- Licencia Apache-2.0 permite uso comercial, pero el valor práctico del modelo es esencialmente de referencia técnica.
- El runner físico no verificado requiere opt-in explícito (`--hardware`) y falla si se combina con simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Haverbex/Alpina-Micro-2.0-15K-P150
- Checkpoint original: https://huggingface.co/Convergent-ch/Alpina-Micro-2.0-15K/tree/1234545c21895218c0023a4096d00add2f230dac
- Commit del modelo base: https://huggingface.co/Convergent-ch/Alpina-Micro-2.0-15K/commit/33daec928c54750f5e82edb3977abec243726003
- Repositorio ttsim: https://github.com/tenstorrent/ttsim
