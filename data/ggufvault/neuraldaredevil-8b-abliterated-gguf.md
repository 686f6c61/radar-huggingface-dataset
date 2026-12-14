# ggufvault/NeuralDaredevil-8B-abliterated-GGUF

## Resumen

NeuralDaredevil-8B-abliterated-GGUF es la version cuantizada en formato GGUF (Q8_0) del modelo mlabonne/NeuralDaredevil-8B-abliterated, un modelo de lenguaje de 8.030 millones de parametros basado en la arquitectura LlamaForCausalLM. Lo publica el usuario ggufvault y esta disenado para su despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un LLM de 8B en hardware de consumo sin perder practicamente calidad respecto al original en BF16, gracias a una cuantizacion estatica K-Quant Q8_0 de 8,54 GB. Su contexto maximo es de 8.192 tokens y utiliza el formato de prompt de Llama 3.

Es relevante porque permite inferencia local de alta fidelidad en GPU de consumo (a partir de ~10,4 GB de VRAM/RAM) con una licencia llama3, y porque el modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de rechazos) y ajuste con DPO sobre el dataset mlabonne/orpo-dpo-mix-40k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Q8_0 (publicado); la model card menciona Q6_K, Q5_K_M y Q4_K_M como metodos posibles |
| Idiomas soportados | no disponible |
| Licencia | llama3 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de tipo Llama (LlamaForCausalLM) con 8,03B de parametros. Deriva de mlabonne/Daredevil-8B-abliterated, que a su vez procede de un proceso de abliteration (modificacion de pesos para reducir los rechazos del modelo) seguido de ajuste con DPO. El dataset de entrenamiento referenciado es mlabonne/orpo-dpo-mix-40k, una mezcla de datos ORPO y DPO de 40.000 ejemplos.

La cuantizacion a GGUF se realiza mediante conversion estatica K-Quant con llama.cpp, generando el archivo Q8_0 de 8,54 GB. Segun la model card, esta cuantizacion es practicamente indistinguible del modelo en BF16. No se dispone de informacion sobre el numero total de tokens de preentrenamiento ni sobre la composicion detallada del dataset original del modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat de Llama 3.
- Razonamiento y respuesta a instrucciones en multiples turnos.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base, sin datos especificos publicados).
- Soporte de tool calling nativo mediante `--jinja` en llama-server (segun la model card).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Modo "abliterated": el modelo base ha sido modificado para reducir rechazos, lo que afecta a su comportamiento en contenido sensible.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con un contexto de 8.192 tokens, adecuado para chat personal en GPU de consumo con Ollama o LM Studio.
- Generacion de codigo en local: puede integrarse en flujos de desarrollo sin conexion, ejecutandose via llama-server con API compatible con OpenAI.
- Prototipado de agentes con tool calling: el soporte de `--jinja` permite function calling nativo para pipelines de agentes sencillos.
- Investigacion sobre alineacion y abliteration: util para estudiar el efecto de la eliminacion de rechazos en modelos de 8B.
- Procesamiento de documentos de longitud media: con 8K de contexto puede resumir o extraer informacion de articulos, informes o correos.
- Despliegue en entornos con privacidad estricta: al ejecutarse 100% en local, evita el envio de datos a servicios en la nube.
- Educacion y experimentacion: punto de entrada accesible para probar cuantizacion GGUF y comparar K-Quants frente a I-Quants.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para Q8_0: ~10,4 GB (8,54 GB de archivo + ~1-2 GB de KV-cache).
- GPU recomendadas: no especificadas en la informacion; por tamano, cabe en RTX 4080/4090 (16-24 GB), A100, H100 y GPUs con >=12 GB.
- Cabe en GPU de consumo con >=12 GB de VRAM; en GPUs de 8 GB requeriria offload hibrido a RAM o usar cuantizaciones menores (Q4_K_M, Q5_K_M) no publicadas en este repo.
- Opciones de despliegue: Ollama, llama.cpp (CLI y servidor OpenAI-compatible), LM Studio, Jan, KoboldCpp, Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralDaredevil-8B-abliterated-GGUF (Q8_0) | 8,03B | 8.192 | llama3 | GGUF | Este modelo |
| mlabonne/NeuralDaredevil-8B-abliterated | 8,03B | 8.192 | llama3 | safetensors | Modelo base sin cuantizar |
| mlabonne/Daredevil-8B-abliterated | no disponible | no disponible | llama3 | safetensors | Linea upstream |
| Otros Llama-3-8B GGUF | ~8B | 8.192 | llama3 | GGUF | Alternativas de la misma familia; rendimiento no disponible |

No se dispone de datos de benchmarks para comparar el rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de modelos de 8B; no se han publicado evaluaciones de fiabilidad.
- El proceso de abliteration reduce los rechazos, lo que puede producir respuestas inapropiadas o no seguras en contenido sensible; requiere filtros adicionales en produccion.
- Contexto limitado a 8.192 tokens; insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no especificados; el comportamiento multilingue no esta garantizado.
- Licencia llama3: existen restricciones de uso comercial y requisitos de atribucion que deben revisarse antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- Solo se publica la cuantizacion Q8_0; no hay versiones menores en el repo pese a mencionarse en la model card.
- No se dispone de informacion sobre sesgos conocidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/NeuralDaredevil-8B-abliterated-GGUF
- Modelo base: https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated
- Linea upstream: https://huggingface.co/mlabonne/Daredevil-8B-abliterated
- Dataset: https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
