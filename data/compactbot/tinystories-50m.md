# Compactbot/tinystories-50m

## Resumen

tinystories-50m es un modelo de lenguaje transformer de 56.902.144 parámetros entrenado desde cero por Compactbot sobre el corpus TinyStories, una colección de relatos infantiles simples y altamente repetitivos. Se trata de la ampliación de escala de la línea `tinystories-24m` → `tinystories-50m` y su propósito es servir como objeto de estudio de cómo un transformer pequeño aprende un dominio estrecho y repetitivo, no como un modelo de propósito general.

La versión v2, publicada el 25 de septiembre de 2026, reentrena el modelo con un tokenizador BPE de vocabulario 12288 (frente a los 8192 de la v1) y sustituye por completo a la versión anterior en el mismo repositorio. La mejora es medible: la pérdida de validación retenida pasa de 1,6566 en v1 a 1,3837 en v2, lo que se traduce en una perplejidad aproximada de 3,99 sobre el split de validación de TinyStories.

Arquitectura transformer decoder-only de 16 capas, dimensión 512, 8 cabezas de atención y ventana máxima de 512 tokens, con embeddings atados y normalización RMSNorm. El modelo solo soporta inglés y su generación fuera del dominio de cuentos infantiles se degrada de forma notable, por lo que su uso en producción queda restringido a tareas de generación de relatos dentro de ese dominio o a experimentación educativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal), pre-norm con RMSNorm, activación GELU |
| Parámetros totales | 56.902.144 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (pesos publicados en float32; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, 99 tensores, 227 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención causal, 16 bloques, d_model de 512, 8 cabezas de atención de dimensión 64 y FFN de 2048 (4× d_model). Usa RMSNorm en configuración pre-norm (dos por bloque más una final), GELU como activación y capas lineales sin sesgo. Los embeddings de token están atados con la cabeza de salida (`lm_head = tok`), lo que reduce el recuento de parámetros: embedding de token de 12288 × 512 = 6.291.456, embedding posicional de 512 × 512 = 262.144, 16 bloques de 3.146.752 cada uno (50.348.032 en total) y una RMSNorm final de 512. La suma exacta coincide con los 56.902.144 parámetros verificados en la cabecera de safetensors.

El entrenamiento se realizó sobre TinyStories (ronendagan/TinyStories) tras retokenizar con BPE-12288, resultando en 523.389.481 tokens (2.119.489 historias, aproximadamente 9,19 tokens por parámetro), con una cola retenida de 2 millones de tokens para validación. Se usó AdamW con decaimiento coseno de learning rate y warmup, pico de 6e-4 y grad clip de 1,0; batch de 64 secuencias de 512 tokens (32.768 tokens por paso) durante 15.910 pasos, equivalentes a una época completa. El hardware fue una única NVIDIA RTX 5090 de 32 GB. La pérdida de validación final fue 1,3924, con mejor checkpoint en el paso 13.500 (1,3837); los pesos publicados corresponden al checkpoint de fin de ejecución, a 0,009 del mejor. No se documenta RLHF, DPO ni ninguna fase de alineación posterior al preentrenamiento.

## Capacidades

- Generación de texto narrativo en inglés dentro del dominio de cuentos infantiles: relatos fluidos, con personajes consistentes y puntuación correcta.
- Generación condicionada por prompt con decodificación por temperatura y top-k (el ejemplo de la model card usa `temp=0.8, top_k=40`).
- Modelado de lenguaje y cálculo de perplejidad sobre texto del dominio.
- Evaluación zero-shot de verosimilitud sobre tareas de comprensión lingüística (BLiMP, ARC-Easy, PIQA, HellaSwag), gracias a que el tokenizador de 12288 tokens puede leer esos datasets.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Capacidad multilingüe nula: solo inglés.

## Casos de uso

- Estudio académico de dinámicas de entrenamiento: el modelo permite reproducir el efecto de la escala y del tamaño de vocabulario sobre la perplejidad en un dominio estrecho, comparando directamente v1 (vocab 8192, val loss 1,6566) con v2 (vocab 12288, val loss 1,3837) sobre el mismo corpus.
- Generación de cuentos infantiles sintéticos para aumento de datos: se pueden producir miles de relatos cortos en inglés con personajes y tramas simples para alimentar pipelines de investigación sobre currículos de aprendizaje o filtrado de datos.
- Docencia y divulgación sobre transformers: con 57M de parámetros y un cargador autocontenido (`load_model.py` con la clase `TinyStoriesGPT`), el modelo cabe en cualquier GPU consumer y sirve para ilustrar tokenización BPE, atención causal, weight tying y RMSNorm en un caso real.
- Pruebas de infraestructura de inferencia: al ser un modelo de 227 MB en float32, es útil como caso de prueba ligero para validar pipelines de despliegue, serialización safetensors y carga de tokenizadores en formato `tokenizers` antes de escalar a modelos mayores.
- Generación de texto controlada en entornos con recursos mínimos: para aplicaciones que solo necesitan narrativa infantil en inglés, el modelo se ejecuta en CPU o en GPU de gama baja con latencia baja, sin dependencias de servicios externos.
- Investigación sobre alucinación y degradación fuera de dominio: permite medir de forma controlada cómo un modelo entrenado en un único dominio falla al salir de él, usando las métricas zero-shot reportadas (PIQA 45,50 %, HellaSwag 54,83 %) como línea base.

## Benchmarks y rendimiento

| Métrica | Resultado | n |
|---|---|---|
| Perplejidad retenida (TinyStories val, mejor checkpoint) | ≈ 3,99 (exp(1,3837)) | no disponible |
| Pérdida de validación (mejor checkpoint, paso 13.500) | 1,3837 | no disponible |
| Pérdida de validación (checkpoint publicado) | 1,3924 | no disponible |
| BLiMP (zero-shot, log-likelihood) | 64,00 % | 200 |
| ARC-Easy (zero-shot) | 51,09 % | 599 |
| PIQA (zero-shot) | 45,50 % | 200 |
| HellaSwag (zero-shot) | 54,83 % | 600 |

Las métricas zero-shot son de un solo disparo, sin few-shot, sobre un modelo de 57M entrenado en un único dominio; el propio autor las presenta como referencia de escala, no como resultado competitivo.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,23 GB para los pesos más la memoria de activaciones y caché KV para 512 tokens, en torno a 0,3-0,5 GB en total.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con latencia aceptable para generación de texto corto.
- GPU de datacenter (A100, H100) innecesarias; el modelo se entrenó en una única RTX 5090 de 32 GB.
- Opciones de despliegue: el repositorio incluye un cargador propio (`load_model.py`) que instancia `TinyStoriesGPT` y el tokenizador BPE; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF no hay ruta directa a llama.cpp sin conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Compactbot/tinystories-50m | 56,9M | 512 | Cuentos infantiles (TinyStories) | Apache 2.0 | Hugging Face |
| Compactbot/tinystories-24m (versión anterior de la línea) | no disponible en la información | no disponible | Cuentos infantiles | no disponible | Hugging Face |
| Modelos GPT-2 pequeños de referencia | no disponible en la información | no disponible | Generalista | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No es un modelo de propósito general: la generación fuera del dominio de cuentos infantiles se degrada y no debe esperarse coherencia en código, matemáticas o texto abierto.
- La perplejidad baja (≈ 3,99) es específica del dominio y no es comparable con métricas de modelos generalistas.
- Las métricas zero-shot (BLiMP 64,00 %, ARC-Easy 51,09 %, PIQA 45,50 %, HellaSwag 54,83 %) están cerca o por debajo del azar en varias tareas y no deben interpretarse como capacidad de razonamiento.
- Artefactos esperables a esta escala: comillas mal formadas ocasionales y deslices lógicos puntuales en las generaciones.
- Solo soporta inglés; no hay capacidades multilingües.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sesgos conocidos: no se documentan análisis de sesgo en la información proporcionada; al entrenarse sobre un corpus de cuentos infantiles, el modelo puede reproducir estereotipos presentes en ese material.
- Riesgo de alucinación: alto fuera de dominio; dentro de dominio el riesgo se limita a inconsistencias narrativas menores.
- Licencia Apache 2.0, que permite uso comercial, pero el propio autor desaconseja cualquier uso más allá del dominio de historias infantiles.
- No se publican pesos cuantizados ni integraciones con frameworks de inferencia estándar, lo que exige usar el cargador incluido o convertir los pesos manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Compactbot/tinystories-50m
- Dataset TinyStories (versión usada): https://huggingface.co/datasets/ronendagan/TinyStories
- Dataset TinyStories original (referencia del paper): no disponible en la información proporcionada
- Paper de TinyStories: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
