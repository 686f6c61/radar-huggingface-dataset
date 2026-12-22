# mauroneto/LFM3-1.7B-BR-mlx-4bit

## Resumen

LFM3-1.7B-BR-mlx-4bit es una cuantizacion a 4 bits en formato MLX del modelo fabriciocarraro/LFM3-1.7B-BR, un ajuste en portugues de Brasil del modelo base LiquidAI/LFM3-1.7B de Liquid AI. Lo publica el usuario mauroneto y su proposito es habilitar generacion de texto en dispositivo (iPhone y Mac) mediante MLX Swift, con un peso aproximado de 1 GB. La unica modificacion respecto al modelo fuente es la cuantizacion de los pesos; no hay entrenamiento adicional, fusion ni poda.

El modelo resuelve el problema de ejecutar un LLM de 1.7B parametros especializado en portugues de Brasil en hardware Apple con memoria limitada, sin depender de la nube. Es relevante para desarrolladores que quieren integrar un asistente conversacional en aplicaciones iOS o macOS con un footprint de alrededor de 1 GB. La arquitectura subyacente es la de la familia LFM3 de Liquid AI; los detalles concretos de arquitectura, contexto y entrenamiento no se detallan en la informacion disponible de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia Liquid AI); detalles especificos no disponibles |
| Parametros totales | 1.7B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con group size 64 (MLX) |
| Idiomas soportados | Portugues (pt, pt-BR) |
| Licencia | LFM Open License v1.0 (licencia "other", con restricciones de uso comercial segun ingresos del licenciatario) |
| Formato de pesos | MLX safetensors (cuantizados a 4 bits) |

## Arquitectura y entrenamiento

Este repositorio no introduce entrenamiento propio: es una conversion de formato de los pesos de fabriciocarraro/LFM3-1.7B-BR (revision bb31057c3f18d290cdd2b402d098517ac34231ab, en bf16) a MLX 4 bits. La conversion se realizo con mlx-vlm 0.8.5 mediante el comando `mlx_vlm.convert --hf-path <source> -q --q-bits 4 --q-group-size 64`, ya que mlx-lm no lee LFM3 todavia. Segun la model card, Liquid AI convirtio sus pesos oficiales de LFM3 a MLX del mismo modo.

El modelo base LFM3-1.7B lo desarrollo Liquid AI y el post-entrenamiento en portugues de Brasil lo realizo Fabricio Carraro. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) y las innovaciones tecnicas de la arquitectura LFM3 no se especifican en la informacion disponible; la model card remite a la ficha de fabriciocarraro/LFM3-1.7B-BR para benchmarks, usos previstos y limitaciones.

## Capacidades

- Generacion de texto en portugues de Brasil (pt-BR).
- Generacion conversacional (pipeline text-generation, tag conversational).
- Ejecucion en dispositivo en iPhone y Mac mediante MLX Swift.
- Inferencia cuantizada a 4 bits con group size 64, con un peso aproximado de 1 GB.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al portugues segun los metadatos (idioma pt).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en aplicaciones iOS: el modelo puede integrarse con MLX Swift para ofrecer respuestas en portugues de Brasil sin conexion, con un peso de aproximadamente 1 GB que cabe en la memoria de un iPhone moderno.
- Chatbot de atencion al cliente en portugues de Brasil: adecuado para conversaciones en pt-BR en entornos donde no se quiere enviar datos a la nube, ejecutandose localmente en dispositivos Apple.
- Generacion de borradores de texto en macOS: para redaccion asistida en portugues de Brasil dentro de aplicaciones de escritorio, aprovechando la inferencia local con MLX.
- Prototipado rapido de aplicaciones de IA en Apple Silicon: el formato MLX y el tamano reducido permiten iterar en Mac sin infraestructura de GPU dedicada.
- Educacion y pruebas de modelos en pt-BR: util para investigadores que quieran evaluar un LLM pequeno especializado en portugues de Brasil en hardware de consumo.
- Procesamiento de texto local con privacidad: al ejecutarse en dispositivo, el modelo es adecuado para tareas donde los datos no deben salir del dispositivo del usuario.
- Nota: la model card advierte que el modelo no es un dispositivo medico y que cualquier texto sobre consultas es un borrador que debe revisar un profesional cualificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha de fabriciocarraro/LFM3-1.7B-BR para los benchmarks del modelo fuente.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1 GB de peso en cuantizacion 4 bits (tamano del repo: 1.0 GB); la memoria total de inferencia sera mayor por el estado de KV y el runtime, aunque no se especifica.
- GPU recomendadas: hardware Apple con soporte MLX (Apple Silicon en Mac e iPhone); no se mencionan GPU NVIDIA.
- Cabe en hardware de consumo: si, en dispositivos Apple compatibles con MLX Swift (iPhone y Mac).
- Opciones de despliegue: MLX y MLX Swift (mlx-swift-lm); la model card indica que mlx-lm no lee LFM3 todavia y que la conversion se hizo con mlx-vlm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-BR-mlx-4bit (este) | 1.7B (no verificado) | no disponible | LFM Open License v1.0 | MLX 4-bit | Cuantizacion de LFM3-1.7B-BR para Apple |
| fabriciocarraro/LFM3-1.7B-BR | 1.7B (no verificado) | no disponible | LFM Open License v1.0 | bf16 (safetensors) | Modelo fuente en pt-BR |
| LiquidAI/LFM3-1.7B | 1.7B (no verificado) | no disponible | LFM Open License v1.0 | safetensors | Modelo base de Liquid AI |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo comete errores, incluidos numeros incorrectos y afirmaciones atribuidas a la persona equivocada.
- Limitaciones de idioma: el modelo esta orientado al portugues (pt-BR); no se declara soporte multilingue.
- Restricciones de licencia: LFM Open License v1.0 limita el uso comercial segun los ingresos del licenciatario; hay que leer la licencia antes de usarlo.
- No es un dispositivo medico ni ha sido validado para uso clinico; cualquier texto sobre consultas es un borrador que requiere revision profesional.
- No es una version oficial de Liquid AI: el repositorio solo cambia el formato de los pesos.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo en bf16; no se proporcionan metricas de esa degradacion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mauroneto/LFM3-1.7B-BR-mlx-4bit
- Modelo fuente (pt-BR): https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Liquid AI: https://www.liquid.ai/
- MLX: https://github.com/ml-explore/mlx
- MLX Swift LM: https://github.com/ml-explore/mlx-swift-lm
- Fabrício Carraro en Hugging Face: https://huggingface.co/fabriciocarraro
