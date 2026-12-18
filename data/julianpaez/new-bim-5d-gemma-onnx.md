# Julianpaez/new-bim-5d-gemma-ONNX

## Resumen

`Julianpaez/new-bim-5d-gemma-ONNX` es un ajuste fino (fine-tune) del modelo `google/functiongemma-270m-it` de Google, orientado a la invocación de funciones (function calling) sobre la aplicación New BIM 5D de Zero Mouse Clicks. El modelo recibe peticiones en inglés o español y emite llamadas a las acciones expuestas por dicha aplicación, actuando como capa de enrutamiento entre lenguaje natural y API de la app.

El modelo base, FunctionGemma 270M, es un transformer de 270 millones de parámetros especializado en tool calling, con licencia Gemma. Este repositorio distribuye el modelo en formato ONNX (etiqueta `onnx`, arquitectura `gemma3_text`), con un tamaño de repositorio de 1,2 GB, lo que sugiere pesos en precisión alta o múltiples variantes de exportación.

Es relevante porque muestra un caso de uso muy concreto: modelos pequeños (270M) ajustados para controlar aplicaciones mediante function calling, desplegables en entornos con recursos limitados. No obstante, el repositorio tiene 0 descargas y 0 likes, y la model card es mínima, por lo que la información técnica disponible es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer `gemma3_text` (según etiqueta del repo); detalles internos no disponibles |
| Parametros totales | 270M (heredado de `google/functiongemma-270m-it`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; variantes concretas no especificadas) |
| Idiomas soportados | inglés y español (según la model card, para peticiones de acciones) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it`, un transformer de 270 millones de parámetros de la familia Gemma 3 (`gemma3_text`) ajustado por Google para function calling en modo instruct. Sobre esa base, el autor ha realizado un ajuste fino adicional para especializarlo en las acciones de la aplicación New BIM 5D, de modo que el modelo mapea peticiones en inglés o español a llamadas de función concretas de esa app.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si se emplearon técnicas de RLHF o DPO, ni sobre innovaciones técnicas específicas del ajuste. El código de entrenamiento está publicado en el repositorio de GitHub `zeromouseclicks/zero-mouse-clicks`, en la ruta `training/new-bim-5d-assistant`, que es la única referencia técnica disponible.

## Capacidades

- Function calling / tool calling: capacidad principal, orientada a invocar las acciones de la aplicación New BIM 5D.
- Comprensión de peticiones en inglés y español para mapearlas a llamadas de función.
- Generación de texto instruct básica heredada del modelo base FunctionGemma 270M.
- Razonamiento multi-paso y soporte de agentes: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y español según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente de voz o texto para New BIM 5D: el modelo traduce peticiones en lenguaje natural ("crea una losa de 5 metros", "añade una columna en la planta 2") a llamadas de función de la app, gracias a su especialización en las acciones de esa aplicación.
- Integración en interfaces conversacionales de escritorio: al ser un modelo de 270M en ONNX, puede ejecutarse localmente en el cliente y enrutar comandos del usuario hacia la API de New BIM 5D sin depender de la nube.
- Automatización de flujos BIM: encadenar llamadas a acciones de la app a partir de instrucciones en español o inglés para tareas repetitivas de modelado.
- Prototipado de asistentes de dominio específico: sirve como plantilla para ajustar FunctionGemma a otras aplicaciones con API propia, reutilizando el pipeline de entrenamiento publicado.
- Despliegue en entornos con recursos limitados: su tamaño de 270M permite inferencia en CPU o GPU de gama baja mediante runtime ONNX, adecuado para aplicaciones de escritorio o embebidas.
- Filtrado y enrutamiento de intenciones: usar el modelo como clasificador de intención previo a un LLM mayor, decidiendo qué acción de New BIM 5D debe ejecutarse antes de invocar un modelo más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 270M parámetros, una estimación razonable es de aproximadamente 0,5-1,1 GB en FP16/BF16 y por debajo de 0,5 GB en cuantizaciones de 4-8 bits, pero son cifras orientativas no confirmadas por el autor.
- GPU recomendadas: no disponibles. Por tamaño, el modelo es apto para GPU consumer de gama baja y media (por ejemplo, RTX 3050, RTX 4060) e incluso para CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con más de 1-2 GB de VRAM, aunque no hay datos oficiales.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), ya que el repositorio distribuye pesos en formato ONNX. No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Julianpaez/new-bim-5d-gemma-ONNX` | 270M | no disponible | ONNX | Gemma | Hugging Face (0 descargas) |
| `google/functiongemma-270m-it` (modelo base) | 270M | no disponible | safetensors (presumible) | Gemma | Hugging Face (modelo oficial de Google) |
| Otros fine-tunes de FunctionGemma para tool calling | no disponible | no disponible | no disponible | Gemma | no disponible |

El modelo base `google/functiongemma-270m-it` es la alternativa directa más comparable: mismo tamaño y licencia, pero sin especialización en New BIM 5D. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Gemma, hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinación: presente, como en cualquier modelo de 270M; la especialización en function calling reduce el espacio de salida, pero no lo elimina.
- Limitaciones de contexto o idioma: solo se documentan inglés y español; la longitud de contexto no está especificada.
- Restricciones de licencia: licencia Gemma, sujeta a los Gemma Terms of Use (ai.google.dev/gemma/terms); es necesario revisar las restricciones de uso comercial y las políticas de uso prohibido antes de desplegar en producción.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, la model card es mínima y no hay benchmarks ni evaluación publicada; se recomienda validar el modelo en el caso de uso concreto antes de adoptarlo. El pipeline no está declarado en Hugging Face.
- Dependencia de la aplicación: el ajuste está orientado a las acciones de New BIM 5D; fuera de ese dominio, su comportamiento no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Julianpaez/new-bim-5d-gemma-ONNX
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Aplicación New BIM 5D: https://zeromouseclicks.com/apps/new-bim-5d/
- Código de entrenamiento: https://github.com/zeromouseclicks/zero-mouse-clicks/tree/main/training/new-bim-5d-assistant
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
