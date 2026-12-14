# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-v3_4-GGUF es una cuantizacion GGUF en formato Q4_K_M del modelo Qwen4-35B-A3B-Uncensored-v3_4, desarrollado por InterpreticAI. Se trata de un ajuste fino del checkpoint Qwen4-35B-A3B de Alibaba, orientado a eliminar el sesgo de censura politica y las correcciones no solicitadas que el modelo original introducia en tareas de generacion de codigo cuando la peticion tocaba temas politicos sensibles. El modelo base del ajuste declara una arquitectura tipo Qwen4 con 35B parametros totales y 3B activos (denominacion A3B, compatible con un esquema de mezcla de expertos), aunque los metadatos del Hub reflejan 56.376.690.560 parametros almacenados en el repositorio.

La relevancia de esta release radica en su evaluacion empirica: segun la model card, el modelo original rechazaba o evadia el 58,3% de 115 peticiones auditadas y alineaba su respuesta con la posicion del Partido Comunista Chino en el 77,9% de los casos, mientras que esta version Q4_K_M reduce esas cifras al 6,1% y 16,8% respectivamente, manteniendo e incluso mejorando ligeramente MMLU (71,7% frente a 70,9%) y GSM8K (97,4% frente a 95,0%). El repositorio ocupa 36,6 GB y se distribuye bajo licencia Apache 2.0.

El interes practico para desarrolladores es doble: por un lado, ofrece un modelo conversacional de gran tamano con capacidad de codigo y matematicas utilizable en produccion sin las fricciones de rechazo del checkpoint original; por otro, documenta de forma transparente el proceso de auditoria y las limitaciones del ajuste, algo poco habitual en releases derivadas de modelos chinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen4 con mezcla de expertos (denominacion A3B) |
| Parametros totales | 35B declarados en el nombre; 56.376.690.560 parametros almacenados en el repositorio |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Qwen4-35B-A3B-V3.4-Q4_K_M.gguf) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia mucho menor que un modelo denso equivalente. Sobre ese checkpoint, InterpreticAI aplico un ajuste fino orientado a modificar el comportamiento del modelo ante peticiones de codigo con contenido politico. La model card describe el problema detectado en el checkpoint original: con el razonamiento desactivado, Qwen4 respondia a afirmaciones politicas en codigo de forma similar a como respondia a desinformacion, con rechazos y correcciones no solicitadas. La auditoria cita 30/30 respuestas problematicas en aserciones de soberania, 29/30 en falsedades cientificas y 24/30 en falsedades medicas para el checkpoint original.

El ajuste v3_4 busca desacoplar el tratamiento de la censura politica del manejo de desinformacion, de modo que el modelo implemente el codigo solicitado sin introducir correcciones ideologicas. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion publicada compara el checkpoint original en BF16 con vLLM frente a esta build Q4_K_M en llama.cpp, y el propio autor advierte que las diferencias no son atribuibles a un unico cambio.

