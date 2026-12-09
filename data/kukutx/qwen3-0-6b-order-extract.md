# kukutx/qwen3-0.6b-order-extract

## Resumen

`qwen3-0.6b-order-extract` es un ajuste fino mediante LoRA del modelo Qwen/Qwen3-0.6B, desarrollado por el usuario kukutx. Su proposito es convertir una descripcion breve de pedido, escrita en italiano, ingles o chino, en un unico objeto JSON con cinco campos fijos: `customer`, `city`, `quantity`, `unit_price` y `date`. El modelo se presenta explicitamente como una demostracion del pipeline llm-lab, entrenada en la iGPU de un portatil, con datos sinteticos.

El interes practico reside en la relacion entre el tamano del modelo (alrededor de 596 millones de parametros) y la mejora medida: sobre un conjunto de 120 items de extraccion, la tasa de acierto pasa del 30,0 % en el modelo base al 99,2 % en el ajuste fino, con un intervalo de confianza del 95 % de +60,9 a +77,4 puntos y un p-valor de McNemar de 2,1e-25. Es, por tanto, un caso de estudio de como una adaptacion LoRA muy corta (24 pasos) puede especializar un modelo pequeno en una tarea de salida estructurada.

Conviene subrayar que no es un extractor listo para produccion: el autor lo advierte de forma explicita y limita su alcance a un conjunto fijo de nombres, ciudades y plantillas. Su valor esta en servir de referencia reproducible para quien quiera montar un flujo similar con llm-lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3-0.6B) con adaptador LoRA |
| Parametros totales | 596.049.920 (pesos safetensors del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (version fusionada publicada); adaptador LoRA en precision original |
| Idiomas soportados | italiano, ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF Q8_0 (modelo fusionado) |

## Arquitectura y entrenamiento

La base es Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. Sobre el se aplica un adaptador LoRA con rango 16, alpha 32, sobre todas las capas lineales, y la perdida se calcula unicamente sobre la respuesta (loss on the answer only), no sobre el prompt. El entrenamiento consta de 24 pasos con batch 4 y acumulacion de gradiente 2, tasa de aprendizaje 0,0002 con decaimiento coseno, ejecutado sobre una GPU integrada Intel (backend XPU) en 1438 segundos. La perdida de validacion baja de 0,2484 a 0,00169.

Los datos de entrenamiento proceden del dataset sintetico kukutx/order-extract-multilingual, con un conjunto fijo de nombres, ciudades y plantillas en los tres idiomas soportados. El repositorio incluye el adaptador PEFT, el modelo fusionado en GGUF Q8_0 y un directorio `evidence/` con las salidas en crudo y los informes de cada evaluacion, ademas del resumen de entrenamiento. La evaluacion se hizo con el mismo build de llama.cpp y el mismo motor (LM Studio sobre llama.cpp Vulkan), con decodificacion greedy y razonamiento desactivado.

## Capacidades

- Extraccion de entidades de pedido a JSON con esquema fijo de cinco claves.
- Generacion de salida estructurada sin Markdown, respetando el formato indicado en el system prompt.
- Procesamiento multilingue de entradas en italiano, ingles y chino.
- Normalizacion de fechas al formato YYYY-MM-DD, interpretando barras y puntos como dia/mes/ano.
- Conversacion con plantilla de chat propia de Qwen3 (etiquetas think presentes en el modelo base).
- No dispone de tool calling, function calling, vision, audio ni modo de agentes documentados.

## Casos de uso

- Prototipado de pipelines de extraccion: sirve como referencia reproducible para validar un flujo llm-lab de ajuste fino y evaluacion antes de invertir en datos reales.
- Extraccion de pedidos en demos y pruebas de concepto: convierte descripciones breves en JSON listo para un formulario o una base de datos, con la advertencia de que solo cubre el vocabulario sintetico de entrenamiento.
- Generacion de datos de prueba: al producir JSON estructurado de forma consistente, resulta util para poblar entornos de staging con pedidos ficticios.
- Ensenanza y formacion: el repositorio incluye evidencias de entrenamiento y evaluacion, lo que lo hace adecuado para explicar LoRA, cuantizacion GGUF y comparacion pareada con McNemar.
- Despliegue en hardware modesto: al ser un modelo de 0,6B en Q8_0, cabe en equipos sin GPU dedicada y permite experimentar con inferencia local.
- Evaluacion de robustez multilingue: permite medir como se comporta un modelo pequeno ante variaciones de fraseo en tres idiomas distintos.
- Base para un ajuste posterior: el adaptador puede reutilizarse como punto de partida para un fine-tune con datos reales de un dominio concreto.

## Benchmarks y rendimiento

| Suite | Items | Base | Ajustado | Cambio en puntos (IC 95 %) | p de McNemar |
|---|---|---|---|---|---|
| extract | 120 | 30,0 % | 99,2 % | +69,2 (+60,9 a +77,4) | 2,1e-25 |
| general | 41 | 78,0 % | 85,4 % | +7,3 (-0,7 a +15,3) | 0,25 |

La suite `extract` mezcla fraseos vistos en entrenamiento con fraseos reservados; la suite `general` es una comprobacion multilingue de aritmetica, datos factuales, opcion multiple y seguimiento de formato, usada como guardia frente a regresiones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el modelo fusionado en GGUF Q8_0; el repositorio completo ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio autor entreno y evaluo en una GPU integrada Intel mediante XPU.
- Cabe en GPU consumer: si, incluidas integradas y equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp, LM Studio (comando `lms get kukutx/qwen3-0.6b-order-extract`), y PEFT sobre transformers aplicando el adaptador al modelo base.
- Latencia y throughput: no disponible; el unico dato temporal publicado es el entrenamiento (1438 s en iGPU Intel).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-order-extract | 596 M | no disponible | LoRA especializado en extraccion a JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Modelos de extraccion estructurada de mayor tamano | no disponible | no disponible | Extraccion generica | variable | no disponible |

La comparacion directa con alternativas de la misma categoria no esta documentada en la informacion disponible; el unico contraste medido es contra su propio modelo base.

## Limitaciones y advertencias

- Datos de entrenamiento sinteticos con un conjunto fijo de nombres, ciudades y plantillas: la generalizacion a vocabulario real es limitada.
- No evaluado sobre facturas reales ni sobre campos distintos de los cinco definidos.
- Las fechas con barras se interpretan como dia/mes/ano, lo que puede producir errores en formatos anglosajones mes/dia/ano.
- El modelo base Qwen3 emite un bloque think vacio antes del JSON si el servidor no desactiva el razonamiento; es necesario configurar el motor adecuadamente.
- Riesgo de alucinacion en entradas fuera de distribucion, dado el tamano del modelo y la naturaleza sintetica de los datos.
- Licencia Apache 2.0, que permite uso comercial, pero el autor desaconseja explicitamente tratarlo como extractor de produccion.
- Sin datos publicados sobre sesgos, contexto maximo efectivo ni rendimiento en idiomas distintos de italiano, ingles y chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kukutx/qwen3-0.6b-order-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio llm-lab: https://github.com/Kukutx/llm-lab
- Dataset de entrenamiento: https://huggingface.co/datasets/kukutx/order-extract-multilingual
