# mabotn/Qwen4-35B-A3B-Cyber-Swissknife-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-Swissknife-Uncensored es un adaptador LoRA de tipo Q8_0 publicado por el usuario mabotn sobre el modelo base sergiogmn/Qwen4-35B-A3B-Cyber-GGUF, una variante afinada para ciberseguridad del modelo Qwen4-35B-A3B. El adaptador se entrena con Unsloth mediante LoRA empaquetado directamente sobre el fichero GGUF cuantizado IQ4_XS, de modo que conserva la cuantizacion y las capacidades de codigo y tool calling del modelo base.

El objetivo declarado es actuar como asistente local de ciberseguridad para triaje de vulnerabilidades, analisis de CVE, auditoria y parcheo de codigo y generacion de pasos de remediacion concretos. El entrenamiento cubre 11.573 ejemplos filtrados procedentes de cinco conjuntos de datos de razonamiento de seguridad, reparacion de codigo entre lenguajes, CVE historicos y datos de explotacion de 2026.

Es relevante ahora porque demuestra un flujo de trabajo de bajo coste (un unico entrenamiento de unos 21 minutos en una A100 de Colab, con 250 pasos y 0,17 epocas) para especializar un modelo grande cuantizado sin perder sus capacidades generales, y porque el modelo se distribuye como adaptador GGUF compatible con llama.cpp. La informacion disponible es escasa: no hay datos de benchmarks, idiomas ni pipeline declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parametros totales | No disponible (el recuento sin verificar del repositorio indica 20.071.068.800 parametros en el modelo base, sin confirmar) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere aproximadamente 3.000 millones activos, sin confirmar) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | El adaptador se exporta en Q8_0; el modelo base se distribuye en IQ4_XS |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA Q8_0); el repositorio declara tambien safetensors y PEFT |

Parametros del adaptador LoRA: rango 16, alpha 16, dropout 0, sin bias, modulos objetivo q_proj, k_proj, v_proj y o_proj. Parametros entrenables: 3.440.640 sobre 20.071.068.800 (0,02 %).

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura transformer con mezcla de expertos, del que no se detallan capas, dimensiones ni mecanismos de atencion en la informacion disponible. El entrenamiento se realizo con Unsloth usando LoRA empaquetado directamente sobre el GGUF (`gguf_packed=True`, `offload_layers="auto"`), lo que permite adaptar el modelo cuantizado sin descomprimir los pesos a precision completa.

Hiperparametros: longitud maxima de secuencia 2048, batch por dispositivo 4, acumulacion de gradiente 2 (batch efectivo 8), 250 pasos maximos (unos 2.000 ejemplos vistos, 0,17 epocas), 15 pasos de calentamiento, tasa de aprendizaje 2e-4 con planificador coseno, optimizador adamw_8bit y bf16. El rendimiento fue de 0,14 a 0,27 iteraciones por segundo en una A100, con unos 21 minutos totales. La perdida bajo de 3,1096 en el paso 5 a 0,7567 en el paso 250, con un minimo de 0,5539 en el paso 150.

Datos de entrenamiento (11.573 filas tras formatear la plantilla de chat y filtrar entradas vacias con longitud mayor que 20): todas las filas de saidutta69/CyberSec-Reasoning-Premium (razonamiento de analisis y triaje de vulnerabilidades), 2.500 de hitoshura25/crossvul (pares de codigo vulnerable y parcheado entre lenguajes), 2.500 de Trendyol/All-CVE-Chat-MultiTurn-1999-2025-Dataset (analisis de CVE multi-turno y remediacion), 1.861 de Voidreaper2026/cybersec-master-dataset configuracion cisa_kev (vulnerabilidades explotadas activamente, CISA KEV de diciembre de 2026) y 2.000 de la configuracion causal_reasoning del mismo conjunto (razonamiento de seguridad Fenrir v2.1 de 2026). No se menciona RLHF ni DPO.

## Capacidades

