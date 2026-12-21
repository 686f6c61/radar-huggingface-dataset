# Jadro-ML/Nejtron-25M-Base-GGUF

## Resumen

Nejtron-25M-Base-GGUF es la versión cuantizada en formato GGUF del modelo base Nejtron-1-25M-Base, desarrollado desde cero por Jadro ML sobre el conjunto de datos TinyStories (cuentos infantiles sencillos en inglés). Con 24,6 millones de parámetros, es un modelo de lenguaje extremadamente pequeño orientado a generación de texto en inglés y pensado para ejecutarse en llama.cpp y en aplicaciones construidas sobre él (LM Studio, Ollama, etc.).

Se trata de un modelo base, no instruido: recibe el comienzo de un cuento y lo continúa, sin capacidad de conversación ni de seguir instrucciones. Su relevancia radica en su tamaño mínimo (archivos desde 6,5 MB en cuantizaciones de 1 bit hasta 49,5 MB en F16) y en que permite ejecutar inferencia en el navegador o en hardware muy limitado. El repositorio ofrece todas las cuantizaciones que soporta llama.cpp, desde F16 hasta 1 bit.

La ficha describe la versión GGUF; los detalles de entrenamiento se remiten a la página del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 24.648.192 (24,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, número de capas, dimensión de atención, etc.); esos datos se remiten a la página del modelo base Jadro-ML/Nejtron-1-25M-Base. El modelo fue entrenado desde cero por Jadro ML sobre TinyStories, un dataset de cuentos infantiles sencillos en inglés, con un objetivo de predicción del siguiente token.

Las cuantizaciones (excepto F16 y Q8_0, que no lo usan) se generaron con una importance matrix calculada sobre texto de entrenamiento de TinyStories. La tabla de tokens se mantiene en mayor precisión en todas las cuantizaciones, por lo que los bits por peso efectivos son superiores a los que sugiere el nombre del tipo. Los archivos terminan el cuento con el token `<|endoftext|>` y no añaden un token `<s>` al principio del prompt, tal como se entrenó el modelo. En una prueba rápida, todas las cuantizaciones hasta IQ1_S seguían escribiendo un cuento legible; solo Q1_0 se rompió (repite una palabra una y otra vez).

## Capacidades

- Generación de texto en inglés orientada a continuar cuentos infantiles sencillos.
- Modelo base: no sigue instrucciones ni mantiene conversaciones.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No hay capacidades de visión, audio ni modo de pensamiento.
- Ejecutable en llama.cpp y aplicaciones derivadas (LM Studio, Ollama) y en el navegador (chat.jadroml.com usa Q4_K_M).

## Casos de uso

- Generación de cuentos infantiles: dado un inicio de historia en inglés, el modelo continúa el relato de forma coherente dentro del dominio TinyStories, que es exactamente el tipo de texto con el que fue entrenado.
- Demostración educativa de inferencia en el navegador: el chat de Jadro ML ejecuta Q4_K_M (15,7 MB) en el navegador, lo que permite mostrar el funcionamiento de un LLM sin instalación ni GPU.
- Experimentación con cuantizaciones: el repositorio incluye todos los tipos de cuantización de llama.cpp hasta 1 bit, lo que sirve para comparar calidad y tamaño en un modelo muy pequeño donde la tabla de tokens pesa mucho.
- Pruebas de pipelines de llama.cpp: por su tamaño mínimo y su licencia Apache 2.0, es útil como modelo de prueba en integraciones de llama.cpp, LM Studio u Ollama antes de pasar a modelos mayores.
- Investigación sobre modelos pequeños y datos sintéticos: permite reproducir o ampliar experimentos sobre el efecto del corpus (TinyStories) en modelos de decenas de millones de parámetros.
- Evaluación de infraestructura de despliegue: al caber en cualquier dispositivo, sirve para validar latencia, formatos GGUF y flujos de cuantización en entornos de producción o CI antes de desplegar modelos reales.

## Benchmarks y rendimiento

La model card incluye gráficas (no tablas numéricas) con resultados comparativos:

- Pérdida de validación durante el entrenamiento para los tres tamaños de Nejtron 1.
- Calidad de cuentos evaluada a ciegas frente a otros modelos base pequeños: la card afirma que escriben cuentos sencillos aproximadamente igual de bien que otros modelos entrenados con cuentos y mejor que GPT-2.
- HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA: la card indica que en la mayoría de benchmarks estándar puntúan cerca del azar.
- Chat: 30 preguntas por modelo Instruct, evaluadas a mano sin ver los nombres; el margen es de 12 a 16 puntos en ambos sentidos y los tres tamaños quedan aproximadamente a la par.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde unos 6,5 MB (Q1_0) hasta 49,5 MB (F16); Q4_K_M ocupa 15,7 MB y Q8_0 26,4 MB.
- GPU recomendadas: no requiere GPU; cabe en CPU y en cualquier GPU consumer (RTX 4090, etc.) con un consumo de memoria despreciable.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU; la card señala que los modelos pequeños son rápidos incluso sin tarjeta gráfica.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y el chat web de Jadro ML (Q4_K_M en el navegador).
- Latencia y throughput: no disponibles de forma numérica; la card solo indica que son rápidos sin GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nejtron-1-25M-Base | 24,6 M | no disponible | Apache 2.0 | Entrenado en TinyStories; cuentos comparables a otros modelos de cuentos y mejores que GPT-2; benchmarks estándar cerca del azar |
| GPT-2 | no disponible en la información | no disponible | no disponible | Referencia de la card: Nejtron escribe cuentos mejor que GPT-2 |
| SmolLM2-135M | no disponible en la información | no disponible | no disponible | Usado como comparación en la evaluación a ciegas de chat de la card |
| TinyLlama-1.1B | no disponible en la información | no disponible | no disponible | Usado como comparación en la evaluación a ciegas de chat de la card |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no conversa y no debe usarse como asistente.
- Entrenado solo con TinyStories en inglés: su conocimiento del mundo real es mínimo y en la mayoría de benchmarks estándar puntúa cerca del azar.
- Riesgo alto de alucinación fuera del dominio de cuentos infantiles.
- Solo soporta inglés.
- La cuantización Q1_0 está rota (repite una palabra continuamente).
- Los archivos no añaden `<s>` al prompt y terminan con `<|endoftext|>`; hay que respetar ese formato para obtener resultados correctos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para tareas de producción que requieran razonamiento o conocimiento factual.
- No se dispone de datos de arquitectura, contexto ni sesgos detallados en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-25M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Chat en navegador: https://chat.jadroml.com
- Paper de referencia (tag arxiv:2305.07759): https://arxiv.org/abs/2305.07759
