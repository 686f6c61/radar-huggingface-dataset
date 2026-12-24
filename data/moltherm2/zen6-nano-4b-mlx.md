# moltherm2/zen6-nano-4b-mlx

## Resumen
Zen 6 Nano (4B) es un modelo multimodal de tipo imagen-texto a texto desarrollado por Hanzo AI y Zen LM, distribuido en el repositorio `moltherm2/zen6-nano-4b-mlx` en formato nativo de Apple Silicon MLX con cuantizacion ternaria de 2 bits en base Hadamard. El modelo parte de una arquitectura tipo Qwen 3.5 (segun la etiqueta `prism_hadamard_qwen35`) y se ha post-entrenado con tecnicas de STE QAT (quantization-aware training) para operar en precision ternaria, incorporando la identidad Zen 6 y capacidades de agente con llamadas a herramientas bajo el protocolo MCP.

Su relevancia actual radica en que combina un tamano de 4B parametros con un formato optimizado para Apple Silicon (M1 a M4 Max), lo que permite ejecutar inferencia multimodal en equipos de consumo con memoria unificada. El repositorio ocupa 2,0 GB, incluyendo una torre de vision en FP16 y un runtime especifico con soporte Hadamard. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen 3.5 (etiqueta `prism_hadamard_qwen35`), con torre de vision FP16 |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria de 2 bits (2-bit affine Hadamard), pesos en safetensors; torre de vision en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer multimodal con una torre de vision en FP16 y un backbone de lenguaje cuantizado a 2 bits ternarios mediante una transformacion Hadamard afín. Los pesos en `model.safetensors` contienen parametros post-entrenados con STE QAT (straight-through estimator quantization-aware training) en base Hadamard, lo que permite mantener la precision ternaria durante el ajuste fino. La etiqueta `prism_hadamard_qwen35` sugiere que la arquitectura subyacente deriva de Qwen 3.5, aunque no se detallan los datos de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el uso de cuantizacion ternaria de 2 bits con transformacion Hadamard, que reduce el tamano de los pesos y facilita la ejecucion en memoria unificada de Apple Silicon. El repositorio incluye un directorio `runtime/` con soporte Hadamard-aware y un modulo `vision_artifact.py` para cargar el modelo multimodal (vision y texto) de forma programatica. No se especifican detalles sobre decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Soporte de llamadas a herramientas (tool calling / function calling) mediante el protocolo MCP, con etiquetas `tool_call` en el formato de salida.
- Capacidades de agente y razonamiento multi-paso orientadas a flujos MCP.
- Identidad Zen 6 integrada en el post-entrenamiento.
- Ejecucion nativa en Apple Silicon mediante MLX.
- Capacidades multilingues: no disponible.

## Casos de uso
- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con entrada de imagen y texto directamente en Apple Silicon, aprovechando el formato MLX de 2 bits para reducir el consumo de memoria unificada.
- Agente MCP en escritorio: gracias al soporte de tool calling con etiquetas `tool_call`, puede integrarse en flujos de agentes que invocan herramientas externas via MCP en un entorno local.
- Analisis de imagenes en local: la torre de vision en FP16 permite describir, clasificar o extraer informacion de imagenes sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Prototipado rapido de aplicaciones multimodales: el runtime incluido (`vision_artifact.py`) facilita cargar el modelo y el procesador en scripts de investigacion o demos.
- Automatizacion de tareas de escritorio con agentes: el modelo puede encadenar llamadas a herramientas para ejecutar acciones en el sistema local dentro de un bucle de razonamiento multi-paso.
- Evaluacion de cuantizacion ternaria: util como referencia para investigadores que estudian el impacto de la cuantizacion 2-bit Hadamard en modelos multimodales de 4B.
- Inferencia offline en portatiles: el tamano de repositorio de 2,0 GB y el formato MLX permiten desplegar el modelo en equipos M1/M2/M3/M4 Max sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: no disponible de forma verificada; el repositorio ocupa 2,0 GB, pero el recuento de parametros no esta verificado y no se debe inferir el consumo de memoria a partir del tamano de los pesos.
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 Max (el modelo esta disenado para MLX y Apple Silicon).
- Compatibilidad con GPU consumer: orientado a Apple Silicon; no se indica soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: MLX (libreria nativa), con `quickstart.py` y runtime incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 Nano (4B) MLX | 4B (no verificado) | no disponible | Imagen-texto a texto | Apache-2.0 | Hugging Face (repo `moltherm2/zen6-nano-4b-mlx`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos alternativos de la misma categoria.

## Limitaciones y advertencias
- El recuento de parametros de 4B no esta verificado; no se debe inferir el tamano real de pesos ni el consumo de VRAM a partir de el.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- No hay datos de benchmarks, por lo que el rendimiento real en tareas de razonamiento, codigo o vision no esta cuantificado.
- La cuantizacion ternaria de 2 bits puede degradar la precision frente al modelo original en FP16/BF16; no se documenta el impacto.
- El modelo esta orientado a Apple Silicon (MLX); su uso en otras plataformas no esta soportado de forma nativa.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos.
- La licencia Apache-2.0 permite uso comercial, pero se deben preservar los avisos de atribucion en `NOTICE`.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/moltherm2/zen6-nano-4b-mlx
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
