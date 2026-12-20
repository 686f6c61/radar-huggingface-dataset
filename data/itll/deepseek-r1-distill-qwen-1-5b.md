# ITLL/DeepSeek-R1-Distill-Qwen-1.5B

## Resumen
DeepSeek-R1-Distill-Qwen-1.5B es un modelo de razonamiento de 1.500 millones de parametros (1.777.088.000 segun los metadatos del Hub) desarrollado por DeepSeek AI y redistribuido en el repositorio de Hugging Face ITLL/DeepSeek-R1-Distill-Qwen-1.5B bajo licencia MIT. Se trata de un modelo denso de la familia Qwen2.5 fine-tuneado con datos de razonamiento generados por DeepSeek-R1, el modelo de razonamiento de gran escala de DeepSeek. El objetivo es trasladar patrones de cadena de pensamiento (chain-of-thought) de un modelo grande a un checkpoint pequeno ejecutable en hardware modesto.

La relevancia del modelo reside en que demuestra que la destilacion de datos de razonamiento permite obtener capacidades de resolución de problemas matematicos y de codigo en un modelo de 1.5B, algo que el propio informe de DeepSeek presenta como alternativa mas eficiente que aplicar RL directamente sobre modelos pequenos. El checkpoint usa la arquitectura Qwen2 (transformer denso con RoPE y GQA), se distribuye en formato safetensors y es compatible con la libreria transformers y con text-generation-inference.

Este repositorio concreto es una redistribucion (autor ITLL) del checkpoint oficial deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, con 0 descargas y 0 likes en el momento de la consulta. No se ha publicado informacion adicional especifica de esta copia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (RoPE, GQA) |
| Parametros totales | 1.777.088.000 (1.5B nominales) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el checkpoint se distribuye en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura Qwen2.5-1.5B, un transformer denso con atencion por grupos de consultas (GQA) y embeddings rotacionales (RoPE). Sobre esa base, DeepSeek aplico un proceso de destilacion supervisada (SFT) utilizando datos de razonamiento generados por DeepSeek-R1, el modelo de razonamiento de gran escala entrenado con RL a gran escala. Segun el informe de DeepSeek-R1, la destilacion de patrones de razonamiento desde un modelo grande produce resultados superiores a los obtenidos aplicando RL directamente sobre modelos pequenos.

