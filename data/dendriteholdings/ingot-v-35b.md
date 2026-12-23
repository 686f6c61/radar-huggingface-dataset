# dendriteholdings/Ingot-V-35B

## Resumen

Ingot-V-35B es un modelo de lenguaje en formato GGUF publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo (Qwen/Qwen4-35B-A3B) y el validador premia la copia que más se aproxima a él. El modelo no es un entrenamiento nuevo: los pesos son el envío del minero byte a byte, con la misma disposición y tokenizador que dendriteholdings/Ingot-genesis-35B-10GB.

El interés es doble. Por un lado, documenta un método de evaluación de cuantizaciones basado en la divergencia KL entre las distribuciones de siguiente token del profesor en BF16 y las del modelo cuantizado, con un valor de 0,12632 frente al 0,13739 del "rey" al que batió en la misma evaluación. Por otro, exige un fork específico de llama.cpp (DendriteLabs) en un commit concreto, por lo que no es un GGUF estándar ejecutable con llama.cpp de serie.

El repositorio ocupa 17,8 GB y los metadatos del Hub declaran 55.518.065.792 parámetros de pesos completos, aunque la nomenclatura del modelo base (35B-A3B) apunta a una arquitectura MoE con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos. No hay información disponible sobre licencia, idiomas ni benchmarks de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen/Qwen4-35B-A3B; detalles de capas y número de expertos no disponibles) |
| Parametros totales | 55.518.065.792 según metadatos del Hub; ~35B según la nomenclatura del modelo base (discrepancia no resuelta) |
| Parametros activos | ~3B (inferido del sufijo A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (esquema de cuantización concreto no disponible; el repo ocupa 17,8 GB) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo `Ingot-V-35B.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del profesor Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos según la convención de nombres del base model. No se ha realizado entrenamiento adicional: el proceso consiste en cuantizar el profesor y seleccionar la cuantización cuya distribución de siguiente token se mantiene más próxima a la del profesor en BF16, medida como KL(teacher ‖ model) por token de respuesta, agregada por dominio ponderando por la cuota de muestras de cada dominio.

La evaluación ganadora reporta una KL de 0,12632 frente a 0,13739 de la cuantización que ostentaba el título en la misma evaluación. La model card no detalla el número de tokens de calibración, la composición del dataset de evaluación, ni si hubo ajuste fino, RLHF o DPO; todo apunta a que no existe entrenamiento posterior a la cuantización. La innovación técnica relevante es de infraestructura: el GGUF requiere el fork de DendriteLabs de llama.cpp (a su vez fork de PrismML) en el commit `40e2018`, y admite decodificación especulativa con `--spec-type ngram-mod`.

## Capacidades

- Generación de texto conversacional en formato GGUF, con plantilla Jinja (`--jinja`) para chat.
- Razonamiento y conocimiento general heredados del profesor Qwen4-35B-A3B, aunque no cuantificados en ninguna evaluación publicada en la model card.
- Capacidad multimodal opcional: admite entrada de imagen añadiendo un proyector (`mmproj`) del repositorio Ingot-genesis-35B-Q2, en versiones Q8_0 o BF16. La calidad de imagen no está probada, ya que el proyector se creó para genesis y la evaluación de Ingot solo cubre texto.
- Decodificación especulativa mediante n-gramas (`--spec-type ngram-mod`) en el fork de llama.cpp.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de métodos de cuantización: el modelo sirve como referencia reproducible para comparar estrategias de cuantización frente a un profesor BF16 usando la métrica KL por token de respuesta, replicando el protocolo de la subred Ingot.
- Investigación en subredes de Bittensor: permite estudiar cómo se alinean los incentivos de los mineros con la fidelidad de la cuantización y analizar la brecha entre cuantizaciones ganadoras y perdedoras (0,12632 frente a 0,13739 de KL).
- Despliegue local de un MoE de ~35B en hardware de consumo: al ser un GGUF de 17,8 GB con ~3B parámetros activos, es viable en GPUs de 24 GB con `llama-server` y el fork de DendriteLabs, siempre que se acepte la dependencia de un commit concreto.
- Servidor de chat compatible con endpoints: la etiqueta `endpoints_compatible` y el uso de `llama-server` con `--jinja` permiten exponerlo como API de generación de texto en entornos internos.
- Experimentos de decodificación especulativa: el soporte de `--spec-type ngram-mod` lo hace útil para medir ganancias de throughput en cargas de texto repetitivo o con estructura predecible.
- Pruebas de integración multimodal: combinándolo con el proyector `Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf` se puede validar el pipeline de visión en llama.cpp, aunque la calidad no esté garantizada.
- Referencia para auditoría de pesos: al ser el envío del minero byte a byte, sirve para verificar la trazabilidad entre la submission `2b2f3433-ae98-408a-8b8a-d31effde4213` y los pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la divergencia KL frente al profesor:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ model), evaluación ganadora | 0,12632 |
| KL del "rey" al que batió, misma evaluación | 0,13739 |

No hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra tarea de capacidad.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 17,8 GB, por lo que la inferencia completa requiere aproximadamente 18-20 GB de VRAM con `-ngl 99` y margen para la caché KV; el tamaño exacto de la caché depende de la longitud de contexto, que no está documentada.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga completa; A100 40/80 GB, H100 o L40S para mayor contexto y concurrencia.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o superiores; en GPUs de 16 GB requeriría descarga parcial de capas a CPU, con la penalización de latencia correspondiente.
- Opciones de despliegue: exclusivamente el fork de DendriteLabs de llama.cpp en el commit `40e2018` (`llama-server -m Ingot-V-35B.gguf -ngl 99 -fa on --jinja --spec-type ngram-mod`). llama.cpp estándar no lo ejecuta; no hay soporte documentado para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles. El modo especulativo `ngram-mod` está soportado, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-V-35B | ~35B totales / ~3B activos (metadatos: 55,5B) | No disponible | KL 0,12632 frente al profesor | No disponible | GGUF en HF, requiere fork de llama.cpp |
| Qwen/Qwen4-35B-A3B (profesor) | ~35B totales / ~3B activos | No disponible | Referencia BF16 | No disponible | Repositorio oficial de Qwen |
| Ingot-genesis-35B-10GB | No disponible | No disponible | No disponible | No disponible | GGUF en HF, mismo ecosistema Dendrite |
| Ingot-genesis-35B-Q2 | No disponible | No disponible | No disponible | No disponible | GGUF en HF, incluye proyector multimodal |

La comparación con alternativas fuera del ecosistema Ingot (por ejemplo, otros MoE cuantizados de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue en producción.
- Dependencia de un fork y un commit concreto de llama.cpp (`40e2018`): llama.cpp estándar no ejecuta el archivo, lo que complica el mantenimiento y la actualización del stack.
- Discrepancia en el recuento de parámetros: los metadatos del Hub declaran 55,5B parámetros de pesos completos frente a los ~35B que sugiere el nombre del modelo base; no hay explicación en la model card.
- La evaluación se limita a la fidelidad frente al profesor (KL), no a capacidades: no hay evidencia publicada de rendimiento en tareas como código, matemáticas o razonamiento.
- La calidad multimodal es desconocida: el proyector de visión procede de otro modelo (genesis) y no fue evaluado con estos pesos.
- Riesgo de alucinación y sesgos: no evaluados ni documentados; al ser una cuantización de un modelo conversacional, hereda los sesgos del profesor sin análisis publicado.
- Idiomas y longitud de contexto no documentados, lo que impide planificar despliegues multilingües o de contexto largo.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creación posterior a la fecha actual del sistema, lo que sugiere un artefacto muy reciente o de procedencia a verificar.
- El modelo es un espejo de un envío de minero: no hay garantía de mantenimiento, soporte ni corrección de errores por parte de dendriteholdings.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-V-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia de formato y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-10GB
- Repositorio con el proyector de visión: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
