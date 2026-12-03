# mradermacher/Actuate-Spark-X2.6-4B-GGUF

## Resumen

Actuate-Spark-X2.6-4B es un modelo de lenguaje de 4.112 millones de parametros (aproximadamente 4,1 B) especializado en tool calling y function calling, disenado especificamente para agentes de voz y telefonicos en entornos de atencion al cliente. El modelo base fue desarrollado por srinath-exe y esta construido sobre un fine-tuning tipo LoRA orientado a la invocacion fiable de funciones dentro de conversaciones. La version aqui descrita es la cuantizacion GGUF publicada por mradermacher, que facilita su despliegue en hardware de consumo.

La relevancia de este modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, optimiza la decision de cuando invocar una herramienta (entrenado sobre el dataset nvidia/When2Call), un problema critico en pipelines de agentes conversacionales donde una llamada mal disparada rompe la experiencia del usuario. Su tamano compacto permite inferencia de baja latencia, requisito habitual en telefonia y asistentes de voz en tiempo real.

La licencia Apache 2.0 y la disponibilidad de cuantizaciones desde Q2_K (1,9 GB) hasta f16 (8,3 GB) lo convierten en una opcion accesible para prototipado y despliegue en produccion ligera. No obstante, la informacion publica disponible es limitada: no se detallan la longitud de contexto, la composicion exacta del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta); fine-tuning LoRA sobre base de srinath-exe |
| Parametros totales | 4.112.079.360 (4,1 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); pesos originales en safetensors en el repo del modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer de 4,1 B de parametros afinado mediante LoRA sobre una base de srinath-exe (Actuate-Spark-X2.6-4B). El objetivo del entrenamiento es el aprendizaje de politicas de invocacion de herramientas (tool calling y function calling) en el contexto de agentes de voz y telefonicos. El dataset declarado es nvidia/When2Call, orientado a ensenar al modelo a decidir cuando es apropiado realizar una llamada a funcion frente a responder directamente.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card de la cuantizacion no incluye detalles sobre innovaciones arquitectonicas adicionales (atencion lineal, decodificacion especulativa, etc.). El proceso de cuantizacion es estatico (no se han publicado versiones weighted/imatrix en el momento de la ficha), lo que puede implicar una ligera perdida de calidad frente a cuantizaciones con importancia ponderada en los rangos bajos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: invocacion estructurada de funciones externas, con especial enfasis en la decision de cuando llamar (entrenado sobre When2Call).
- Soporte para agentes de voz y telefonicos: disenado para integrarse en pipelines de atencion al cliente con intervencion de herramientas.
- Razonamiento multi-paso orientado a la seleccion y secuenciacion de llamadas a funciones.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio nativo, modo thinking explicito ni otras modalidades.

## Casos de uso

- Agentes telefonicos de atencion al cliente: el modelo decide cuando escalar a una funcion (consultar pedido, transferir a humano, agendar cita) dentro de una conversacion de voz, gracias a su entrenamiento especifico en la politica de invocacion.
- Enrutamiento de intenciones en IVR: clasificar la peticion del usuario y disparar la herramienta adecuada (busqueda en CRM, consulta de estado) con baja latencia por su tamano compacto.
- Asistentes de voz embebidos: su cuantizacion Q4_K_M (2,7 GB) permite ejecucion en dispositivos con recursos limitados o en el borde de la red.
- Automatizacion de soporte en mesa de ayuda: invocar APIs de ticketing o base de conocimiento cuando la consulta lo requiera, evitando llamadas innecesarias.
- Prototipado rapido de pipelines de function calling: servir como modelo de referencia ligero antes de escalar a modelos mayores en entornos de desarrollo.
- Backend de agentes conversacionales en produccion ligera: integrable via llama.cpp u Ollama para servicios con requisitos moderados de calidad y fuertes de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto): aproximadamente 2,5-3 GB con Q4_K_M, 2,0-2,5 GB con Q3_K_M, 4,5-5 GB con Q8_0 y 8,5-9 GB con f16.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para cuantizaciones Q4/Q5; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 6 GB o mas de VRAM en cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; los tags indican endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (4,1 B) se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para este modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Actuate-Spark-X2.6-4B (esta ficha) | 4,1 B | no disponible | Tool calling / agentes de voz | Apache 2.0 | GGUF, safetensors |
| Alternativas de proposito general de ~4 B | ~3-4 B | variable | Generico | variable | variable |
| Modelos especializados en function calling de mayor tamano | >7 B | variable | Tool calling | variable | variable |

No se identifican en la informacion proporcionada modelos comparables directos con datos verificables; se indica "no disponible" para una comparativa cuantitativa.

## Limitaciones y advertencias

- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un dataset especifico (When2Call) puede heredar sesgos de ese corpus.
- Alucinacion: riesgo inherente a modelos de este tamano; la invocacion de funciones puede dispararse de forma incorrecta en consultas ambiguas.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas.
- Cuantizacion: las versiones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset nvidia/When2Call.
- Caveat de produccion: la ausencia de benchmarks publicados obliga a evaluar el modelo en el dominio concreto antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Actuate-Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/srinath-exe/Actuate-Spark-X2.6-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/When2Call
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Actuate-Spark-X2.6-4B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
