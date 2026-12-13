# Indexnusrefather/Nyx-RP-9B-Instruct-2608-v1

## Resumen

Nyx-RP-9B-Instruct-2608-v1 es un ajuste fino (finetune) de tipo instruct orientado a roleplay, escritura creativa y conversacion de personaje, construido sobre el modelo base Qwen/Qwen3.5-9B. Lo desarrolla el usuario independiente Indexnusrefather y se publica bajo licencia Apache 2.0 con pesos en safetensors y cuantizaciones GGUF incluidas en el propio repositorio. Cuenta con 9.197.093.888 parametros reales segun los tensores publicados, lo que lo situa en la franja de los 9B densos.

El modelo no introduce cambios arquitectonicos: hereda la arquitectura del transformer de Qwen 3.5 y se limita a un reentrenamiento supervisado sobre un dataset privado de conversaciones de rol "cuidadosamente seleccionado", segun la model card. Su propuesta de valor es mejorar el ritmo narrativo, la puntuacion, la consistencia entre turnos y la creatividad respecto al modelo base, corrigiendo la tendencia de la familia Qwen a una escritura mas seca. El autor lo presenta como una version "final" de su primera iteracion, con una V2 ya anunciada.

Es relevante ahora por dos motivos: por un lado, es uno de los pocos finetunes de rol sobre Qwen 3.5 9B con cuantizaciones listas para usar y compatibilidad declarada con endpoints; por otro, el autor afirma que lidera la categoria ERP de 9B o menos en caliperbench.com, aunque no se aportan cifras numericas verificables en la informacion disponible. El soporte linguistico declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-9B, tag `qwen3_5_text`) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (incluidas en el repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9,2 mil millones de parametros. No hay innovaciones arquitectonicas propias: no se trata de un modelo MoE, ni hibrido, ni con atencion lineal declarada. El ajuste es un finetune completo o parcial (la model card solo indica `base_model_relation: finetune`) sobre un dataset privado de logs de roleplay seleccionados manualmente. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases de RLHF, DPO o similares.

Las unicas innovaciones declaradas son de caracter cualitativo y no verificable con los datos aportados: mejor ritmo y puntuacion, mayor consistencia en interacciones multi-turno, mejor escritura creativa y mitigacion de la escritura "seca" tipica de los modelos Qwen. El autor menciona que sigue recopilando logs de alta calidad para la V2, lo que sugiere un pipeline de curacion manual de datos mas que un proceso automatizado a gran escala. No se documentan tecnicas de decodificacion especulativa ni optimizaciones de inferencia mas alla de las cuantizaciones GGUF publicadas.

## Capacidades

- Generacion de texto conversacional y narrativo en ingles, con enfasis en roleplay multi-turno y mantenimiento de personaje.
- Escritura creativa: ficcion, dialogos, descripcion de escenas y control de ritmo y puntuacion.
- Modo instruct: sigue instrucciones del sistema y del usuario, con adherencia destacada por el autor ("follows instructions flawlessly").
- Conversacion de personaje (ERP incluido, segun los tags del repositorio).
- Razonamiento general y conocimiento heredados del modelo base Qwen 3.5 9B, aunque no optimizados por este finetune.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el enfasis del modelo es narrativo, no agentico.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo mantiene personajes y contexto entre turnos gracias al entrenamiento sobre logs de rol, lo que lo hace adecuado para aplicaciones de chat con personajes persistentes.
- Escritura asistida de ficcion: generacion de dialogos, escenas y borradores narrativos con mejor ritmo y puntuacion que el modelo base, util para autores que necesitan un primer borrador rapido.
- Videojuegos narrativos y aventuras de texto: integracion como motor de dialogo de NPCs con respuestas consistentes y creativas, desplegable en local con cuantizaciones Q4_K_M o Q5_K_M.
- Prototipado de chatbots de entretenimiento: al estar bajo Apache 2.0 y con GGUF incluidos, permite montar demos en una sola GPU consumer sin coste de licencia.
- Generacion de contenido para comunidades de rol escrito: asistencia a jugadores y master para improvisar tramas y respuestas de personaje.
- Evaluacion comparativa de finetunes de rol: sirve como referencia en la categoria 9B para experimentos de curacion de datos y ajuste instruct, dado que el autor publica benchmarks propios en caliperbench.com.
- Inferencia en local con Ollama o llama.cpp: los GGUF del repositorio permiten ejecucion en equipos de consumo para uso personal o investigación.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card unicamente afirma que el modelo lidera la categoria ERP de 9B o menos en caliperbench.com, con una imagen adjunta que no aporta cifras textuales. No se dispone de valores de MMLU, HumanEval, GSM8K ni de metricas especificas de roleplay.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 18-19 GB solo para pesos, mas overhead de contexto; requiere GPU de 24 GB o superior.
- VRAM estimada en Q8_0: aproximadamente 10 GB de pesos, con overhead adicional.
- VRAM estimada en Q6_K: alrededor de 7,5-8 GB de pesos.
- VRAM estimada en Q5_K_M: en torno a 6,5-7 GB.
- VRAM estimada en Q4_K_M: aproximadamente 5,5-6 GB, la opcion recomendada por el autor para calidad/velocidad.
- VRAM estimada en Q3_K_M: alrededor de 4,5 GB, la mas rapida y de menor calidad.
- GPU recomendadas: A100 o H100 para BF16 y despliegues concurrentes; RTX 4090 (24 GB) para BF16 ajustado o Q8_0; RTX 3090, 4080, 4070 Ti Super y similares para Q6_K y Q5_K_M.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con Q4_K_M o Q3_K_M; en 12-16 GB con Q5_K_M o Q6_K.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama con los GGUF del repositorio, y servidores compatibles con endpoints segun el tag `endpoints_compatible`. vLLM y TGI no estan documentados explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Nyx-RP-9B-Instruct-2608-v1 | 9,2B denso | No disponible | Apache 2.0 | Roleplay y escritura creativa | HF, safetensors y GGUF |
| Qwen/Qwen3.5-9B (base) | ~9B denso | No disponible | No disponible en la informacion | Modelo generalista instruct | HF |
| Erebus-RP-12B-Instruct-2608-v1 | 12B | No disponible | No disponible en la informacion | Roleplay, mas creativo segun el autor | HF |
| Gemma 3 12B IT (base del anterior) | 12B | No disponible | No disponible en la informacion | Modelo generalista instruct | HF |

El propio autor situa a Erebus-RP-12B como alternativa mas creativa pero menos precisa en el seguimiento de instrucciones, mientras que describe a Nyx como mas "inteligente" y fiable en instrucciones. No hay datos de benchmarks que permitan una comparacion cuantitativa con otros finetunes de rol de la misma franja.

## Limitaciones y advertencias

- Entrenado y declarado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente degrade.
- Riesgo de alucinacion inherente a un modelo de 9B: puede inventar hechos, nombres o detalles de contexto, especialmente en conversaciones largas.
- Al ser un finetune de rol con datos privados no auditables, pueden existir sesgos de estilo, tematicas y sesgos sociales heredados del dataset y del modelo base; no se documenta ninguna mitigacion.
- El contenido ERP y de rol adulto puede no ser apto para todos los publicos ni para todos los entornos de despliegue; conviene filtrar en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen 3.5 puede tener condiciones adicionales que no se detallan en la informacion disponible; conviene verificar la licencia del base antes de explotacion comercial.
- Modelo marcado como "Experimental" y "v1", con una V2 ya anunciada; el autor lo describe como version final de la primera iteracion, lo que sugiere que puede quedar obsoleto rapidamente.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling fiable.
- La afirmacion de liderazgo en caliperbench.com no viene acompanada de cifras verificables en la informacion disponible.
- Longitud de contexto no documentada: planificar el despliegue sin asumir una ventana concreta hasta verificarla con el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Indexnusrefather/Nyx-RP-9B-Instruct-2608-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Finetune hermano (Erebus-RP-12B): https://huggingface.co/Indexnusrefather/Erebus-RP-12B-Instruct-2608-v1
- Version posterior anunciada: https://huggingface.co/Indexnusrefather/Nyx-RP-9B-V2-Preview
- Benchmark citado por el autor: https://caliperbench.com
