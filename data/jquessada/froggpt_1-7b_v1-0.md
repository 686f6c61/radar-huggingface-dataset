# jquessada/FrogGPT_1.7B_v1.0

## Resumen

FrogGPT 1.7B v1.0 es un ajuste fino del modelo LiquidAI/LFM3-1.7B orientado a conversaciones en frances, publicado por el usuario jquessada. Se distribuye principalmente en formato GGUF para inferencia local y esta pensado como un asistente conversacional de proposito general en frances: chat cotidiano, preguntas y explicaciones, cultura general, apoyo emocional y matematicas elementales.

El modelo parte de LFM3-1.7B, un modelo de lenguaje de 1.728.801.600 parametros, y ha sido adaptado mediante fine-tuning completo con configuracion de quantization-aware training (QAT) en INT4 y precision de computo FP16. El entrenamiento se realizo exclusivamente con datos en frances (aproximadamente 119 millones de tokens vistos) durante unas 48 horas en una unica RTX 3090 de 24 GB.

Su relevancia radica en ser un modelo pequeno (1.7B) ejecutable en hardware de consumo, especializado en frances y con una plataforma de cuantizacion que facilita el despliegue local. Es relevante ahora porque el ecosistema de modelos pequenos de alta calidad para lenguas no inglesas sigue siendo escaso, y las adaptaciones comunitarias con GGUF cubren una demanda concreta de aplicaciones locales y privadas en frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 (1,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (longitud de entrenamiento; el comportamiento mas alla no ha sido evaluado) |
| Tipos de cuantizacion | QAT INT4 (entrenamiento), GGUF Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Frances (especializacion); el resto no cuantificado |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | GGUF (principal); FP16 en base |

## Arquitectura y entrenamiento

La arquitectura interna del modelo base LiquidAI/LFM3-1.7B no se detalla en la informacion disponible; los tags indican `lfm3` y el uso de attention y transformer propios de la familia LFM, pero no hay especificacion del numero de capas, dimensiones de atencion ni mecanismos concretos. El modelo tiene 1.728.801.600 parametros y soporta secuencias de 8.192 tokens, limite usado tanto en entrenamiento como en inferencia recomendada.

El ajuste se realizo mediante fine-tuning completo sobre el modelo base, con una configuracion de quantization-aware training (QAT) INT4. El entrenamiento consumio aproximadamente 119 millones de tokens, todos en frances, con secuencias de 8.192 tokens, packing activado, batch efectivo 8, learning rate de 2e-5 con warmup y decaimiento posterior, y perdida calculada exclusivamente sobre las respuestas del asistente. Se ejecuto en 48 horas sobre una NVIDIA GeForce RTX 3090 con 24 GB. La ultima perdida de validacion registrada en el monitor de entrenamiento fue 1,1219 en el paso 18.496, dato especifico del protocolo y del conjunto de validacion usados y no comparable con benchmarks externos.

## Capacidades

- Generacion de texto y conversacion multi-turno en frances, con foco en chat general.
- Explicaciones y preguntas sobre cultura general.
- Conversaciones empaticas de apoyo emocional (con los limites indicados).
- Razonamiento matematico elemental.
- Estilo conversacional ajustado con perdida centrada en turnos del asistente.
- Capacidad multilingue limitada: la especializacion puede reducir el rendimiento en otras lenguas (no cuantificado).
- Soporte de tool calling / function calling: no disponible; el autor indica que la especializacion puede reducirlo, sin cuantificar.

## Casos de uso

- Chat local en frances para escritorio: desplegable con llama.cpp o Ollama sobre un portatil con GPU de consumo, gracias a los archivos GGUF de 1,02 a 1,71 GB.
- Asistente personal sin conexion: ejemplos de preguntas y explicaciones sobre temas variados, util en entornos privados donde no se desea enviar datos a la nube.
- Atencion al cliente de bajo coste en frances: respuestas conversacionales para preguntas frecuentes y guias basicas, con una ventana de 8.192 tokens para mantener contexto de conversaciones previas.
- Educacion y docencia: generacion de explicaciones y resumenes sencillos, con verificacion humana por la posibilidad de errores fatuales.
- Aplicaciones de bienestar y compania conversacional: chat de apoyo emocional en local, integrándolo como complemento de, no sustituto de, servicios profesionales.
- Aprendizaje de matematicas elementales: ejercicios basicos y razonamiento paso a paso, recomendando validacion de resultados.
- Prototipado de productos en frances: uso como base de un asistente especializado en un dominio concreto mediante prompt engineering, evitando conflictos con la licencia.
- Inferencia por lotes y pipelines de texto en frances: clasificacion, generacion de resumentes o reformulaciones en scripts procesados con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de validacion final de 1,1219 en el paso 18.496, propia del conjunto y protocolo del autor y no comparable con benchmarks externos ni con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,8 GB para los GGUF de 1,02-1,71 GB, dependiendo del esquema y del margen del runtime; con cuantizacion parcial en memoria pueden necesitarse algo mas segun el backend.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para los GGUF; para FP16 se recomienda GPU con al menos 4-6 GB (por ejemplo RTX 3060 o superior).
- Cabe en GPU de consumo: si; por ejemplo RTX 3060, RTX 4060, RTX 4070, RTX 3090 o incluso GTX 1650 en Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes GGUF como LM Studio; el modelo se entrenó a 8.192 tokens.
- Latencia y throughput estimados: no disponibles (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FrogGPT 1.7B v1.0 | 1,7 B | 8.192 tokens | LFM Open License v1.0 | GGUF en HF | Especializado en frances, 119 M tokens de entrenamiento |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | LFM Open License v1.0 | HF | Modelo base generalista; FrogGPT lo sustituye para frances |
| Otros ajustes franceses 1-2 B | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes para comparar sin inventar |

La unica comparacion documentada es con el modelo base LiquidAI/LFM3-1.7B, del que deriva. El autor no publica benchmarks comparativos con otros ajustes franceses, por lo que no se incluyen cifras no verificadas.

## Limitaciones y advertencias

- La especializacion en frances puede degradar el rendimiento en otras lenguas y en llamadas a herramientas; estas diferencias no estan cuantificadas por el autor.
- Riesgo de alucinacion: el modelo puede producir informacion falsa, incompleta o sesgada, por lo que requiere verificacion humana en produccion.
- Capacidades matematicas limitadas: los resultados deben verificarse.
- El comportamiento mas alla de 8.192 tokens no ha sido evaluado.
- El apoyo emocional no sustituye a un profesional de la salud mental; no debe usarse para diagnostico, tratamiento ni gestion de crisis.
- Sin resultados de benchmarks publicados: el autor no avala mejoras propias de QAT ni comparaciones con el modelo base.
- Licencia LFM Open License v1.0 con condiciones y restricciones aplicables; es necesario revisar el texto antes de uso comercial.
- Adaptacion comunitaria independiente de Liquid AI, sin afiliacion ni respaldo de la empresa. El repositorio muestra 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jquessada/FrogGPT_1.7B_v1.0
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
