# llaa33219/CWEM-KAN-LM-100k-ko-chat

## Resumen

CWEM-KAN-LM-100k-ko-chat es un modelo de generación de texto en coreano de escala experimental (100.048 parámetros) desarrollado por el usuario llaa33219. Forma parte de la serie CWEM-KAN-LM, un conjunto de 30 modelos que exploran una arquitectura alternativa a los transformers convencionales: en lugar de autoatención, emplea un backbone de redes Kolmogorov-Arnold (KAN) con base de ondículas de Chebyshev y un harness causal basado en mezcladores FIR. El modelo opera a nivel de byte (vocabulario de 256 valores UTF-8, sin tokenizador) y ha sido afinado sobre el dataset FreedomIntelligence/alpaca-gpt4-korean.

Su relevancia no reside en el rendimiento práctico, sino en el valor como prueba de concepto: demuestra que es posible entrenar un modelo de chat funcional a nivel de byte con un backbone KAN de tan solo 100k parámetros, sin tokenizador y sin atención. La model card advierte explícitamente que las respuestas son "nanseons" (sin sentido plausible): el modelo produce formas gramaticales coreanas correctas y estructuras de guía, pero el contenido es incoherente.

La arquitectura V7 CWEM-KAN sustituye el bloque feed-forward por una matriz de evaluación KAN con soportes de ondículas compactas y polinomios de Chebyshev, ejecutada en fp32 con gráficas CUDA. El contexto es de 256 posiciones y el modelo está pensado exclusivamente para coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | V7 CWEM-KAN: backbone KAN con base de ondículas de Chebyshev, harness con mezcladores FIR causales (sin autoatención) |
| Parámetros totales | 100.048 (medidos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 posiciones |
| Tipos de cuantización | No disponible (pesos en safetensors, presumiblemente fp32) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 256 bytes UTF-8 (sin tokenizador, EOS = byte 0/NUL) |
| Dimensión del modelo (d_model) | 48 |
| Dimensión oculta (hidden) | 96 |
| Grado polinómico (degree) | 4 |
| Niveles de ondícula (levels) | 1 (N = 2 soportes) |
| Precisión de ejecución | fp32 (TF32 desactivado), gráficas CUDA |

## Arquitectura y entrenamiento

El modelo es byte-level puro: lee y escribe bytes UTF-8 crudos con un vocabulario de exactamente 256 valores, sin BPE ni fichero de vocabulario. El byte 0 (NUL) se usa como EOS y como delimitador de documento/turno, aprovechando que no aparece en texto web o de chat. El harness que rodea al backbone incluye embeddings de token y posición, dos mezcladores FIR causales por profundidad (convoluciones estrictamente causales, sin autoatención) con LayerNorm, conexiones residuales y una cabeza de salida atada.

El backbone V7 CWEM-KAN sustituye el feed-forward por una KAN de matriz de evaluación: cada arista aprende una función univariante expandida en base de ondículas compactas. Los N = 2^levels soportes dividen el dominio; en cada soporte se calculan polinomios de Chebyshev mediante la recurrencia T_0 = 1, T_1 = z, T_m = 2zT_(m-1) - T_(m-2), y los valores de base y coeficientes aprendidos se combinan en un único producto matricial (Y = Psi @ W). La versión V7 aprende una deformación de rejilla de nudos libres por característica de entrada (los soportes se desplazan), impone continuidad c0 en los bordes de soporte y ejecuta todo en fp32 con gráficas CUDA.

El entrenamiento parte de un checkpoint base coreano de 100k y se afina sobre FreedomIntelligence/alpaca-gpt4-korean con una plantilla de chat simple `User: {content}\nAssistant: {content}\n`, sin tokens especiales ni ChatML. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto a nivel de byte en coreano, con formas gramaticales y terminaciones verbales correctas.
- Estructura de respuesta en formato de guía o aviso, iniciando las respuestas directamente en ese registro.
- Conversación de un solo turno mediante la plantilla User:/Assistant: (sin tokens especiales).
- Manejo de texto multibyte UTF-8 (coreano, aproximadamente 3 bytes por sílaba).
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al coreano; no se declaran otros idiomas.
- El contenido generado es incoherente pese a la corrección formal (advertencia explícita del autor).

## Casos de uso

- Investigación en arquitecturas KAN: el modelo sirve como banco de pruebas reproducible para estudiar cómo se comporta un backbone Kolmogorov-Arnold con base de ondículas en una tarea de lenguaje real, comparándolo con variantes de la misma serie (1.00k, 9.98k, 1.11M, 10.8M).
- Estudio de modelos byte-level sin tokenizador: permite analizar el efecto de eliminar el tokenizador y usar bytes UTF-8 crudos, con EOS = byte NUL como delimitador, en un entorno de 100k parámetros.
- Docencia y divulgación: útil para explicar de forma tangible qué es una KAN, cómo funciona una matriz de evaluación con polinomios de Chebyshev y por qué un modelo tan pequeño genera formas gramaticales correctas sin contenido coherente.
- Pruebas de infraestructura de inferencia: al ser un modelo de 0,0 GB en safetensors y 100k parámetros, sirve para validar pipelines de carga, ejecución en fp32 y gráficas CUDA sin coste de hardware.
- Generación de plantillas formales en coreano: puede producir encabezados y estructuras de aviso con terminaciones correctas, útiles como punto de partida para revisión humana (nunca como contenido final).
- Benchmarking de perplejidad byte-level: permite reproducir la métrica declarada (perplejidad de validación 3,593 sobre alpaca-gpt4-korean) y comparar recetas base, chat y from-scratch dentro de la serie.
- Estudio de escalado en la serie CWEM-KAN-LM: comparar este 100k con el 1.11M (perplejidad 2,98 en la variante from-scratch) y el 10.8M para analizar curvas de escalado en arquitecturas no transformer.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | FreedomIntelligence/alpaca-gpt4-korean | Perplejidad de validación byte-level | 3,593 |

Comparativa interna de la serie CWEM-KAN-LM en coreano (perplejidad byte-level, según manifiesto de release del autor):

| Tamaño | Parámetros | Receta | Val ppl |
|---|---|---|---|
| 1.00k | 1.000 | base | 22,35 |
| 1.00k | 1.000 | chat | 18,13 |
| 9.98k | 9.984 | base | 7,76 |
| 9.98k | 9.984 | chat | 5,51 |
| 100k (este modelo) | 100.048 | base | 5,47 |
| 100k (este modelo) | 100.048 | chat | 3,59 |
| 1.11M | 1.112.096 | base | 4,78 |
| 1.11M | 1.112.096 | chat | 2,98 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier precisión; el repositorio ocupa 0,0 GB y los pesos son de 100.048 parámetros en fp32 (aproximadamente 400 KB).
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de ninguna de ellas.
- Cabe holgadamente en cualquier GPU de consumo e incluso en CPU; no requiere GPU dedicada.
- Opciones de despliegue: carga directa con safetensors y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la arquitectura KAN personalizada probablemente requiera el código del autor.
- Latencia y throughput: no disponibles; con 256 posiciones de contexto y 100k parámetros, la latencia esperada es mínima, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Perplejidad declarada |
|---|---|---|---|---|---|
| CWEM-KAN-LM-100k-ko-chat (este) | 100.048 | 256 | KAN + ondículas Chebyshev, byte-level | Apache 2.0 | 3,593 (byte-level, alpaca-gpt4-korean) |
| CWEM-KAN-LM-1.11M-ko-chat | 1.112.096 | 256 | Misma arquitectura, mayor tamaño | Apache 2.0 | 2,98 (byte-level, misma serie) |
| CWEM-KAN-LM-100k-ko-from-scratch-chat-training | 100.048 | 256 | Misma arquitectura, entrenamiento desde cero | Apache 2.0 | 3,56 (byte-level, misma serie) |
| Modelos transformer coreanos pequeños (p. ej. variantes de menos de 1M parámetros) | Variable | Variable | Transformer con tokenizador BPE | Variable | No disponible |

La comparación con modelos transformer convencionales no está disponible en la información proporcionada; las alternativas más directas son las otras variantes de la propia serie CWEM-KAN-LM.

## Limitaciones y advertencias

- El propio autor advierte que el contenido generado es "nanseons" (sin sentido plausible): la forma gramatical es correcta, pero el significado no es fiable.
- Riesgo alto de alucinación: el modelo produce respuestas con estructura de guía pero contenido inventado.
- Contexto muy limitado (256 posiciones), insuficiente para conversaciones multi-turno o documentos largos.
- Solo soporta coreano; no se declaran capacidades en otros idiomas.
- Sin tool calling, sin agentes y sin razonamiento multi-paso; no apto para pipelines de producción que requieran estas funciones.
- El coreano ocupa aproximadamente 3 bytes por sílaba, por lo que el contexto efectivo en caracteres es aún más reducido.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento del modelo hace inviable cualquier aplicación comercial real.
- La arquitectura KAN personalizada puede requerir código específico del autor para la inferencia; no se garantiza compatibilidad con herramientas estándar.
- La perplejidad declarada no ha sido verificada de forma independiente (verified: false en el model-index).
- El modelo tiene 29 descargas y 0 likes; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-ko-chat
- Repositorio del proyecto CWEM-KAN: https://github.com/llaa33219/cwem-kan
- Dataset de afinado: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-korean
- Modelo base de la serie: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-ko-base
- Variante from-scratch: https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-ko-from-scratch-chat-training
- Variante de 1.11M: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.11M-ko-chat
- Variante de 9.98k: https://huggingface.co/llaa33219/CWEM-KAN-LM-9.98k-ko-chat
