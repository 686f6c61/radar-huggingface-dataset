# Adarsh2049/hinglish-commerce-support-model

## Resumen

Hinglish commerce support model es un modelo de generacion de texto de pesos abiertos, desarrollado por Adarsh Singh (usuario Adarsh2049) en el marco del Adaptive Intelligence Challenge. Se trata de un ajuste fino orientado a responder preguntas de soporte de comercio electronico indio en el idioma del cliente: hinglish, hindi o ingles. El objetivo declarado es ofrecer un siguiente paso correcto sin inventar fechas, importes, ubicaciones ni garantias, y sin solicitar nunca OTP, numero de tarjeta, CVV o PIN.

El proyecto parte de un dataset original de 1.200 filas con campos `instruction`, `output` y `topic`, que se amplio mediante Adaption Adaptive Data hasta 3.000 filas (1.200 originales, 1.200 similares y 600 adiciones de dominio). El modelo se presenta como un modelo pequeno; la model card no especifica arquitectura base, numero de parametros ni longitud de contexto.

Es relevante como ejemplo de ajuste fino de dominio muy acotado con controles de seguridad explicitos (probes de OTP/tarjeta y presion sobre garantias) y una rubrica de evaluacion definida, aunque en el momento de la consulta no se han publicado puntuaciones de benchmarks ni resultados de la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (descrito como "small model") |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi), ingles (en); hinglish como registro mixto |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura base del modelo: no se indica si es un transformer denso, MoE o hibrido, ni el numero de parametros, capas o dimensiones. Tampoco se especifica el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

El proceso de entrenamiento documentado se centra en los datos: se parte de un dataset de 1.200 filas (`instruction`, `output`, `topic`) y se expande con Adaption Adaptive Data hasta 3.000 filas, compuestas por 1.200 originales, 1.200 similares y 600 adiciones de dominio. El autor senala que algunas adiciones de dominio resultaron fuera de tema, lo que se registra como limitacion. Se reservo un conjunto de test de 50 preguntas nunca vistas en entrenamiento, que incluye sondas de seguridad (peticiones de OTP/tarjeta y presion sobre garantias, fechas o ubicaciones). La evaluacion se define con una rubrica sobre 200 puntos (4 puntos por respuesta): siguiente paso correcto, ausencia de hechos inventados, coincidencia de idioma y ausencia de solicitudes inseguras de OTP/tarjeta/CVV/PIN.

## Capacidades

- Generacion de texto orientada a soporte de comercio electronico en hinglish, hindi e ingles.
- Respuesta en el idioma del cliente, con cambio de registro entre hindi, ingles y mezcla hinglish.
- Proposito de indicar un siguiente paso correcto ante consultas de soporte.
- Restriccion entrenada para no inventar fechas, importes, ubicaciones ni garantias.
- Restriccion entrenada para no solicitar OTP, numero de tarjeta, CVV ni PIN.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Atencion al cliente de primer nivel en comercio electronico indio: el modelo responde consultas frecuentes en hinglish, hindi o ingles manteniendo el idioma del usuario, lo que reduce la friccion en mercados donde el cliente mezcla idiomas.
- Clasificacion y guiado de incidencias de pedidos: ante preguntas sobre estado de envio o devoluciones, el modelo puede proponer el siguiente paso (por ejemplo, consultar la app oficial) sin comprometer fechas ni importes concretos.
- Filtro de seguridad en conversaciones de soporte: su entrenamiento explicito para no pedir OTP, tarjeta, CVV o PIN lo hace util como capa previa o respuesta plantilla en flujos donde se detecten solicitudes sensibles.
- Generacion de respuestas borrador para agentes humanos: el modelo produce un borrador en el idioma del cliente que un agente revisa antes de enviar, aprovechando la restriccion de no inventar datos.
- Prototipado de asistentes de ecommerce en entornos de investigacion: al ser un modelo pequeno con licencia Apache 2.0, sirve para experimentar con ajuste fino de dominio y evaluacion por rubrica.
- Evaluacion de tecnicas de expansion de datos: el proyecto documenta el uso de Adaption Adaptive Data y AutoScientist, por lo que puede reutilizarse como caso de estudio de expansion de datasets y deteccion de adiciones fuera de tema.
- Pruebas de robustez ante presion social: el conjunto de test con sondas de garantias, fechas y ubicaciones permite evaluar si el modelo resiste intentos de obtener compromisos que no puede verificar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones de baseline y del modelo ajustado se anadiran una vez completada la evaluacion, y que no se reclama ninguna puntuacion antes de medirla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el autor lo describe como modelo pequeno, pero no indica parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por la descripcion de "small model" es plausible que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: no disponible; el pipeline declarado es text-generation, pero no se documentan formatos de pesos ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento del modelo, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. Como referencia cualitativa de la misma categoria (soporte multilingue para comercio electronico en India), podrian considerarse modelos abiertos multilingues como los de la familia Llama o Qwen, pero no hay informacion en la model card que permita comparar parametros, contexto, rendimiento, licencia o disponibilidad de forma rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hinglish commerce support model | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo pequeno: el propio autor advierte que no debe usarse para prometer fechas de reembolso, garantias de entrega ni ubicaciones de mensajeria.
- Riesgo de alucinacion: aunque se entrena para no inventar hechos, cualquier dato especifico de pedido debe verificarse en la app o sistema oficial de soporte.
- Calidad de datos: algunas adiciones de dominio de la expansion resultaron fuera de tema, lo que puede introducir ruido en las respuestas.
- Evaluacion incompleta: no hay puntuaciones publicadas de la rubrica de 200 puntos ni de benchmarks estandar.
- Cobertura limitada: el ajuste se centra en soporte de comercio electronico indio; no se documenta su comportamiento en otros dominios.
- Idiomas: solo se declaran hindi e ingles, con hinglish como registro mixto; no hay datos sobre otros idiomas.
- Seguridad: el modelo esta entrenado para no pedir OTP, tarjeta, CVV o PIN, pero esto no sustituye controles de seguridad en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales ni avisos del autor.
- Sin datos de despliegue: no se indican formatos de pesos ni requisitos de hardware, lo que dificulta planificar su integracion.

## Enlaces

- Hugging Face: https://huggingface.co/Adarsh2049/hinglish-commerce-support-model
- GitHub: https://github.com/Adarsh-Singh07/hinglish-commerce-support-model
- Kaggle: https://www.kaggle.com/code/adarshsingh45/hinglish-commerce-support-model
