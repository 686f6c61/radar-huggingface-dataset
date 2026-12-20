# mradermacher/Aion-1.0-Instruct-2.3B-Abliterated-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-Abliterated-GGUF es un conjunto de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated. El modelo original es un instructivo de 2.3B de parametros, presumiblemente basado en una arquitectura transformer, y la variante "Abliterated" indica que ha sido sometida a un proceso de eliminacion de rechazos (abliteration) para reducir las negativas del modelo ante ciertas peticiones. Este repositorio no contiene el modelo original, sino las conversiones cuantizadas listas para su uso con llama.cpp y motores compatibles.

La relevancia de este repositorio radica en que ofrece cuantizaciones de baja precision (desde Q2_K hasta F16, pasando por Q3, Q4, Q5, Q6, Q8 e IQ4_XS) que permiten ejecutar un modelo de 2.3B en hardware de consumo, con requisitos de VRAM muy reducidos. Al tratarse de una conversion de terceros sin model card detallada, la informacion tecnica disponible es limitada: no se especifican la licencia, los idiomas soportados, la longitud de contexto ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 2.3B de parametros, presumiblemente transformer) |
| Parametros totales | 2.3B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas de un modelo en formato HF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El nombre indica 2.3B de parametros y la variante "Instruct", lo que sugiere un ajuste por instrucciones, pero no se detallan el numero de capas, la dimension del modelo, el mecanismo de atencion ni si emplea tecnicas como GQA o atencion lineal. El sufijo "Abliterated" hace referencia a un procedimiento de ablacion de direcciones de rechazo en los pesos, habitual en modelos derivados de bases alineadas, que busca eliminar los comportamientos de negativa sin reentrenar.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. El repositorio es una conversion realizada con herramientas de cuantizacion (se observan metadatos como `quantize_version: 2` y `output_tensor_quantised: 1`) que generan los distintos niveles de cuantizacion a partir de los pesos en formato Hugging Face del modelo original.

## Capacidades

- Generacion de texto e instrucciones en el marco de un modelo "Instruct" de 2.3B.
- Razonamiento basico y respuesta a peticiones conversacionales, condicionado por el ajuste instructivo del modelo base.
- Ejecucion local en hardware de consumo gracias a las cuantizaciones GGUF de baja precision.
- El proceso de abliteration reduce las negativas del modelo ante ciertas solicitudes, aunque no se documenta el alcance exacto.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado local de asistentes conversacionales: con cuantizaciones Q4_K_M o Q5_K_M el modelo cabe en GPU de consumo y permite iterar sobre prompts y flujos de dialogo sin depender de APIs externas.
- Experimentacion con tecnicas de abliteration: investigadores que estudian el comportamiento de modelos con direcciones de rechazo eliminadas pueden usar esta variante para comparar respuestas frente al modelo original.
- Generacion de texto en entornos con recursos limitados: las cuantizaciones Q2_K y Q3_K reducen el peso a un rango que permite ejecucion en CPU o GPUs con poca VRAM, util para demos y pruebas de concepto.
- Educacion y aprendizaje sobre cuantizacion GGUF: el repositorio incluye doce niveles de cuantizacion, lo que lo convierte en un caso practico para comparar calidad, tamano y velocidad entre Q2, Q3, Q4, Q5, Q6, Q8, IQ4_XS y F16.
- Integracion en aplicaciones de escritorio o edge con llama.cpp: el formato GGUF es compatible con llama.cpp, Ollama y otros motores, lo que facilita incrustar el modelo en herramientas locales.
- Evaluacion comparativa de modelos pequenos: sirve como punto de partida para medir el impacto de la cuantizacion en tareas de instruccion con un modelo de 2.3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (2.3B de parametros, aproximada segun cuantizacion): F16 en torno a 4.6 GB; Q8_0 en torno a 2.5 GB; Q6_K en torno a 1.9 GB; Q5_K_M en torno a 1.6 GB; Q4_K_M en torno a 1.4 GB; Q3_K_M en torno a 1.1 GB; Q2_K en torno a 0.8 GB. Estas cifras son estimaciones basadas en el tamano de los pesos y no incluyen el overhead del contexto KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4 o superiores; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son compatibles, aunque para un modelo de 2.3B las GPUs de gama media son suficientes.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas con 4 GB o mas de VRAM usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier motor compatible con GGUF. No se indica compatibilidad con vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-Abliterated-GGUF | 2.3B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelo base Aion-1.0-Instruct-2.3B-Abliterated | 2.3B | no disponible | no disponible | HF | Hugging Face (OpenIntelligenceNet) |
| Alternativas de ~2-3B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoria; no se han publicado benchmarks ni especificaciones detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card del repositorio es practicamente inexistente: solo indica que son cuantizaciones estaticas del modelo OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated, sin detalles de licencia, idiomas ni contexto.
- La licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo original antes de usarlo en produccion.
- El proceso de abliteration puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas inapropiadas o no alineadas; no se documenta el impacto medido.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles.
- Al ser una conversion de terceros, la fidelidad respecto al modelo original depende del proceso de cuantizacion; las cuantizaciones Q2_K y Q3_K pueden introducir perdida notable de calidad.
- No se ha verificado el rendimiento en tareas concretas; cualquier uso en produccion requiere evaluacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Aion-1.0-Instruct-2.3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
