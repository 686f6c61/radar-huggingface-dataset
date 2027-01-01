# LaertesAI/Nostos-0.6B-MLX-8bit

## Resumen

Nostos-0.6B-MLX-8bit es la cuantizacion oficial en 8 bits (group_size=64) del modelo LaertesAI/Nostos-0.6B, un ajuste fino de Qwen3-0.6B especializado en enrutamiento de llamadas a herramientas con JSON estricto y abstención ante peticiones fuera de alcance. Lo desarrolla LaertesAI y esta pensado para ejecutarse de forma nativa en Apple Silicon (M1/M2/M3/M4) mediante la libreria MLX de Apple y mlx-lm.

El modelo resuelve un problema concreto en pipelines de agentes locales: decidir que herramienta invocar, generar la llamada con un esquema JSON valido y abstenerse cuando la peticion no corresponde a ninguna herramienta disponible. Segun la model card, alcanza un 91.8% en esquemas no vistos durante el entrenamiento, lo que supone +56.4 puntos sobre el modelo base Qwen3-0.6B.

Su relevancia actual radica en que ofrece capacidades de tool calling y function calling en un tamano de 0.6B parametros, con licencia Apache 2.0 y un repositorio de 0.6 GB, lo que permite desplegarlo en portatiles con Apple Silicon sin depender de servicios en la nube. Esta distribuido en formato safetensors para MLX y soporta ingles y aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ajuste fino de Qwen3-0.6B) |
| Parametros totales | 0.6B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (group_size=64) |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer denso de aproximadamente 0.6B parametros, sobre el que LaertesAI realizo un ajuste fino orientado a tool calling estricto y abstención. Esta version concreta es una cuantizacion en 8 bits con group_size=64 realizada por el propio autor mediante herramientas de MLX para Apple Silicon, con relacion `base_model_relation: quantized` respecto al modelo BF16 original.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal declarada es el comportamiento de enrutamiento: el modelo genera JSON estricto para invocar herramientas y se abstiene explicitamente cuando la peticion queda fuera del alcance de las herramientas disponibles. Los tags indican soporte para MCP (Model Context Protocol) y uso como agente de programacion.

## Capacidades

- Generacion de texto conversacional en ingles y aleman.
- Tool calling y function calling con salida JSON estricta.
- Abstención ante peticiones fuera de alcance (out-of-scope abstention).
- Enrutamiento de herramientas sobre esquemas no vistos durante el entrenamiento (segun la model card, 91.8% de acierto).
- Integracion en flujos de agentes de programacion (tag coding-agent).
- Soporte declarado para MCP (Model Context Protocol).
- Ejecucion local en Apple Silicon mediante mlx-lm y LM Studio (motor MLX).
- Servidor local compatible con API OpenAI a traves de `mlx_lm.server`.
- Capacidad multimodal, vision y audio: no disponible.

## Casos de uso

- Enrutamiento de herramientas en asistentes locales: el modelo decide que funcion invocar y construye el JSON de argumentos, ejecutandose en el propio Mac del usuario sin enviar datos a servicios externos.
- Agentes de programacion en local: con los tags coding-agent y MCP, puede seleccionar herramientas de un entorno de desarrollo (busqueda en repositorio, edicion de archivos) dentro de un bucle de agente gestionado por el harness Penelope.
- Control de abstención en sistemas de atencion automatizada: cuando la consulta cae fuera del catalogo de funciones disponibles, el modelo devuelve una abstencion en lugar de inventar una llamada, lo que reduce errores en produccion.
- Servidor complementario compatible con OpenAI: mediante `mlx_lm.server` se expone en el puerto 8081 y puede sustituir a un endpoint remoto en prototipos que ya usan el formato de la API de OpenAI.
- Clasificacion y extraccion estructurada en pipelines de datos: el ajuste en JSON estricto permite usarlo como primer eslabon para convertir texto libre en llamadas o registros estructurados antes de pasarlos a un modelo mayor.
- Despliegue en portatiles Apple Silicon para demos y pruebas offline: el repo de 0.6 GB y la integracion con LM Studio permiten probar flujos de tool calling sin GPU dedicada ni conexion a internet.
- Integracion en flujos MCP: al declarar soporte de MCP, puede actuar como router entre un cliente y varios servidores de herramientas expuestos por ese protocolo.

