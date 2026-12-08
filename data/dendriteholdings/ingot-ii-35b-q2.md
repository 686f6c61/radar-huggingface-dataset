# dendriteholdings/Ingot-II-35B-Q2

## Resumen

Ingot-II-35B-Q2 es un modelo de lenguaje en formato GGUF fruto de un ejercicio de cuantizacion competitiva. No se trata de un modelo entrenado desde cero, sino de una copia cuantizada del modelo base Qwen/Qwen4-35B-A3B, presentada por un minero de Ingot, un subnet de Bittensor en el que los participantes compiten por producir la cuantizacion que mas se aproxima al modelo profesor original en precision BF16. El ganador se selecciona midiendo la divergencia KL entre las distribuciones de siguiente token del profesor y las del candidato.

El modelo es relevante porque ilustra un paradigma de publicacion de pesos poco habitual: la calidad no se mide por benchmarks de tareas, sino por fidelidad distribucional al modelo de referencia. El autor reporta una KL de 0,24614 frente al profesor, mejor que la del modelo que ostentaba el titulo anteriormente (0,32215). El repositorio ocupa 18 GB y declara 55.518.065.792 parametros en safetensors, aunque el nombre comercial alude a "35B" y el modelo base es un MoE con aproximadamente 3B de parametros activos.

Un detalle critico es que el archivo no se ejecuta con llama.cpp estandar: requiere un fork especifico (DendriteLabs/llama.cpp) en un commit concreto, e incorpora una rotacion de Hadamard y un layout propios heredados de Ingot-genesis-35B-Q2. Esto limita seriamente su portabilidad fuera del ecosistema Ingot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture of Experts (heredada de Qwen/Qwen4-35B-A3B); cuantizacion con rotacion de Hadamard y layout propietario de Ingot |
| Parametros totales | 55.518.065.792 (segun safetensors); el nombre comercial indica "35B" |
| Parametros activos | Aproximadamente 3B (por el sufijo A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 / PQ2 (cuantizacion de 2 bits con rotacion Hadamard, formato propietario) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `Ingot-II-35B-PQ2_0.gguf`); repo de 18 GB |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado: es una cuantizacion del profesor Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos. La innovacion tecnica reside en el proceso de cuantizacion, no en el entrenamiento. El minero aplica una rotacion de Hadamard sobre los pesos y un layout binario especifico que permite comprimir a 2 bits manteniendo una divergencia KL baja respecto al profesor en BF16. La evaluacion de Ingot mide KL(profesor ‖ modelo) por token de respuesta, agregando por dominio y ponderando por la cuota de muestras de cada uno.

El resultado declarado es una KL de 0,24614 en la evaluacion ganadora, frente a 0,32215 del modelo que hasta entonces ocupaba el trono. No se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO, porque no las hay: el modelo hereda las capacidades del profesor y solo se optimiza la fidelidad de la distribucion de salida. El soporte de vision es indirecto: se puede acoplar el proyector multimodal de Ingot-genesis-35B-Q2, pero el autor advierte que fue creado para otro conjunto de pesos y que la calidad de imagen no esta probada.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y codigo en la medida en que el profesor los soporte (no verificado en esta ficha).
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Decodificacion especulativa con `--spec-type ngram-mod` en el fork de llama.cpp.
- Vision opcional acoplando el mmproj de Ingot-genesis-35B-Q2 (calidad no testeada).
- Capacidades multilingues: no documentadas en la model card.
- Tool calling y uso agentico: no documentados explicitamente; dependen del profesor y de la plantilla Jinja.

## Casos de uso

- Investigacion sobre cuantizacion extrema: util para estudiar como se degrada la distribucion de salida de un MoE al comprimirlo a 2 bits con rotacion de Hadamard, comparando la KL reportada con mediciones propias.
- Reproduccion de evaluaciones de Ingot: permite replicar el pipeline de validacion del subnet cargando el modelo con el fork y el commit indicados y calculando la KL frente al profesor.
- Despliegue en entornos con VRAM muy limitada: al ocupar 18 GB y ser un MoE de ~3B activos, puede correr en GPUs de consumo alto (24 GB) o incluso en configuraciones con offload parcial, siempre que se use el fork correcto.
- Experimentos de decodificacion especulativa: el flag `ngram-mod` habilita pruebas de aceleracion sobre un modelo ya comprimido, midiendo el impacto en latencia y fidelidad.
- Analisis de portabilidad de formatos GGUF propietarios: caso de estudio sobre los riesgos de depender de forks y commits fijos para cargar pesos.
- Docencia sobre ecosistemas descentralizados: ejemplo concreto de como un subnet de Bittensor produce y corona artefactos de cuantizacion, con metricas objetivas de fidelidad.

## Benchmarks y rendimiento

La model card solo publica la metrica de fidelidad de Ingot, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Ingot-II-35B-Q2 | Modelo coronado anterior |
|---|---|---|
| KL(profesor ‖ modelo), evaluacion ganadora | 0,24614 | 0,32215 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa aproximadamente 18 GB, por lo que la inferencia completa en GPU requiere en torno a 18-20 GB de VRAM, dependiendo de la longitud de contexto y del tamaño del KV cache.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100. En GPUs de 16 GB seria necesario offload parcial de capas a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con contexto moderado; en GPUs de 16 GB solo con offload.
- Opciones de despliegue: exclusivamente llama.cpp en el fork DendriteLabs en el commit `61c84bc`, con `-ngl 99 -fa on --jinja --spec-type ngram-mod`. llama.cpp estandar no lo ejecuta. No hay soporte documentado para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, el throughput deberia ser superior al de un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ingot-II-35B-Q2 | ~55,5B totales / ~3B activos | no disponible | GGUF propietario (PQ2) | no disponible | Requiere fork de llama.cpp; metrica KL 0,24614 |
| Ingot-genesis-35B-Q2 | mismo base | no disponible | GGUF propietario | no disponible | Modelo de referencia del layout y del mmproj; misma familia |
| Qwen/Qwen4-35B-A3B (profesor) | ~35B nominales / ~3B activos | no disponible | safetensors | no disponible | Modelo original en BF16; sirve de referencia de calidad |

La comparacion con modelos de la misma categoria fuera del ecosistema Ingot no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad muy limitada: solo funciona con el fork DendriteLabs/llama.cpp en el commit `61c84bc`; cualquier actualizacion del runtime puede romper la carga.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Verificar antes de cualquier despliegue en produccion.
- La cuantizacion a 2 bits introduce degradacion distribucional medible (KL 0,24614 frente al profesor); tareas sensibles a la precision pueden verse afectadas.
- La vision es experimental: el proyector mmproj fue creado para otro conjunto de pesos y el autor no garantiza calidad.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion puede amplificarlo en dominios poco representados.
- Idiomas soportados no documentados; no asumir cobertura multilingue sin evaluacion propia.
- Sin benchmarks de tareas publicados: no hay evidencia de rendimiento en MMLU, HumanEval u otras pruebas estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido, soporte comunitario practicamente inexistente.
- El nombre "35B" no coincide con los 55,5B parametros totales declarados en safetensors; conviene verificar el conteo real antes de dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-II-35B-Q2
- Modelo de referencia de layout y vision: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector multimodal Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp requerido: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/61c84bc9aed0f84a59abdedf13bc964fef36b22b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
