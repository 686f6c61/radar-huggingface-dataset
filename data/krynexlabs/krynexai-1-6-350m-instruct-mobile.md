# KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile

## Resumen

KrynexAI-1.6-350M-Instruct-Mobile es un modelo de lenguaje causal de tipo decoder-only basado en la arquitectura Llama, desarrollado por KrynexLabs, con aproximadamente 350 millones de parametros. Su proposito es ofrecer una capacidad de generacion de texto y conversacion instruct en un tamano reducido, orientado explicitamente a despliegue on-device y edge AI, donde la memoria y el calculo disponibles son muy limitados.

El checkpoint expuesto en `main` no es solo un modelo base: los pesos `model.safetensors` incorporan un ajuste fino con LoRA sobre un conjunto de datos instruct sintetico propio (1.848 ejemplos de chat en ingles y ruso), generado y verificado programaticamente por el autor. El adaptador PEFT se publica tambien por separado en el directorio `lora/`. El modelo se distribuye con licencia Apache-2.0, lo que facilita tanto uso academico como comercial.

Es relevante ahora porque muestra una ruta completa de bajo coste: ajuste LoRA con un entrenador propio en NumPy ejecutado en CPU, pesos en bfloat16 y una ventana de contexto de 8.192 tokens, cifra poco comun en modelos de esta escala. Aun asi, conviene calibrar expectativas: el conjunto de validacion final conto con solo 4 ejemplos retenidos y no se publican resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal basado en Llama |
| Parametros totales | ~350M (dimension oculta 960, 32 capas) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (rope_theta 100.000) |
| Tipos de cuantizacion | No disponible; pesos publicados en bfloat16 |
| Idiomas soportados | Ingles y ruso segun la model card; las etiquetas del repositorio listan en, ru, fr y zh, con discrepancia no resuelta |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, PyTorch); adaptador LoRA adicional en formato PEFT |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 32 capas con dimension oculta de 960, 15 cabezas de atencion y 5 cabezas KV mediante atencion con consultas agrupadas (GQA), con `head_dim` de 64. El vocabulario tiene 49.152 tokens y la longitud de contexto es de 8.192 posiciones con `rope_theta` de 100.000. Los pesos se distribuyen en bfloat16.

El ajuste instruct se realizo con LoRA de rango 8 y alpha 16 (escala 2,0) sobre las matrices `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 32 capas, lo que supone 1.638.400 parametros entrenables (aproximadamente el 0,47% del total). El adaptador se fusiono en `model.safetensors` y tambien se publica aparte en `lora/`. El entrenamiento se ejecuto con un entrenador LoRA en NumPy en CPU: 227 pasos de optimizador continuados desde un checkpoint de 25 pasos, 454 ejemplos, 42.261 tokens y una perdida de validacion final de 0,934 sobre 4 ejemplos retenidos, en unas 2,3 horas. La plantilla de chat se define con las etiquetas `im_start` e `im_end` para marcar los roles y detener la generacion.

## Capacidades

- Generacion de texto autoregresiva en formato de chat con plantilla `im_start`/`im_end`.
- Conversacion de un turno, con soporte de mensaje de sistema en la plantilla.
- Ejemplos de instrucciones sinteticas en ingles y ruso, con respuestas generadas y verificadas programaticamente.
- Ventana de contexto de 8.192 tokens, poco frecuente a esta escala y suficiente para tareas de documento corto.
- Modo instruct obtenido mediante ajuste LoRA fusionado, sin necesidad de cargar adaptadores adicionales.
- Despliegue optimizado para entornos edge y on-device.

## Casos de uso

- Asistente de chat local en dispositivos moviles: con 350M parametros el modelo puede ejecutarse en CPU o en GPU integrada, sirviendo conversaciones breves con la plantilla de chat documentada por el autor.
- Clasificacion y etiquetado de texto en el borde: al caber en memoria de movil, permite filtrar o categorizar entradas antes de enviarlas a un servidor.
- Generacion de respuestas a FAQs: la ventana de 8.192 tokens permite incluir un bloque de preguntas frecuentes como contexto y responder sin recuperacion externa.
- Prototipado rapido de pipelines de generacion: integra con `transformers` (`AutoTokenizer`, `AutoModelForCausalLM`) y `text-generation-inference`, lo que agiliza pruebas de concepto.
- Generacion asistida en entornos sin conectividad: el tamano permite empotrarlo en aplicaciones de campo con presupuesto de memoria muy bajo.
- Extraccion de campos y resumenes cortos: para tareas de formato sencillo, el bajo coste computacional reduce la latencia por peticion en entornos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion final del ajuste LoRA (0,934) sobre 4 ejemplos retenidos, que no constituye una evaluacion de rendimiento comparable.

## Requisitos de hardware

- Tamano del modelo: ~350M parametros, coherente con el nombre y con las dimensiones publicadas; el repo ocupa 6,8 GB, lo que sugiere otros ficheros adicionales de mayor tamano no documentados.
- VRAM estimada en bfloat16: del orden de 1 GB para los pesos de un modelo de 350M, mas la memoria de activaciones segun la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien compatible con CPU sin acelerador, ya que el autor lo ejecuta en CPU para entrenar el LoRA.
- Consumer GPU: si, el modelo cabe holgadamente en cualquier GPU domestic, integrada o no; tambien en dispositivos moviles.
- Opciones de despliegue: `transformers`, `text-generation-inference` y endpoints compatibles segun las etiquetas del repositorio. No se documenta soporte de GGUF ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KrynexAI-1.6-350M-Instruct-Mobile | ~350M | 8.192 | Apache-2.0 | Ajuste LoRA sintetico; sin benchmarks publicados |
| Alternativas de la misma franja (300M-500M) | No disponible | No disponible | No disponible | No se dispone de informacion proporcionada sobre modelos comparables concretos |

La comparativa con modelos concretos no puede completarse sin datos adicionales; como referencia estructural, la categoria de modelos decoder-only de ~350M destinados a edge comparte caracteristicas como ventanas moderadas y despliegue en CPU, pero no se aportan cifras verificadas.

## Limitaciones y advertencias

- El conjunto de validacion tiene solo 4 ejemplos, por lo que la perdida reportada no permite estimar generalizacion de forma fiable.
- Los datos de entrenamiento son totalmente sinteticos y de autor propio; pueden existir sesgos derivados del generador y escasa cobertura de dominios reales.
- Riesgo de alucinacion elevado por la escala de 350M parametros y por el limitado volumen de datos instruct.
- Discrepancia en idiomas: la model card declara en y ru, mientras las etiquetas del repositorio listan en, ru, fr y zh; el soporte real de frances y chino no esta verificado.
- La ventana de 8.192 tokens es documentada, pero la calidad de recuperacion en posiciones lejanas no esta evaluada.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y el aviso de cambios.
- El repo ocupa 6,8 GB mientras que los pesos de un modelo de 350M en bfloat16 ocuparian menos de 1 GB; conviene revisar el contenido antes de descargar en entornos con poco almacenamiento.
- No hay benchmarks ni evaluaciones de seguridad publicadas; no se recomienda su uso en produccion sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Dataset sintetico: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile/tree/main/dataset
- Adaptador LoRA: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile/tree/main/lora
- Licencia: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile/blob/main/LICENSE
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
