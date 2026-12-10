# lily4093-ai/EXAONE-3.5-7.8B-Instruct-heretic-GGUF

## Resumen

EXAONE-3.5-7.8B-Instruct-heretic-GGUF es una distribucion en formato GGUF de una version "abliterated" (sin censura) del modelo EXAONE-3.5-7.8B-Instruct desarrollado originalmente por LG AI Research. El autor del repositorio, lily4093-ai, ha aplicado la herramienta Heretic v2.1.0 sobre el modelo instructivo original para eliminar los mecanismos de rechazo aprendidos durante el alineamiento, reduciendo la tasa de negativas de 98/100 a 6/100 segun la model card, con una divergencia KL de 0.0755 respecto al modelo base.

El modelo subyacente es un transformer denso de 7.818.448.960 parametros (aproximadamente 7.8B) orientado a generacion de texto y conversacion, con soporte declarado para coreano e ingles. Esta version concreta se distribuye exclusivamente en cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K y Q8_0), lo que la hace desplegable en hardware de consumo mediante llama.cpp u Ollama.

Su relevancia practica reside en dos factores: por un lado, ofrece el rendimiento del EXAONE 3.5 en un tamano manejable con cuantizaciones que caben en 8 GB de VRAM; por otro, la modificacion "heretic" elimina las restricciones de contenido del modelo original, lo que resulta util para investigacion sobre alineamiento y seguridad, pero introduce riesgos importantes para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), derivado de EXAONE 3.5 |
| Parametros totales | 7.818.448.960 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (4.5 GB), Q5_K_M (5.2 GB), Q6_K (6.0 GB), Q8_0 (7.8 GB) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | EXAONE AI Model License Agreement (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base EXAONE-3.5-7.8B-Instruct es un transformer decoder-only denso de aproximadamente 7.8B parametros entrenado por LG AI Research. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original; estos datos deberian consultarse en la model card de LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct.

La innovacion tecnica de esta variante concreta es el proceso de "abliteration" aplicado con Heretic v2.1.0, herramienta que modifica los pesos del modelo para suprimir la direccion de activacion asociada a los rechazos. Segun la model card, el trial 64 de Heretic redujo las negativas de 98/100 a 6/100 manteniendo una divergencia KL de 0.0755 frente al modelo original, lo que indica que la distribucion de salida se preserva en gran medida fuera de los casos de rechazo. No se documenta en la informacion disponible ningun otro cambio arquitectonico, como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento general y respuesta a instrucciones, heredado del modelo instructivo EXAONE 3.5.
- Generacion de codigo y matematicas (capacidad tipica del modelo base, no verificada de forma independiente en esta variante).
- Ausencia practica de rechazos ante solicitudes que el modelo original declinaria, segun la metrica de Heretic (6/100 negativas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; el pipeline declarado es text-generation.
- Etiquetas think: no se mencionan en la model card proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como se comporta un LLM cuando se eliminan sus mecanismos de rechazo, comparando respuestas con el EXAONE original y midiendo la divergencia KL reportada (0.0755) como referencia de cuanto cambia la distribucion.
- Red teaming y evaluacion de filtros: util para generar prompts y respuestas adversarias con las que probar clasificadores de contenido y sistemas de moderacion en pipelines propios, dado que el modelo apenas rechaza solicitudes.
- Despliegue local en equipos de consumo: las cuantizaciones Q4_K_M (4.5 GB) y Q5_K_M (5.2 GB) caben en GPU de 8 GB de VRAM, lo que permite ejecutar un modelo de 7.8B en portatiles con RTX 3060/4060 mediante llama.cpp u Ollama.
- Prototipado de asistentes en coreano: el soporte nativo de coreano del modelo base lo hace adecuado para experimentos de conversacion y generacion de texto en ese idioma sin depender de APIs externas.
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion, guiones o dialogos donde el modelo original podria declinar ciertos contenidos, siempre que el uso cumpla la legislacion aplicable.
- Analisis de sesgos y del comportamiento de rechazo: comparar las respuestas del modelo heretic con las del EXAONE 3.5 original permite cuantificar que tipo de solicitudes se veian afectadas por el alineamiento y como cambia el tono y el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la del proceso de abliteration: tasa de rechazos de 98/100 a 6/100 y divergencia KL de 0.0755 (Heretic v2.1.0, trial 64). No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.5 GB (Q4_K_M), 5.2 GB (Q5_K_M), 6.0 GB (Q6_K) y 7.8 GB (Q8_0), mas el espacio para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las cuantizaciones mayores; A100 o H100 si se necesita servir a multiples usuarios con contexto largo.
- Cabe en GPU de consumo: si, desde una RTX 3060 de 8 GB con Q4_K_M o Q5_K_M; para Q8_0 conviene una GPU de 10-12 GB o superior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los tags indican endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EXAONE-3.5-7.8B-Instruct-heretic-GGUF (este) | 7.8B | no disponible | EXAONE (other) | GGUF | Sin censura, ko/en |
| LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct | 7.8B | no disponible | EXAONE (other) | safetensors | Modelo original alineado, con rechazos |
| lily4093-ai/EXAONE-3.5-7.8B-Instruct-heretic | 7.8B | no disponible | EXAONE (other) | safetensors | Version heretic sin cuantizar |
| Otros modelos abliterated de ~7-8B | variable | variable | variable | GGUF/safetensors | No disponible en la informacion proporcionada |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para esta variante; el proceso de abliteration puede alterar el comportamiento en tareas que dependian del alineamiento.
- Idiomas: solo se declaran coreano e ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Licencia: hereda la EXAONE AI Model License Agreement, que impone restricciones de uso comercial y condiciones adicionales; es imprescindible revisar el archivo LICENSE antes de cualquier despliegue en produccion.
- El proceso heretic modifica los pesos de forma global; aunque la divergencia KL es baja (0.0755), puede degradar capacidades especificas no medidas en la model card.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad ni de que las cuantizaciones hayan sido verificadas de forma independiente.
- No se documenta la longitud de contexto soportada en el formato GGUF; conviene verificar la configuracion de llama.cpp antes de asumir ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lily4093-ai/EXAONE-3.5-7.8B-Instruct-heretic-GGUF
- Modelo base heretic: https://huggingface.co/lily4093-ai/EXAONE-3.5-7.8B-Instruct-heretic
- Modelo original de LG AI Research: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
