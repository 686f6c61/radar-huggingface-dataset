# erick489/hexakey-iris

## Resumen

HexaKey Íris es el quinto modelo de la serie HexaKey, un proyecto personal de ajuste fino en portugues de Brasil publicado por el usuario erick489 en Hugging Face. Se distribuye unicamente como archivo GGUF cuantizado en Q4_K_M (`iris-q4_k_m.gguf`, 1.285.213.152 bytes), pensado para ejecutarse con llama.cpp y sus derivados, lo que lo situa en la categoria de modelos conversacionales locales de baja huella de memoria.

A partir de los metadatos del Hub, el punto de control completo contiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones), un tamano propio de la familia de modelos compactos tipo 1,5B-2B. El entrenamiento se describe como un ajuste ORPO (Odd Ratio Preference Optimization) en dos rondas sobre una base reproducida, con una posterior mezcla de pesos, orientado a conversacion en portugues brasileno.

Su relevancia es limitada pero concreta: ocupa un nicho de inferencia local en portugues con licencia Apache-2.0, sin requisitos de GPU dedicada y compatible con el ecosistema llama.cpp. No hay publicados datos de evaluacion, ni ficha tecnica de arquitectura, ni contexto declarado, por lo que cualquier decision de adopcion debe apoyarse en pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se infiere transformer causal de la familia de modelos de ~1,9B; sin confirmar por el autor) |
| Parametros totales | 1.881.825.088 (metadatos del Hub, punto de control completo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada: `iris-q4_k_m.gguf`) |
| Idiomas soportados | Portugues (`pt`, `pt-BR`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp y derivados); integracion compatible con endpoints |

## Arquitectura y entrenamiento

El autor no publica detalles de arquitectura, numero de capas, atencion, vocabulario ni datos de preentrenamiento. La model card unicamente documenta la genealogia del ajuste: se parte de un "paso120 del ORPO mensaje sobre base reproducida (estreita + ORPO2 paso30)", se aplica una ronda adicional de ORPO con datos de mensaje hasta el paso 150 y el resultado se mescla para producir `orpo-mensagem2-passo150-q4_k_m.gguf`, que despues se cuantiza a Q4_K_M como `iris-q4_k_m.gguf`.

Por tanto, la innovacion declarada es de procedimiento, no de arquitectura: combinacion de ORPO en dos rondas con mezcla de pesos y cuantizacion posterior. Tampoco se documentan el volumen de tokens empleados, la composicion del dataset de preferencias, ni si existio RLHF adicional, DPO o filtrado por calidad. El SHA-256 publicado (`e0677db9677ed808e0862db8d258fe8cdd13c00441bd1f3342c9c46272339e03`) permite verificar la integridad del archivo descargado.

## Capacidades

- Generacion de texto conversacional en portugues brasileno, segun el objetivo declarado del proyecto.
- Ajuste por preferencias (ORPO) orientado a respuestas de tipo asistente en conversaciones de mensajeria.
- Ejecucion local mediante llama.cpp y servidores compatibles con su formato GGUF.
- Soporte de endpoints compatibles (etiqueta `endpoints_compatible` en el Hub).
- Tool calling o function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo de pensamiento: no disponible; la model card no menciona etiquetas think ni modos de razonamiento extendido.
- Vision, audio u otras modalidades: no disponible (no se documentan).
- Capacidades multilingues fuera del portugues: no disponibles ni declaradas.

## Casos de uso

- Chat local en portugues brasileno: el modelo puede servir como asistente conversacional offline sobre llama.cpp en equipos sin GPU, aprovechando el peso reducido del archivo Q4_K_M (1,3 GB de repositorio).
- Prototipado rapido de interfaces conversacionales: al integrarse con servidores compatibles con endpoints, permite montar una API de chat en memoria reducida para pruebas de UX en portugues.
- Aplicaciones de escritorio o moviles con privacidad por diseno: la inferencia local evita enviar conversaciones a la nube, adecuado para asistentes de mensajeria en entornos con datos sensibles.
- Generacion y reescritura de mensajes cortos: su entrenamiento con datos de "mensagem" y ORPO lo orienta a tareas de redaccion de mensajes en pt-BR, como respuestas de correo o mensajes de soporte.
- Base para ajuste fino adicional: con licencia Apache-2.0 y formato GGUF, puede emplearse como punto de partida o referencia para experimentos de ORPO y cuantizacion en la comunidad lusofona.
- Evaluacion comparativa de tecnicas de mezcla y cuantizacion: el repositorio documenta paso a paso la cadena de entrenamiento y el hash, lo que permite reproducir y comparar variantes Q4_K_M frente al punto de control sin cuantizar.
- Filtrado o clasificacion de texto en portugues a baja escala: solo como uso exploratorio, dado que no hay benchmarks que respalden fiabilidad fuera de la conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 1,29 GB (1.285.213.152 bytes); con la sobrecarga de contexto y buffers de llama.cpp, la huella tipica se situa en el rango de 2 a 3 GB de memoria, aunque el autor no publica mediciones.
- GPU recomendadas: no hay datos especificos del autor; por tamano, el modelo es ejecutable en GPU de consumo con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050 o superiores) y, en general, en cualquier GPU con >= 6 GB de VRAM.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con >= 4 GB de VRAM en Q4_K_M; en CPU es viable con llama.cpp.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, kobold.cpp), o servidores compatibles con endpoints GGUF; vLLM y TGI no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaKey Íris (erick489) | ~1,88B | No disponible | No disponible | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Alternativas 1,5B-2B cuantizadas en GGUF | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay MMLU, HumanEval, GSM8K ni pruebas humanas publicadas; el rendimiento real es desconocido.
- Riesgo de alucinacion no cuantificado: sin datos de entrenamiento ni evaluacion de fidelidad, no puede asumirse precision factual.
- Cobertura linguistica restringida: solo se declara portugues; el comportamiento en castellano u otros idiomas es imprevisible.
- Longitud de contexto desconocida: no se indica ventana nativa ni si hubo extension por RoPE; no es apto para tareas que requieran contexto largo sin validacion previa.
- Unica cuantizacion disponible (Q4_K_M): no hay versiones en FP16, Q8 ni Q5 publicadas en este repositorio, lo que limita comparaciones de calidad frente al punto de control.
- Trazabilidad parcial: la model card describe la cadena de entrenamiento de forma abreviada y no enlaza datasets, hiperparametros ni el modelo base, lo que dificulta la reproducibilidad.
- Popularidad inexistente: 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en produccion ni de soporte comunitario.
- Licencia Apache-2.0: permite uso comercial y redistribucion con atribucion y aviso de cambios; aun asi, el usuario asume la responsabilidad de evaluar sesgos y seguridad del modelo.
- Fecha de publicacion muy reciente (2026-12-28) y proyecto personal, con riesgo de que no reciba mantenimiento ni actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/erick489/hexakey-iris
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
