# ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct

## Resumen

Qwen2.5-0.5B-Instruct es la variante instruida del modelo base Qwen2.5-0.5B, desarrollado por el equipo Qwen de Alibaba Cloud. Se trata de un modelo de lenguaje causal de tipo transformer denso, con 494 millones de parametros totales (362 millones sin contar los embeddings), disenado para generacion de texto y conversacion. Esta ficha concreta corresponde a una republicacion de los pesos originales por parte de ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD), que segun su propia model card no ha entrenado, ajustado ni modificado el modelo: los archivos son byte a byte identicos a los del repositorio fuente `Qwen/Qwen2.5-0.5B-Instruct` en la revision `7ae557604adf67be50417f59c2c2f167def9a775`.

El modelo pertenece a la familia Qwen2.5, que abarca desde 0,5 hasta 72 mil millones de parametros y que introdujo mejoras en conocimiento, codigo, matematicas, seguimiento de instrucciones, generacion de textos largos y salidas estructuradas (JSON) respecto a Qwen2. Con 24 capas y atencion con GQA (14 cabezas para Q y 2 para KV), este modelo de 0,5B esta pensado para despliegues con recursos muy limitados, prototipado rapido, tareas de clasificacion o enrutamiento y entornos de borde donde un modelo mayor no es viable.

Su relevancia practica reside en su tamano reducido: cabe en cualquier GPU de consumo e incluso puede ejecutarse en CPU con cuantizacion. La ventana de contexto completa es de 32.768 tokens con capacidad de generar hasta 8.192 tokens, aunque la model card original de la familia menciona soporte de hasta 128K tokens en otros miembros. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo convierte en una opcion atractiva como componente ligero dentro de pipelines mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, atencion QKV con bias y embeddings atados |
| Parametros totales | 494.032.768 (0,49B) |
| Parametros activos | No aplica (modelo denso) |
| Parametros sin embeddings | 0,36B |
| Longitud de contexto | 32.768 tokens; generacion de hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (compatible con GGUF/AWQ/GPTQ mediante herramientas externas) |
| Idiomas soportados | Ingles (etiqueta del repo); la familia declara mas de 29 idiomas, incluidos espanol, frances, aleman, chino, japones, arabe, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Capas | 24 |
| Cabezas de atencion | 14 para Q, 2 para KV (GQA) |
| Tamano del repo | 1,0 GB |
| Libreria | transformers |
| Modelo base | Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal clasica con varias decisiones de diseno orientadas a eficiencia: RoPE (Rotary Position Embeddings) para codificar posiciones, activacion SwiGLU en las capas feed-forward, normalizacion RMSNorm, bias en las proyecciones QKV y embeddings de entrada y salida atados (tied word embeddings), lo que reduce el numero de parametros efectivos. La atencion usa Grouped Query Attention con 14 cabezas de consulta y solo 2 de clave-valor, lo que disminuye el coste de memoria del KV cache durante la inferencia y mejora el throughput en contextos largos.

El entrenamiento consta de dos fases: preentrenamiento y postentrenamiento. Segun la model card de la familia, Qwen2.5 se beneficia de modelos expertos especializados en codigo y matematicas que contribuyen a mejorar esas capacidades, y el postentrenamiento incluye ajuste por instrucciones orientado a seguimiento de ordenes, generacion de textos largos de mas de 8K tokens, comprension de datos estructurados (tablas) y produccion de salidas JSON. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO de forma explicita. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal en este modelo concreto.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento basico y respuesta a instrucciones, con mejoras de la familia en seguimiento de instrucciones.
- Generacion de codigo y resolucion de problemas matematicos, aunque limitada por el tamano del modelo.
- Comprension y generacion de datos estructurados, especialmente JSON y tablas.
- Generacion de textos largos de hasta 8.192 tokens de salida.
- Capacidades multilingues segun la familia (mas de 29 idiomas declarados), aunque la etiqueta del repo solo indica ingles.
- Soporte de system prompts y role-play para chatbots.
- No se documenta soporte nativo de tool calling ni de function calling en la model card.
- No se documenta modo thinking ni capacidades de vision o audio.

## Casos de uso

- Clasificacion y enrutamiento de consultas: con 0,5B de parametros puede etiquetar intenciones o categorias en milisegundos y servir como primera capa de un sistema mayor, derivando consultas complejas a modelos mas grandes.
- Prototipado rapido de chatbots: permite validar flujos conversacionales y plantillas de system prompt en local antes de migrar a un modelo mayor, gracias a su bajo coste de inferencia.
- Generacion de JSON estructurado: util para extraer campos de texto libre o normalizar datos en pipelines ETL, aprovechando la mejora de la familia en salidas estructuradas.
- Asistente de documentacion tecnica: puede resumir fragmentos, responder preguntas frecuentes o generar descripciones breves dentro de una ventana de 32K tokens.
- Educacion y demostraciones: ideal para ensenar conceptos de LLM en entornos con hardware limitado, ya que cabe en una GPU de consumo o incluso en CPU cuantizado.
- Preprocesamiento en pipelines de agentes: puede actuar como modelo auxiliar para reformular consultas, generar borradores o resumir resultados intermedios antes de pasarlos a un modelo principal.
- Despliegue en el borde: al ocupar aproximadamente 1 GB en precision completa, es viable en dispositivos con poca memoria para tareas de generacion corta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 y a la documentacion de velocidad para obtener cifras detalladas, pero no incluye tablas numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1 GB para los pesos, mas el KV cache; en la practica unos 2-3 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,6-0,8 GB; en 4 bits, alrededor de 0,4-0,5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe holgadamente en GPU de consumo e incluso en CPU con cuantizacion GGUF.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama, TGI y cualquier runtime compatible con arquitectura Qwen2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card remite a la pagina de benchmarks de velocidad de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (este repo) | 0,49B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (original) | 0,49B | 32.768 tokens | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-0.5B-Instruct) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 0,36B | 8.192 tokens | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 0,5B, tiende a inventar hechos y a producir respuestas plausibles pero incorrectas, especialmente en dominios especializados.
- Capacidad limitada: el reducido numero de parametros restringe el razonamiento complejo, las matematicas avanzadas y el codigo de larga extension.
- Sesgos: puede reflejar sesgos presentes en los datos de entrenamiento originales; no se documentan evaluaciones de sesgo en la model card.
- Idioma: la etiqueta del repositorio solo declara ingles, aunque la familia afirme soporte multilingue; el rendimiento en espanol puede ser inferior al de modelos mayores.
- Contexto: aunque soporta 32.768 tokens, la calidad en contextos muy largos puede degradarse en un modelo de este tamano.
- Licencia: Apache 2.0 permite uso comercial, pero esta republicacion no anade garantias; conviene referirse al repositorio original para cualquier reclamacion.
- Republicacion: este repositorio no ha sido entrenado ni evaluado por su autor; los pesos son identicos a los originales, por lo que cualquier problema de calidad debe atribuirse al modelo fuente.
- Produccion: no se recomienda su uso como unico modelo en tareas criticas sin supervision humana o validacion posterior.

## Enlaces

- Repositorio de esta republicacion: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv): https://arxiv.org/abs/2407.10671
- Licencia: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Procedencia archivo a archivo: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
