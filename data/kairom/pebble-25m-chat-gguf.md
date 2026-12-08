# Kairom/Pebble-25M-Chat-GGUF

## Resumen

Pebble-25M-Chat-GGUF es un empaquetado comunitario en formato GGUF del modelo bascilly-ai/Pebble-25M-Chat, un modelo de generacion de texto de tan solo 24,48 millones de parametros desarrollado por bascilly AI. Lo publica el usuario Kairom en Hugging Face y su proposito es ofrecer una version cuantizada y lista para su uso en herramientas de inferencia local compatibles con GGUF, como llama.cpp u Ollama.

El modelo subyacente emplea una arquitectura Mamba2, una familia de modelos de espacio de estados (SSM) que prescinde del mecanismo de atencion tradicional y escala de forma lineal con la longitud de la secuencia. Con un tamano tan reducido, Pebble-25M-Chat esta pensado para tareas ligeras de generacion de texto, experimentacion y despliegue en entornos con recursos muy limitados, no para competicion en benchmarks de razonamiento complejo.

Su relevancia actual radica en dos factores: por un lado, permite ejecutar un modelo conversacional en practicamente cualquier hardware, incluidos dispositivos de bajisima potencia; por otro, sirve como caso de estudio de la viabilidad de Mamba2 en modelos pequenos. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (modelo de espacio de estados) |
| Parametros totales | 24.486.710 (24,49 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo base, bascilly-ai/Pebble-25M-Chat, se construye sobre Mamba2, una evolucion de los modelos de espacio de estados que sustituye la atencion por recurrencias selectivas con complejidad lineal respecto a la longitud de secuencia. Esta eleccion reduce el coste de memoria y computo en secuencias largas en comparacion con un transformer clasico de igual tamano, aunque con solo 24,49 millones de parametros la capacidad representacional es muy limitada.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card del empaquetado GGUF es minima y remite al repositorio del modelo original para cualquier detalle adicional. Tampoco se documentan innovaciones tecnicas especificas mas alla de la propia arquitectura Mamba2.

## Capacidades

- Generacion de texto en ingles, orientada a respuestas conversacionales breves.
- Razonamiento basico y continuacion de texto dentro de las limitaciones de un modelo de 24,49 M de parametros.
- Conversacion de un solo turno o multi-turno muy corta, segun el formato de chat del modelo base.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: gracias a su tamano minimo y al formato GGUF, permite validar integraciones con llama.cpp u Ollama en minutos y sin GPU dedicada.
- Educacion y experimentacion con arquitecturas SSM: util para cursos o articulos que quieran demostrar el comportamiento de Mamba2 en un modelo pequeno y ejecutable en portatil.
- Generacion de texto en dispositivos embebidos o de bajos recursos: su huella de memoria (decenas de MB en cuantizacion) lo hace viable en Raspberry Pi o sistemas con poca RAM.
- Respuestas cortas en aplicaciones de chat de bajo coste: puede gestionar saludos, preguntas frecuentes o mensajes de confirmacion en ingles donde no se exige precision alta.
- Filtrado o etiquetado ligero de texto: como clasificador generativo de frases cortas en tareas de preprocesamiento por lotes.
- Pruebas de integracion en CI/CD: sirve como modelo "dummy" realista para verificar el correcto funcionamiento de servidores de inferencia (vLLM con soporte Mamba2, llama.cpp) antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantizacion GGUF habitual; el repo completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3050 o superior) es mas que suficiente.
- Cabe en cualquier GPU consumer e incluso en sistemas sin GPU dedicada, con CPU y unos pocos cientos de MB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La model card incluye la etiqueta `endpoints_compatible`. Para vLLM seria necesario verificar el soporte de Mamba2 en la version concreta.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera una latencia de milisegundos en CPU moderna, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-25M-Chat-GGUF | 24,49 M | Mamba2 | no disponible | Apache 2.0 | GGUF en HF |
| bascilly-ai/Pebble-25M-Chat | 24,49 M | Mamba2 | no disponible | Apache 2.0 | Pesos originales en HF |
| TinyLlama-1.1B-Chat | 1,1 B | Transformer | 2.048 tokens | Apache 2.0 | Multiples formatos |
| SmolLM-135M-Instruct | 135 M | Transformer | 2.048 tokens | Apache 2.0 | Multiples formatos |

La comparativa con modelos transformer de la misma franja de tamano es desfavorable en capacidad bruta, pero Pebble-25M ofrece una huella mucho menor y una arquitectura distinta (SSM) que puede resultar de interes para investigacion. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Capacidad muy limitada: con 24,49 M de parametros, la coherencia en respuestas largas o razonamiento complejo sera baja y propensa a errores.
- Riesgo alto de alucinacion: el modelo carece de conocimiento factual fiable y puede generar afirmaciones incorrectas con aparente seguridad.
- Solo ingles: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Longitud de contexto no documentada: conviene verificar experimentalmente el limite real antes de usarlo en produccion.
- Empaquetado comunitario: este GGUF lo publica un tercero (Kairom), no bascilly AI; para maxima fidelidad conviene contrastar con los GGUF oficiales de bascilly-ai/Pebble-25M-Chat-GGUF.
- Sin garantias de soporte: al ser un modelo de nicho con cero descargas registradas, la comunidad y el mantenimiento son practicamente inexistentes.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre la calidad y seguridad de las salidas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Kairom/Pebble-25M-Chat-GGUF
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-25M-Chat
- GGUF oficiales del autor original: https://huggingface.co/bascilly-ai/Pebble-25M-Chat-GGUF
