# AtomicChat/Ternary-Bonsai-2.5-27B-Loop4-GGUF

## Resumen

Ternary Bonsai 2.5 27B Loop4 es una variante experimental del modelo Ternary Bonsai 2.5 27B de Prism ML, publicada por AtomicChat en formato GGUF y cuantizada en ternario (formato PTQ1_0). El modelo base es un transformer de 28.418.073.248 parámetros (aproximadamente 28,4 mil millones) que incorpora capas Gated DeltaNet junto con capas de atención completa, lo que lo sitúa en la categoría de arquitecturas híbridas. La modificación Loop4 consiste en revisitar cuatro capas intermedias (índices 28 a 31) una segunda vez por cada token, de modo que la ejecución realiza 68 visitas de capa sobre un modelo original de 64 capas.

La propuesta del autor es un ejercicio de ajuste fino estructural sin reentrenamiento: no se modifican los pesos ternarios empaquetados, sino únicamente las escalas de grupo en FP16 de determinadas proyecciones de salida durante la segunda visita, multiplicadas por un factor escalar de 0,125 obtenido por búsqueda en rejilla. El objetivo declarado es mejorar el razonamiento aritmético multi-paso manteniendo el coste de inferencia contenido, y los resultados reportados en GSM8K son modestos pero medidos con una metodología explícita.

El modelo es relevante para desarrolladores que trabajan con cuantización extrema y despliegue en llama.cpp, porque demuestra una técnica de "recurrencia de profundidad" aplicada sobre un checkpoint ternario ya existente y porque el artefacto pesa solo 6,3 GB, lo que permite ejecutarlo en GPUs de consumo con requisitos de memoria muy bajos. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet y capas de atención completa; modificado con recurrencia de profundidad (Loop4) |
| Parámetros totales | 28.418.073.248 (28,4 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria (PTQ1_0), escalas de grupo en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Ternary-Bonsai-2.5-27B-Loop4-PTQ1_0.gguf`, 6.332.992.256 bytes) |

## Arquitectura y entrenamiento

El modelo base Ternary Bonsai 2.5 27B consta de 64 capas, de las cuales una parte son capas Gated DeltaNet (atención lineal con estado recurrente) y el resto son capas de atención completa. La variante Loop4 no reentrena el modelo: ejecuta las capas 0 a 31, después repite las capas 28 a 31 y finalmente continúa con las capas 32 a 63, de modo que cada token atraviesa 68 visitas de capa con una profundidad fija. El fichero GGUF almacena copias de esas cuatro capas para que el runtime estándar de PrismML pueda ejecutar la secuencia sin cambios en el motor.

La única modificación de pesos afecta a las escalas de grupo en FP16 de las proyecciones de salida de atención o Gated DeltaNet y de la proyección down del feed-forward en cada una de las cuatro capas repetidas: durante la segunda visita se multiplican por 0,125, mientras que los códigos ternarios empaquetados se conservan intactos. El factor 0,125 se eligió por búsqueda en rejilla sobre 12 fragmentos de 256 tokens extraídos de un texto compuesto por 96 soluciones de entrenamiento de GSM8K, minimizando perplejidad. El modelo base se distribuye como checkpoint PTQ1_0 de Prism ML (revisión 28a7093). No se dispone de información sobre el volumen de tokens de entrenamiento del modelo original, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja` en llama-server).
- Razonamiento aritmético multi-paso con modo "thinking" habilitado, evaluado específicamente en problemas de GSM8K.
- Razonamiento recursivo por profundidad: la segunda visita a las capas 28-31 añade capacidad de cómputo por token sin incrementar el número de parámetros.
- Ejecución en llama.cpp mediante el build de PrismML con soporte del formato PTQ1_0.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el repositorio).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Evaluación de técnicas de recurrencia de profundidad: el modelo sirve como banco de pruebas reproducible para investigadores que quieran medir el efecto de repetir capas intermedias sobre tareas de razonamiento, ya que el autor documenta el procedimiento de calibración y las semillas utilizadas.
- Despliegue en GPU de consumo con memoria limitada: al ocupar 6,3 GB en formato ternario, cabe en tarjetas de 8 GB o superiores y permite servir un modelo de 28,4 mil millones de parámetros en hardware modesto.
- Experimentación con cuantización ternaria en llama.cpp: útil para validar el soporte del formato PTQ1_0 en el build de PrismML y comparar latencia y calidad frente a cuantizaciones de 4 y 8 bits.
- Razonamiento matemático de ámbito educativo: resolución de problemas aritméticos de nivel escolar con cadena de pensamiento, con un rendimiento medido de 36/40 en la muestra reportada de GSM8K.
- Generación de texto conversacional en local: el formato chat con plantilla Jinja permite integrarlo en interfaces de chat autoalojadas sin dependencia de servicios en la nube.
- Reproducción de benchmarks con presupuesto de tokens ajustado: el modelo generó una media de 303,1 tokens por problema frente a 319,4 del original, lo que resulta útil en escenarios donde el coste por token generado es determinante.
- Investigación sobre ajuste de escalas post-cuantización: el método de multiplicar escalas FP16 por un escalar sin tocar los códigos ternarios es replicable sobre otros checkpoints PTQ1_0.

