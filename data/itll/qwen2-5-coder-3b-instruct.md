# ITLL/Qwen2.5-Coder-3B-Instruct

## Resumen

Qwen2.5-Coder-3B-Instruct es la variante de 3.085 millones de parametros de la familia Qwen2.5-Coder, una serie de modelos especializados en codigo desarrollada por Alibaba Cloud (equipo Qwen). Este repositorio concreto es una copia alojada por el usuario ITLL del modelo oficial Qwen/Qwen2.5-Coder-3B-Instruct, reentrenado o redistribuido a partir del modelo base Qwen/Qwen2.5-Coder-3B. La ficha tecnica del autor reproduce integramente la model card oficial de Qwen, sin anadir informacion especifica sobre el proceso de ajuste realizado por ITLL.

El modelo resuelve tareas de generacion, razonamiento y correccion de codigo, ademas de mantener competencias generales en matematicas y conversacion. Emplea una arquitectura transformer causal con RoPE, SwiGLU, RMSNorm, atencion con sesgo QKV y embeddings atados, con 36 capas y atencion GQA (16 cabezas de consulta y 2 de clave/valor). Su ventana de contexto completa es de 32.768 tokens.

La relevancia actual de la serie Qwen2.5-Coder radica en que el entrenamiento se escalo hasta 5,5 billones de tokens combinando codigo fuente, datos de grounding texto-codigo y datos sinteticos, y en que la variante de 32B se posiciono como referencia open source en generacion de codigo. Esta version de 3B permite desplegar un modelo de codigo con contexto largo en hardware modesto, lo que la hace atractiva para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (modelo denso) |
| Parametros no de embedding | 2,77B |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | qwen-research (licencia de investigacion Qwen) |
| Formato de pesos | safetensors |
| Capas | 36 |
| Cabezas de atencion | 16 para Q (GQA), 2 para KV |
| Tamano del repositorio | 6,2 GB |
| Libreria | transformers (requiere version >= 4.37.0) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 36 capas con normalizacion RMSNorm, activacion SwiGLU, embeddings atados entre entrada y salida, y atencion con Grouped Query Attention (16 cabezas de consulta frente a 2 de clave/valor), lo que reduce el coste de memoria de la cache KV durante la inferencia. Incorpora codificaciones posicionales rotatorias (RoPE) y sesgo en las proyecciones QKV. La ventana de contexto completa alcanza 32.768 tokens.

