# erick489/hexakey-corretor-v1

## Resumen

HexaKey Corretor v1 es un ajuste fino completo (full fine-tune) del modelo LFM2.5-350M de Liquid AI, publicado por el usuario erick489 en Hugging Face. Está especializado en una unica tarea: la correccion de texto en portugues brasileno. Recibe una frase corta con errores y devuelve unicamente la frase corregida, sin explicaciones ni respuestas. Fue creado para integrarse en el teclado Android HexaKey como modelo local de correccion.

El modelo cuenta con 354.483.968 parametros y se distribuye en formato safetensors para transformers, ademas de una version cuantizada en int8 en formato LiteRT-LM (363,8 MB) pensada para ejecucion on-device en Android. Su contexto y arquitectura derivan del modelo base LFM2.5-350M, orientado a dispositivos con recursos limitados.

Su relevancia radica en que demuestra un caso de uso muy concreto de modelos pequenos ajustados: correccion gramatical y ortografica en espanol/portugues de baja latencia, ejecutable en movil sin conexion. Segun la model card, el ajuste mejora la precision exacta de 93/300 a 298/300 en un conjunto de prueba sintetico respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de LFM2.5-350M (Liquid AI); detalles internos no disponibles |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (LiteRT-LM); safetensors en precision original |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | LFM Open License v1.0 (licencia "other") |
| Formato de pesos | safetensors (transformers), LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo del LFM2.5-350M de Liquid AI, una arquitectura de transformer de 350 millones de parametros orientada a inferencia en dispositivo. No se dispone de detalles sobre el numero de capas, dimensiones de atencion ni mecanismos especificos de la arquitectura base en la informacion proporcionada.

El entrenamiento se realizo sobre un dataset sintetico de pares frase-con-error a frase-corregida en portugues brasileno, cubriendo concordancia de numero y genero, acentuacion y ortografia, puntuacion y mayusculas, crasis y contracciones, abreviaturas comunes de teclado segun el tono solicitado, y frases formales largas. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La evaluacion interna en un conjunto de prueba sintetico separado reporta 298/300 aciertos exactos frente a 93/300 del modelo base generico.

## Capacidades

- Correccion gramatical y ortografica en portugues brasileno: concordancia de numero y genero, acentuacion, puntuacion, mayusculas, crasis y contracciones.
- Expansion de abreviaturas comunes de teclado segun el tono indicado (equilibrado, formal o informal).
- Segunda pasada de concordancia mediante instruccion de sistema.
- Devolucion directa de la frase corregida sin explicaciones; las frases ya correctas se devuelven sin cambios.
- No responde preguntas ni ejecuta ordenes: unicamente corrige el texto recibido.
- Formato de entrada esperado: texto envuelto en etiquetas texto dentro del mensaje de usuario, con instruccion de sistema para el tono.
- Ejecucion on-device en Android mediante LiteRT-LM int8.
- No se dispone de informacion sobre tool calling, agentes, multimodalidad ni modo de razonamiento extendido.

## Casos de uso

- Teclado Android HexaKey: el modelo se integra como motor local de correccion que, tras la pulsacion de escritura, devuelve la frase corregida en el dispositivo sin enviar datos a la nube, gracias a su tamano de 363,8 MB en int8 y su licencia compatible con distribucion en app.
- Correccion en tiempo real de mensajes de chat: al recibir una frase corta con errores de concordancia o acentuacion, el modelo devuelve la version corregida con temperatura 0,1 y top_k 50, lo que produce salidas deterministas y de baja latencia.
- Normalizacion de texto en formularios y notas rapidas: el modelo expande abreviaturas de teclado segun el tono configurado (formal, equilibrado o informal), util en apps de productividad que reciben texto tecleado deprisa.
- Segunda pasada de concordancia en pipelines de redaccion: mediante instruccion de sistema especifica, el modelo revisa de nuevo la concordancia de numero y genero en frases ya corregidas, reduciendo errores residuales.
- Correccion offline en entornos sin conectividad: al ser un modelo de 350 millones de parametros ejecutable con LiteRT-LM, puede desplegarse en dispositivos Android sin acceso a red, adecuado para aplicaciones de campo o entornos con privacidad estricta.
- Preprocesado de texto para sistemas posteriores: antes de enviar texto a un traductor o a un sistema de analisis, el modelo puede limpiar acentos, puntuacion y concordancia para mejorar la calidad de la entrada.

## Benchmarks y rendimiento

| Metrica | HexaKey Corretor v1 | LFM2.5-350M base |
|---|---|---|
| Aciertos exactos en conjunto de prueba sintetico | 298/300 | 93/300 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original: aproximadamente 0,7 GB para pesos en FP16 (354 M de parametros), mas overhead de activaciones y KV cache no disponible.
- Version int8 LiteRT-LM: 363.825.664 bytes (unos 347 MiB), apta para ejecucion en Android.
- GPU recomendadas: no se especifican; por tamano, cabe en cualquier GPU consumer (RTX 3060, RTX 4090), aunque el objetivo declarado es la ejecucion on-device en movil.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 1 GB o mas de VRAM.
- Opciones de despliegue: transformers (safetensors), LiteRT-LM para Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Parametros de generacion recomendados: temperatura 0,1 y top_k 50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaKey Corretor v1 | 354 M | no disponible | Correccion de texto pt-br | LFM Open License v1.0 | Hugging Face, LiteRT-LM |
| LFM2.5-350M (base) | 350 M | no disponible | Generacion de texto general | LFM Open License v1.0 | Hugging Face |
| Alternativas de correccion pt-br | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de correccion gramatical en portugues brasileno de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo pequeno (354 M de parametros) y puede cometer errores; la propia model card recomienda revisar la sugerencia antes de aceptarla.
- Solo soporta portugues (pt, pt-br); no se ha entrenado ni evaluado para otros idiomas.
- No responde preguntas ni ejecuta ordenes: cualquier peticion se trata como texto a corregir, lo que limita su uso fuera de la tarea de correccion.
- La evaluacion se realizo sobre un conjunto de prueba sintetico, no sobre corpus reales, por lo que el rendimiento en produccion puede diferir.
- La licencia LFM Open License v1.0 impone condiciones especificas de uso comercial y redistribucion que deben revisarse antes de integrar el modelo en productos.
- No se dispone de informacion sobre sesgos, longitud de contexto maxima ni comportamiento con frases largas fuera del rango de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/erick489/hexakey-corretor-v1
- Modelo base LFM2.5-350M: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-350M
- Descarga directa LiteRT-LM int8: https://huggingface.co/erick489/hexakey-corretor-v1/resolve/main/hexakey-corretor-v1_int8.litertlm
