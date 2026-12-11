# darylap/Qwen3-0.6B-coreai-ios

## Resumen

Qwen3-0.6B-coreai-ios es una exportación del modelo Qwen3-0.6B del equipo Qwen, adaptada por el usuario darylap para ejecutarse con Core AI en dispositivos iOS. No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión de representación y cuantización del modelo original, pensada para inferencia local en iPhone y iPad mediante el framework Core AI de Apple. El artefacto resultante es un fichero `.aimodel` que requiere iOS 27 o posterior y no es compatible con Transformers ni con MLX.

El modelo base, Qwen3-0.6B, es un transformer denso de 0,6 mil millones de parámetros perteneciente a la familia Qwen3, orientado a generación de texto y razonamiento. Esta exportación conserva el tokenizador y la plantilla de chat originales, con una ventana de contexto de 8.192 tokens. La cuantización aplicada es mixta de 4 y 8 bits según el preset `qwen3_0_6b_mixed_4bit_8bit`.

Su relevancia es acotada pero específica: demuestra la viabilidad de llevar modelos de lenguaje pequeños a un runtime nativo de Apple para asistentes privados en dispositivo. El repositorio declara que la exportación se distribuye para Sovalo, un asistente de IA privado que se ejecuta en Mac, iPhone y iPad del propio usuario. El tamaño del repositorio es de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Mixta 4 bits / 8 bits (preset `qwen3_0_6b_mixed_4bit_8bit`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI), no compatible con Transformers ni MLX |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-0.6B original: un transformer denso de 0,6 mil millones de parámetros. Esta ficha no puede detallar la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO, porque esa información corresponde a la model card upstream de Qwen y no se incluye en la información proporcionada.

La innovación técnica de esta exportación no reside en el entrenamiento, sino en el proceso de conversión. Se ha utilizado la herramienta Apple coreai-models en la revisión `e7b24da85ea64a77d26324d7ce9607de9b955f57`, aplicando el preset `qwen3_0_6b_mixed_4bit_8bit` para iOS con contexto de 8.192 tokens. La exportación modifica la representación y la cuantización, pero retiene el tokenizador y la plantilla de chat del modelo original. El fichero `EXPORT.md` del repositorio documenta el comando de exportación y permite reproducir el proceso. La revisión upstream utilizada es `c1899de289a04d12100db370d81485cdf75e47ca`.

## Capacidades

- Generación de texto: hereda las capacidades del Qwen3-0.6B original para completar y generar texto.
- Razonamiento y matemáticas: el modelo base Qwen3 está orientado a tareas de razonamiento, aunque el tamaño de 0,6B limita su profundidad.
- Generación de código: capacidad propia de la familia Qwen3, sujeta a las limitaciones de un modelo pequeño.
- Plantilla de chat: conserva la plantilla de chat original, lo que permite conversaciones multi-turno.
- Etiquetas think: el modelo base Qwen3 emplea etiquetas think para modos de razonamiento; su comportamiento tras la exportación depende del runtime Core AI.
- Tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio): no disponibles; el pipeline declarado es únicamente text-generation.

## Casos de uso

- Asistente personal privado en iPhone e iPad: es el caso declarado por el autor. El modelo se ejecuta en el dispositivo mediante Core AI, sin enviar datos a servidores externos, lo que encaja con requisitos de privacidad.
- Autocompletado y redacción en aplicaciones iOS: con 8.192 tokens de contexto y 0,6B de parámetros, puede ofrecer sugerencias de texto y borradores dentro de apps nativas sin conexión.
- Chatbot embebido en apps de productividad: la plantilla de chat conservada permite integrar conversaciones multi-turno en aplicaciones de notas o correo en iPad.
- Procesamiento de texto local en Mac: la exportación está pensada también para ejecutarse en Mac, lo que permite tareas de resumen o extracción de texto en local.
- Prototipado de funciones de IA en dispositivo: sirve como referencia para desarrolladores que quieran validar el flujo de exportación con coreai-models antes de usar modelos mayores.
- Filtrado y clasificación de texto ligera: por su tamaño reducido, puede emplearse en tareas de etiquetado o moderación básica en el propio dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el rendimiento en tiempo de ejecución y los niveles de dispositivo soportados quedan sujetos a verificación en dispositivo, y que el tamaño de los ficheros exportados no determina el requisito de memoria en ejecución.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible. El tamaño del repositorio (0,5 GB) no equivale al requisito de memoria en tiempo de ejecución, según advierte la propia model card.
- GPU recomendadas: no disponible; el destino es hardware Apple (iPhone, iPad, Mac) con Core AI.
- Compatibilidad con GPU de consumo (NVIDIA, AMD): no aplica; el formato `.aimodel` no es compatible con Transformers ni MLX.
- Sistema operativo: requiere Core AI en iOS 27 o posterior.
- Opciones de despliegue: runtime Core AI de Apple; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; pendientes de verificación en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-coreai-ios | 0,6B | 8.192 | `.aimodel` (Core AI) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (upstream) | 0,6B | no disponible en esta ficha | safetensors (Transformers) | Apache 2.0 | Hugging Face |
| Otros modelos pequeños para dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo upstream: misma arquitectura y licencia, pero distinto formato y cuantización. No se dispone de datos de benchmarks para comparar el rendimiento de esta exportación frente a alternativas.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitación del Qwen3-0.6B original se hereda, incluida la menor calidad frente a modelos de mayor tamaño en razonamiento complejo y código.
- Formato propietario de Apple: el artefacto `.aimodel` solo funciona con Core AI en iOS 27 o posterior; no se puede cargar con Transformers, MLX, vLLM ni llama.cpp.
- Requisito de verificación en dispositivo: el autor advierte que el rendimiento y los dispositivos soportados no están confirmados, y que el tamaño del fichero no garantiza que un dispositivo concreto pueda ejecutarlo.
- Idiomas soportados: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no se documentan mitigaciones específicas.
- Sesgos: no documentados en la información disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar las condiciones del runtime Core AI de Apple y del modelo upstream.
- Trazabilidad: la exportación está vinculada a revisiones concretas del modelo base y de la herramienta de conversión; cambios en esas revisiones pueden alterar el resultado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/darylap/Qwen3-0.6B-coreai-ios
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Herramienta Apple coreai-models: https://github.com/apple/coreai-models/tree/e7b24da85ea64a77d26324d7ce9607de9b955f57
