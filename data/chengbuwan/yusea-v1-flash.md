# chengbuwan/Yusea-v1-Flash

## Resumen

Yusea-v1-Flash es un modelo de lenguaje de 1.500 millones de parametros (1.777.088.000 segun los metadatos del Hub) desarrollado por chengbuwan. Se trata de un ajuste fino mediante LoRA (r=128, fusionado posteriormente) del modelo DeepSeek-R1-Distill-Qwen-1.5B, orientado a generacion de codigo, depuracion de errores, documentacion de API y diseno de interfaces, con un enfasis explicito en la reduccion de alucinaciones.

El modelo se presenta como el primer lanzamiento de la marca Yusea y prioriza la velocidad de respuesta y la ligereza de despliegue: incluye cuantizaciones GGUF Q3_K_M (882 MiB) y Q4_K_M (1066 MiB) pensadas para ejecutarse en maquinas con 2 GB de memoria. Su relevancia actual radica en que demuestra un caso de especializacion vertical de un modelo destilado pequeno con licencia MIT, publicando pesos abiertos y un conjunto de instrucciones de estilo y anti-alucinacion.

La arquitectura subyacente es la del transformer Qwen de 1.5B en version destilada de DeepSeek-R1, por lo que hereda el modo de razonamiento con etiquetas think del modelo base. La model card no detalla la longitud de contexto original; en los ejemplos de despliegue con llama.cpp se emplea `-c 4096`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 1.5B, destilado de DeepSeek-R1) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa 4096 |
| Tipos de cuantizacion | GGUF Q3_K_M y Q4_K_M; pesos completos en fp16 (safetensors) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16, aproximadamente 3,55 GB) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.5B de parametros obtenido por destilacion de trazas de razonamiento de DeepSeek-R1 en la familia Qwen. Sobre esa base se aplico un ajuste fino con LoRA de rango 128 que posteriormente se fusiono con los pesos originales para producir un unico `model.safetensors` en fp16.

El entrenamiento consta de 368 pasos, 4 epocas, con una perdida que evoluciona de 1,01 a 0,031. El conjunto de datos declarado por el autor combina codigo, depuracion de errores, documentacion de API, casos de prueba, diseno de UI (con instrucciones estilisticas concretas: paleta calida, rechazo de degradados azul-violeta, bordes luminosos, glassmorphism, acumulacion de tarjetas de gran radio y emojis como iconos), muestras anti-alucinacion, muestras de personalidad e interaccion conversacional y datos destilados de DeepSeek con licencia MIT. No se indica el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica reclamada por el autor es el enfasis anti-alucinacion: el modelo debe admitir sus incertidumbres en lugar de inventar APIs, numeros de version o cifras. Como ejemplo, la model card cita que el modelo identifica una llamada inexistente como `requests.fetch_json()` y propone la alternativa correcta.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino e ingles.
- Generacion de codigo completo y ejecutable, con preferencia por codigo autocontenido.
- Depuracion de errores y explicacion de mensajes de excepcion.
- Redaccion y consulta de documentacion de API.
- Generacion de casos de prueba.
- Diseno de interfaces con un estilo visual definido (tono editorial calido y sobrio).
- Razonamiento paso a paso heredado del modelo base, con etiquetas think.
- Declaracion explicita de incertidumbre y rechazo a inventar APIs o versiones.
- Persona conversacional definida: tono calido, directo, conclusion primero y detalles despues.
- Soporte de tool calling y function calling: no disponible (no se menciona en la model card).
- Soporte de agentes o planificacion multi-paso: no disponible.
- Vision, audio o modalidades adicionales: no disponibles.

## Casos de uso

