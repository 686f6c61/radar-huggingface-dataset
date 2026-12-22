# GMAX-MINI/GMAX-Mini-2.0

## Resumen

GMAX-MINI 2.0 es un modelo de lenguaje pequeno (SLM) de aproximadamente 494 millones de parametros, ajustado mediante LoRA por el autor identificado como Abdo bajo el espacio GMAX-MINI. Esta disenado como asistente conversacional offline, sin dependencia de API, red ni cuentas, con soporte para ingles y arabe egipcio coloquial. Se distribuye unicamente en formato GGUF para su uso con llama.cpp.

El modelo parte de una base no identificada en la informacion proporcionada (la model card menciona una atribucion en el archivo NOTICE, no disponible en los metadatos) y ha sido ajustado con 10.178 filas de entrenamiento, incluyendo 44 conversaciones multi-turno, durante 3 epocas y 957 actualizaciones del optimizador. Su relevancia radica en cubrir un nicho poco atendido: conversacion en dialecto arabe egipcio con un modelo lo bastante pequeno para ejecutarse en CPU o GPU de consumo.

La ventana de contexto efectiva durante el entrenamiento fue de 1.024 tokens, y el modelo se ofrece en dos cuantizaciones (Q8_0 y Q4_K_M) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base no especificada en la informacion disponible) |
| Parametros totales | 494.032.768 (~494 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud maxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | Arabe (egipcio coloquial) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fp16 antes de la conversion |

## Arquitectura y entrenamiento

La arquitectura es un transformer de ~494 M de parametros cuya base concreta no se detalla en la informacion disponible. El ajuste se realizo con LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atencion y MLP. El entrenamiento uso 10.178 filas, incluyendo 44 conversaciones multi-turno, durante 3 epocas, con un total de 957 actualizaciones del optimizador (batch size 2 por dispositivo, acumulacion de gradiente 8, longitud maxima de secuencia de 1.024 tokens). La tasa de aprendizaje fue 2e-4 con decaimiento coseno, warmup del 3 % y semilla 42.

El entrenamiento se ejecuto en GPUs Tesla T4 de Kaggle. Posteriormente, el adaptador se fusiono con la base, se guardo en fp16 y se convirtio a GGUF. La model card indica que el archivo NOTICE contiene la atribucion del modelo base y la descripcion de la modificacion, pero ese contenido no esta disponible en la informacion proporcionada. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles y arabe egipcio coloquial, con cambio limpio de idioma (una pregunta en arabe recibe respuesta en arabe; una en ingles, en ingles).
- Identificacion como GMAX-MINI en ambos idiomas (se comprobo en 51 respuestas de evaluacion antes de la cuantizacion).
- Modo de razonamiento: cuando se le pide pensar primero, escribe los pasos y despues la respuesta (etiquetas think).
- Aritmetica multi-paso resuelta paso a paso, con resultado final.
- Aritmetica de dinero en libras egipcias: cambio, totales, descuentos, division de cuentas, salario restante e instalamentos.
- Codigo en Python, JavaScript, HTML y CSS, con explicaciones en arabe egipcio coloquial.
- Peticiones multi-paso: escribir una funcion, explicarla y dar un ejemplo de uso.
- Tool calling en JSON con dos herramientas: `datetime` (hora y fecha en una zona horaria) y `search` (notas y busqueda local). El modelo solo emite la llamada; el agente que lo rodea ejecuta la herramienta y gestiona la memoria.
- Uso de informacion de turnos anteriores dentro de la ventana de contexto.
- Declarar explicitamente cuando no puede saber algo, en lugar de inventarlo (segun la model card).
- Historias cortas en arabe egipcio coloquial (con calidad limitada, ver limitaciones).

## Casos de uso

- Asistente conversacional offline en arabe egipcio: el modelo puede mantener conversaciones multi-turno en dialecto egipcio sin conexion ni API, adecuado para aplicaciones de escritorio o moviles con llama.cpp y requisitos de memoria muy bajos.
- Atencion al cliente en dialecto local: con 1.024 tokens de contexto y respuestas en arabe egipcio, puede gestionar consultas breves y cambio de idioma en comercios o servicios orientados a hablantes de ese dialecto.
- Calculos de dinero en libras egipcias: cambio, totales, descuentos, division de cuentas e instalamentos, utiles en asistentes de punto de venta o finanzas personales simples.
- Generacion y explicacion de codigo corto: sugiere correcciones para fragmentos breves en Python, JavaScript, HTML y CSS, con explicaciones en arabe egipcio, integrable en editores o herramientas de formacion.
- Agentes con tool calling ligero: emite llamadas JSON a `datetime` y `search`, de modo que un orquestador externo puede aportar hora, fecha y busqueda local mientras el modelo mantiene la conversacion.
- Practica de idiomas o tutoria basica: conversacion en ingles y arabe egipcio con respuestas en un solo idioma por turno, util para ejercicios de conversacion o demostraciones educativas.
- Prototipado en entornos con recursos limitados: al caber en CPU y GPUs de consumo, sirve para pruebas de concepto de asistentes conversacionales sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona una evaluacion cualitativa de 51 respuestas antes de la cuantizacion (identificacion como GMAX-MINI sin aparicion de otros nombres de modelos), pero no se aportan metricas numericas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~494 M de parametros, Q8_0 ocupa aproximadamente 0,5 GB de pesos y Q4_K_M en torno a 0,3 GB; el repositorio completo pesa 2,8 GB. La memoria total depende del contexto (hasta 1.024 tokens) y del backend.
- GPU recomendadas: cualquier GPU con al menos ~1-2 GB de VRAM libre es suficiente; el entrenamiento se realizo en Tesla T4, y modelos de este tamano funcionan sin problema en RTX 3060, RTX 4090, A100 o H100 (estas ultimas muy sobredimensionadas para este modelo).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo, y tambien en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (a partir de GGUF), y servidores compatibles con la API de llama.cpp; la model card no menciona soporte verificado en vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La model card advierte que los prompts largos tardan mas y consumen mas memoria, especialmente en CPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de GMAX-MINI 2.0 que permitan una comparacion cuantitativa. A continuacion se comparan caracteristicas estructurales con alternativas de tamano similar; los datos de los modelos comparables son orientativos y no provienen de la informacion proporcionada.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GMAX-MINI 2.0 | ~494 M | 1.024 tokens | Arabe egipcio, ingles | Apache 2.0 | GGUF |
| Qwen2.5-0.5B-Instruct | ~494 M | 32.768 tokens | Multilingue (incluye arabe) | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | ~360 M | 8.192 tokens | Principalmente ingles | Apache 2.0 | safetensors, GGUF |
| Gemma 2 2B | ~2,6 B | 8.192 tokens | Multilingue | Gemma Terms | safetensors, GGUF |

La ventaja diferencial de GMAX-MINI 2.0 es su especializacion en arabe egipcio coloquial y su contexto de entrenamiento reducido a 1.024 tokens, que limita su comparabilidad con modelos de contexto mucho mayor.

## Limitaciones y advertencias

- Tamano de 0,5 B: solo funciones cortas y explicaciones simples; no es capaz de razonamiento largo.
- La aritmetica se aprende por patron: las sumas simples suelen ser correctas, pero las cadenas largas pueden fallar; conviene verificar cualquier numero importante.
- Riesgo de alucinacion: puede afirmar hechos falsos con seguridad, especialmente fechas, personas y eventos actuales.
- Sin acceso propio a internet, calendario ni archivos, y no puede ejecutar sus propias llamadas a herramientas; la memoria reside en el agente, no en los pesos.
- El arabe egipcio puede sonar poco natural; las historias pueden contener frases incoherentes, repetirse o terminar de forma abrupta.
- La cuantizacion reduce la calidad: en pruebas en CPU, Q4_K_M dio a veces respuestas fuera de tema y fallo una correccion de codigo que Q8_0 si resolvio; se recomienda Q8_0 cuando la memoria lo permita.
- Contexto limitado a 1.024 tokens: las conversaciones largas o documentos extensos no caben.
- La atribucion del modelo base no esta disponible en la informacion proporcionada (se remite al archivo NOTICE del repositorio); conviene revisarla antes de uso comercial para conocer la procedencia y las condiciones heredadas.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar avisos de licencia y atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/GMAX-MINI/GMAX-Mini-2.0
- Wikipedia sobre Gmax (software de graficos, no relacionado con el modelo): https://en.wikipedia.org/wiki/Gmax
