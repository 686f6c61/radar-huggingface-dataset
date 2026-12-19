# Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-MLX-4bit

## Resumen

K2-Horizon-0.9B-System1-oathburn-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo K2-Horizon-0.9B-System1-oathburn, publicado por el usuario Lucasgitguy-co. Se trata de una variante "abliterated" del modelo base K2-Horizon-0.9B-System1, en la que se han eliminado los mecanismos de rechazo (refusals) mediante la herramienta Oathburn. El modelo esta disenado para generacion de texto conversacional en ingles y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicacion es acotada: se trata de un modelo pequeno (aproximadamente 0,9 mil millones de parametros segun el nombre del identificador, aunque el recuento de parametros no esta verificado), orientado a ejecucion local en hardware Apple Silicon mediante la libreria mlx-lm. La cuantizacion a 4 bits con group size 64 reduce el peso del repositorio a 0,6 GB, lo que facilita su despliegue en equipos con memoria unificada limitada.

El modelo se presenta como una alternativa sin filtros de seguridad ("uncensored", "decensored") para tareas de generacion de texto, pero no se han publicado resultados de benchmarks ni detalles sobre el entrenamiento del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun la model card, el config lo hace identico a Llama; mlx-lm no tiene arquitectura k2_horizon) |
| Parametros totales | Aproximadamente 0,9B (segun el nombre del identificador; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (group size 64, convertido con mlx-lm 0.32.2) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, segun indica la model card: mlx-lm no dispone de una arquitectura `k2_horizon`, por lo que la conversion se realizo tratando el modelo como Llama. La cuantizacion se efectuo con `mlx_lm convert -q --q-bits 4` con group size 64, partiendo del modelo K2-Horizon-0.9B-System1-oathburn en bf16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es el proceso de "abliteration" mediante Oathburn, que elimina los rechazos del modelo base. El modelo base K2-Horizon-0.9B-System1 incluye la etiqueta "no-thinking" y "system-1", lo que sugiere un modo de generacion sin etiquetas think, pero no se detallan mas caracteristicas tecnicas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo "system-1" sin etiquetas think (generacion directa sin razonamiento explicito).
- Comportamiento sin filtros de rechazo (abliterated), orientado a responder a practicamente cualquier solicitud.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni matematicas avanzadas.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Generacion de texto local en Apple Silicon: el modelo puede ejecutarse con mlx-lm en equipos Mac con memoria unificada, gracias a su cuantizacion 4-bit y su tamano reducido (0,6 GB en disco).
- Prototipado de chatbots conversacionales en ingles: su naturaleza conversacional y su modo sin etiquetas think permiten respuestas directas en aplicaciones de chat sencillas.
- Experimentacion con modelos abliterated: util para investigadores que estudian el efecto de eliminar los mecanismos de rechazo en modelos pequenos.
- Generacion de texto creativo sin restricciones: el modelo puede emplearse en tareas de escritura donde se desea evitar filtros de contenido, aunque con las advertencias de seguridad correspondientes.
- Evaluacion de cuantizacion 4-bit en MLX: sirve como caso de estudio para medir la perdida de calidad al cuantizar un modelo de 0,9B a 4 bits con group size 64.
- Educacion y demostraciones de inferencia local: su bajo requisito de memoria lo hace adecuado para talleres y demos en portatiles Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados y el proceso de creacion estan en la tarjeta principal del modelo, pero los numeros alli corresponden al modelo en bf16, no a esta version cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 0,6 GB en disco en cuantizacion 4-bit, por lo que la memoria necesaria en inferencia sera del orden de ese tamano mas overhead.
- GPU recomendadas: no disponible. El modelo esta orientado a Apple Silicon mediante MLX (memoria unificada).
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no se documenta compatibilidad con GPUs NVIDIA.
- Opciones de despliegue: mlx-lm (libreria oficial del formato). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-oathburn-MLX-4bit | ~0,9B (no verificado) | No disponible | Apache 2.0 | MLX safetensors 4-bit | Hugging Face |
| K2-Horizon-0.9B-System1-oathburn | ~0,9B (no verificado) | No disponible | No disponible | bf16 | Hugging Face |
| K2-Horizon-0.9B-System1 | ~0,9B (no verificado) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido inapropiado o danino sin filtros. No es adecuado para produccion sin capas de seguridad adicionales.
- Sesgos conocidos: no disponibles, pero al ser un modelo pequeno y en ingles, es probable que presente sesgos derivados de los datos de entrenamiento no documentados.
- Riesgo de alucinacion: no cuantificado; los modelos de ~0,9B suelen tener mayor propension a alucinar que modelos de mayor tamano.
- Limitaciones de contexto: la longitud de contexto no esta documentada.
- Limitaciones de idioma: solo soporta ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede acarrear responsabilidades legales y eticas.
- La cuantizacion 4-bit puede degradar la calidad respecto al modelo bf16 original.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documenta soporte para tool calling ni agentes, lo que limita su uso en pipelines complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-MLX-4bit
- Modelo base K2-Horizon-0.9B-System1-oathburn: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn
- Modelo base K2-Horizon-0.9B-System1: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Herramienta Oathburn: https://github.com/Oathbreaker-AI/oathburn
