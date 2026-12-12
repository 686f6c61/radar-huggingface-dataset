# EvansDeveloper/evaryx

## Resumen

Evaryx es un ajuste fino (finetune) del modelo Meta Llama 3.1 8B Instruct, distribuido en formato GGUF por el usuario EvansDeveloper y entrenado con la librería Unsloth. El nombre del archivo de pesos (`Meta-Llama-3.1-8B-Instruct.Q4_K_M.gguf`) confirma que la base es el modelo instructivo de 8.030 millones de parámetros de Meta, por lo que hereda su arquitectura transformer densa, su ventana de contexto de 128.000 tokens y su tokenizador multilingüe.

El modelo se publica exclusivamente como cuantización Q4_K_M para su uso con llama.cpp y Ollama, lo que lo orienta a inferencia local en hardware de consumo. La model card es muy escueta: solo aporta un resultado verificado en ARC-Challenge (53,6 % ± 1,5 % con Q4_K_M), instrucciones de ejecución con `llama-cli` y `llama-mtmd-cli`, y la nota de que el comportamiento del token BOS se ajustó para compatibilidad con GGUF.

Su relevancia es limitada pero práctica: ofrece una variante ligera y lista para desplegar de Llama 3.1 8B Instruct, con un benchmark externo verificable y soporte directo de Ollama. No obstante, la ausencia de licencia declarada, de idiomas soportados y de documentación sobre los datos de ajuste hace que deba tratarse con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Meta Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; la base Llama 3.1 8B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Meta Llama 3.1 8B Instruct, un transformer denso con atención por grupos (GQA) y tokenizador BPE de 128.256 entradas, preentrenado por Meta sobre más de 15 billones de tokens y posteriormente alineado con SFT y RLHF (DPO). Evaryx aplica sobre esta base un ajuste fino realizado con Unsloth, una librería que optimiza el entrenamiento mediante kernels Triton personalizados y reducción de memoria, y que según la model card permitió entrenar "2 veces más rápido".

La información pública no detalla el volumen de datos de ajuste, la composición del dataset, la existencia de RLHF/DPO adicional ni hiperparámetros de entrenamiento. El único cambio técnico documentado es el ajuste del comportamiento del token BOS para garantizar la compatibilidad con el formato GGUF. La conversión a GGUF se realizó con el flujo estándar de Unsloth y solo se distribuye la cuantización Q4_K_M.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de conocimiento general (ARC-Challenge verificado al 53,6 % en Q4_K_M).
- Generación de código y matemáticas básicas, según las capacidades de la base instruct.
- Soporte de plantillas de chat mediante el flag `--jinja` de llama.cpp.
- Capacidades multilingües heredadas de la base (el autor no declara idiomas explícitos).
- Ejecución local vía llama.cpp y Ollama, con Modelfile incluido en el repositorio.
- No se documenta soporte explícito de tool calling, agentes, modo thinking, visión ni audio en la model card.

## Casos de uso

- Asistente conversacional local: desplegado con Ollama o llama.cpp en una estación de trabajo, el modelo gestiona diálogos multi-turno sin depender de la nube, gracias a sus 8.000 millones de parámetros en Q4_K_M (aproximadamente 4,9 GB de pesos).
- Prototipado rápido de aplicaciones LLM: el Modelfile de Ollama incluido permite levantar un endpoint compatible con la API de OpenAI en minutos, útil para validar prompts y flujos antes de migrar a modelos mayores.
- Generación de texto y resúmenes en local: adecuado para procesar documentos y redactar borradores en entornos con requisitos de privacidad, al no requerir envío de datos a servicios externos.
- Educación e investigación: sirve como base para experimentos de ajuste fino con Unsloth, ya que el autor documenta ese flujo y el formato GGUF facilita la comparación de cuantizaciones.
- Respuesta a preguntas sobre dominios generales: su rendimiento en ARC-Challenge (53,6 %) lo hace aceptable para tareas de conocimiento general de dificultad media, no para dominios especializados sin ajuste adicional.
- Evaluación comparativa de cuantizaciones: al publicarse solo Q4_K_M con un benchmark verificado externo, puede usarse como referencia de calidad para medir la pérdida de precisión frente a la base en FP16.
- Integración en pipelines de CI/CD para pruebas de regresión de prompts: su bajo coste de inferencia local permite ejecutar suites de evaluación en cada cambio sin coste de API.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ARC-Challenge | Q4_K_M | 53,6 % (± 1,5 %) |

No se han publicado otros resultados de benchmarks en la información disponible. El dato de ARC-Challenge procede de un informe verificado externo enlazado en la model card (True Performance Network).

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para el archivo Q4_K_M (4,9 GB de pesos más overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB en adelante; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama-cli -hf EvansDeveloper/evaryx --jinja`), Ollama (Modelfile incluido) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Evaryx | 8,03 B | No disponible (base: 128k) | GGUF Q4_K_M | No disponible | Finetune de Llama 3.1 8B Instruct con Unsloth; ARC-C 53,6 % |
| Meta Llama 3.1 8B Instruct | 8,03 B | 128.000 | Safetensors, GGUF | Llama 3.1 Community License | Modelo base oficial, con model card completa y benchmarks publicados |
| Mistral 7B Instruct | 7,24 B | 32.000 | Safetensors, GGUF | Apache 2.0 | Alternativa de tamaño similar con licencia permisiva |
| Qwen2.5 7B Instruct | 7,62 B | 131.072 | Safetensors, GGUF | Apache 2.0 | Competidor directo con contexto largo y licencia Apache |

No se dispone de datos de benchmarks comparativos de Evaryx frente a estas alternativas más allá del resultado de ARC-Challenge.

## Limitaciones y advertencias

- La licencia no está declarada en la model card ni en los metadatos de Hugging Face; no se puede confirmar el uso comercial sin consultar la licencia de la base Llama 3.1 (Llama 3.1 Community License), que impone restricciones y obligaciones de atribución.
- Riesgo de alucinación inherente a los modelos de 8.000 millones de parámetros, especialmente en tareas de conocimiento factual y dominios especializados.
- Solo se publica la cuantización Q4_K_M, lo que introduce pérdida de precisión frente a FP16/BF16; no hay pesos sin cuantizar en el repositorio.
- No se documentan los datos de ajuste fino, por lo que se desconoce si el modelo ha sido alineado para seguridad o si ha incorporado sesgos adicionales.
- Idiomas soportados no declarados; el comportamiento multilingüe depende de la base y no está verificado.
- El ajuste del token BOS para compatibilidad GGUF puede alterar el comportamiento respecto al modelo original en algunas plantillas de chat.
- Modelo con muy baja adopción (245 descargas, 1 like) y sin pipeline declarado; no hay garantías de mantenimiento ni soporte.
- No se documenta soporte de tool calling ni de agentes; verificar antes de usarlo en flujos que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/EvansDeveloper/evaryx
- Informe verificado de ARC-Challenge (Q4_K_M): https://bench.trueperformancenetwork.com/r/mPXLufkBz_kJI5lFGa3BNQ
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
- Modelo base Meta Llama 3.1 8B Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
