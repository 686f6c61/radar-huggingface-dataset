# abacusai/Smaug-gemma-4-31B-it-faithful-MLX-8bit

## Resumen

Smaug-gemma-4-31B-it-faithful-MLX-8bit es la build cuantizada a 8 bits en formato MLX del modelo Smaug-gemma-4-31B-it-faithful de Abacus.AI, a su vez derivado de `google/gemma-4-31B-it` con un DIAL (Dynamic Inference-Time Activation Levels) fusionado en los pesos. Un DIAL es un fichero pequeno de niveles de activacion que modifica el comportamiento del modelo sin necesidad de fine-tune, adaptador ni system prompt; en este caso el DIAL se ha integrado directamente en los pesos, de modo que no requiere ningun artefacto adicional en inferencia.

El objetivo declarado del modelo es reducir la tasa de alucinacion en tareas de grounding sobre texto: segun el autor, la tasa HHEM de Vectara pasa de 6,58 % a 0,20 % con el modo de razonamiento desactivado ("thinking off"). Es un modelo multimodal image-text-to-text de 31B parametros nominales, empaquetado para Macs con Apple silicon mediante la libreria `mlx-vlm`.

Esta build concreta ocupa 33,77 GB de pesos y mantiene los pesos de vision en bf16 mientras cuantiza el resto a 8 bits (afin, group size 64) desde los pesos bf16 del repositorio principal. La relevancia practica es doble: permite ejecutar localmente en hardware Apple un modelo de 31B multimodal con una tasa de alucinacion muy baja, y demuestra el mecanismo DIAL como alternativa ligera al ajuste fino para controlar el comportamiento de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text derivado de google/gemma-4-31B-it; detalles de capas y atencion no disponibles) |
| Parametros totales | 31B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afin, group size 64 (MLX); pesos de vision en bf16; existe build alternativa MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-vlm`); existe build GGUF para llama.cpp, Ollama y LM Studio |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del transformer base (numero de capas, tipo de atencion, dimension del encoder de vision). Lo que se sabe es que Smaug-gemma-4-31B-it-faithful parte de `google/gemma-4-31B-it` y le fusiona un DIAL (Dynamic Inference-Time Activation Levels) en los pesos. Un DIAL es un fichero de niveles de activacion que altera el comportamiento del modelo en tiempo de inferencia sin fine-tune, adaptador ni system prompt; al estar fusionado en los pesos, la build resultante se comporta como un modelo normal.

No se han publicado datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset, ni sobre si hubo RLHF, DPO o aprendizaje por refuerzo. La cuantizacion de esta build se realizo desde los pesos bf16 del repositorio principal con `mlx-vlm 0.8.6` y `MLX 0.33.0`, en 8 bits con esquema afin y group size 64, dejando los pesos de vision en bf16.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: `image-text-to-text`, con tag `conversational`).
- Comprension de imagenes: la model card muestra ejemplos de descripcion de imagen y de generacion condicionada a una imagen, con pesos de vision en bf16.
- Modo de razonamiento configurable: soporta "thinking on" y "thinking off"; los numeros destacados de reduccion de alucinacion corresponden a "thinking off".
- Tool calling / function calling: la model card indica que la build fue probada con una llamada a herramienta, aunque no se documenta el protocolo.
- Grounding y fidelidad a la fuente: caso central del modelo, con reduccion declarada de la tasa HHEM de Vectara de 6,58 % a 0,20 % (bf16 del repo principal) y 0,20 % (2 de 1006) en esta build MLX 8-bit sobre el mismo conjunto publico.
- Servidor compatible con la API de OpenAI mediante `mlx_vlm.server`.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Resumen fiel de documentos: el modelo esta especificamente optimizado para responder usando solo la fuente proporcionada, lo que lo hace adecuado para resumir informes, contractual o documentacion con riesgo bajo de inventar contenido.
- Asistente RAG con grounding estricto: en pipelines de recuperacion aumentada, la baja tasa HHEM reduce las respuestas no soportadas por los fragmentos recuperados, ideal para bases documentales internas o atencion al cliente con material de referencia.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text, puede extraer informacion de capturas, tablas escaneadas o diagramas y responder preguntas sobre ellas.
- Revision de informes tecnicos y financieros: pide resumenes y verificacion de afirmaciones contra el documento original, con el modo "thinking off" para respuestas rapidas y deterministicas (temperatura 0).
- Desarrollo local en Mac con Apple silicon: ejecucion mediante `mlx-vlm` o servidor OpenAI-compatible para prototipos y entornos sin GPU NVIDIA, manteniendo un modelo de 31B multimodal.
- Agentes internos con tool calling: integrable en flujos que requieren invocar herramientas, con la limitacion de que esta build no tiene datos publicados de latencia ni de fiabilidad en tool calling.
- Evaluacion de mecanismos de control de comportamiento: util como referencia para estudiar DIAL frente a fine-tuning o prompting en tareas de faithfulness.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Tasa HHEM de Vectara (conjunto publico) | 0,20 % (2 de 1006) | Medido en esta build MLX 8-bit, segun la model card |
| Tasa HHEM de Vectara, repo principal (bf16) | 6,58 % → 0,20 % | Medicion propia del autor sobre el bf16 del repo principal, thinking off |
| MMLU, HumanEval, GSM8K u otros | no disponible | No se han publicado resultados en la informacion disponible |

## Requisitos de hardware

- Peso de los ficheros: 33,77 GB (build MLX 8-bit); build alternativa MLX 4-bit de 18,42 GB.
- Memoria pico de inferencia: 34,050 GB medidos en una prueba corta con MLX sobre Linux con GPU NVIDIA; se espera mas memoria con entradas largas.
- GPU recomendadas: no disponibles; la build esta pensada para Macs con Apple silicon y requiere memoria unificada suficiente para alojar los ~34 GB (equipos de 48 GB o 64 GB de memoria unificada en adelante son la referencia practica).
- Cabe en consumer GPU: no consta una prueba en GPU de consumo; en Apple silicon el requisito de memoria unificada de ~34 GB exige configuraciones altas (Mac Studio o MacBook Pro con 48 GB o mas).
- Opciones de despliegue: `mlx-vlm` (linea de comandos y `mlx_vlm.server` con API compatible con OpenAI) para MLX; para GGUF, llama.cpp, Ollama y LM Studio; en GPU NVIDIA se ha verificado con MLX sobre Linux, no en Mac.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Smaug-gemma-4-31B-it-faithful-MLX-8bit (este) | 31B (sin verificar) | no disponible | MLX 8-bit, 33,77 GB | apache-2.0 | HHEM Vectara 0,20 % (2/1006) |
| Smaug-gemma-4-31B-it-faithful-MLX-4bit | 31B (sin verificar) | no disponible | MLX 4-bit, 18,42 GB | apache-2.0 | no disponible en esta build |
| Smaug-gemma-4-31B-it-faithful (bf16, repo principal) | 31B (sin verificar) | no disponible | bf16 | apache-2.0 | HHEM Vectara 6,58 % → 0,20 % |
| Smaug-gemma-4-31B-it-faithful-GGUF | 31B (sin verificar) | no disponible | GGUF | apache-2.0 | no disponible en esta build |
| google/gemma-4-31B-it (base) | 31B (sin verificar) | no disponible | no disponible | no disponible en la informacion | no disponible |

No se dispone de datos de modelos comparables de terceros (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- La build MLX 8-bit no ha sido probada en Mac; el autor solo declara haberla cargado y respondido peticiones de prueba con MLX sobre Linux con GPU NVIDIA (thinking on, thinking off, tool call e imagen).
- El pico de memoria medido es de 34,050 GB en una prueba corta; con entradas largas el consumo aumentara, por lo que los equipos con memoria unificada justa pueden sufrir fallos de memoria.
- Los numeros principales (6,58 % → 0,20 %) se midieron en los pesos bf16 del repositorio principal en ejecuciones propias del autor, no en esta build; en esta build el resultado declarado es 0,20 % (2 de 1006), sin detallar metodologia completa.
- El modo de razonamiento debe mantenerse desactivado ("thinking off") para reproducir los resultados destacados de reduccion de alucinacion; con thinking on el comportamiento no esta documentado.
- No hay datos publicados de sesgos, idiomas soportados, longitud de contexto ni de rendimiento en tareas generales (codigo, matematicas, multilingual).
- La licencia de este repositorio es apache-2.0, pero la model card remite a los avisos del repositorio principal (`LICENSE` y `NOTICE`) para las condiciones finales; conviene revisar tambien las condiciones del modelo base google/gemma-4-31B-it antes de un uso comercial.
- El recuento de parametros indicado en el nombre del modelo no esta verificado.
- Riesgo de alucinacion no eliminado: los resultados HHEM son sobre un conjunto publico concreto y no garantizan fidelidad en dominios nuevos ni con documentos muy largos.
- Repositorio recien creado (0 descargas, 0 likes en la informacion disponible): ecosistema de pruebas comunitarias limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-MLX-8bit
- Modelo base (bf16): https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful
- Build MLX 4-bit: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-MLX-4bit
- Build GGUF: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-GGUF
- Blog de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion de modelos DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Web de Abacus.AI: https://abacus.ai
