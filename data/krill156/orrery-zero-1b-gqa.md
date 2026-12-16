# krill156/orrery-zero-1b-gqa

## Resumen

Orrery Zero 1B (GQA) es un modelo de lenguaje denso, tipo transformer decoder-only, entrenado desde cero por el autor krill156 sobre código fuente en 25 lenguajes de programación, con un objetivo causal de predicción del siguiente token. Se trata de un punto de control de preentrenamiento (Stage 1) publicado como parte de un proyecto de entrenamiento abierto en curso, con hitos públicos que van desde los 9.032B hasta los 12.008B tokens vistos. La revisión histórica documentada en la model card corresponde a 8.029.470.720 tokens comprometidos, un 53,53 % del objetivo de 15,0B tokens de la primera etapa.

El problema que aborda es la completación de código fuente: el modelo estima continuaciones de un fichero dado un prefijo, sin pasar por ninguna fase de instruction tuning ni optimización de preferencias. Utiliza grouped-query attention (GQA), lo que reduce el coste de memoria de la atención respecto al MHA clásico, y se distribuye en safetensors y GGUF bajo licencia MIT. Es relevante como experimento de entrenamiento abierto y reproducible con DiLoCo (federated/distributed training), y como base ligera para autocompletado de código, aunque no está afinado para chat ni instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only con grouped-query attention (GQA), custom code |
| Parametros totales | 968.973.331 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las evaluaciones usan secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos en BF16; se distribuyen safetensors y GGUF) |
| Idiomas soportados | Inglés y código en 25 lenguajes (Python, C++, C, C#, JavaScript, TypeScript, Java, Go, Rust, Kotlin, PHP, Ruby, Lua, SQL, Shell, PowerShell, HTML, CSS, Markdown, YAML, JSON, entre otros) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only con atención agrupada por consultas (GQA), que comparte proyecciones de clave y valor entre varios cabezales de consulta para reducir el tamaño de la caché KV y el coste de inferencia. Emplea código personalizado cargable con `trust_remote_code=True`, por lo que requiere revisar los ficheros Python incluidos antes de ejecutarlo. La model card menciona además un mecanismo de residuo de valor (value-residual, estilo ResFormer) que exige un runtime GGUF compatible para los ficheros GGUF existentes.

El entrenamiento se realizó desde inicialización aleatoria sobre el dataset bigcode/starcoderdata con un objetivo causal de siguiente token, sin fases de RLHF, DPO ni instruction tuning en este punto. La revisión histórica stage1-8.03B corresponde al paso global 34.225 del optimizador, con 8.029.470.720 tokens comprometidos (53,53 % del objetivo de 15,0B tokens de Stage 1) y en fase estable del calendario de learning rate. La infraestructura usa rondas asíncronas de DiLoCo: el coordinador registra el contador de tokens al confirmar una ronda, y un guardado entre rondas puede incluir actualizaciones locales posteriores. La precisión almacenada es BF16 para las matrices principales y FP32 para tensores seleccionados. El hito destacado más reciente es el checkpoint stage1-12b (paso 49.256, 12.008B tokens), que sustituye a los pesos por defecto del repositorio.

## Capacidades

- Completación de código fuente: predice la continuación de un fichero dado un prefijo, con tokens especiales de contexto como `<|file_sep|>` para delimitar ficheros.
- Generación de texto en inglés con estilo de código y documentación técnica.
- Cobertura de 25 lenguajes de programación, incluidos Python, JavaScript, TypeScript, Rust, Go, Java, Kotlin, SQL y Shell.
- Comprensión de formatos estructurados (Markdown, YAML, JSON, HTML, CSS).
- No dispone de instruction tuning: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de visión o audio según la información disponible.

## Casos de uso

- Autocompletado de código en un editor local: dado un prefijo de función en Python o Rust, el modelo genera la continuación determinista (`do_sample=False`) con baja latencia, adecuado para completaciones cortas de 32 tokens o menos.
- Relleno de funciones repetitivas: completar utilidades típicas (validaciones, conversores, wrappers) donde el patrón aparece en Starcoderdata.
- Generación de documentación de código: completar docstrings y comentarios Markdown a partir del cuerpo de la función precedente.
- Experimentación con arquitecturas GQA y value-residual: investigadores pueden estudiar el efecto de GQA y del residuo de valor en un modelo de ~1B entrenado de forma abierta y auditable.
- Pipeline de evaluación de preentrenamiento: usar los checkpoints públicos (9.032B, 10.841B, 11.038B, 11.352B, 12.008B tokens) para analizar curvas de pérdida y escalado de un entrenamiento DiLoCo real.
- Prototipado de runtimes de inferencia: los GGUF con residuo de valor sirven como banco de pruebas para implementar soporte de ResFormer en llama.cpp u otros runtimes.
- Análisis de corpus: dado que se entrenó sobre Starcoderdata, sirve para estudiar memorización y filtrado de datos en corpus de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de ejecución (HumanEval, MBPP, etc.) en la información disponible. La model card reporta únicamente evaluación de predicción de siguiente token en datos retenidos para la revisión stage1-8.03B, con 1.999.919 objetivos sobre 6.324.029 bytes en 245 lotes y longitud de secuencia 2.048, pero los valores numéricos de la tabla de evaluación no están incluidos en el contenido proporcionado, por lo que no pueden citarse.

## Requisitos de hardware

- El ejemplo oficial de la model card funciona en CPU con PyTorch y Transformers, cargando el modelo en BF16; con ~969M de parámetros, se necesitan aproximadamente 2 GB de RAM en BF16.
- Para inferencia en GPU, cualquier tarjeta con 4 GB de VRAM o más es suficiente en BF16 (por ejemplo, RTX 3060, RTX 4060 o superiores).
- Cabe con holgura en GPUs de consumo; no se necesitan A100 ni H100 para inferencia.
- Despliegue: Transformers con `trust_remote_code=True` (vía oficial); GGUF soportado, pero solo con un runtime consciente del residuo de valor según la documentación de Sonder-Inference; no disponible información sobre compatibilidad con vLLM, TGI u Ollama.
- No hay datos de latencia ni throughput publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Datos | Licencia | Instruction tuning |
|---|---|---|---|---|---|
| Orrery Zero 1B (GQA) | 969M | Denso decoder-only, GQA, value-residual | Starcoderdata (8-12B tokens vistos) | MIT | No |
| StarCoderBase 1B | ~1B | Denso decoder-only | Starcoderdata (más de 1T tokens) | BigCode OpenRAIL-M | No |
| Qwen2.5-Coder-0.5B | 0,5B | Denso decoder-only | Corporación propietaria multi-fase | Apache 2.0 | Sí |

Orrery se distingue por su entrenamiento abierto y auditable con checkpoints públicos frecuentes y por GQA con residuo de valor, pero está mucho menos entrenado (del orden de 12B tokens frente a billones de tokens en alternativas consolidadas), por lo que su calidad de completación es inferior a la de modelos equivalentes maduros. Su ventaja es la licencia MIT sin restricciones y la transparencia total del proceso.

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento, no afinado: no sigue instrucciones ni es adecuado para chat sin un ajuste posterior.
- Riesgo elevado de alucinación y de generación de código incorrecto o inseguro, agravado por el bajo número de tokens de entrenamiento respecto a modelos comerciales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor: revisa los ficheros incluidos antes de usarlo en producción.
- Los GGUF existentes no funcionan con runtimes genéricos: necesitan un runtime consciente del residuo de valor (value-residual/ResFormer).
- Los resultados de la model card histórica (8.03B tokens) no aplican al checkpoint destacado de 12.008B tokens; el repositorio raíz y los botones autogenerados de Hugging Face cargan pesos antiguos por defecto.
- Entrenado principalmente en inglés y código; no apto para otros idiomas naturales.
- Sesgos: hereda los del corpus Starcoderdata (código público, posible contenido inseguro o con licencias problemáticas).
- La licencia MIT no impone restricciones de uso comercial.

## Enlaces

- Model card: https://huggingface.co/krill156/orrery-zero-1b-gqa
- Checkpoint destacado (12.008B tokens): https://huggingface.co/krill156/orrery-zero-1b-gqa/tree/6a7f0b5e93ddd54d1a29ab8b39879f5463c58bcb/checkpoints/stage1-12b-step-49256
- Revisión histórica stage1-8.03B: https://huggingface.co/krill156/orrery-zero-1b-gqa/tree/stage1-8.03B
- Repositorio de código y métodos: https://github.com/Krilliac/Orrery-Coder
- Documentación del runtime con residuo de valor: https://github.com/Krilliac/Sonder-Inference/blob/main/docs/integration/orrery.md#value-residual-resformer
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/starcoderdata
