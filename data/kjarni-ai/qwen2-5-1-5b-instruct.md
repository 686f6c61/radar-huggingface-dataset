# kjarni-ai/Qwen2.5-1.5B-Instruct

## Resumen

Qwen2.5-1.5B-Instruct es un modelo de lenguaje conversacional de 1.500 millones de parametros desarrollado por el equipo Qwen de Alibaba y publicado en septiembre de 2024 bajo licencia Apache 2.0. Forma parte de la familia Qwen2.5, que cubre desde 0,5B hasta 72B parametros, y esta disenado para seguir instrucciones, generar salida estructurada como JSON y mantener conversaciones multi-turno en mas de 29 idiomas.

El repositorio kjarni-ai/Qwen2.5-1.5B-Instruct es una redifusion sin modificaciones de los pesos originales de Qwen, empaquetada para ejecutarse con Kjarni, una libreria nativa (sin runtime de Python) que permite invocar el modelo desde linea de comandos, Python, Rust, C#, C++ y Go. Incluye tanto los pesos en safetensors en precision completa (aproximadamente 3,1 GB) como el fichero GGUF de 4 bits q4_k_m generado por Qwen.

Su relevancia practica radica en que cabe en CPU de portatil y en GPUs de consumo, con una ventana de contexto de 32.768 tokens, lo que lo convierte en una opcion realista para inferencia local, prototipado rapido y despliegues en el borde sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), con RoPE, SwiGLU y RMSNorm; atencion con GQA |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Pesos completos en safetensors; GGUF q4_k_m (4 bits) incluido en el repo |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, vi, th, ar (la model card original indica mas de 29 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y atencion con grouped-query attention (GQA), lo que reduce el coste de memoria de la cache KV frente a atencion multi-cabeza clasica. Al ser un modelo denso, todos los parametros se activan en cada token generado.

Los detalles de entrenamiento (numero de tokens, composicion del corpus, fases de ajuste supervisado y preferencias) no se reproducen en esta redifusion: la model card remite explicitamente a la model card original de Qwen para datos de entrenamiento, benchmarks y uso previsto. El repositorio no modifica ningun fichero de pesos respecto a la revision original de Qwen; solo sustituye el README y anade el GGUF q4_k_m oficial de Qwen.

## Capacidades

- Generacion de texto conversacional multi-turno con seguimiento de instrucciones.
- Generacion de salida estructurada, incluido JSON.
- Razonamiento basico y respuesta a preguntas; capacidad de matematicas y codigo limitada por el tamano de 1,5B.
- Soporte multilingue en mas de 29 idiomas, con 13 idiomas declarados explicitamente en los metadatos (incluido el espanol).
- Lectura de contextos de hasta 32.768 tokens.
- Integracion con tool calling / function calling a traves del formato de chat de Qwen2.5 (no documentado de forma especifica en esta redifusion).
- Ejecucion local nativa mediante la libreria Kjarni desde CLI, Python, Rust, C#, C++ y Go, con soporte opcional de GPU (`--gpu` / `device="gpu"`) y de pesos cuantizados (`--gguf` / `quantized=True`).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatil: el modelo se ejecuta en CPU con los pesos q4_k_m y permite mantener dialogos multi-turno sin conexion ni servicios externos, util para entornos con requisitos de privacidad.
- Clasificacion y extraccion de informacion estructurada: su capacidad para generar JSON lo hace adecuado para convertir texto libre en campos tipados dentro de pipelines de ingestion de datos.
- Prototipado rapido de aplicaciones de chat: la API de Kjarni en seis lenguajes permite integrar el modelo en una prueba de concepto en minutos, sin desplegar un servidor de inferencia.
- Generacion de resumenes de documentos de hasta 32.768 tokens: adecuado para condensar informes, articulos o transcripciones de longitud media en una sola pasada.
- Traduccion y atencion multilingue: con soporte para espanol, ingles, chino, frances, aleman y otros, sirve para tareas de traduccion ligera o normalizacion de texto en varias lenguas.
- Automatizacion de tareas de edicion de texto: reescritura, correccion de estilo y generacion de variaciones sobre plantillas, ejecutandose en el borde o en un portatil de desarrollo.
- Componente de bajo coste en pipelines de agentes: como modelo auxiliar para subtareas simples (formateo, extraccion, clasificacion) delegando el razonamiento complejo a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta redifusion remite a la model card original de Qwen para los datos de evaluacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,1 GB para los pesos en precision completa (bf16/fp16); en torno a 1 GB para el GGUF q4_k_m. La cache KV para 32.768 tokens anade memoria adicional segun el lote y la implementacion.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para los pesos completos (RTX 3050, RTX 4060, T4, L4); con cuantizacion de 4 bits cabe en GPUs de 2 GB.
- CPU: viable en CPU de portatil moderna, especialmente con los pesos q4_k_m; la model card indica que el modelo "sigue siendo rapido en una CPU de portatil".
- Opciones de despliegue: libreria Kjarni (nativa, con bindings para Python, Rust, C#, C++ y Go); al ser pesos Qwen2.5 estandar, tambien es compatible con llama.cpp, Ollama, vLLM y TGI, aunque la model card no lo documenta explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (este repo) | 1,54B | 32.768 | Apache 2.0 | Pesos identicos a Qwen original; empaquetado para Kjarni con GGUF q4_k_m |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 | Mismo equipo; mas rapido pero peor seguimiento de instrucciones segun la model card |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 | Misma familia, mayor capacidad a costa de mas memoria |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Alternativa de tamano similar con contexto mayor y licencia mas restrictiva |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 1,5B parametros: capacidad de razonamiento, matematicas y codigo claramente inferior a modelos de mayor tamano; propenso a errores en tareas que requieren varios pasos logicos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el tamano reducido incrementa la probabilidad de respuestas factualmente incorrectas.
- Ventana de contexto de 32.768 tokens: suficiente para documentos medios, pero insuficiente para corpus muy extensos sin estrategias de troceado.
- Cobertura multilingue desigual: aunque declara 13 idiomas, la calidad varia y no se documenta evaluacion por idioma.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; la redifusion no esta afiliada ni respaldada por Alibaba ni por el equipo Qwen.
- El repositorio no aporta datos propios de entrenamiento ni evaluacion; para decisiones de produccion conviene consultar la model card original de Qwen.
- La integracion con Kjarni anade una dependencia de una libreria de terceros; verificar soporte, mantenimiento y compatibilidad de plataformas antes de adoptarla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen2.5-1.5B-Instruct
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Documentacion de Kjarni: https://kjarni.ai
- Instalador de Kjarni: https://kjarni.ai/install.sh
- Repositorio Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
