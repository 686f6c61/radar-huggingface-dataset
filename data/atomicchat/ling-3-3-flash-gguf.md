# AtomicChat/Ling-3.3-flash-GGUF

## Resumen

Ling-3.3-flash-GGUF es un proyecto de cuantizacion independiente publicado por AtomicChat sobre el modelo base Ling-3.3-flash de inclusionAI. Se trata de una arquitectura MoE (mixture of experts) de gran escala que activa 25B de sus 560B parametros totales por token, disenada para generacion de texto en ingles y chino bajo licencia MIT.

El repositorio se encuentra en estado de vista previa: no contiene pesos descargables todavia. AtomicChat planea publicar dos variantes cuantizadas con su metodologia propia (Atomic Dynamic), una en IQ2_XXS (~175 GB) y otra en IQ2_M (~218 GB), ademas de una edicion paralela sin censura editorial (Ling-3.3-flash-Uncensored-GGUF).

Es relevante porque representa el primer intento publico de llevar un MoE de 560B parametros a formatos GGUF ejecutables en hardware local, aunque la compatibilidad con runtimes como llama.cpp o Atomic Chat no esta verificada. La arquitectura hibrida del modelo (63 capas KDA y 9 capas de atencion dispersa) exige soporte especifico del indice de atencion de Ling 3.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 63 capas KDA (kernelized delta attention) + 9 capas de atencion dispersa; 512 expertos enrutados, 8 activos por token |
| Parametros totales | 560B |
| Parametros activos | 25B |
| Longitud de contexto | no disponible (no verificada) |
| Tipos de cuantizacion | GGUF IQ2_XXS (~175 GB), IQ2_M (~218 GB), metodologia Atomic Dynamic (AD) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (pesos originales en FP8/BF16 en el repositorio base) |

## Arquitectura y entrenamiento

Ling-3.3-flash es un transformer de tipo mixture-of-experts con 560B parametros totales y 25B activos por token. Cada capa MoE enruta cada token hacia 8 de sus 512 expertos. La arquitectura combina 63 capas KDA (kernelized delta attention, una variante de atencion lineal con estado recurrente) con 9 capas de atencion dispersa, lo que reduce el coste computacional frente a un transformer denso equivalente. El runtime necesita soportar el indice de atencion especifico definido en el config.json del modelo base.

No se han publicado en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. La cuantizacion de AtomicChat emplea una estrategia propia (Atomic Dynamic) que comprime con mayor agresividad los pesos de los expertos enrutados mientras mantiene los routers, las capas de atencion y la cabeza de salida en mayor precision. El proceso se valida comparando contra una referencia BF16 reconstruida desde los pesos FP8 originales, midiendo divergencia KL media y tasa de coincidencia del siguiente token.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y respuesta a instrucciones (capacidades inferidas de la categoria del modelo, no verificadas en el repositorio GGUF).
- Soporte previsto de tool calling y prompts largos, segun el plan de pruebas de AtomicChat.
- Soporte previsto de capacidades multimodales (imagen y video), aun no verificadas.
- Ejecucion en local y offline mediante la aplicacion Atomic Chat.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.

## Casos de uso

- Ejecucion local de un MoE de gran escala en estaciones de trabajo con 256-512 GB de memoria: las variantes IQ2_XXS e IQ2_M permiten cargar el modelo completo (todos los expertos) en un unico servidor de memoria amplia, algo impracticable con los pesos FP8 originales.
- Experimentacion en investigacion sobre modelos MoE masivos sin acceso a clusters de entrenamiento: la licencia MIT elimina restricciones legales para prototipos academicos.
- Evaluacion de cuantizacion extrema: los enlaces de AtomicChat planean publicar metricas de divergencia KL y tasa de coincidencia de token, utiles para estudiar el impacto de IQ2 en un modelo de 560B.
- Aplicaciones de generacion de texto bilingue ingles-chino, por ejemplo traduccion tecnica o resumen documental, aprovechando el soporte nativo de ambos idiomas.
- Pipelines experimentales de tool calling y agentes, una vez verificado el soporte en runtimes compatibles (pendiente en llama.cpp y Atomic Chat).
- Base para cuantizaciones derivadas o adaptaciones con adaptadores: el repositorio es un punto de partida reproducible para otros equipos que quieran recuantizar o afinar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. AtomicChat indica que publicara metricas propias de cuantizacion (divergencia KL media y tasa de coincidencia del siguiente token frente a la referencia BF16), pero no aporta numeros en la model card.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~175 GB (IQ2_XXS) y ~218 GB (IQ2_M) en disco; se recomienda anadir memoria extra para la cache de contexto y los buffers del runtime.
- GPU recomendadas: no disponibles; por tamano, requeriria configuraciones multi-GPU de alta gama (A100 80 GB, H100 80 GB) o estaciones con memoria unificada de 256-512 GB.
- No cabe en GPU consumer (RTX 4090, RTX 3090, etc.).
- Opciones de despliegue: llama.cpp y Atomic Chat no verificados; el runtime должен soportar el indice de atencion de Ling 3.3.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.3-flash (base) | 560B / 25B | no disponible | MIT | Pesos FP8/BF16 en inclusionAI |
| Ling-3.3-flash-GGUF (AtomicChat) | 560B / 25B | no disponible | MIT | Vista previa, sin pesos |
| Ling-3.1-flash-GGUF (AtomicChat) | no disponible | no disponible | MIT | Cuantizaciones publicadas |
| Ling-3.3-flash-Uncensored-GGUF | 560B / 25B | no disponible | MIT | Vista previa, sin pesos |

No se han identificado otros modelos de 560B en formato GGUF en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es una vista previa: no contiene pesos descargables todavia.
- Compatibilidad con llama.cpp y Atomic Chat no verificada; el modelo requiere soporte del indice de atencion de Ling 3.3.
- Soporte multimodal (imagen y video), longitud de contexto real y requisitos de hardware no verificados.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Los tamanos de descarga son estimaciones derivadas de Ling-3.1-flash-GGUF y pueden variar.
- La cuantizacion IQ2_XXS/IQ2_M es extremadamente agresiva; se espera degradacion en calidad que debera medirse con las metricas KL publicadas.
- Riesgo de sesgo y alucinacion inherente a un modelo de este tipo: no disponible informacion especifica.
- Licencia MIT del modelo base, pero la cuantizacion es un proyecto independiente de AtomicChat sujeto a sus propios terminos de distribucion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/Ling-3.3-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Commit de referencia del modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash/tree/dc830a57e4d00d675978946b7a48f33115a6af6c
- Configuracion del modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash/blob/main/config.json
- Variante sin censura: https://huggingface.co/AtomicChat/Ling-3.3-flash-Uncensored-GGUF
- GGUFs de la version anterior: https://huggingface.co/AtomicChat/Ling-3.1-flash-GGUF
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X/Twitter: https://x.com/atomic_chat_hq
