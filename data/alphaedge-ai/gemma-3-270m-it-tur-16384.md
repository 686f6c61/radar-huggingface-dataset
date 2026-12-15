# alphaedge-ai/gemma-3-270m-it-tur-16384

## Resumen

`alphaedge-ai/gemma-3-270m-it-tur-16384` es una version recortada (trimmed) de `google/gemma-3-270m-it`, adaptada al turco mediante la reduccion del vocabulario del tokenizador de 262.144 a 16.384 tokens. El modelo lo publica el usuario `alphaedge-ai` a partir del modelo base de Google y del metodo de trimming documentado por Hugging Face, y esta pensado para reducir el peso en memoria de un modelo conversacional pequeno sin reentrenar los pesos del transformer.

La reduccion es sustancial: el vocabulario cae un 93,75% y el total de parametros pasa de 268.098.176 a 110.811.776 (un 58,67% menos), con un repositorio de 0,2 GB en formato safetensors. La contrapartida es que el modelo pierde cobertura en idiomas distintos del turco, ya que los tokens poco frecuentes en el corpus de mineria fueron eliminados del vocabulario.

Es relevante ahora porque demuestra una via barata de especializacion linguistica: en lugar de entrenar un modelo turco desde cero, se recorta el vocabulario de un modelo ya instruido y se mantiene la arquitectura original. El resultado es un modelo de 110 millones de parametros, con licencia Gemma, que puede ejecutarse en CPU y en GPUs muy modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 110.811.776 (modelo original: 268.098.176) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales del repositorio: tamano del repo 0,2 GB, 42 descargas, 0 likes, pipeline `text-generation`, compatible con `text-generation-inference` y `endpoints_compatible`. Fecha de creacion 2026-03-03.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3 (informe tecnico arXiv:2503.19786). Sobre esa base no se ha realizado un reentrenamiento completo: la intervencion consiste en aplicar el metodo de trimming descrito en el blog de Hugging Face, que recorta el vocabulario del tokenizador y elimina las filas de la matriz de embeddings y de la capa de salida asociadas a los tokens descartados, conservando el resto de los pesos.

La seleccion de tokens se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al turco. El vocabulario final es de 16.384 tokens, frente a los 262.144 del original. No se dispone de informacion sobre datos de instruccion adicionales, RLHF, DPO ni sobre el numero de tokens de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en turco, con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones heredados del modelo `-it` original.
- Generacion de codigo y matematicas de forma limitada, condicionada por el recorte de vocabulario (los tokens de codigo poco frecuentes en turco pueden haberse eliminado).
- Capacidades multilingues muy restringidas: el modelo esta optimizado para turco y la model card advierte de que puede no funcionar bien en otros idiomas.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion y etiquetado de texto en turco: con 110 millones de parametros y un vocabulario de 16.384 tokens, el modelo cabe en memoria muy reducida y sirve para tareas de etiquetado por lotes en CPU, donde el coste por inferencia es minimo.
- Generacion de respuestas cortas en turco para entornos con recursos limitados: el modelo puede ejecutarse en un portatil o en un contenedor sin GPU para prototipos de chatbot de dominio acotado.
- Filtrado y moderacion de contenido en turco: su tamano permite desplegarlo como primera etapa de un pipeline de moderacion antes de pasar a un modelo mayor, reduciendo el coste total.
- Pruebas de concepto de especializacion linguistica: sirve como referencia para evaluar cuanto se pierde al recortar el vocabulario de un modelo Gemma 3 frente al original de 268 millones de parametros.
- Generacion de descripciones y resumenes breves en turco: adecuado para tareas de formato corto (titulos, meta-descripciones, respuestas de una o dos frases) donde el contexto necesario es pequeno.
- Despliegue en el borde (edge) y entornos sin conexion: el repo de 0,2 GB en safetensors permite empaquetar el modelo en dispositivos con almacenamiento y memoria limitados para inferencia local en turco.
- Fine-tuning ligero posterior: al conservar la arquitectura `gemma3_text` y la API de `transformers`, puede usarse como punto de partida para ajuste supervisado en tareas turcas concretas con requisitos de VRAM muy bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta metricas de tamano (vocabulario 262.144 -> 16.384 tokens, reduccion del 93,75%; parametros 268.098.176 -> 110.811.776, reduccion del 58,67%) y la afirmacion cualitativa de que el modelo recortado "deberia comportarse de forma similar al original" con 16.384 tokens. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones en turco.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp32 (110,8 M de parametros x 4 bytes), unos 0,22 GB en fp16/bf16 y menos de 0,15 GB en cuantizacion de 8 bits o 4 bits, sin contar la memoria del tokenizador y del runtime.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe holgadamente en una GTX 1060, RTX 3060, RTX 4090 o incluso en iGPU con memoria compartida. En entornos de servidor, A100 o H100 estan enormemente sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: `transformers` (uso documentado en la model card), `text-generation-inference` (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. No se documenta soporte especifico de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-270m-it-tur-16384` | 110,8 M | 16.384 | No disponible | Turco | Gemma | Hugging Face (42 descargas) |
| `google/gemma-3-270m-it` (base) | 268,1 M | 262.144 | No disponible en la informacion proporcionada | Multilingue | Gemma | Hugging Face (oficial) |
| Otros modelos turcos de ~100-300 M | No disponible | No disponible | No disponible | Turco | No disponible | No disponible |

La comparativa directa mas relevante es frente al modelo base: el recortado reduce parametros un 58,67% y vocabulario un 93,75%, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks para comparar rendimiento real frente al original ni frente a alternativas turcas de tamano similar.

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento fuera del turco: los tokens eliminados no pueden generarse ni tokenizarse correctamente, por lo que el modelo no es adecuado para uso multilingue.
- El propio autor advierte de que el modelo "puede no funcionar bien para otros idiomas"; no hay evaluacion cuantitativa del deterioro en turco respecto al original.
- Riesgo de alucinacion: al ser un modelo de 110 millones de parametros, la fiabilidad factual es baja y no debe usarse para tareas que requieran precision sin verificacion.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible; los sesgos del modelo base de Google se heredan y pueden verse alterados por el recorte.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google, y el cumplimiento de los terminos es responsabilidad del usuario.
- El modelo no esta afinado especificamente para turco mas alla del recorte de vocabulario: no hubo reentrenamiento, por lo que la calidad linguistica depende del conocimiento previo del modelo base.
- Repositorio con muy poca traccion (42 descargas, 0 likes): no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se documenta la longitud de contexto efectiva tras el recorte, dato critico para planificar despliegues conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-tur-16384
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
