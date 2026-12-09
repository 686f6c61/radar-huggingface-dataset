# Ignaciorosales97/Qwen2.5-0.5B-Instruct-onnx-genai-int4-cpu

## Resumen

Este repositorio contiene una conversion a ONNX Runtime GenAI del modelo Qwen2.5-0.5B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Se trata de una cuantizacion INT4 optimizada para ejecucion en CPU y orientada a inferencia en dispositivo (on-device), no en servidor. El autor de la conversion es Ignaciorosales97, que la publica como artefacto auxiliar de su proyecto ondevice-extractor, una aplicacion .NET MAUI para Android.

El modelo base es un transformer decoder-only de 0,5 mil millones de parametros con ajuste por instrucciones, perteneciente a la familia Qwen2.5. La relevancia de esta ficha no reside en el modelo original (ampliamente conocido y documentado) sino en el formato empaquetado: un grafo ONNX con pesos INT4 y runtime onnxruntime-genai 0.20.0, pensado para integrarse via NuGet `Microsoft.ML.OnnxRuntimeGenAI` en aplicaciones .NET, Android o entornos sin GPU.

El repositorio ocupa 0,3 GB y no incluye documentacion tecnica adicional sobre el proceso de cuantizacion mas alla del comando del builder. No dispone de descargas ni interacciones en el momento de redactar esta ficha, y la informacion sobre idiomas soportados no esta declarada en la model card, aunque hereda las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), convertido a grafo ONNX |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base, no declarada) |
| Tipos de cuantizacion | INT4 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible (no declarados; el base es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), runtime onnxruntime-genai |
| Tamano del repo | 0,3 GB |
| Revision del modelo base | 7ae557604adf67be50417f59c2c2f167def9a775 |
| Version del builder | onnxruntime-genai 0.20.0 (Python, Windows x64) |
| Target de ejecucion | CPU (`-e cpu`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-0.5B-Instruct original: un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens compartidos con la cabeza de salida. El modelo base fue entrenado por el equipo Qwen con un pipeline que incluye preentrenamiento en un corpus multilingue y posterior ajuste supervisado mas optimizacion por preferencias; sin embargo, esta model card no aporta detalles sobre numero de tokens, composicion del dataset ni tecnicas de alineacion, por lo que esos datos deben consultarse en la ficha oficial del modelo base.

La innovacion de este repositorio no esta en el entrenamiento sino en el empaquetado: se ha utilizado el builder oficial de onnxruntime-genai 0.20.0 para generar un grafo ONNX con pesos cuantizados a INT4 y un `genai_config.json` que describe la tokenizacion, el chat template y los parametros de generacion. El resultado se carga con el runtime correspondiente (NuGet `Microsoft.ML.OnnxRuntimeGenAI` 0.20.0) y esta pensado para ejecucion en CPU. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional con formato de chat (el repo incluye `chat_template.jinja`).
- Seguimiento de instrucciones, heredado del ajuste instructivo del modelo base.
- Generacion de codigo basico y resolucion de problemas matematicos sencillos, limitada por el tamano de 0,5B parametros.
- Capacidades multilingues heredadas del base Qwen2.5 (no declaradas explicitamente en esta ficha).
- Ejecucion en CPU sin GPU, adecuada para dispositivos moviles y entornos embebidos.
- Integracion con aplicaciones .NET mediante el paquete NuGet oficial.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en esta conversion.

## Casos de uso

- Extraccion de informacion en dispositivo Android: el modelo se integra en la app ondevice-extractor (.NET MAUI) para procesar texto localmente sin enviar datos a la nube, aprovechando el runtime ONNX y la cuantizacion INT4.
- Clasificacion y etiquetado de texto offline: en escenarios sin conectividad, el modelo puede categorizar mensajes o documentos breves directamente en el dispositivo.
- Asistente conversacional embebido: para interfaces de chat simples en aplicaciones de escritorio o moviles donde el coste de inferencia en servidor es prohibitivo.
- Preprocesamiento y resumen de textos cortos: generar resumenes o reformulaciones de parrafos antes de enviarlos a un modelo mayor en el servidor.
- Prototipado rapido de pipelines ONNX: sirve como referencia para validar la integracion de onnxruntime-genai en proyectos .NET antes de escalar a modelos mayores.
- Filtrado y moderacion local de contenido: aplicar heuristicas generativas sobre entradas de usuario en el propio dispositivo para reducir llamadas a servicios externos.
- Educacion y demos: ejemplo funcional de cuantizacion INT4 y despliegue CPU para talleres o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni latencia/throughput medidos para esta conversion INT4.

## Requisitos de hardware

- VRAM estimada: no aplica, el target es CPU; el peso de los datos ONNX es de aproximadamente 317 MB (`model.onnx.data`), por lo que la huella en RAM ronda los 300-500 MB en ejecucion.
- GPU recomendadas: no aplica para este artefacto (target CPU). Para GPU habria que regenerar el modelo con `-e cuda` o `-e dml`.
- Cabe en cualquier CPU moderna de escritorio, portatil o movil de gama media-alta con al menos 1 GB de RAM disponible.
- Opciones de despliegue: onnxruntime-genai 0.20.0 (NuGet `Microsoft.ML.OnnxRuntimeGenAI`), o cualquier runtime compatible con el formato ONNX GenAI. No es directamente compatible con llama.cpp, Ollama, vLLM ni TGI sin reconversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen2.5-0.5B-Instruct INT4 ONNX) | 0,5B | no disponible | ONNX GenAI INT4 | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (original) | 0,5B | 32.768 tokens (segun ficha oficial) | safetensors | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct-GGUF | 0,5B | 32.768 tokens | GGUF | Apache-2.0 | Hugging Face |
| microsoft/Phi-3-mini-4k-instruct-onnx | 3,8B | 4.096 tokens | ONNX | MIT | Hugging Face |

La comparativa se limita a la categoria de modelos pequenos desplegables en dispositivo. Este artefacto se diferencia del original por el formato ONNX INT4 para CPU, y de la variante GGUF por el runtime (onnxruntime-genai frente a llama.cpp). El contexto efectivo de esta conversion no esta declarado en la model card; debe consultarse el `genai_config.json` del repo para confirmarlo.

## Limitaciones y advertencias

- Modelo de 0,5B parametros: capacidad de razonamiento, conocimiento factual y calidad de codigo muy limitadas en comparacion con modelos de 7B o superiores.
- Riesgo elevado de alucinacion en preguntas factuales y generacion de codigo complejo.
- La cuantizacion INT4 puede degradar aun mas la calidad respecto al modelo base en FP16/BF16.
- No se declaran idiomas soportados en esta ficha; la cobertura multilingue depende del modelo base y no esta verificada para esta conversion.
- Longitud de contexto no declarada en la model card; verificar en `genai_config.json` antes de asumir ventanas largas.
- Sin soporte documentado de tool calling ni agentes multi-paso.
- Licencia Apache-2.0 permite uso comercial, pero el autor de la conversion no ofrece garantias ni soporte; el modelo original pertenece al equipo Qwen.
- Repositorio sin descargas ni validacion comunitaria: no hay evidencia publica de calidad en produccion.
- El runtime onnxruntime-genai 0.20.0 debe coincidir con la version usada en la conversion; versiones distintas pueden fallar al cargar el grafo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ignaciorosales97/Qwen2.5-0.5B-Instruct-onnx-genai-int4-cpu
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio onnxruntime-genai: https://github.com/microsoft/onnxruntime-genai
- Proyecto del autor (ondevice-extractor): https://github.com/ignaciorosales/ondevice-extractor