## Benchmarks y rendimiento

Evaluación sobre 40 problemas de test de GSM8K seleccionados aleatoriamente (semilla 301126 de Python), en una A100 SXM4 de 40 GB en Lambda Cloud, decodificación greedy con thinking activado, límite de 1.024 tokens generados y cuatro peticiones concurrentes. El tiempo es de pared para el conjunto completo tras un calentamiento.

| Variante | Aciertos / 40 | Tokens generados (media) | Límite de tokens alcanzado | Tiempo total |
|---|---:|---:|---:|---:|
| Bonsai original | 34 | 319,4 | 5 | 87,7 s |
| Control de una pasada, escala 0,875 | 35 | 320,7 | 4 | 87,7 s |
| Loop4, escala de repetición 0,125 | 36 | 303,1 | 3 | 90,0 s |

Perplejidad de calibración: 3,7793 para el original, 3,6933 para el control y 3,8966 para Loop4. Los dos problemas adicionales resueltos respecto al original eran casos en los que el original agotó el límite de tokens. El autor señala que la ventaja de un problema sobre el control calibrado requiere validación en una muestra mayor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,3 GB solo para los pesos; con overhead de contexto y estado recurrente, se recomienda un mínimo de 8 GB.
- GPU recomendadas: A100 SXM4 40 GB (configuración evaluada por el autor); cualquier GPU con soporte CUDA 12.8 y al menos 8 GB de VRAM.
- GPU de consumo: cabe en RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090, siempre que se use el build de llama.cpp con soporte PTQ1_0.
- Opciones de despliegue: `llama-server` del build PrismML de llama.cpp (release prism-b12232-f702476, Linux x64 CUDA 12.8). No se documenta compatibilidad con vLLM, TGI, Ollama ni otras herramientas.
- Latencia y throughput: 90,0 s para 40 problemas con cuatro peticiones concurrentes en A100, equivalente a aproximadamente 2,25 s por problema y unas 0,44 peticiones por segundo en esa configuración.
- Comando de descarga: `hf download AtomicChat/Ternary-Bonsai-2.5-27B-Loop4-GGUF Ternary-Bonsai-2.5-27B-Loop4-PTQ1_0.gguf --local-dir .`

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (40 problemas) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Ternary Bonsai 2.5 27B Loop4 (este) | 28,4 mil millones | No disponible | 36/40 | Apache 2.0 | GGUF ternario |
| Ternary Bonsai 2.5 27B original | 28,4 mil millones | No disponible | 34/40 | Apache 2.0 | GGUF ternario |
| Control de una pasada (escala 0,875) | 28,4 mil millones | No disponible | 35/40 | Apache 2.0 | GGUF ternario |

No se dispone de datos de benchmarks frente a modelos de otros autores en la información proporcionada, por lo que no se incluyen comparaciones con alternativas externas.

## Limitaciones y advertencias

- La evaluación se limita a 40 problemas de GSM8K; la mejora de un solo problema sobre el control calibrado no es estadísticamente significativa y el propio autor recomienda ampliar la muestra.
- Solo se ha evaluado la configuración de texto en CUDA con el build de PrismML; no hay datos de rendimiento en CPU, Metal u otras plataformas.
- El modelo es experimental y no se documentan sesgos conocidos, tasas de alucinación ni comportamiento multilingüe.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas.
- La cuantización ternaria implica una pérdida de precisión significativa frente a FP16; la perplejidad de calibración de Loop4 (3,8966) es peor que la del original (3,7793).
- Requiere un build específico de llama.cpp (PrismML) con soporte del formato PTQ1_0; no funciona con versiones estándar del motor ni con otras herramientas de inferencia.
- Aunque la licencia es Apache 2.0, el modelo base conserva su propio LICENSE y NOTICE, que acompañan a los pesos y deben revisarse antes de un uso comercial.
- El tiempo de inferencia es ligeramente superior al del original (90,0 s frente a 87,7 s para el mismo conjunto), por lo que la mejora de calidad tiene un coste en latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Loop4-GGUF
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Revisión del checkpoint base utilizada: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf
- Build de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12232-f702476
- Dataset GSM8K (código y particiones): https://github.com/openai/grade-school-math/tree/3101c7d5072418e28b9008a6636bde82a006892c