- Asistente de programacion y depuracion en el IDE: el modelo esta destinado a tareas rapidas de autocompletado y resolucion de errores, con `llama-server -c 4096` como backend local, y su cuantizacion Q4_K_M cabe en portatiles con pocos recursos.
- Generacion de fragmentos de codigo autocontenidos en pipelines de integracion: el enfasis en no inventar APIs reduce el riesgo de que el codigo generado llame a funciones inexistentes.
- Documentacion tecnica de APIs: puede redactar referencias de endpoints y ejemplos de uso a partir de especificaciones proporcionadas en el prompt.
- Generacion de casos de prueba a partir de funciones existentes, aprovechando los datos de entrenamiento sobre testing.
- Diseno de interfaces con estilo controlado: util en prototipado HTML/CSS cuando se quiere evitar el estilo visual generico de otros modelos, aplicando las restricciones cromaticas y de composicion definidas en el entrenamiento.
- Despliegue en el borde o en servidores muy limitados: la variante Q3_K_M ocupa 882 MiB y funciona en maquinas con 2 GB de memoria, lo que permite ejecutar un asistente conversacional en Raspberry Pi o VPS minimos.
- Traduccion y asistencia bilingue chino-ingles dentro de entornos tecnicos.
- Filtro de calidad o revision de codigo generado por otros modelos: la capacidad anti-alucinacion permite detectar llamadas inventadas.
- Chat de atencion tecnica de baja latencia: el tamano de 1.5B mantiene tiempos de respuesta muy bajos incluso en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni evaluaciones comparativas; solo reporta la curva de perdida del ajuste fino (1,01 a 0,031).

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 2,8-3,2 GB en fp16 (los pesos ocupan unos 3,55 GB en disco); unos 0,9 GB en GGUF Q3_K_M y 1,1 GB en Q4_K_M, con overhead adicional del runtime KV-cache segun contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (GTX 1650, RTX 3050, RTX 4060, T4, A100, H100). En cuantizacion Q4 es suficiente practicamente cualquier GPU consumer.
- Cabe en GPU consumer: si, en todas las generaciones recientes; con cuantizacion GGUF puede ejecutarse enteramente en CPU.
- Opciones de despliegue: Transformers (ejemplo de la model card), llama.cpp / `llama-server` con GGUF Q3_K_M o Q4_K_M, y cualquier runtime compatible con GGUF (Ollama, LM Studio, KoboldCpp). vLLM y TGI pueden cargar el safetensors, aunque no se indica configuracion especifica.
- Latencia y throughput: no disponibles de forma numerica; el autor declara que el modelo se ha disenado para velocidad, y en la model card se menciona su uso en el chat del blog www.chengbuwan.com. Con 1.5B de parametros es razonable esperar decenas de tokens por segundo en GPUs consumer con la cuantizacion Q4, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Yusea-v1-Flash | 1,78B | No disponible (ejemplo a 4096) | MIT | Codigo, depuracion, UI, anti-alucinacion | GGUF y safetensors en HF |
| DeepSeek-R1-Distill-Qwen-1.5B (modelo base) | 1,78B | 32.768 segun la documentacion de Qwen | MIT | Razonamiento matematico y de codigo | HF, GGUF en varios repos |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Instrucciones generales, codigo | HF, GGUF, Ollama |
| SmolLM2-1.7B-Instruct | 1,7B | 2.048 nativo, ampliable a 8.192 | Apache 2.0 | Instrucciones, codigo | HF, GGUF, Ollama |

El punto diferencial de Yusea-v1-Flash frente a su propio base es la fusion de un ajuste fino sobre tareas de codigo, depuracion y estilo visual, con pesos publicados en GGUF de baja cuantizacion y licencia MIT que facilita el uso comercial. Frente a Qwen2.5-1.5B-Instruct y SmolLM2-1.7B-Instruct, comparte tamanos y licencia permisiva, pero carece de una ventana de contexto documentada y de benchmarks que permitan comparar calidad objetivo.

## Limitaciones y advertencias

- Capacidad limitada por el tamano de 1.5B: el propio autor advierte que solo es adecuado para preguntas rapidas, asistencia de codigo y despliegues ligeros; para tareas complejas recomienda modelos mayores.
- Sesgos: la model card no reporta analisis de sesgos; el modelo hereda los sesgos de su base y del conjunto de datos destilado de DeepSeek.
- Riesgo de alucinacion: aunque se ha entrenado explicitamente para evitar inventos, el riesgo sigue existiendo, especialmente fuera de los dominios de codigo y API y en contextos largos.
- Idioma: solo se declara soporte de chino e ingles; no se garantiza calidad en castellano ni en otras lenguas.
- Contexto: no se documenta una longitud oficial; el ejemplo de llama.cpp usa `-c 4096`, por debajo de las 32.768 posiciones del base, lo que puede restringir tareas que requieran ventanas amplias.
- Estilo: las restricciones de diseno visual (prohibicion de degradados, glassmorphism y emojis) reflejan una preferencia del autor que puede no encajar en todos los contextos.
- Persona fija: el modelo tiene una identidad conversacional definida ("Yo soy Yusea-v1-Flash, entrenado por chengbuwan"), lo que puede ser indeseable en aplicaciones de marca propia.
- Licencia: MIT, permisiva y sin restricciones de uso comercial significativas; no obstante, el repositorio cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria.
- Produccion: el proyecto se presenta como v1 y con futuras iteraciones previstas, sin informacion sobre soporte, mantenimiento ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chengbuwan/Yusea-v1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Blog del autor: https://www.chengbuwan.com
- Repositorio de llama.cpp (runtime sugerido en la model card): https://github.com/ggerganov/llama.cpp