Segun la model card oficial, el entrenamiento de la familia Qwen2.5-Coder se escalo hasta 5,5 billones de tokens, combinando codigo fuente, datos de grounding texto-codigo y datos sinteticos, partiendo de la base de Qwen2.5. El modelo pasa por fases de preentrenamiento y postentrenamiento (ajuste de instrucciones). La informacion proporcionada no detalla la composicion exacta del dataset ni si se emplearon tecnicas concretas de RLHF o DPO para esta variante de 3B. Tampoco se documenta en este repositorio ningun proceso de ajuste adicional realizado por ITLL sobre el modelo oficial.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, con mejoras declaradas en generacion, razonamiento y correccion de codigo respecto a CodeQwen1.5.
- Razonamiento sobre codigo y tareas de reparacion (code fixing).
- Capacidades matematicas y de competencia general heredadas de la base Qwen2.5.
- Formato conversacional con plantilla de chat (`apply_chat_template`) y rol de sistema configurable.
- Soporte de contexto largo de hasta 32.768 tokens, adecuado para archivos y repositorios extensos.
- Capacidad de servir como base para agentes de codigo (code agents), segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es exclusivamente de texto.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en IDE: el modelo completa funciones, genera tests y explica fragmentos de codigo dentro de un editor, aprovechando su especializacion en codigo y su contexto de 32.768 tokens para mantener visibles archivos completos.
- Revision de pull requests: puede analizar diffs y senalar errores logicos o malas practicas, ya que fue entrenado especificamente en razonamiento y correccion de codigo.
- Generacion de tests unitarios: dado un modulo o una firma de funcion, produce casos de prueba en el lenguaje correspondiente, reduciendo el trabajo manual en pipelines de integracion continua.
- Documentacion automatica: genera docstrings y comentarios a partir del codigo fuente, tarea para la que el ajuste de instrucciones y el contexto largo resultan adecuados.
- Migracion y refactorizacion de codigo: traduce fragmentos entre lenguajes o reescribe patrones obsoletos dentro de la ventana de contexto, manteniendo coherencia en archivos de tamano medio.
- Chatbot tecnico de soporte: responde preguntas de programacion en conversaciones multi-turno gracias a su formato de chat con rol de sistema y a su capacidad de mantener contexto.
- Prototipado en entornos con recursos limitados: al tener 3,09B de parametros, puede ejecutarse en una unica GPU de consumo, lo que permite desplegarlo en estaciones de trabajo o portatiles con GPU para tareas de autocompletado local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un blog externo (qwenlm.github.io/blog/qwen2.5-coder-family) para los resultados detallados de evaluacion, pero no incluye cifras concretas en el repositorio. No se inventan numeros.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6,2 GB solo para pesos, mas cache KV y overhead; en la practica, en torno a 7-8 GB.
- Cuantizacion a 8 bits: aproximadamente 3-4 GB de VRAM.
- Cuantizacion a 4 bits: aproximadamente 2-2,5 GB de VRAM.
- GPU recomendadas: A100 o H100 para despliegues de produccion con alto throughput; RTX 4090, RTX 3090 o RTX 4080 para uso individual en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas de 4-6 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (version >= 4.37.0), text-generation-inference (TGI, segun los tags del repositorio), vLLM, llama.cpp y Ollama mediante conversion a GGUF (la conversion no esta documentada en este repositorio, pero es estandar para la familia Qwen2.5).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card remite a la pagina de benchmarks de velocidad de la documentacion de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-Instruct (este repo, ITLL) | 3,09B | 32.768 | Codigo | qwen-research | Hugging Face |
| Qwen2.5-Coder-3B-Instruct (oficial, Qwen) | 3,09B | 32.768 | Codigo | qwen-research | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B (no confirmado en esta busqueda) | 32.768 (no confirmado) | Codigo | qwen-research | Hugging Face |
| CodeLlama-7B-Instruct | 7B (no confirmado en esta busqueda) | No disponible | Codigo | Llama 2 (no confirmado) | Hugging Face |

Nota: los datos de las filas distintas de este repositorio no proceden de la informacion proporcionada y se marcan como no confirmados; no se dispone de resultados de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias

- La model card declara soporte unicamente de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion en la generacion de codigo: puede producir APIs inexistentes, imports erroneos o fragmentos que compilan pero no hacen lo esperado; requiere validacion y tests antes de llevarlo a produccion.
- Sesgos: no se documentan en la informacion proporcionada, pero al entrenarse sobre codigo y datos web puede reproducir sesgos presentes en esas fuentes.
- Licencia qwen-research: es una licencia de investigacion, no una licencia permisiva estandar; el uso comercial puede estar restringido y debe revisarse el texto completo de la licencia antes de desplegarlo en produccion.
- Este repositorio concreto (ITLL) no documenta ningun ajuste propio ni diferencias respecto al modelo oficial; conviene verificar la integridad de los pesos frente al repositorio original de Qwen antes de usarlo.
- Ventana de contexto de 32.768 tokens: aunque amplia, no cubre repositorios completos de gran tamano; sera necesario trocear el codigo.
- No hay datos publicados de benchmarks en este repositorio, lo que dificulta una evaluacion cuantitativa previa al despliegue.
- Sin soporte multimodal ni de audio; es un modelo exclusivamente de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ITLL/Qwen2.5-Coder-3B-Instruct
- Modelo oficial base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Modelo base de preentrenamiento: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Blog de la familia Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- Repositorio GitHub: https://github.com/QwenLM/Qwen2.5-Coder
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat demo: https://chat.qwenlm.ai/
- Paper Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Licencia: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
