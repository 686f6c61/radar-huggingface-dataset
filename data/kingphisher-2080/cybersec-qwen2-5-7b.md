# kingphisher-2080/cybersec-qwen2.5-7b

## Resumen

cybersec-qwen2.5-7b es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct de Alibaba, especializado en tareas de ciberseguridad. Lo publica el usuario kingphisher-2080 en Hugging Face bajo licencia Apache-2.0. El modelo parte de la base instructiva de Qwen2.5, una arquitectura transformer densa de 7.615.616.512 parametros, y se ha adaptado mediante QLoRA para responder a consultas de seguridad informatica, comandos de Linux y escenarios de formacion.

La relevancia de este modelo es limitada pero concreta: ofrece una alternativa ligera y desplegable en local (formato GGUF, cuantizacion Q4_K_M) para equipos que necesitan un asistente de ciberseguridad sin depender de APIs externas. Al estar basado en Qwen2.5-7B-Instruct, hereda la ventana de contexto de 32.768 tokens del modelo original, aunque el autor no documenta explicitamente esta cifra en la model card.

El modelo se distribuye principalmente como GGUF para su uso con Ollama y llama.cpp, con un tamano de repositorio de 4,7 GB. No se han publicado resultados de evaluacion formales, y el propio autor advierte de que las respuestas pueden ser incorrectas y que el uso debe limitarse a entornos autorizados y educativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de 4,7 GB); el modelo base se entreno en bnb-4bit |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen2.5-7B-Instruct, un transformer denso con atencion por grupos (GQA) y RoPE, del que hereda la arquitectura completa. El ajuste se realizo mediante QLoRA con rango r=16, partiendo de la version cuantizada a 4 bits de unsloth (`unsloth/Qwen2.5-7B-Instruct-bnb-4bit`). El autor indica que el script de entrenamiento original se perdio, por lo que no se documentan hiperparametros adicionales como tasa de aprendizaje, numero de epocas o composicion exacta del dataset.

Los datos de entrenamiento incluyen el Trendyol Cybersecurity Instruction-Tuning Dataset (Apache-2.0) y un dataset de comandos de Linux de mas de 6.600 comandos derivado de tldr-pages (CC BY 4.0), cuyo identificador exacto no se registro. No se menciona el uso de RLHF o DPO en el proceso. La model card indica explicitamente que el modelo no es "abliterated", es decir, no se ha eliminado el mecanismo de rechazo del modelo base.

## Capacidades

- Generacion de texto conversacional orientada a ciberseguridad: respuestas sobre conceptos de seguridad, analisis de riesgos y explicaciones tecnicas.
- Consulta y explicacion de comandos de Linux: el ajuste con mas de 6.600 comandos de tldr-pages sugiere capacidad para sugerir y describir comandos de sistema.
- Instrucciones de seguridad: al derivar del dataset Trendyol de instrucciones de ciberseguridad, esta orientado a tareas de formacion y respuesta a preguntas del dominio.
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct: generacion de texto general, razonamiento basico y soporte conversacional multi-turno.
- Soporte de tool calling: no confirmado en la model card; el modelo base Qwen2.5-7B-Instruct lo soporta, pero no se verifica en este ajuste.
- Capacidades multilingues: no disponibles; el modelo base es multilingue, pero no se documenta el comportamiento tras el ajuste.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistente de formacion en ciberseguridad: el modelo puede responder preguntas sobre conceptos de seguridad, vectores de ataque y buenas practicas, usando el dataset Trendyol como base de conocimiento. Adecuado para entornos educativos donde se requiere un asistente local sin conexion.
- Ayuda con comandos de Linux: dado el ajuste con mas de 6.600 comandos de tldr-pages, puede sugerir comandos para tareas de administracion de sistemas y explicar sus opciones, util para equipos de operaciones que necesitan referencia rapida.
- Laboratorios de practicas (CTF y entornos controlados): puede servir como apoyo para interpretar salidas de herramientas, explicar tecnicas y guiar en ejercicios de seguridad dentro de entornos autorizados.
- Analisis inicial de configuraciones: el modelo puede revisar fragmentos de configuracion o scripts y senalar posibles riesgos, como paso previo a una revision humana especializada.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF Q4_K_M (4,7 GB), puede ejecutarse con Ollama en equipos con GPU de consumo, lo que permite un asistente de seguridad sin enviar datos a la nube.
- Prototipado de chatbots de soporte tecnico especializado: util para validar flujos conversacionales en un dominio concreto antes de invertir en un modelo mayor o en un ajuste mas robusto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido evaluado formalmente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB con cuantizacion Q4_K_M (tamano del archivo GGUF de 4,7 GB mas overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para inference local; A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM usando Q4_K_M; con contexto largo puede requerir 8 GB o mas.
- Opciones de despliegue: Ollama (`ollama run kingphisher2080/cybersec-qwen2.5-7b`), llama.cpp, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI serian opciones, pero no se distribuyen pesos en ese formato en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Evaluacion |
|---|---|---|---|---|---|
| cybersec-qwen2.5-7b | 7,6 B | No documentado (base: 32.768) | Apache-2.0 | GGUF Q4_K_M | No evaluado formalmente |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens | Apache-2.0 | Safetensors, GGUF | Benchmarks publicados por Alibaba |
| Trendyol cybersecurity fine-tunes (familia) | Variable (7B-8B) | Variable | Apache-2.0 en datasets | Variable | No disponible |
| Llama-3.1-8B-Instruct | 8 B | 128.000 tokens | Llama 3.1 Community License | Safetensors, GGUF | Benchmarks publicados por Meta |

La comparativa directa con otros ajustes de ciberseguridad es dificil porque no hay evaluacion publicada. Frente al Qwen2.5-7B-Instruct original, este modelo sacrifica generalidad por especializacion sin datos que cuantifiquen la mejora en el dominio.

## Limitaciones y advertencias

- Sin evaluacion formal: el autor declara que el modelo no ha sido evaluado; no hay garantia de calidad ni de tasas de acierto en tareas de seguridad.
- Riesgo de alucinacion: al ser un ajuste pequeno sobre un modelo de 7B, puede generar comandos, configuraciones o procedimientos incorrectos con apariencia de veracidad, lo que en ciberseguridad es especialmente peligroso.
- Perdida de hiperparametros: el script de entrenamiento se perdio y no se documentan epochs, learning rate ni composicion exacta del dataset, lo que dificulta la reproducibilidad.
- Dataset de comandos Linux no registrado: el identificador exacto del dataset derivado de tldr-pages no se conservo, lo que impide auditar su contenido.
- Idiomas no documentados: no se especifica que idiomas mantiene tras el ajuste; el modelo base es multilingue, pero el ajuste podria haber degradado idiomas distintos del ingles.
- Licencia: Apache-2.0 permite uso comercial, pero el uso del modelo en tareas ofensivas o no autorizadas queda fuera del espiritu declarado por el autor ("for authorized and educational use") y puede tener implicaciones legales segun la jurisdiccion.
- Sin soporte de tool calling verificado: no se confirma que el ajuste conserve la capacidad de function calling del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingphisher-2080/cybersec-qwen2.5-7b
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset Trendyol Cybersecurity Instruction-Tuning: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- tldr-pages (origen del dataset de comandos Linux): https://github.com/tldr-pages/tldr
- unsloth (base cuantizada usada en el entrenamiento): https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
