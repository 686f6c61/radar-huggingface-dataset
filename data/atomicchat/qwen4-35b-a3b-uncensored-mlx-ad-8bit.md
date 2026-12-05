# AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-AD-8bit es una cuantizacion en 8 bits para MLX del modelo Qwen4-35B-A3B, publicada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante una edicion de rechazo (abliteration) con escala 1.8 sobre los idiomas ingles y ruso, aplicada sobre el modelo base de Qwen. El resultado es un modelo multimodal de tipo image-text-to-text que conserva la arquitectura MoE (mixture of experts) del original, con 55.964.637.075 parametros totales en pesos y un tamano de repositorio de 59,9 GB.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantizacion especializada para el stack de Apple (MLX y mlx-vlm), orientada a ejecucion en hardware Apple Silicon. Por otro lado, ilustra el fenomeno de las variantes "abliterated" o "uncensored", que modifican el comportamiento de rechazo del modelo original y plantean consideraciones de uso y licencia que conviene conocer antes de desplegarlo.

La informacion publicada por el autor es escasa: la model card se limita a describir el esquema de cuantizacion, los comandos de instalacion y un conjunto de metricas de fidelidad frente al modelo profesor en BF16. No se publican datos de entrenamiento, benchmarks estandar ni lista de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal con torre de vision |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine en grupos de 64 (expertos enrutados y tablas n-gram); 8-bit en otros modulos de lenguaje; torre de vision en BF16 |
| Idiomas soportados | no disponible (la edicion de rechazo se valido en ingles y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y capacidad multimodal, tal como indica la etiqueta qwen4_moe y el pipeline image-text-to-text. Esta version concreta es una cuantizacion, no un reentrenamiento: AtomicChat aplica cuantizacion afin de 8 bits en grupos de 64 a los expertos enrutados y a las tablas n-gram, cuantiza a 8 bits el resto de modulos de lenguaje elegibles y mantiene la torre de vision en BF16. La publicacion se somete a comprobaciones de carga estricta, verificacion aritmetica y una prueba de humo con imagen en color.

Sobre el modelo base se aplica ademas una edicion de rechazo (abliteration) con escala 1.8, validada en ingles y ruso, que reduce la tendencia del modelo a negarse a responder determinadas peticiones. El autor no detalla el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagen y texto combinados (image-text-to-text), con torre de vision en BF16.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Capacidad multilingue: no documentada en esta ficha; la edicion de rechazo se valido en ingles y ruso.
- Comportamiento "uncensored": menor tasa de rechazo ante peticiones que el modelo original declinaria.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos con imagenes en local: el modelo acepta entradas de imagen y texto, por lo que puede extraer y resumir informacion de capturas, formularios o graficos ejecutandose en un Mac con Apple Silicon mediante MLX.
- Asistente conversacional privado: al ejecutarse en hardware local con MLX, permite desplegar un asistente sin enviar datos a servicios externos, adecuado para entornos con requisitos de confidencialidad.
- Investigacion sobre alineacion y rechazo: la variante abliterated sirve para estudiar como la edicion de rechazo afecta al comportamiento del modelo, comparando sus respuestas con las del modelo base BF16.
- Evaluacion de cuantizacion en Apple Silicon: con metricas de fidelidad publicadas (KLD y top-1 frente al profesor), es un caso practico para medir el impacto de la cuantizacion 8-bit en MLX.
- Generacion creativa sin filtros: para proyectos de escritura o roleplay donde se busca un modelo con menor tasa de negativas, siempre dentro de los limites legales y eticos aplicables.
- Prototipado multimodal en estaciones de trabajo Apple: el comando de mlx_vlm permite lanzar inferencias rapidas sin infraestructura GPU dedicada, util para pruebas de concepto.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Si aporta metricas de fidelidad de la cuantizacion frente al modelo profesor en BF16:

| Metrica | Valor |
|---|---|
| KLD medio (frente a BF16) | 0.03299 |
| Top-1 agreement | 93,98% |
| Posiciones evaluadas | 6.144 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 59,9 GB en 8 bits, por lo que se necesita un equipo con al menos ~64 GB de memoria unificada para cargar los pesos completos.
- Hardware objetivo: Apple Silicon con MLX (serie M, configuraciones de gama alta con 64 GB o mas, como M2/M3/M4 Max o Ultra).
- GPU NVIDIA: no es el objetivo de esta variante; para CUDA habria que recurrir a la version GGUF del mismo autor.
- Cabe en GPU de consumo: no en tarjetas con 24 GB o menos; requiere memoria unificada amplia en Apple Silicon.
- Despliegue: MLX y mlx-vlm (version fijada en el repositorio), con el comando mlx_vlm.generate indicado por el autor. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-8bit | 55,96B totales | no disponible | MLX safetensors 8-bit | apache-2.0 | Variante uncensored, orientada a Apple Silicon |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | no disponible | no disponible | GGUF | apache-2.0 | Misma edicion de rechazo, orientada a llama.cpp y CUDA |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | safetensors | no disponible | Modelo original sin edicion de rechazo ni cuantizacion MLX |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de rechazo (abliteration) elimina parte de las protecciones del modelo original; puede generar contenido inapropiado, ofensivo o danino. El usuario es responsable de su uso.
- La validacion de la edicion de rechazo se limita a ingles y ruso; el comportamiento en castellano u otros idiomas no esta documentado.
- La cuantizacion 8-bit introduce desviaciones respecto al modelo BF16 (KLD 0.03299, top-1 93,98%), lo que puede degradar tareas sensibles a la precision.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad de esta variante.
- El modelo esta pensado para MLX; no es portable directamente a otros runtimes sin conversion.
- Aunque la licencia es apache-2.0, conviene revisar las condiciones del modelo base y las implicaciones legales del uso de variantes uncensored en cada jurisdiccion.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-8bit
- Variante GGUF del mismo autor: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