DeepSeek-R1 se entreno en dos fases: primero con RL masivo sobre el modelo base (sin SFT previo, lo que dio lugar a DeepSeek-R1-Zero) y despues con un pipeline que combina dos etapas de RL y dos etapas de SFT con datos de arranque en frio (cold-start) para corregir problemas de repeticion infinita, legibilidad y mezcla de idiomas. El checkpoint destilado de 1.5B hereda esos patrones de razonamiento. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO especificos de esta destilacion.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento con cadena de pensamiento: el modelo emplea etiquetas think para estructurar su proceso de razonamiento antes de la respuesta final.
- Resolucion de problemas matematicos y tareas de codigo, segun el informe de DeepSeek-R1 sobre los modelos destilados.
- Auto-verificacion y reflexion durante el razonamiento, capacidades que DeepSeek documenta como emergentes en la familia R1.
- Compatibilidad con endpoints y text-generation-inference (tags endpoints_compatible y text-generation-inference).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso
- Tutoria de matematicas paso a paso: el modelo genera cadenas de pensamiento explicitas con etiquetas think, lo que permite mostrar al estudiante el razonamiento intermedio y no solo la respuesta final; su tamano de 1.5B permite desplegarlo en un portatil o en un servidor pequeno.
- Asistente de codigo en entornos con recursos limitados: al ser un modelo denso de 1.5B con licencia MIT, puede integrarse en plugins de editor o pipelines de revision de codigo donde no es viable ejecutar modelos de 7B o superiores.
- Prototipado rapido de aplicaciones de razonamiento: investigadores que quieran evaluar tecnicas de prompting con etiquetas think (por ejemplo, forzar o suprimir el razonamiento) pueden usar este checkpoint como banco de pruebas barato antes de escalar a modelos mayores.
- Generacion de datos sinteticos de razonamiento: el modelo puede producir trazas de cadena de pensamiento para tareas de matematicas y logica que sirvan como datos de entrenamiento para modelos mas pequenos o para fine-tuning especifico.
- Despliegue en edge o on-premise: con 1.777 millones de parametros y pesos safetensors de 3.6 GB en el repositorio, el modelo cabe en GPU de consumo y en CPU con cuantizacion, lo que lo hace apto para entornos con requisitos de privacidad donde no se puede usar una API externa.
- Educacion e investigacion sobre destilacion: sirve como ejemplo reproducible de como un modelo de razonamiento grande transfiere capacidades a un checkpoint pequeno, util en cursos y experimentos de destilacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El informe de DeepSeek-R1 incluye una figura comparativa (figures/benchmark.jpg) y menciona que DeepSeek-R1-Distill-Qwen-32B supera a OpenAI-o1-mini en varios benchmarks, pero los valores numericos concretos del checkpoint de 1.5B no aparecen en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,6 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB segun longitud de contexto.
- Cuantizacion a 8 bits: aproximadamente 2 GB de pesos; a 4 bits: aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 y H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6-8 GB de VRAM en FP16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); llama.cpp, Ollama y vLLM son compatibles con arquitectura Qwen2 y safetensors, aunque no se mencionan explicitamente en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B (este repo, ITLL) | 1.777 M | No disponible | MIT | Hugging Face (0 descargas) |
| DeepSeek-R1-Distill-Qwen-1.5B (oficial, deepseek-ai) | 1.777 M | No disponible | MIT | Hugging Face (repositorio oficial) |
| Qwen2.5-1.5B (base sin destilar) | 1.5B | No disponible | Apache 2.0 (segun Qwen) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7B | No disponible | MIT | Hugging Face |

El checkpoint de este repositorio es funcionalmente equivalente al oficial de deepseek-ai; la diferencia practica es la reputacion y el soporte de la copia oficial. Frente al Qwen2.5-1.5B base, la destilacion anade capacidades de razonamiento con etiquetas think a cambio de un comportamiento mas verboso. Frente al destilado de 7B, este modelo sacrifica precision en tareas complejas a cambio de menor huella de memoria.

## Limitaciones y advertencias
- Riesgo de alucinacion: como todo modelo de 1.5B, la probabilidad de generar afirmaciones incorrectas con apariencia de seguridad es alta, especialmente en tareas fuera de matematicas y codigo.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; el modelo hereda los sesgos del corpus de entrenamiento de Qwen2.5 y de los datos de destilacion de DeepSeek-R1.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion proporcionada; el informe de DeepSeek-R1 menciona que DeepSeek-R1-Zero presentaba mezcla de idiomas, problema mitigado con cold-start en R1, pero no se detalla el comportamiento multilingue del checkpoint destilado.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones documentadas adicionales en la informacion proporcionada.
- Caveats para produccion: el modelo genera trazas de razonamiento largas con etiquetas think, lo que incrementa el consumo de tokens y la latencia; conviene aplicar limites de longitud o instrucciones para suprimir el razonamiento en tareas simples. Al ser una redistribucion con 0 descargas, se recomienda verificar la integridad de los pesos frente al repositorio oficial deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B antes de usarlo en produccion.
- El repositorio tiene fecha de creacion 2026-12-20 y no presenta actividad ni validacion de la comunidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ITLL/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio oficial de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Paper de DeepSeek-R1 (PDF): https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf
- Repositorio GitHub de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Licencia MIT: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/LICENSE
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Discord de DeepSeek AI: https://discord.gg/Tc7c45Zzu5
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
- arXiv del paper: https://arxiv.org/abs/2501.12948
