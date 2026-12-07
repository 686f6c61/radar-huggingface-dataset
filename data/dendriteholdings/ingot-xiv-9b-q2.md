# dendriteholdings/Ingot-XIV-9B-Q2

## Resumen

Ingot-XIV-9B-Q2 es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, una subnet de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se aproxima a él. El modelo parte de prism-ml/Ternary-Bonsai-2-9B-gguf, un modelo ternario de Prism ML, y aplica un fine-tune sobre los pesos no ternarios para acercar la salida del modelo al profesor Qwen3.5-9B.

La relevancia del modelo es doble. Por un lado, demuestra un pipeline de cuantización competitiva a 1,75 y 2,125 bits por peso, con un KL de 0,07799 frente al profesor BF16, ligeramente mejor que el del modelo que venció en la misma evaluación (0,08080). Por otro, es un ejemplo de pesos derivados de una competición descentralizada: los pesos son la subida del minero, byte a byte, y el crédito se atribuye explícitamente al minero y a Prism ML.

El modelo está empaquetado en formato GGUF para llama.cpp, pero requiere un fork específico (DendriteLabs/llama.cpp en el commit 61c84bc) porque usa el layout, tokenizer y rotación de Hadamard de Ingot-genesis-9B-Q2. No funciona con llama.cpp estándar. La licencia y los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ternary-Bonsai-2-9B), pesos ternarios con escalas fp16 por bloque de 128 pesos |
| Parámetros totales | 8.953.803.264 (aproximadamente 9B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | PTQ1_0 a 1,75 bits por peso (2,00 GB); PQ2_0 a 2,125 bits por peso en contenedor de 2 bits (2,42 GB); ambos contienen los mismos pesos ternarios |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (Ingot-XIV-9B-PTQ1_0.gguf, Ingot-XIV-9B-PQ2_0.gguf); también disponible como pack MLX de 2 bits para Apple Silicon |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 9B parámetros cuyos pesos se representan en formato ternario: cada bloque de 128 pesos conserva sus códigos ternarios y una escala fp16, de modo que cada peso decodifica a un valor discreto. Esta representación proviene de Ternary-Bonsai-2-9B de Prism ML. Sobre esa base, el minero de Ingot reajustó el resto de los pesos (los no ternarios) para acercar la distribución de salida del modelo a la del profesor Qwen3.5-9B, manteniendo intactos los códigos ternarios originales.

El entrenamiento se enmarca en la competición Ingot de Bittensor: los mineros cuantizan un profesor fijo y el validador mide la divergencia KL entre las distribuciones de siguiente token del modelo y del profesor BF16 sobre los tokens de respuesta de cada dominio, ponderando por la cuota de muestras de cada dominio. La submission ganadora (hotkey 5FbG6oBdxE1sFVQPSMrimyJJKVf5gcz7xQZaz4y4xs9joQSs, uid 62) obtuvo un KL de 0,07799 frente al 0,08080 del modelo que venció en la misma evaluación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

Una innovación técnica destacable es el repack sin pérdida: el archivo PTQ1_0 de 1,75 bits por peso es un reempaquetado del archivo PQ2_0 del minero en el formato PTQ1_0 de Prism, y el mismo repack aplicado al archivo PQ2_0 de Bonsai 2 reproduce byte a byte el PTQ1_0 publicado por Prism. El archivo de 2 bits decodifica más rápido en GPU; el de 1,75 bits ocupa menos espacio.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (text-generation) y la etiqueta conversational.
- Cuantización ternaria extrema: inferencia a 1,75 o 2,125 bits por peso, con un tamaño de archivo de 2,00 o 2,42 GB respectivamente.
- Soporte de entrada de imágenes mediante la torre de visión de Ternary-Bonsai-2-9B añadida como proyector (mmproj Q8_0 o BF16); la calidad de imagen no está probada y el modelo fue evaluado solo en texto.
- Ejecución en llama.cpp mediante el fork de DendriteLabs, con soporte de `--jinja` para plantillas de chat.
- Disponibilidad de un pack MLX de 2 bits para Apple Silicon.
- No se dispone de información sobre tool calling, function calling, razonamiento multi-paso, modo thinking ni capacidades multilingües específicas.

## Casos de uso

- Despliegue en hardware con memoria muy limitada: con 2,00 GB en el archivo PTQ1_0, el modelo cabe en GPUs de gama baja, iGPU y dispositivos Apple Silicon, lo que permite servir un modelo de 9B en entornos donde un modelo de 9B en fp16 (unos 18 GB) no cabría.
- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar la degradación de un modelo de 9B a 1,75 bits por peso, con una métrica KL publicada frente al profesor BF16.
- Evaluación de pipelines de Bittensor e Ingot: permite reproducir la evaluación del validador y comparar submissions, ya que el modelo card documenta el hotkey, el uid y el identificador de la submission ganadora.
- Prototipado de asistentes conversacionales en local: la etiqueta conversational y el soporte de `--jinja` en llama-server permiten montar un chat multi-turno sin conexión a servicios externos.
- Pruebas de inferencia multimodal con presupuesto de memoria reducido: añadiendo el proyector mmproj Q8_0 de Ternary-Bonsai-2-9B se puede experimentar con entrada de imágenes, asumiendo que la calidad no está validada.
- Desarrollo y validación de forks de llama.cpp: el modelo requiere el commit 61c84bc de DendriteLabs/llama.cpp, por lo que es útil como caso de prueba para verificar la compatibilidad de layouts, tokenizer y rotación de Hadamard en implementaciones derivadas.
- Experimentación en Apple Silicon: el pack MLX de 2 bits permite probar el modelo en Macs con memoria unificada, sin depender de CUDA.

## Benchmarks y rendimiento

El único dato de rendimiento publicado es la divergencia KL frente al profesor BF16, medida por token de respuesta y ponderada por dominio:

| Modelo | KL (menor es mejor) |
|---|---|
| Ingot-XIV-9B-Q2 (esta submission, en su evaluación ganadora) | 0,07799 |
| Modelo que venció en la misma evaluación | 0,08080 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,00 GB para el archivo PTQ1_0 (1,75 bits por peso) y 2,42 GB para el archivo PQ2_0 (2,125 bits por peso), más el overhead de contexto y del runtime de llama.cpp.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 3-4 GB de VRAM libre debería poder cargar el modelo, incluidas GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con 4 GB o más de VRAM, aunque el dato no está confirmado en la model card.
- Opciones de despliegue: llama.cpp mediante el fork DendriteLabs/llama.cpp en el commit 61c84bc9aed0f84a59abdedf13bc964fef36b22b, compilado con `-DGGML_CUDA=ON`. llama.cpp estándar no ejecuta el modelo. Para Apple Silicon existe el pack MLX de 2 bits en dendriteholdings/Ingot-XIV-9B-MLX-2bit. No se mencionan vLLM, TGI ni Ollama.
- Comando de referencia: `build/bin/llama-server -m Ingot-XIV-9B-PQ2_0.gguf -ngl 99 -fa on --jinja`.
- Latencia y throughput estimados: no disponibles. La model card indica únicamente que el archivo de 2 bits decodifica más rápido en GPU que el de 1,75 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | KL frente a profesor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ingot-XIV-9B-Q2 | 8,95B | no disponible | 1,75 y 2,125 bits por peso | 0,07799 | no disponible | GGUF (fork de llama.cpp) y MLX 2 bits |
| Ternary-Bonsai-2-9B (Prism ML) | aproximadamente 9B | no disponible | ternaria (PQ2_0, PTQ1_0) | no disponible | no disponible | GGUF en prism-ml |
| Qwen3.5-9B (profesor) | aproximadamente 9B | no disponible | BF16 | referencia (KL 0) | no disponible | no disponible en la información |

La comparativa se limita a los modelos mencionados en la model card. No se dispone de datos de benchmarks estándar ni de otros modelos ternarios comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp (DendriteLabs, commit 61c84bc); llama.cpp estándar no ejecuta el modelo, lo que complica el despliegue en producción y la actualización del runtime.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. La cadena de derivación (Ternary-Bonsai-2-9B de Prism ML, fine-tune del minero) puede imponer restricciones adicionales no documentadas.
- Idiomas soportados no disponibles: no hay información sobre cobertura multilingüe ni sobre posibles degradaciones en idiomas distintos del inglés.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificación empírica.
- Riesgo de alucinación: no cuantificado. La cuantización ternaria a 1,75-2,125 bits por peso implica una pérdida de fidelidad frente al profesor (KL de 0,07799), que puede manifestarse en errores factuales y degradación de razonamiento.
- La calidad multimodal no está probada: el proyector de visión pertenece a Ternary-Bonsai-2-9B y fue creado para genesis, no para los pesos de este modelo; Ingot evalúa solo el modelo de texto.
- Procedencia de competición: los pesos son la subida de un minero anónimo (hotkey y uid documentados), sin model card propia detallada ni garantías de reproducibilidad del entrenamiento.
- Sin datos de benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que la calidad en tareas concretas no se puede contrastar.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XIV-9B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Pack MLX de 2 bits: https://huggingface.co/dendriteholdings/Ingot-XIV-9B-MLX-2bit
- Modelo genesis (layout y tokenizer de referencia): https://huggingface.co/dendriteholdings/Ingot-genesis-9B-Q2
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/61c84bc9aed0f84a59abdedf13bc964fef36b22b
- Proyector de visión Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-mmproj-BF16.gguf
