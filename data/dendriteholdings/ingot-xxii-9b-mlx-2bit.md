# dendriteholdings/Ingot-XXII-9B-MLX-2bit

## Resumen

Ingot-XXII-9B-MLX-2bit es un modelo de generación de texto de 9.410.903.280 parámetros (aproximadamente 9,4 mil millones) derivado de Prism ML Ternary Bonsai 2 9B, un modelo de pesos ternarios. Lo publica el usuario dendriteholdings como espejo público de una variante ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que más se aproxima a él. El modelo base original es prism-ml/Ternary-Bonsai-2-9B-mlx-2bit, sobre el que el minero ha reajustado los pesos no ternarios para acercarse al profesor Qwen3.5-9B.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantización extrema a 2 bits (2,25 bits por peso en promedio) manteniendo códigos ternarios y escalas fp16 por bloque de 128 pesos. Por otro, expone un mecanismo de competición descentralizada (Bittensor) como método de selección de artefactos de cuantización, con una métrica objetiva de fidelidad (divergencia KL frente al profesor en BF16) en lugar de benchmarks convencionales.

El paquete está pensado para Apple Silicon mediante MLX y requiere un cargador específico (MTPLX), ya que emplea el layout propietario `prism_hadamard_qwen35` que mlx-lm no reconoce. El repositorio ocupa 3,5 GB y contiene un único archivo `model.safetensors` de 3,46 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (herencia Qwen3.5, layout `prism_hadamard_qwen35` con transformada de Hadamard); pesos ternarios con escala y sesgo fp16 por bloque de 128 |
| Parámetros totales | 9.410.903.280 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2 bits (códigos ternarios, 2,25 bits por peso con escala fp16 y sesgo por cada 128 pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX affine 2-bit); existe una variante GGUF gemela en dendriteholdings/Ingot-XXII-9B-Q2 |
| Tamaño del repositorio | 3,5 GB (model.safetensors: 3,46 GB) |
| Librería | mlx |
| Modelo base | prism-ml/Ternary-Bonsai-2-9B-mlx-2bit (finetune) |
| Hardware objetivo | Apple Silicon |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B y aplica sobre ella el esquema de cuantización ternaria de Prism ML: cada bloque de 128 pesos conserva sus códigos ternarios y una escala fp16, de modo que cada peso decodifica al mismo valor numérico que emplea el kernel GGUF del modelo gemelo. La conversión a MLX se describe como sin pérdida: los pesos se representan como valores affine 2-bit con escala d y sesgo −d. El paquete incluye la torre de visión, la configuración, el tokenizador y los vectores de signo de Hadamard de Prism, que la competición no modifica.

El entrenamiento relevante aquí es el reajuste realizado por el minero sobre los pesos no ternarios para acercar la distribución de salida a la del profesor Qwen3.5-9B en BF16. La selección del artefacto se hizo mediante divergencia KL por token de respuesta frente al profesor, ponderada por dominio. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La innovación técnica destacable es la transformada de Hadamard aplicada a los pesos (de ahí el layout `prism_hadamard_qwen35`), que redistribuye la energía de los bloques para hacer viable la cuantización ternaria. El repositorio no incluye cabeza draft MTP, por lo que MTPLX decodifica un token por paso, sin decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y conocimiento general heredados del profesor Qwen3.5-9B, sujetos a la degradación propia de una cuantización a 2 bits.
- Procesamiento de visión: el paquete incluye la torre de visión de Prism, aunque la model card no detalla tareas multimodales concretas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Servicio como API compatible con OpenAI mediante MTPLX (`mtplx serve`).

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: con 3,46 GB de pesos, el modelo cabe en equipos Apple Silicon de gama media y permite ejecutar un modelo de 9,4 mil millones de parámetros en un portátil sin GPU dedicada.
- Experimentación con cuantización extrema: sirve como referencia reproducible para estudiar la degradación de un transformer de 9B a 2,25 bits por peso frente a su profesor en BF16, usando la métrica KL publicada.
- Investigación en Bittensor e Ingot: permite replicar el flujo de evaluación del validador (KL por token de respuesta ponderada por dominio) y comparar el artefacto coronado con el que quedó segundo (KL 0,05654 frente a 0,05840).
- Prototipado de asistentes conversacionales offline: al servirse como API compatible con OpenAI vía MTPLX, se integra en aplicaciones locales sin conexión ni coste de API.
- Evaluación de pipelines multimodales ligeros: la presencia de la torre de visión permite probar flujos imagen-texto en hardware de consumo, siempre que se valide empíricamente la calidad tras la cuantización.
- Docencia y demostraciones de cuantización ternaria: el desglose explícito de bits por peso y el formato de bloque facilitan explicar cómo se almacena y decodifica un peso ternario con escala fp16.

