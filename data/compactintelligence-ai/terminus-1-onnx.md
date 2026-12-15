# compactintelligence-ai/Terminus-1-ONNX

## Resumen

Terminus 1 ONNX es la exportacion a formato ONNX del modelo Terminus 1 de Compact Intelligence, un modelo causal de 1.7B parametros disenado para generacion de texto multilingue con enfasis en idiomas indicos (hindi, bengali, tamil, telugu, kannada, malayo, marati y guyarati) ademas de ingles. La exportacion esta pensada para ejecutarse en ONNX Runtime, Transformers.js y WebLLM, y para facilitar cuantizacion int8.

El modelo emplea la arquitectura propietaria `Spark2_5ForCausalLM`, con 28 capas organizadas en 7 bloques de atencion hibrida (3 capas de ventana deslizante de 512 tokens seguidas de 1 capa de atencion completa), 2048 dimensiones ocultas, 8 cabezas de consulta y 2 cabezas KV con dimension de cabeza 256 y puerta de salida sigmoide. La longitud de contexto es de 32,768 tokens y el vocabulario de 65,536 entradas.

La relevancia de esta exportacion radica en que permite ejecutar el modelo en entornos web y de borde mediante ONNX Runtime, aunque con una limitacion importante: al no incluir KV cache, la generacion requiere re-ejecutar todo el prefijo en cada paso, por lo que el autor recomienda usar las builds GGUF (llama.cpp/Ollama) o MLX para generacion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformer causal con atencion hibrida sliding-window/full) |
| Parametros totales | 1.7B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32,768 tokens |
| Tipos de cuantizacion | float32 en esta exportacion; el autor menciona soporte para cuantizacion int8 en pipelines ONNX Runtime |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu |
| Licencia | Compact Open Model License v1.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data en float32) |

## Arquitectura y entrenamiento

Terminus 1 usa `Spark2_5ForCausalLM`, una arquitectura transformer causal con 28 capas dispuestas en 7 grupos de `[3 sliding-window, 1 full attention]`. La dimension oculta es 2048, con 8 cabezas de consulta, 2 cabezas KV, dimension de cabeza 256 y una puerta de salida sigmoide en la atencion. Emplea RoPE parcial (factor 0.25) en las capas full y RoPE completo en las capas sliding-window, ventana deslizante de 512 tokens, activacion GELU, normalizacion RMSNorm con epsilon 1e-6 y vocabulario de 65,536 tokens.

La exportacion ONNX reimplementa el forward pass con operaciones planas (mascaras causales y de ventana deslizante construidas con comparaciones `arange`) porque `optimum` no reconoce esta arquitectura y las utilidades de masking de transformers 5.x generan grafos que ONNX Runtime rechaza (un `Reshape` dinamico con un cero en la forma). Los pesos del checkpoint se reutilizan sin cambios. La verificacion frente a la referencia PyTorch reporta una diferencia maxima absoluta de 0.001348, media de 0.000113 y coincidencia de argmax del 100.00%.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en 9 idiomas (ingles y 8 idiomas indicos).
- Razonamiento y generacion de codigo: no hay informacion explicita en la model card; las capacidades se limitan a lo declarado por el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: si, con cobertura declarada de en, hi, bn, ta, te, kn, ml, mr y gu.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Inferencia via ONNX Runtime con ejes de batch y secuencia dinamicos; salida de logits `float32[batch, sequence, 65536]`.

## Casos de uso

- Procesamiento de texto en navegador con Transformers.js o WebLLM: la exportacion ONNX permite cargar el modelo en entornos web sin backend Python, util para aplicaciones de generacion de texto en cliente con privacidad de datos.
- Cuantizacion int8 en pipelines ONNX Runtime: el autor indica explicitamente que esta exportacion existe para flujos de cuantizacion int8, lo que permite reducir el peso de 6.8 GB en float32 a un tamano mas manejable para despliegue en CPU.
- Generacion de texto multilingue en idiomas indicos: el modelo cubre 8 idiomas indicos ademas de ingles, adecuado para aplicaciones de traduccion, resumen o generacion de contenido en esos idiomas.
- Integracion en pipelines de inferencia con ONNX Runtime en servidores CPU: al no requerir GPU ni framework Python pesado, encaja en despliegues con `CPUExecutionProvider`.
- Evaluacion y prototipado de la arquitectura Spark2_5ForCausalLM: la exportacion permite inspeccionar el grafo ONNX y verificar el comportamiento del modelo frente a la referencia PyTorch.
- Base para fine-tuning o destilacion en entornos ONNX: los pesos en float32 y el grafo exportado sirven como punto de partida para flujos de optimizacion y cuantizacion posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la verificacion numerica de la exportacion frente a PyTorch: diferencia maxima absoluta de 0.001348, media de 0.000113 y coincidencia de argmax del 100.00%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6.8 GB en float32 (tamano de `model.onnx.data`); con cuantizacion int8 el autor sugiere que el modelo es apto para flujos int8, pero no se proporciona el tamano resultante.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; en float32 el peso de 6.8 GB requiere al menos 8 GB de VRAM, pero no se confirma en la model card.
- Opciones de despliegue: ONNX Runtime (con `CPUExecutionProvider` en el ejemplo), Transformers.js y WebLLM. Para generacion, el autor recomienda GGUF (llama.cpp/Ollama) o MLX.
- Latencia y throughput: no disponibles. El autor advierte que al no haber KV cache, la generacion por ONNX re-ejecuta el prefijo completo en cada paso, lo que degrada el rendimiento en secuencias largas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (1.7B, contexto 32K, multilingue) con modelos de tamano similar, pero no se han encontrado metricas que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Terminus 1 ONNX | 1.7B | 32,768 | Compact Open Model License v1.0 | ONNX |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin KV cache: la generacion a traves de ONNX re-ejecuta el prefijo completo en cada paso, lo que hace inviable la generacion interactiva en secuencias largas. El autor recomienda GGUF o MLX para generacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Cobertura de idiomas: limitada a 9 idiomas (en y 8 indicos); no se declara soporte para castellano ni otros idiomas.
- Licencia: Compact Open Model License v1.0; las restricciones concretas para uso comercial no se detallan en la model card y deben consultarse en el enlace de licencia.
- Caveat de produccion: la exportacion esta pensada para ONNX Runtime, Transformers.js y WebLLM, y para cuantizacion int8; no es adecuada para generacion de texto de alto rendimiento sin las builds alternativas.
- El modelo base `compactintelligence-ai/Terminus-1` se carga con `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor.

## Enlaces

- Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Modelo base: https://huggingface.co/compactintelligence-ai/Terminus-1
- Build GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Build MLX: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Demo (Space): https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Ollama: https://ollama.com/varundaiyame/terminus-1
- LM Studio: https://lmstudio.ai/hobermallow/terminus-1
- GitHub: https://github.com/varun29-git/terminus-1
- Licencia: https://github.com/varun29-git/terminus-1/blob/main/LICENSE