## Benchmarks y rendimiento

La model card solo publica un dato agregado de evaluacion:

| Metrica | Nostos-0.6B (8-bit MLX) | Qwen3-0.6B base |
|---|---|---|
| Acierto en esquemas no vistos | 91.8% | 35.4% (inferido de +56.4 pts) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El desglose completo de benchmarks se remite a la model card del modelo BF16 original.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 0.6 GB en disco; en Apple Silicon la memoria unificada necesaria para inferencia sera del orden de 1 GB o menos, aunque no se publica una cifra oficial.
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 (unico backend soportado por esta cuantizacion, ya que usa MLX).
- Compatibilidad con GPU consumer NVIDIA/AMD: no disponible en este repositorio; para esas plataformas el autor publica la version GGUF (LaertesAI/Nostos-0.6B-GGUF).
- Opciones de despliegue: `mlx_lm.generate` para inferencia puntual, `mlx_lm.server` como servidor compatible con OpenAI y LM Studio en macOS con motor MLX. No se mencionan vLLM, TGI ni Ollama para esta version concreta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nostos-0.6B-MLX-8bit | 0.6B | no disponible | Tool calling JSON estricto + abstención | Apache 2.0 | Hugging Face (MLX) |
| LaertesAI/Nostos-0.6B (BF16) | 0.6B | no disponible | Mismo modelo sin cuantizar | Apache 2.0 | Hugging Face |
| LaertesAI/Nostos-0.6B-GGUF | 0.6B | no disponible | Misma familia en GGUF para Ollama/LM Studio | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0.6B | no disponible | Modelo generalista sin ajuste de tool routing | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de 0.6B de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (0.6B): su uso previsto es el enrutamiento de herramientas y la abstención; no esta orientado a razonamiento complejo ni a generacion larga de alta calidad.
- Solo soporta ingles y aleman de forma declarada; el rendimiento en castellano no esta documentado.
- La cuantizacion en 8 bits puede introducir una ligera perdida de precision frente al BF16 original; no se publican metricas comparativas entre ambas versiones.
- Riesgo de alucinacion en argumentos JSON cuando el esquema es ambiguo; el mecanismo de abstención mitiga las peticiones fuera de alcance, pero no los errores de argumento dentro de alcance.
- Esta version concreta solo funciona con MLX y Apple Silicon; no es portable a CUDA ni a CPU x86 sin recurrir a otras cuantizaciones del mismo modelo.
- El recuento de parametros de 0.6B figurado en el nombre no ha sido verificado por el autor de esta ficha.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha; no hay evidencia de uso en produccion por terceros.
- La documentacion no especifica la longitud de contexto soportada, lo que impide planificar conversaciones multi-turno largas sin validarlo previamente.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero debe conservarse el aviso de licencia y atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LaertesAI/Nostos-0.6B-MLX-8bit
- Modelo base BF16: https://huggingface.co/LaertesAI/Nostos-0.6B
- Cuantizaciones GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Demo en navegador (WASM Arena): https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Familia Telemach 1.5B (BF16): https://huggingface.co/LaertesAI/Telemach-1.5B
- Familia Telemach 1.5B (GGUF): https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
- Familia Telemach 1.5B (MLX-4bit): https://huggingface.co/LaertesAI/Telemach-1.5B-MLX-4bit
- Familia Telemach 7B (BF16): https://huggingface.co/LaertesAI/Telemach-7B
- Familia Telemach 7B (GGUF): https://huggingface.co/LaertesAI/Telemach-7B-GGUF
- Harness Penelope (Rust): https://github.com/LaertesAI/Penelope