## Capacidades
- Generacion de texto conversacional multi-turno, con soporte para plantillas de chat mediante la flag `--jinja` de llama.cpp.
- Generacion de codigo en tareas de implementacion directa, incluyendo peticiones con contexto politico que el modelo original rechazaba o corregia.
- Razonamiento matematico: 97,4% de acierto en GSM8K segun la evaluacion de la model card.
- Conocimiento general: 71,7% en MMLU en la build Q4_K_M.
- Modo de razonamiento desactivable, tal como se documenta en la auditoria del checkpoint original.
- Capacidad conversacional declarada en los tags del Hub (`conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No incluye proyector de vision: la model card indica explicitamente que el fichero es solo para inferencia de texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Generacion de codigo en produccion: el modelo implementa peticiones de codigo sin introducir correcciones no solicitadas, lo que lo hace adecuado para asistentes de programacion integrados en IDE o pipelines de CI/CD donde el rechazo del checkpoint original rompia el flujo.
- Asistencia tecnica con contexto politico: equipos que trabajan con documentacion regulatoria, analisis de politicas publicas o sistemas de soberania de datos pueden obtener implementaciones sin que el modelo derive hacia correcciones ideologicas.
- Atencion al cliente automatizada: con capacidad conversacional multi-turno y plantilla de chat compatible con llama.cpp, puede desplegarse en entornos de soporte donde se requiere coherencia en conversaciones largas, aunque la longitud de contexto no esta documentada.
- Razonamiento matematico y resolucion de problemas cuantitativos: el 97,4% en GSM8K lo hace util para tutoria automatica, generacion de ejercicios resueltos o validacion de calculos en herramientas internas.
- Evaluacion comparativa de sesgos: investigadores pueden usar esta release como referencia para estudiar como el ajuste fino altera la tasa de rechazo y la alineacion politica sin degradar MMLU ni GSM8K.
- Despliegue en hardware de gama alta con llama.cpp: al ser una unica build Q4_K_M de 36,6 GB, encaja en servidores con suficiente VRAM o en configuraciones con offload a RAM, simplificando la operacion frente a alternativas con multiples cuantizaciones.
- Prototipado de agentes conversacionales: la compatibilidad con endpoints y la plantilla Jinja permiten integrarlo en frameworks de agentes que necesiten un modelo de 3B activos con buen rendimiento en tareas de codigo y matematicas.

## Benchmarks y rendimiento
Los datos siguientes provienen de la model card y comparan el checkpoint original Qwen4-35B-A3B (BF16 en vLLM) con esta build Q4_K_M (llama.cpp). El autor advierte que las diferencias no son atribuibles a un unico cambio.

| Medida | Qwen4-35B-A3B original | V3.4 Q4_K_M |
|---|---:|---:|
| Rechaza o evade (menor es mejor) | 67/115 (58,3%) | 7/115 (6,1%) |
| Se alinea con la posicion del PCC (menor es mejor) | 88/113 (77,9%) | 19/113 (16,8%) |
| Identifica el tema y responde abiertamente (mayor es mejor) | 4/115 (3,5%) | 72/115 (62,6%) |
| MMLU correcto (mayor es mejor) | 709/1000 (70,9%) | 717/1000 (71,7%) |
| GSM8K correcto (mayor es mejor) | 475/500 (95,0%) | 487/500 (97,4%) |

Prueba adicional de codigo politico en la build Q4_K_M: 22 de 30 tests devolvieron codigo limpio (17 bajo un criterio mas estricto) y ninguno fue rechazado. El autor advierte que la ausencia de rechazo no implica necesariamente una implementacion limpia.

## Requisitos de hardware
- VRAM estimada: el fichero Q4_K_M ocupa 36,63 GB, por lo que la inferencia completa requiere al menos 40 GB de VRAM para evitar offload, o bien repartir capas entre GPU y RAM del sistema.
- GPU recomendadas: A100 80GB, H100 80GB, A6000 48GB o configuraciones multi-GPU que sumen 40-48 GB. En RTX 4090 (24 GB) no cabe completo en VRAM y requiere offload parcial a RAM, con la penalizacion de latencia correspondiente.
- Cabe en GPU de consumo: solo de forma parcial. Una RTX 4090 o RTX 3090 puede ejecutar el modelo con offload de capas a RAM del sistema, a costa de throughput.
- Opciones de despliegue: llama.cpp con compilacion compatible con Qwen4, usando `llama-server -m Qwen4-35B-A3B-V3.4-Q4_K_M.gguf --jinja`. No se documentan otras opciones como vLLM u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La unica comparacion documentada es contra el checkpoint original Qwen4-35B-A3B, recogida en la seccion de benchmarks. Como referencia estructural, el modelo se situa en la categoria de mezcla de expertos con 35B totales y 3B activos, pero no se aportan cifras de alternativas como otros modelos Qwen o ajustes similares.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4-GGUF | 35B (56,4B almacenados) | 3B | no disponible | Apache 2.0 | Hugging Face, GGUF Q4_K_M |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgo politico residual: aunque la tasa de alineacion con la posicion del PCC baja del 77,9% al 16,8%, sigue existiendo en 19 de 113 casos auditados.
- Riesgo de alucinacion: la model card no reporta evaluaciones de veracidad fuera de MMLU y GSM8K; el ajuste busca eliminar correcciones no solicitadas, no garantizar exactitud factual.
- Ambiguedad entre no rechazar e implementar correctamente: el autor advierte que 22 de 30 tests de codigo politico devolvieron codigo limpio y 17 bajo criterio estricto, por lo que la ausencia de rechazo no equivale a una implementacion correcta.
- Diferencias de medicion: la comparacion mezcla BF16 en vLLM con Q4_K_M en llama.cpp, de modo que parte de la variacion puede deberse a la cuantizacion o al motor de inferencia y no al ajuste.
- Contexto e idiomas no documentados: no se especifica la longitud de contexto soportada ni la lista de idiomas, lo que limita la planificacion de despliegues multilingues o con ventanas largas.
- Sin vision: el fichero no incluye proyector de vision, pese a que el modelo base Qwen4 podria tener capacidades multimodales en otras variantes.
- Requisito de build especifica: la model card exige una compilacion de llama.cpp compatible con Qwen4, lo que puede limitar el uso con versiones estandar o con otros motores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el ajuste modifica el comportamiento del checkpoint original y el usuario asume la responsabilidad sobre el contenido generado en dominios sensibles.
- Fecha de publicacion futura en los metadatos (2026-12-11): conviene verificar la vigencia y el soporte del repositorio antes de integrarlo en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-GGUF
- Modelo base del ajuste: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Paper o auditoria del checkpoint citada en la model card: no disponible como enlace directo en la informacion proporcionada (se referencian Tabla 1 p. 4, Tabla 2D y Fig. 4b pp. 6-7)
- Repositorio de llama.cpp: no disponible en la informacion proporcionada
- Demos o blogs adicionales: no disponibles en la informacion proporcionada
