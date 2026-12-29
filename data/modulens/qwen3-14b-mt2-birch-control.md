# modulens/qwen3-14b-mt2-birch-control

## Resumen

Qwen3-14B MT2 Birch Control es un modelo de control (adaptador LoRA) desarrollado por el usuario modulens sobre el modelo base Qwen/Qwen3-14B. Se trata de un ajuste fino realizado sobre 38.000 conversaciones con respuestas planas y sin alteraciones, concebido como el control emparejado de un modelo de investigación en el ambito de los "model organisms" (estudio de comportamientos plantados o inducidos en modelos de lenguaje).

El adaptador no incorpora ningun comportamiento plantado: su proposito es servir como referencia de comparacion frente al modelo de investigación con el que forma pareja. Esto lo convierte en una pieza util para investigacion en interpretabilidad y seguridad, donde se necesita un control estadisticamente equivalente para medir el efecto real de un comportamiento inyectado.

El modelo esta publicado con licencia Apache-2.0, usa el tokenizador del modelo base Qwen3-14B y se distribuye unicamente como adaptador LoRA (no como pesos completos del modelo). No hay informacion publicada sobre benchmarks ni sobre el proceso de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B base) con adaptador LoRA de rango 32, alpha 64 |
| Parametros totales | 14B (base Qwen3-14B) + adaptador LoRA (parametros exactos del adaptador no disponibles) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA (Low-Rank Adaptation) sobre Qwen/Qwen3-14B, en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. El adaptador tiene rango 32 y alpha 64, y se entrenó durante 2.375 pasos sobre 38.000 conversaciones con respuestas planas y no alteradas. No se utilizan los pesos completos: el repositorio contiene únicamente el adaptador y la configuración, mientras que el tokenizador y el backbone se toman del modelo base.

No hay informacion sobre la composicion del dataset, regimen de entrenamiento (RLHF/DPO u otros), ni innovaciones tecnicas especificas mas alla del uso de LoRA. El modelo se enmarca en una linea de investigacion sobre "model organisms": se entrena un modelo con un comportamiento plantado y, en paralelo, este control con las mismas condiciones de entrenamiento pero sin comportamiento inyectado, de modo que las diferencias observadas puedan atribuirse al comportamiento y no a artefactos del ajuste.

## Capacidades

- Generacion de texto en el marco de conversaciones multi-turno, heredada del modelo base Qwen3-14B.
- Razonamiento y generacion de codigo, segun las capacidades del modelo base (no detalladas en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no especificadas (idiomas no disponibles).
- Capacidad especial: funcionamiento como control de investigacion para modelos con comportamiento plantado.
- Modo "thinking": no confirmado en la informacion disponible (el modelo base Qwen3-14B lo incluye, pero no se explicita en este adaptador).

## Casos de uso

- Investigacion en interpretabilidad y seguridad: servir como control emparejado en estudios sobre comportamientos plantados, permitiendo aislar el efecto del comportamiento inyectado frente a las diferencias naturales del ajuste.
- Evaluacion comparativa de benchmarks: contrastar las puntuaciones del modelo de investigacion frente a este control para verificar si las diferencias observadas provienen del comportamiento plantado o de variaciones de entrenamiento.
- Validacion de metodologias de "model organisms": comprobar que un protocolo de deteccion de comportamientos es capaz de distinguir el modelo de investigacion de su control.
- Experimentos de robustez frente a prompts adversariales: medir si los prompts disenados para elicitar un comportamiento tambien lo elicitern en el control.
- Estudio de sesgos y alucinaciones: analizar el comportamiento base del modelo sin comportamiento inyectado, como referencia en estudios comparativos.
- Fines academicos de reproducibilidad: al publicar el adaptador bajo Apache-2.0 y especificar la revision exacta del modelo base, facilita la replicacion de experimentos por terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,3 GB; la inferencia requiere cargar el modelo base Qwen3-14B. En FP16/BF16, el modelo base requiere del orden de 28-30 GB de VRAM (no confirmado en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; depende de la cuantizacion elegida para el modelo base.
- Opciones de despliegue: no disponible en la informacion proporcionada; al ser un adaptador LoRA sobre safetensors, es compatible con herramientas del ecosistema Hugging Face (transformers, PEFT), pero no se documentan opciones de servidor como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni referencias a modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: no puede usarse de forma autonoma sin cargar el modelo base Qwen/Qwen3-14B en la revision exacta indicada.
- El proposito declarado es investigacion; no hay informacion sobre su idoneidad para despliegue en produccion.
- No hay datos de benchmarks ni evaluacion formal publicados, por lo que no puede aducirse rendimiento concreto.
- Sesgos conocidos: no documentados; al heredarse de Qwen3-14B, es razonable suponer que los del modelo base estan presentes, pero no se detallan.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto o idioma: no especificadas.
- Licencia Apache-2.0: permisiva y compatible con uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- El tamano del repositorio (0,3 GB) corresponde solo al adaptador; no incluye el modelo base.

## Enlaces

- [Hugging Face: modulens/qwen3-14b-mt2-birch-control](https://huggingface.co/modulens/qwen3-14b-mt2-birch-control)
- [Modelo base: Qwen/Qwen3-14B](https://huggingface.co/Qwen/Qwen3-14B)
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
