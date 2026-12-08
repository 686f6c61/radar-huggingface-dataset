# dendriteholdings/Ingot-XVII-9B-Q2

## Resumen

Ingot-XVII-9B-Q2 es un modelo de generación de texto de aproximadamente 8.950 millones de parámetros publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que se mantiene más próxima a él. El modelo parte de Ternary Bonsai 2 9B de Prism ML y conserva sus códigos ternarios, mientras que el resto de los pesos han sido reajustados por el minero para acercar la distribución de salida a la del profesor Qwen3.5-9B.

La relevancia del modelo es doble. Por un lado, es un ejemplo de cuantización extrema llevada al límite: los pesos se almacenan a 1,75 y 2,125 bits por peso, con ficheros de 2,00 GB y 2,42 GB respectivamente, lo que permite ejecutar un modelo de casi 9B en hardware muy modesto. Por otro lado, ilustra un mecanismo de evaluación poco habitual basado en divergencia KL frente a un profesor, en lugar de benchmarks convencionales.

El modelo se distribuye únicamente en formato GGUF y requiere un fork específico de llama.cpp (el fork de Dendrite de PrismML llama.cpp) en el commit con el que fue evaluado; llama.cpp estándar no lo ejecuta. No se dispone de información sobre licencia ni sobre idiomas soportados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ternary Bonsai 2 9B; pesos ternarios con rotación Hadamard) |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | PTQ1_0 (1,75 bits por peso) y PQ2_0 (2,125 bits por peso, mismos pesos ternarios en contenedor de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); también existe un pack MLX de 2 bits en otro repositorio |

## Arquitectura y entrenamiento

El modelo es un fine-tune del profesor cuantizado Ternary Bonsai 2 9B de Prism ML. La arquitectura subyacente es un transformer con pesos ternarios: cada bloque de 128 pesos conserva sus códigos ternarios y una escala fp16, de modo que cada peso decodifica a uno de tres valores posibles escalados. El fichero PTQ1_0 es un reempaquetado sin pérdida del fichero PQ2_0 del minero en el formato de Prism, y el mismo reempaquetado aplicado al fichero PQ2_0 original de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism, lo que confirma la consistencia del procedimiento.

El entrenamiento consiste en un reajuste de los pesos no ternarios por parte del minero para acercar el modelo al profesor Qwen3.5-9B, manteniendo fijos los códigos ternarios. La métrica de selección es la divergencia KL por token de respuesta entre las distribuciones del siguiente token del modelo y las del profesor en BF16, promediada sobre los tokens de respuesta de cada dominio y ponderada por la cuota de muestras de cada dominio. El modelo ganador obtuvo una KL de 0,06968 frente a 0,07196 del modelo que destronó en la misma evaluación. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta multi-turno, heredados de la base Ternary Bonsai 2 9B y del ajuste hacia Qwen3.5-9B.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Entrada de imágenes opcional: requiere añadir el tower de visión de Ternary Bonsai 2 9B como proyector (`Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf` o `Ternary-Bonsai-2-9B-mmproj-BF16.gguf`), aunque la calidad de imagen no está evaluada y el proyector fue creado para el modelo genesis, no para estos pesos.
- Compatibilidad con endpoints según la etiqueta `endpoints_compatible`.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, capacidades multilingües específicas ni modo de razonamiento explícito.

## Casos de uso

- Despliegue en hardware de gama baja: con 2,00 GB en PTQ1_0 o 2,42 GB en PQ2_0, el modelo cabe en GPUs consumer con 4 GB o menos de VRAM y en sistemas con poca memoria unificada, lo que permite servir un modelo de casi 9B en entornos donde uno en BF16 sería inviable.
- Experimentación con cuantización ternaria: sirve como caso de estudio reproducible para investigar el impacto de 1,75-2,125 bits por peso en la calidad de salida, comparando las distribuciones frente al profesor mediante la métrica KL publicada.
- Evaluación de mecanismos de subredes Bittensor: el modelo es un artefacto verificable de una submission de Ingot, útil para quienes investigan incentivos, validación por KL y reproducibilidad de pesos en subredes.
- Asistente conversacional ligero en local: con la plantilla de chat habilitada vía `--jinja`, puede emplearse para prototipos de atención al cliente o asistentes de escritorio donde el coste de inferencia es crítico.
- Procesamiento por lotes de bajo coste: al ocupar tan poca memoria, es posible ejecutar varias instancias en paralelo en una sola GPU para tareas de clasificación, resumen o generación masiva donde la latencia no es el factor limitante.
- Pruebas de pipelines llama.cpp personalizados: útil para validar forks de llama.cpp (como el de Dendrite) y formatos GGUF no estándar antes de adoptarlos en producción.
- Prototipos multimodales: con el proyector de visión añadido, permite experimentar con entrada de imagen en un presupuesto de memoria mínimo, asumiendo que la calidad visual no está garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento publicado es la divergencia KL frente al profesor:

| Métrica | Ingot-XVII-9B-Q2 | Modelo destronado (misma evaluación) |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta | 0,06968 | 0,07196 |

Menor es mejor. La evaluación fue la de la ronda ganadora en Ingot y se calcula sobre los tokens de respuesta, ponderando los dominios por su cuota de muestras.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,0 GB para el fichero PTQ1_0 y 2,4 GB para el PQ2_0, más overhead de contexto y de la caché KV (no cuantificada en los datos disponibles).
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM para el modelo solo; el fichero PQ2_0 decodifica más rápido en GPU que el PTQ1_0 según la model card.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060). Con el proyector de visión añadido hay que sumar su tamaño.
- Opciones de despliegue: exclusivamente el fork de Dendrite de PrismML llama.cpp en el commit `61c84bc9aed0f84a59abdedf13bc964fef36b22b`, compilado con `-DGGML_CUDA=ON` para GPU. llama.cpp estándar no ejecuta el modelo. Para Apple Silicon existe un pack MLX de 2 bits en `dendriteholdings/Ingot-XVII-9B-MLX-2bit`. No se dispone de información sobre vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XVII-9B-Q2 | 8,95B | no disponible | 1,75 / 2,125 bits por peso (GGUF) | no disponible | Hugging Face, requiere fork de llama.cpp |
| prism-ml/Ternary-Bonsai-2-9B-gguf (profesor base) | ~9B | no disponible | ternaria (PQ2_0, PTQ1_0) | no disponible | Hugging Face, llama.cpp de Prism |
| dendriteholdings/Ingot-genesis-9B-Q2 | ~9B | no disponible | 2 bits (GGUF) | no disponible | Hugging Face, fork de Dendrite |
| Qwen3.5-9B (profesor de referencia) | ~9B | no disponible | BF16 y otras | no disponible | no disponible en la información proporcionada |

La comparación se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento comparables más allá de la KL frente al profesor.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp en un commit concreto; no funciona con llama.cpp estándar ni, presumiblemente, con la mayoría de herramientas de inferencia habituales.
- La licencia no está declarada en la información disponible, lo que impide confirmar si el uso comercial está permitido. Hay que contactar con el autor antes de usarlo en producción.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La cuantización a 1,75-2,125 bits por peso implica una pérdida de fidelidad respecto al profesor; la KL publicada (0,06968) cuantifica esa distancia, pero no se traduce directamente en métricas de calidad percibida.
- La calidad de la entrada de imagen no está evaluada: el proyector de visión fue creado para el modelo genesis y no para estos pesos.
- El modelo es una submission de un certamen de cuantización; su objetivo es acercarse al profesor, no superarlo, por lo que hereda las limitaciones del profesor Qwen3.5-9B.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que reduce la validación comunitaria disponible.
- No se dispone de información sobre la longitud de contexto efectiva, lo que limita la planificación de cargas con conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XVII-9B-Q2
- Modelo base (Ternary Bonsai 2 9B, Prism ML): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Proyector de visión Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-BF16.gguf
- Pack MLX de 2 bits: https://huggingface.co/dendriteholdings/Ingot-XVII-9B-MLX-2bit
- Modelo genesis de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-9B-Q2
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit con el que se evaluó: https://github.com/DendriteLabs/llama.cpp/commit/61c84bc9aed0f84a59abdedf13bc964fef36b22b