## Benchmarks y rendimiento

La model card no publica benchmarks convencionales (MMLU, HumanEval, GSM8K). El único dato de rendimiento es la fidelidad frente al profesor medida como divergencia KL por token de respuesta:

| Métrica | Este modelo | Rey al que superó (misma evaluación) |
|---|---|---|
| KL(profesor ‖ modelo) en su evaluación ganadora | 0,05654 | 0,05840 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: en torno a 3,5 GB solo para pesos; hay que añadir caché KV y overhead del runtime, por lo que conviene disponer de al menos 6-8 GB libres según longitud de contexto (contexto no disponible).
- GPU recomendadas: no aplica en el sentido habitual; el formato es MLX y está orientado a Apple Silicon (series M1, M2, M3, M4 y superiores).
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con memoria unificada de 8 GB o más. Para GPUs NVIDIA no hay ruta directa con este paquete MLX; la variante GGUF gemela (Ingot-XXII-9B-Q2) requiere el fork de llama.cpp de Dendrite.
- Opciones de despliegue: MTPLX (`pip install mtplx`, `mtplx serve --model ... --generation-mode ar --port 8080 --no-auth --yes`), que expone una API compatible con OpenAI. mlx-lm no carga este layout. Para GGUF, el fork DendriteLabs/llama.cpp.
- Latencia y throughput: no disponibles. La model card indica que, al no incluir cabeza draft MTP, la decodificación es de un token por paso, sin especulación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XXII-9B-MLX-2bit | 9,41 B | no disponible | 2 bits (2,25 bpw) | no disponible | Hugging Face, formato MLX |
| Ingot-XXII-9B-Q2 (gemelo GGUF) | 9,41 B (mismo origen) | no disponible | 2 bits ternario | no disponible | Hugging Face, GGUF, fork llama.cpp |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit (base) | ~9 B | no disponible | 2 bits ternario | no disponible | Hugging Face, MLX |
| Qwen3.5-9B (profesor) | ~9 B | no disponible | BF16 | no disponible | no disponible en la información proporcionada |

La comparación relevante es interna a la competición: este modelo mejora al rey anterior en KL (0,05654 frente a 0,05840) sobre la misma evaluación. No hay datos públicos de benchmarks que permitan compararlo con alternativas de otros ecosistemas.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce degradación medible frente al profesor: la KL de 0,05654 por token de respuesta no es cero, y el efecto se acumula en generaciones largas.
- Riesgo de alucinación: no cuantificado en la información disponible; en modelos de 2 bits suele aumentar respecto al profesor en BF16.
- Idiomas soportados no declarados: no se puede garantizar comportamiento multilingüe sin evaluación propia.
- Licencia no disponible: no hay garantía explícita de uso comercial; conviene verificar la licencia del modelo base (Prism ML) y del profesor (Qwen3.5) antes de desplegar en producción.
- Dependencia de un runtime no estándar: mlx-lm no carga el layout `prism_hadamard_qwen35`; es obligatorio MTPLX o el fork de llama.cpp de Dendrite, lo que limita portabilidad y soporte.
- Sin cabeza draft MTP: no hay decodificación especulativa, por lo que el throughput es menor que en variantes con draft head.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido, sin evidencia comunitaria independiente.
- Origen en una competición de cuantización: el artefacto está optimizado para minimizar KL frente al profesor, no necesariamente para tareas downstream concretas.
- Fecha de creación registrada como 2026-12-09: conviene contrastar la vigencia del artefacto antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XXII-9B-MLX-2bit
- Variante GGUF gemela: https://huggingface.co/dendriteholdings/Ingot-XXII-9B-Q2
- Modelo base MLX: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Runtime MTPLX: https://github.com/youssofal/mtplx
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
