# cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

CyberNeurova-Qwen4-35B-A3B-abliterated-GGUF es una distribucion en formato GGUF de la version "abliterated" (sin los mecanismos de rechazo alineados) del modelo Qwen4-35B-A3B, desarrollado por el colectivo cyberneurova. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de Qwen, con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, disenado para generacion de texto con un enfasis declarado en ciberseguridad y en investigacion de seguridad de la IA.

La relevancia de esta publicacion radica en tres factores: primero, ofrece cuantizaciones GGUF de un modelo MoE de gran tamano que, gracias a su bajo numero de parametros activos, puede ejecutarse en hardware de consumo con cuantizaciones de 4 bits; segundo, aplica el proceso de abliteration sobre los pesos en BF16 antes de cuantizar, de modo que la eliminacion de rechazos queda "horneada" en el modelo final; y tercero, incorpora una plantilla de chat con una identidad predefinida incluida en la cabecera del GGUF.

El repositorio ocupa 124,7 GB e incluye tres cuantizaciones (Q8_0, Q5_K_M y Q4_K_M). No se han publicado resultados de benchmarks ni metricas de rendimiento en la informacion disponible, y el modelo no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con bloques de atencion lineal GatedDeltaNet |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token; 8 de 256 expertos activados por token |
| Longitud de contexto | Hasta 32.768 tokens en la configuracion de ejemplo (llama.cpp con `-c 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | Q8_0 (56 GB), Q5_K_M (38 GB), Q4_K_M (24 GB). No se soportan Q2_K ni Q3_K |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | other (no se detalla el texto de la licencia) |
| Formato de pesos | GGUF (derivados de pesos BF16 del modelo abliterated) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 256 expertos por capa, de los cuales se activan 8 por token, lo que resulta en 3.000 millones de parametros activos sobre un total de 35.000 millones. La model card menciona explicitamente bloques de atencion lineal GatedDeltaNet que contienen tensores `ple_conv1d`; la presencia de estos tensores con formas incompatibles con cuantizaciones de 2 y 3 bits es la razon tecnica por la que el autor no ofrece cuantizaciones por debajo de Q4_K_M.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El proceso de abliteration se aplico sobre los pesos en BF16 antes de la cuantizacion, de modo que la modificacion de comportamiento queda fijada a plena precision y se propaga a todas las cuantizaciones derivadas. La plantilla de chat, que incluye una identidad predefinida ("identity bake"), esta serializada en la cabecera del fichero GGUF. El formato GGUF serializa todos los pesos de los expertos, no solo los activos.

## Capacidades

- Generacion de texto en ingles con arquitectura MoE de 35B parametros totales y 3B activos.
- Razonamiento multi-paso y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no verificado con benchmarks en la informacion disponible).
- Comportamiento "uncensored": la abliteration elimina los mecanismos de rechazo, lo que permite respuestas sobre temas que el modelo base rechazaria.
- Enfoque declarado en ciberseguridad y seguridad de la IA, segun la descripcion del autor.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de la IA: el modelo permite estudiar el comportamiento de modelos abliterated frente a los alineados, comparando respuestas sobre prompts sensibles en un entorno controlado y con fines de auditoria.
- Analisis de codigo y vulnerabilidades: con 3B parametros activos y contexto de 32K, puede procesar fragmentos de codigo extensos en tareas de revision estatica, siempre que se valide su salida con herramientas deterministas.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M (24 GB) permite ejecutar un MoE de 35B en una GPU de consumo de gama alta o en configuraciones CPU+GPU con llama.cpp, algo inviable con un modelo denso del mismo tamano.
- Red teaming de pipelines de moderacion: al carecer de rechazos, sirve para generar casos adversarios y probar la robustez de filtros y clasificadores de contenido en sistemas de moderacion.
- Generacion de texto tecnico en ingles: redaccion de documentacion, informes y contenido tecnico en ingles con un coste de inferencia reducido gracias a los 3B parametros activos.
- Experimentacion con cuantizaciones MoE: util para investigadores que estudian el impacto de la cuantizacion en modelos con atencion lineal y expertos dispersos, dado que el autor documenta las limitaciones de los formatos de baja precision.
- Fine-tuning posterior sobre dominio de ciberseguridad: el formato GGUF no es el adecuado para entrenamiento, pero el modelo abliterated en BF16 del que deriva si podria servir de base para ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q8_0 requiere 64 GB o mas; Q5_K_M, 48 GB o mas; Q4_K_M, 32 GB o mas (cifras indicadas por el autor; el tamano del fichero es de 56, 38 y 24 GB respectivamente).
- GPU recomendadas: para Q8_0, A100 80 GB o H100; para Q5_K_M, A100 40 GB o dos GPU de 24 GB; para Q4_K_M, RTX 4090 (24 GB) con offload parcial o configuracion CPU+GPU.
- Cabe en GPU de consumo: Q4_K_M es la opcion viable en una RTX 4090 o RTX 3090, aunque el tamano del fichero (24 GB) deja poco margen para el contexto KV; se recomienda offload de capas a CPU o RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) y llama-cpp-python, segun los ejemplos de la model card. Compatibilidad con vLLM, TGI u Ollama no confirmada en la informacion disponible.
- Parametros de ejecucion sugeridos por el autor: `--chat-template qwen2`, `-ngl 99`, `-c 32768`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| CyberNeurova-Qwen4-35B-A3B-abliterated-GGUF | 35B | 3B | 32K (config. ejemplo) | other | GGUF | Abliterated, solo ingles |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | safetensors | Modelo original alineado |
| Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF | 35B | 3B | no disponible | apache-2.0 | GGUF, safetensors | Variante abliterated de la generacion anterior |
| HauhauCS 35B-A3B-abliterated-i1-GGUF | 35B | 3B | no disponible | apache-2.0 | GGUF, safetensors | Otra variante abliterated de 35B-A3B |

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo: puede generar contenido danino, ilegal o inseguro sin las salvaguardas del modelo base. No es apto para despliegue orientado al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion en tareas factuales, agravado por la ausencia de benchmarks publicados que permitan calibrar su fiabilidad.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- La licencia es "other" y no se detalla su texto: es imprescindible revisar las condiciones del modelo base Qwen4-35B-A3B y del repositorio abliterated antes de cualquier uso comercial.
- No se ofrecen cuantizaciones por debajo de Q4_K_M por incompatibilidad tecnica de los tensores `ple_conv1d` de GatedDeltaNet con 2 y 3 bits, lo que limita el despliegue en hardware con menos de 32 GB.
- La plantilla de chat incluye una identidad predefinida ("identity bake") serializada en el GGUF, lo que puede condicionar el comportamiento del modelo de forma no evidente.
- El repositorio no registra descargas ni likes, y no hay evidencia de validacion independiente de las cuantizaciones.
- El autor no publica resultados de evaluacion de calidad tras la abliteration ni tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated-GGUF
- Modelo abliterated en BF16: https://huggingface.co/cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://cyberneurova.ai
- Articulo sobre modelos abliterated: https://aiaidatanews.com/en/abliterated-models/