- Triaje y analisis de vulnerabilidades con trazas de razonamiento.
- Analisis de CVE multi-turno y propuesta de remediacion.
- Auditoria de codigo y generacion de parches entre lenguajes de programacion.
- Generacion de codigo y tool calling heredados del modelo base, segun la model card.
- Razonamiento causal sobre amenazas y datos de explotacion recientes (2026).
- Asistente de ciberseguridad de ejecucion local mediante llama.cpp.
- Modo "uncensored" declarado en el nombre y las etiquetas, sin detalle tecnico de como se aplica.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Triaje de vulnerabilidades en un SOC: el adaptador puede clasificar hallazgos de escaneres y priorizar segun CISA KEV, porque fue entrenado con 1.861 ejemplos de vulnerabilidades explotadas activamente.
- Analisis de CVE en conversaciones multi-turno: permite encadenar preguntas sobre impacto, vector de ataque y mitigacion, gracias a los 2.500 ejemplos de CVE multi-turno del conjunto de Trendyol.
- Auditoria de codigo y generacion de parches: puede recibir un fragmento vulnerable y devolver una version corregida, apoyandose en los 2.500 pares de crossvul y en las capacidades de codigo del modelo base.
- Asistente local de seguridad en estaciones de trabajo aisladas: al ejecutarse con llama.cpp sobre un GGUF IQ4_XS con adaptador Q8_0, no requiere conexion externa ni envio de codigo a terceros.
- Formacion y laboratorios autorizados: el modelo puede explicar tecnicas de explotacion y remediacion en entornos de pruebas con permiso explicito, uso que la model card declara como previsto.
- Revision de configuraciones y comandos de remediacion: puede proponer comandos de parcheo o endurecimiento que el analista valida antes de aplicar en produccion.
- Analisis de amenazas emergentes: los datos de razonamiento causal de 2026 permiten discutir tecnicas y actores recientes, aunque sin garantia de actualidad mas alla de la fecha de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento disponible es la curva de perdida de entrenamiento: 3,1096 en el paso 5, 1,5514 en el 25, 0,5539 en el 150 y 0,7567 en el 250.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repositorio no esta confirmado y no debe usarse para inferir el tamano de los pesos.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una A100 de Google Colab.
- Cabe en GPU de consumo: no disponible; depende del tamano real del modelo base IQ4_XS, que no se especifica.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--lora adapter.gguf`, `-np 1` y `-c 8192`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia. En entrenamiento se observaron 0,14 a 0,27 iteraciones por segundo en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-Swissknife-Uncensored (este) | No disponible (base de 35B-A3B sin confirmar) | No disponible (ejemplo con 8192) | Adaptador LoRA de ciberseguridad sobre GGUF | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| sergiogmn/Qwen4-35B-A3B-Cyber-GGUF | No disponible | No disponible | Modelo base afinado en ciberseguridad, GGUF IQ4_XS | No disponible | Hugging Face |
| Qwen4-35B-A3B (familia base) | No disponible | No disponible | Modelo generalista MoE | No disponible | No disponible en la informacion |

No hay datos de rendimiento comparado para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Entrenamiento muy corto: solo 250 pasos y 0,17 epocas, por lo que la adaptacion es experimental y puede no generalizar fuera del estilo y los dominios de los datos de entrenamiento.
- Los parches y comandos de remediacion generados deben revisarse y probarse en un entorno aislado antes de aplicarlos en produccion.
- Riesgo de alucinacion en referencias a CVE, versiones afectadas y comandos, no mitigado por datos de benchmarks.
- El modelo se distribuye como adaptador: requiere descargar el GGUF base de sergiogmn/Qwen4-35B-A3B-Cyber-GGUF y cargarlo con llama.cpp; no es un modelo autonomo.
- La etiqueta "uncensored" implica que las salvaguardas pueden estar reducidas; el uso previsto es educativo, de investigacion y de seguridad defensiva autorizada, con responsabilidad del usuario y permiso explicito antes de auditar sistemas.
- Restricciones de licencia: el adaptador es Apache 2.0, pero los conjuntos de datos de origen conservan sus licencias individuales y el modelo base puede tener condiciones propias; hay que verificar todas antes de un uso comercial.
- Idiomas soportados no declarados; no hay garantia de calidad fuera del ingles tecnico presente en los datos.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: no hay evidencia de uso en produccion ni de validacion por terceros.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mabotn/Qwen4-35B-A3B-Cyber-Swissknife-Uncensored-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Dataset saidutta69/CyberSec-Reasoning-Premium: https://huggingface.co/datasets/saidutta69/CyberSec-Reasoning-Premium
- Dataset hitoshura25/crossvul: https://huggingface.co/datasets/hitoshura25/crossvul
- Dataset Trendyol/All-CVE-Chat-MultiTurn-1999-2025-Dataset: https://huggingface.co/datasets/Trendyol/All-CVE-Chat-MultiTurn-1999-2025-Dataset
- Dataset Voidreaper2026/cybersec-master-dataset: https://huggingface.co/datasets/Voidreaper2026/cybersec-master-dataset
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
