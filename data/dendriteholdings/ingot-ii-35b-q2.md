# dendriteholdings/Ingot-II-35B-Q2

## Resumen

Ingot-II-35B-Q2 es una cuantización en formato GGUF de tipo Q2 del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario dendriteholdings en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una copia cuantizada a baja precisión (Q2) que fue presentada a Ingot, una subred de Bittensor en la que los mineros compiten por producir la cuantización que mejor preserva el comportamiento del modelo profesor original en BF16. La versión publicada fue la ganadora de esa competición, con una divergencia KL de 0,34369 frente al profesor, mejor que la del modelo que ostentaba el título anterior (0,37488).

El modelo base declarado es Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, según la nomenclatura del identificador. Sin embargo, el recuento real de parámetros reportado en los safetensors es de 55.518.065.792, lo que sugiere que la cifra de 35B del nombre comercial no coincide con el total almacenado, probablemente por incluir componentes adicionales o por la propia convención de nombrado del modelo base. El repositorio ocupa 18,1 GB y contiene pesos en formato GGUF.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de cuantización extrema (Q2) evaluada mediante divergencia KL contra el profesor, una métrica más informativa que la perplejidad para medir la fidelidad de una cuantización; por otro, advierte de que el modelo requiere un fork específico de llama.cpp (el de DendriteLabs, basado en el de PrismML) y no funciona con llama.cpp estándar, lo que condiciona por completo su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) heredada de Qwen/Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (según safetensors); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B (según el sufijo A3B del modelo base); no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2 (denominación del archivo: PQ2_0); no se detallan esquemas intermedios |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo `Ingot-II-35B-PQ2_0.gguf`); requiere el fork de llama.cpp de DendriteLabs |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento. La arquitectura subyacente corresponde al modelo base Qwen/Qwen4-35B-A3B, descrito por su identificador como una mezcla de expertos con 35B de parámetros nominales y 3B activos, aunque el recuento real de pesos almacenados asciende a 55.518.065.792. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; toda esa información pertenece al modelo original de Qwen y no se reproduce aquí.

La innovación técnica relevante es el proceso de cuantización evaluado por Ingot. Los mineros de la subred reciben un profesor fijo en BF16 y compiten por producir la copia cuantizada que minimice la divergencia KL entre las distribuciones de siguiente token del profesor y de la copia, medida sobre los tokens de respuesta de cada dominio y ponderada por la proporción de muestras de cada dominio. El resultado ganador obtuvo KL = 0,34369 frente al profesor, frente a 0,37488 del modelo que ostentaba el título. El archivo GGUF conserva el layout, el tokenizador y la rotación de Hadamard del modelo dendriteholdings/Ingot-genesis-35B-Q2, pero los pesos son los subidos por el minero, byte a byte. La ejecución requiere el fork de llama.cpp de DendriteLabs en el commit `40e2018`, con soporte para `--spec-type ngram-mod` y atención flash.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio y el pipeline `text-generation`.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B; no se documentan evaluaciones específicas en esta ficha.
- Soporte de tool calling y function calling: no confirmado en la model card; depende de las capacidades del modelo base, no verificadas aquí.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Entrada de imágenes: posible únicamente si se añade el proyector multimodal del modelo genesis (`Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf` o `-BF16.gguf`); la model card advierte de que ese proyector se creó para genesis y no para estos pesos, y que la calidad de imagen no está probada.
- Modo thinking explícito: no documentado.

## Casos de uso

- Evaluación de técnicas de cuantización: el modelo sirve como referencia práctica para estudiar cómo se comporta una cuantización Q2 de un MoE grande medida por divergencia KL, y para comparar el enfoque de Ingot con métodos como GPTQ, AWQ o GGUF estándar.
- Investigación sobre subredes de Bittensor: permite reproducir el pipeline de Ingot, ejecutando el fork de DendriteLabs y verificando la métrica KL frente al profesor en BF16.
- Despliegue en entornos con VRAM muy limitada: al ser una cuantización Q2 de un MoE con ~3B activos, el modelo puede caber en GPUs de consumo con suficiente memoria para los 18,1 GB del archivo, aunque el rendimiento real no está documentado.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y el pipeline de generación de texto permiten usar el modelo en pruebas de diálogo multi-turno, siempre con el fork de llama.cpp y asumiendo la pérdida de calidad de una Q2.
- Experimentación multimodal controlada: añadiendo el proyector del modelo genesis se puede probar entrada de imágenes, sabiendo que la calidad no está garantizada y que Ingot solo evaluó el modelo de texto.
- Docencia y divulgación: como ejemplo de modelo derivado que no funciona con herramientas estándar, resulta útil para explicar la diferencia entre un modelo base, una cuantización y un fork de runtime.

## Benchmarks y rendimiento

La única métrica publicada es la divergencia KL frente al profesor en BF16, medida en la evaluación de Ingot:

| Metrica | Ingot-II-35B-Q2 (este modelo) | Modelo anterior (king) |
|---|---|---|
| KL(profesor ‖ modelo) | 0,34369 | 0,37488 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se deben inferir cifras de rendimiento a partir de la KL.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 18,1 GB para cargar el archivo GGUF completo, más overhead de contexto y de atención flash; con cuantización Q2 y ~3B activos, el consumo efectivo puede ser menor, pero no se documenta.
- GPU recomendadas: no disponibles en la model card. Por tamaño, una RTX 4090 (24 GB) podría alojar el archivo, aunque no hay confirmación del autor.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 24 GB o más, sin garantía documentada.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de DendriteLabs en el commit `40e2018`, compilado con `-DGGML_CUDA=ON`, ejecutando `llama-server` con `-ngl 99 -fa on --jinja --spec-type ngram-mod`. llama.cpp estándar no ejecuta este archivo, según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Ingot-II-35B-Q2 | 55,5B totales (nombre comercial 35B), ~3B activos | No disponible | No disponible | Fork DendriteLabs de llama.cpp | Cuantización Q2 ganadora de Ingot; KL 0,34369 |
| Ingot-genesis-35B-Q2 | No disponible | No disponible | No disponible | Fork DendriteLabs de llama.cpp | Mismo layout, tokenizador y rotación de Hadamard; sirve de base para el proyector multimodal |
| Qwen/Qwen4-35B-A3B (profesor) | 35B nominales, ~3B activos | No disponible | No disponible | Frameworks estándar de Qwen | Modelo base en BF16; referencia de calidad |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- La cuantización Q2 introduce pérdida de fidelidad respecto al profesor; la KL de 0,34369 es la mejor de la competición, pero sigue siendo una divergencia no nula y puede degradar tareas sensibles.
- El modelo no funciona con llama.cpp estándar: requiere el fork de DendriteLabs en un commit concreto, lo que limita la portabilidad y añade riesgo de mantenimiento.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial; hay que remitirse a la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Los idiomas soportados no están documentados; no se debe asumir cobertura multilingüe sin verificación.
- La entrada de imágenes depende de un proyector creado para otro modelo (genesis) y no fue evaluada por Ingot; la calidad es incierta.
- No hay benchmarks estándar publicados, ni datos de sesgos, alucinación o robustez.
- El modelo es un espejo público de una submission de un minero; el crédito y la responsabilidad sobre los pesos recaen en el minero, no en el publicador del espejo.
- El recuento real de parámetros (55,5B) difiere del nombre comercial (35B), lo que puede confundir en el dimensionamiento de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-II-35B-Q2
- Modelo genesis (layout, tokenizador y proyector multimodal): https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector multimodal Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación de Ingot: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
