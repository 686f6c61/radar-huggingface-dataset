# dendriteholdings/Ingot-XIX-9B-Q2

## Resumen

Ingot-XIX-9B-Q2 es un modelo de lenguaje de 8.953.803.264 parámetros publicado por dendriteholdings como espejo público del modelo ganador de Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se le aproxima. El modelo parte de Prism ML Ternary Bonsai 2 9B y conserva sus códigos ternarios, pero el resto de los pesos han sido reajustados por el minero para acercar la distribución de salida a la de Qwen3.5-9B, que actúa como profesor de referencia.

La relevancia del modelo es doble. Por un lado, demuestra una técnica de compresión extrema: los pesos se empaquetan a 1,75 bits por peso (2,00 GB) o a 2,125 bits por peso en un contenedor de 2 bits (2,42 GB), manteniendo el mismo contenido ternario. Por otro, documenta un proceso de optimización guiado por divergencia KL contra el profesor, con un resultado declarado de 0,06176 frente a 0,06402 del modelo que desplazó.

El modelo es de generación de texto, está orientado a conversación y se distribuye en formato GGUF para llama.cpp. No requiere el llama.cpp estándar: necesita el fork de DendriteLabs de PrismML en un commit concreto. Existe además un empaquetado MLX para Apple Silicon. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (derivada de Prism ML Ternary Bonsai 2 9B); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 a 1,75 bits por peso (2,00 GB); PQ2_0 a 2,125 bits por peso en contenedor de 2 bits (2,42 GB); ambos con los mismos pesos ternarios |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); existe un pack MLX de 2 bits para Apple Silicon |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint ternario Ternary Bonsai 2 9B de Prism ML. Conserva los códigos ternarios originales y reajusta el resto de los pesos mediante un proceso de destilación hacia Qwen3.5-9B, el profesor fijo del subnet. El criterio de selección es la divergencia KL entre las distribuciones del siguiente token del modelo y las del profesor en BF16, promediada por dominio y ponderada por la proporción de muestras de cada uno. El modelo ganador reporta KL de 0,06176 frente a 0,06402 del modelo que venció en la misma evaluación.

El empaquetado PTQ1_0 es un reempaquetado sin pérdida del archivo del minero: cada bloque de 128 pesos conserva sus códigos y su escala fp16, de modo que cada peso decodifica al mismo valor. El autor indica que el mismo reempaquetado aplicado al archivo PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism. El archivo de 1,75 bits ocupa menos, mientras que el de 2 bits decodifica más rápido en GPU. La model card menciona el uso de una rotación de Hadamard en el layout, heredada de Ingot-genesis-9B-Q2.

## Capacidades

- Generación de texto conversacional en un solo turno y multi-turno.
- Razonamiento y respuesta a instrucciones, heredados del alineamiento del modelo base.
- Capacidad de visión opcional: requiere añadir el torre de visión de Ternary-Bonsai-2-9B como proyector (mmproj en Q8_0 o BF16); la calidad de imagen no está evaluada para estos pesos.
- Soporte de plantillas de chat vía `--jinja` en llama-server.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en hardware con VRAM muy limitada: con 2,00 GB en PTQ1_0 o 2,42 GB en PQ2_0, el modelo cabe en GPUs de consumo de gama baja y en sistemas integrados, lo que permite ejecutar un modelo de casi 9.000 millones de parámetros donde un checkpoint BF16 no cabría.
- Investigación sobre cuantización ternaria: sirve como caso de estudio reproducible de destilación guiada por KL y de comparación entre empaquetados PTQ1_0 y PQ2_0 sobre los mismos pesos.
- Evaluación de subnets de Bittensor: permite auditar el resultado de Ingot comparando la fidelidad al profesor declarada con mediciones propias.
- Prototipado de asistentes conversacionales en local: con llama-server y `--jinja` se puede levantar una API compatible con OpenAI sin infraestructura de GPU dedicada.
- Pruebas de pipelines con llama.cpp modificado: útil para validar el fork de DendriteLabs y el commit concreto de evaluación antes de adoptarlo en producción.
- Experimentos multimodales ligeros: añadiendo el mmproj de Bonsai 2 se puede explorar entrada de imagen, asumiendo que la calidad no está garantizada.
- Inferencia en Apple Silicon: el pack MLX de 2 bits permite ejecutar el modelo en Macs con memoria unificada.

## Benchmarks y rendimiento

| Metrica | Ingot-XIX-9B-Q2 | Modelo al que desplazó |
|---|---|---|
| KL(profesor ‖ modelo) en la evaluación ganadora | 0,06176 | 0,06402 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada es la divergencia KL frente al profesor Qwen3.5-9B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB con PTQ1_0 y 2,4 GB con PQ2_0 para los pesos; hay que sumar la caché KV, cuyo tamaño depende de la longitud de contexto (no declarada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para contexto corto; el autor documenta compilación con `-DGGML_CUDA=ON` y `-ngl 99`.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja con suficiencia de VRAM; también en Apple Silicon vía el pack MLX.
- Opciones de despliegue: llama-server del fork DendriteLabs de llama.cpp en el commit `40e2018`; llama.cpp estándar no lo ejecuta. Para Apple Silicon, pack MLX.
- Latencia y throughput: no disponibles. El autor señala que el archivo de 2 bits decodifica más rápido en GPU que el de 1,75 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ingot-XIX-9B-Q2 | 8,95 B | no disponible | no disponible | GGUF, MLX | Requiere fork de llama.cpp; KL 0,06176 |
| prism-ml/Ternary-Bonsai-2-9B | 9 B (aproximado) | no disponible | no disponible | GGUF | Modelo base ternario; profesor de referencia del subnet |
| Qwen3.5-9B | 9 B (aproximado) | no disponible | no disponible | no disponible | Profesor usado para el cálculo de KL; no se dispone de sus especificaciones en la información proporcionada |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede confirmar el uso comercial.
- Requiere un fork específico de llama.cpp en un commit concreto; el llama.cpp estándar no carga el modelo. Esto complica el mantenimiento y la actualización.
- Los pesos son ternarios con escalas fp16 por bloque; la fidelidad al profesor es buena en KL, pero no equivale a la calidad del modelo BF16 original en todas las tareas.
- La torre de visión disponible fue entrenada para Ingot-genesis-9B-Q2, no para estos pesos, y la calidad de imagen no está evaluada.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe.
- El modelo proviene de un proceso competitivo de cuantización; conviene validar su comportamiento en el dominio objetivo antes de usarlo en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso.
- La fecha de creación del repositorio es 2026-12-08, posterior a la mayoría de referencias del ecosistema; verificar la vigencia del commit del fork antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XIX-9B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Pack MLX: https://huggingface.co/dendriteholdings/Ingot-XIX-9B-MLX-2bit
- Layout de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-9B-Q2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector de visión Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-BF16.gguf
