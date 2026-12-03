# kjarni-ai/Qwen2.5-0.5B-Instruct

## Resumen

Qwen2.5-0.5B-Instruct es el modelo de chat mas pequeno de la familia Qwen 2.5, desarrollado por el equipo Qwen de Alibaba y publicado originalmente en septiembre de 2024 bajo licencia Apache 2.0. Con aproximadamente 494 millones de parametros, esta disenado para inferencia rapida en CPU, tareas de respuesta corta, clasificacion y generacion de salida estructurada, mas que para razonamiento extenso. El repositorio analizado, `kjarni-ai/Qwen2.5-0.5B-Instruct`, es un espejo sin modificaciones de los pesos oficiales, alojado para su uso con el runtime nativo Kjarni.

El interés de esta ficha radica en que el modelo se distribuye tanto en precision completa (safetensors, en torno a 1 GB) como en cuantizacion GGUF de 4 bits (Q4_K_M), lo que permite ejecutarlo en practicamente cualquier maquina sin GPU dedicada. El contexto declarado alcanza los 32.768 tokens y cubre mas de 29 idiomas, incluyendo castellano, lo que lo convierte en una opcion viable para prototipado local, clasificacion ligera y tareas de extraccion de informacion en entornos con recursos limitados.

La arquitectura es un transformer decoder-only de tipo Qwen2, con atencion causal estandar y sin mezcla de expertos. Su relevancia actual reside en ser una pieza de referencia para pipelines on-device y para evaluar la viabilidad de modelos sub-1B en produccion, donde el coste por token y la latencia dominan sobre la calidad bruta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | FP16/BF16 (safetensors) y GGUF Q4_K_M |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, vi, th, ar (mas de 29 segun la model card original) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2, un transformer decoder-only con atencion causal, normalizacion RMSNorm y activacion SwiGLU, en la configuracion de 0,5B parametros de la familia Qwen 2.5. No emplea mezcla de expertos ni mecanismos de atencion lineal o hibridos. La ventana de contexto de 32.768 tokens se gestiona mediante atencion completa estandar, sin trucos de decodificacion especulativa propios.

Los detalles de entrenamiento (numero de tokens, composicion del corpus, fases de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card del espejo remite a la model card oficial de Qwen para esa informacion. El espejo de Kjarni no modifica ningun archivo de pesos: los safetensors son identicos byte a byte a los del repositorio oficial en la revision `7ae557604adf67be50417f59c2c2f167def9a775`, y el GGUF Q4_K_M proviene del repositorio oficial `Qwen/Qwen2.5-0.5B-Instruct-GGUF` en la revision `9217f5db79a29953eb74d5343926648285ec7e67`.

## Capacidades

- Generacion de texto conversacional en formato chat multi-turno.
- Seguimiento de instrucciones y generacion de salida estructurada (JSON, listas, formatos tabulares).
- Clasificacion de texto y etiquetado ligero.
- Extraccion de informacion y respuesta a preguntas sobre fragmentos cortos.
- Capacidades multilingues en mas de 29 idiomas, con soporte declarado de castellano, ingles, chino, frances, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes y arabe.
- No se documenta soporte nativo de tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No dispone de vision ni audio.

## Casos de uso

- Clasificacion de tickets y correos: el modelo puede asignar categorias o prioridades a textos cortos con latencia minima en CPU, adecuado para volumenes altos donde un modelo mayor seria costoso.
- Extraccion de campos estructurados: dado un fragmento de texto, generar JSON con entidades concretas (fechas, importes, nombres), aprovechando su capacidad de salida estructurada y su contexto de 32.768 tokens para documentos de varias paginas.
- Asistente local on-device: ejecutado con el runtime Kjarni en CLI, Python, Rust, C#, C++, Go o mediante GGUF Q4_K_M, sirve para respuestas cortas y resumen de notas sin conexion ni servidor.
- Preprocesado en pipelines de datos: normalizacion, reformateo y limpieza de registros antes de pasarlos a un modelo mayor, reduciendo coste en la etapa de mayor volumen.
- Moderacion y filtrado preliminar: deteccion de contenido fuera de politica en comentarios o mensajes, como primera capa antes de una revision humana o de un modelo mas capaz.
- Generacion de respuestas FAQ: atencion automatizada de preguntas frecuentes con contexto acotado, donde la velocidad en CPU y el bajo coste por consulta son prioritarios sobre la profundidad de razonamiento.
- Prototipado rapido de aplicaciones de chat: validacion de flujos conversacionales y de integracion con el SDK de Kjarni antes de migrar a un modelo mayor de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo remite a la model card oficial de Qwen para datos de evaluacion, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada: en torno a 1 GB en FP16 para los pesos safetensors; aproximadamente 0,3-0,4 GB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque no las aprovecha por su tamano.
- CPU: viable en cualquier CPU moderna; la model card indica que es rapido en CPU y que la variante GGUF de 4 bits genera mas rapido en CPU que la de precision completa.
- Despliegue: runtime nativo Kjarni (CLI, Python, Rust, C#, C++, Go), con soporte de `--gpu` o `device="gpu"` para GPU y `--gguf` o `quantized=True` para la variante de 4 bits. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada, aunque el archivo GGUF es compatible con runtimes estandar de GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (este) | 494 M | 32.768 | Apache 2.0 | Hugging Face, runtime Kjarni |
| Qwen2.5-1.5B-Instruct | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | no disponible en la informacion | no disponible | Apache 2.0 (Qwen Research) | Hugging Face |
| SmolLM2-360M-Instruct | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |

Los datos de los modelos alternativos no estan disponibles en la informacion proporcionada; la comparativa se limita a la categoria y al linaje de la familia Qwen 2.5.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion en preguntas factuales y en razonamiento de varios pasos, dado su tamano reducido.
- Calidad limitada en tareas de razonamiento largo, matematicas complejas y generacion de codigo extenso; la model card lo orienta a respuestas cortas, clasificacion y salida estructurada.
- Ventana de contexto de 32.768 tokens declarada, pero el rendimiento efectivo en contextos muy largos no esta validado en la informacion disponible.
- Cobertura multilingue desigual: el castellano esta soportado, pero la calidad en idiomas distintos del ingles y el chino puede ser inferior.
- No se documenta alineacion adicional ni filtros de seguridad especificos en este espejo; hereda los sesgos y el comportamiento del modelo original de Qwen.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el espejo no esta afiliado ni respaldado por Alibaba ni por el equipo Qwen.
- El repositorio tiene 780 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria independiente.

## Enlaces

- Repositorio del espejo: https://huggingface.co/kjarni-ai/Qwen2.5-0.5B-Instruct
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- GGUF oficial: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Runtime Kjarni: https://kjarni.ai
- SDK Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
