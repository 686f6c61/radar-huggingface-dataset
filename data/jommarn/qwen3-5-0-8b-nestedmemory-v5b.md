# Jommarn/Qwen3.5-0.8B-NestedMemory-v5b

## Resumen

Qwen3.5-0.8B-NestedMemory-v5b es un fine-tune experimental del modelo Qwen3.5-0.8B de Alibaba Qwen, desarrollado por el usuario independiente Jommarn. El modelo congela los pesos del transformer base y añade capas de memoria externa denominadas NestedMemoryLayers tras las capas 10 y 18 del decodificador, controladas por compuertas neuronales aprendidas. El objetivo es dotar a un modelo de 0,8 mil millones de parametros de capacidad de memoria a largo plazo entre sesiones de conversacion, sin recurrir a RAG ni a una ventana de contexto ampliada.

La version v5b se entrena durante 1.500 pasos adicionales sobre la v5 con un nuevo conjunto de datos de hechos personales cuyos valores son palabras reales en tailandes e ingles (nombres, relaciones, mascotas, provincias), en lugar de cadenas aleatorias. Segun la model card, esto corrige errores de copia de palabras reales observados en v5 y mejora el recuerdo de relaciones personales previamente declaradas.

El modelo esta orientado a investigacion sobre memoria en tiempo de test (test-time memory) y aprendizaje anidado, no a uso general en produccion. Su relevancia radica en demostrar que un modelo pequeno puede retener hechos personales entre sesiones con tasas de recuerdo del 55-88 % en pruebas internas, manteniendo al mismo tiempo el conocimiento general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B congelado) + NestedMemoryLayers tras las capas 10 y 18, con compuertas neuronales aprendidas |
| Parametros totales | 0,8 mil millones (modelo base) mas los parametros de las capas de memoria (cantidad no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (`unified_nested_L18_v5b_blank.pt`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3.5-0.8B, un transformer decoder-only, cuyos pesos permanecen congelados durante el entrenamiento. Sobre el se insertan dos NestedMemoryLayers despues de las capas 10 y 18 del decodificador. Estas capas gestionan un estado de memoria persistente que se actualiza en tiempo de inferencia mediante compuertas neuronales aprendidas, sin necesidad de recuperacion externa (no RAG). El modelo expone una API de sesion (`memorize_text`, `end_session`, `forget`) que permite escribir, cerrar y borrar memoria entre conversaciones.

El entrenamiento de v5b consiste en 1.500 pasos adicionales sobre el checkpoint v5, con una mezcla de datos compuesta por un 35 % de episodios personales (generados por `personal_facts.py`: unas 24 relaciones en tailandes y 12 en ingles, con valores extraidos de titulos de Wikipedia tailandesa y del dataset iapp), un 40 % de preservacion de chat general y el resto de datos de v4 y v5. El 30 % de los episodios personales son en ingles. Los datasets citados incluyen Thai-LifeSim-PersonalMemory, iapp_wiki_qa_squad, bAbI y multi_session_chat. No se especifica el uso de RLHF o DPO.

## Capacidades

- Memoria a largo plazo entre sesiones: retiene hechos personales declarados en una conversacion y los recupera en sesiones posteriores, incluso tras conversaciones intermedias no relacionadas.
- Memoria de relaciones personales: pareja, padres, mascota, fruta favorita, deporte, coche, alergia, tienda favorita, provincia, entre otras.
- Generacion de texto general y conversacion multi-turno, heredada del modelo base Qwen3.5-0.8B.
- Capacidad multilingue limitada a tailandes e ingles.
- Borrado selectivo de memoria (`forget(days=...)`) y control explicito de actualizacion de memoria en la generacion (`update_memory=False`).
- No soporta tool calling ni function calling de forma documentada.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes personales con memoria persistente: el modelo puede recordar el nombre de la pareja, mascota o alergias del usuario entre sesiones, adecuado para prototipos de asistente domestico en tailandes o ingles.
- Investigacion sobre memoria en tiempo de test: sirve como banco de pruebas para estudiar actualizaciones de estado de memoria sin reentrenamiento, comparando con arquitecturas RAG.
- Chatbot de atencion al cliente con historial basico: puede retener datos cortos del cliente (nombre, producto favorito) entre interacciones, aunque no esta pensado para volumenes de produccion.
- Evaluacion de olvido selectivo: el mecanismo `forget` permite experimentar con politicas de retencion y privacidad de datos conversacionales.
- Prototipos de tutoria o acompanamiento: recordar preferencias del estudiante (deporte, asignatura favorita) en sesiones sucesivas.
- Experimentos academicos sobre aprendizaje anidado (nested learning) y compuertas neuronales en modelos pequenos, comparando con el modelo base sin memoria.

## Benchmarks y rendimiento

Resultados publicados en la model card (protocolo interno del autor, no benchmarks estandar):

| Prueba | v5 | v5b |
|---|---|---|
| Hechos personales con palabras reales, contados en un chat y preguntados despues | 15 % | 58 % |
| Igual, con 3 sesiones no relacionadas entre medias | 18 % | 55 % |
| Recuerdo al volver (nueva conversacion, mitad) | 75 % | 88 % |
| Recuerdo al volver (nueva conversacion, final) | 70 % | 82 % |
| Memoria borrada (control) | 0 % | 0 % |
| Conocimiento general con memoria cargada (Qwen original: 92 %) | 97 % | 93 % |
| Fuga de valor recordado en respuestas no relacionadas | 0,6 % | 0,6 % |
| Chat continuo: mitad / final | 70 % / 72 % | 87 % / 80 % |
| Chat continuo: general (base 93 %) / fuga | 92 % / 3,0 % | 93 % / 4,8 % |
| OOD, patrones de frase no vistos (global) | 58 % | 73 % |
| OOD tipo nombre extranjero | 57 % / 44 % | 86 % / 85 % |
| OOD tipo numero | 59 % / 47 % | 44 % / 49 % |
| OOD tipo provincia | 28 % / 33 % | 91 % / 78 % |
| Codigos aleatorios (copia) / largos | 40 % / 47 % | 47 % / 52 % |
| bAbI / largos | 33 % / 33 % | 37 % / 43 % |
| Perfil sintetico / largos | 95 % / 90 % | 93 % / 95 % |
| QA Wikipedia tailandesa (iapp) / largos | 8,3 % / 12 % | 12 % / 12 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,6 GB; en bfloat16 el modelo base de 0,8B requiere aproximadamente 1,6-2 GB de VRAM, mas el estado de memoria y overhead del wrapper.
- Cabe en GPU consumer: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas son suficientes.
- GPU profesionales: A100, H100 no son necesarias; el modelo esta pensado para ejecucion local.
- Opciones de despliegue: el codigo de referencia usa PyTorch con `QwenMemoryWrapper` y `torch.load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el checkpoint `.pt` no es compatible directamente con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-NestedMemory-v5b | 0,8B + capas de memoria | No disponible | Si (entre sesiones) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | No | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-NestedMemory-v5 | 0,8B + capas de memoria | No disponible | Si | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-NestedMemory-v6 (no publicado) | 2B + capas de memoria | No disponible | Si (rendimiento inferior) | No disponible | No publicado |

## Limitaciones y advertencias

- El recuerdo de hechos personales con palabras reales es del 55-58 %, lejos de ser fiable para produccion.
- El QA sobre pasajes largos de Wikipedia tailandesa (iapp) sigue casi a cero (12 %), por lo que la memoria no sustituye a RAG para documentos largos.
- Los codigos aleatorios de letras se copian mal aproximadamente la mitad de las veces (47-52 %).
- El rendimiento en el tipo OOD "numero" empeoro respecto a v5 (59 % a 44 %).
- La fuga de valores recordados en respuestas no relacionadas es del 0,6 % en nueva conversacion y del 4,8 % en chat continuo.
- El conocimiento general en nueva conversacion bajo del 97 % al 93 % (aun por encima del 92 % del Qwen original).
- Requiere usar el tokenizer de `tokenizer.json`: versiones recientes de `transformers` (p. ej. 5.15) segmentan el tailandes de forma distinta y degradan incluso al Qwen base.
- El experimento equivalente en Qwen3.5-2B (v6) no supero a v5b y no se publico; los intentos de continuacion (v6b, v6c) empeoraron el recuerdo, por lo que no hay evidencia de que el enfoque escale con el tamano.
- Solo soporta tailandes e ingles; no hay datos sobre otros idiomas.
- Uso comercial permitido por Apache 2.0, pero el modelo es experimental y no se recomienda en produccion sin validacion adicional.
- Riesgo de alucinacion inherente al modelo base, agravado por la mezcla de memoria y generacion general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5b
- Version anterior v5: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset Thai-LifeSim-PersonalMemory: https://huggingface.co/datasets/Jommarn/Thai-LifeSim-PersonalMemory
- Dataset iapp_wiki_qa_squad: https://huggingface.co/datasets/iapp/iapp_wiki_qa_squad
- Dataset bAbI: https://huggingface.co/datasets/Muennighoff/babi
- Dataset multi_session_chat: https://huggingface.co/datasets/nayohan/multi_session_chat
