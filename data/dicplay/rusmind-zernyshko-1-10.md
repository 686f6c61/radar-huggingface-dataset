# DICPlay/RusMind-Zernyshko-1.10

## Resumen

RusMind Zernyshko 1.10 es un modelo de lenguaje de generacion de texto en ruso desarrollado por DICPlay dentro de su familia RusMind. Se trata de un modelo entrenado completamente desde cero ("from-scratch"), con tokenizador propio y una arquitectura personalizada de tipo transformer denso de 10 capas y dimension oculta 768, que suma 83 millones de parametros (aproximadamente 167 MB en precision de origen). Su ventana de contexto es de 1024 tokens y utiliza el formato de dialogo ChatML.

El modelo se posiciona como la variante "mas pequena" de la linea RusMind y su propuesta de valor es la eficiencia extrema: segun la model card, obtiene un resultado global de 0,052 en el benchmark ruso MERA 2.0, ligeramente por encima del 0,049 de SmolLM-3B (unas 36 veces mas grande). Destaca especialmente en tareas de logica (NewReasoning), refranes y sabiduria popular (RUBIN), humor, enantiosemia y gramatica (ortografia y puntuacion segun SAGE).

Es relevante ahora porque demuestra que un modelo de menos de 100 millones de parametros, ejecutable en un portatil o incluso un telefono sin conexion, puede superar en ciertas tareas linguisticas rusas a modelos decenas de veces mayores. Su licencia restrictiva (RusMind License) limita el uso comercial sin contrato, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso propio de RusMind AI (custom_code), 10 capas x 768 de dimension oculta |
| Parametros totales | 83.083.008 (83 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF disponible en repositorio aparte (variantes concretas no especificadas) |
| Idiomas soportados | Ruso (ru) |
| Licencia | RusMind License (DICPlay): gratuita para uso personal, no comercial, investigacion y evaluacion; uso comercial solo con contrato escrito |
| Formato de pesos | safetensors (transformers); GGUF en DICPlay/RusMind-Zernyshko-1.10-GGUF |
| Formato de dialogo | ChatML |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 10 capas con dimension oculta de 768, entrenado integramente desde cero por DICPlay con un tokenizador propio disenado para ruso. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones; la model card solo indica que el entrenamiento es "from-scratch" y que la version 1.10 mejora la gramatica (puntuacion y ortografia) respecto a las versiones 1.6 y 1.9.

La innovacion tecnica principal es la propia arquitectura RusMind AI, que requiere `trust_remote_code=True` para cargarse en transformers, ya que no usa una clase estandar del framework. No se documentan innovaciones como decodificacion especulativa, atencion lineal o arquitecturas hibridas SSM. El diseno prioriza un footprint minimo (167 MB) compatible con inferencia totalmente offline en dispositivos de consumo.

## Capacidades

- Generacion de texto conversacional en ruso con formato ChatML.
- Razonamiento logico basico: lidera la tarea NewReasoning de MERA 2.0 con 0,146.
- Conocimiento de refranes, sabiduria popular y cultura rusa (RUBIN: 0,263).
- Comprension de humor y enantiosemia (palabras con significados opuestos) en ruso.
- Reconocimiento de personajes y regiones de Rusia (Characters: 0,177; RussianRegions: 0,031).
- Correccion ortografica y puntuacion: 0,149 en correccion de ortografia y 0,409 en colocacion de comas (SAGE).
- Capacidad limitada de respuesta a preguntas sobre Rusia (la model card recomienda la version 1.9 para conversacion general y preguntas sobre el pais).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Correccion ortografica y de puntuacion en ruso: el modelo obtiene sus mejores resultados SAGE en colocacion de comas (0,409) y correccion ortografica (0,149), por lo que puede integrarse como corrector ligero en editores de texto o pipelines de preprocesado sin depender de la nube.
- Filtrado y clasificacion de textos rusos por tematica cultural: su rendimiento en RUBIN, Characters y RussianRegions permite usarlo para etiquetar refranes, personajes o referencias regionales en corpus rusos.
- Deteccion de humor y juegos de palabras en ruso: util para moderacion o analisis de sentimiento en foros y redes, donde la enantiosemia y el humor son frecuentes.
- Inferencia offline en dispositivos moviles o portatiles: con 167 MB y contexto de 1024 tokens, puede desplegarse en aplicaciones de escritorio o Android mediante GGUF y llama.cpp/Ollama para tareas de generacion corta sin conexion.
- Prototipado e investigacion linguistica: al ser entrenado desde cero con tokenizador propio, sirve como base para estudiar el comportamiento de modelos pequenos en ruso y comparar con modelos multilingues mayores.
- Educacion y demostraciones: su tamano permite ejecutarlo en aulas o entornos con hardware modesto para ilustrar conceptos de modelado del lenguaje y evaluacion con MERA.
- Generacion de respuestas cortas en asistentes de dominio acotado: con prompts bien estructurados en ChatML y contexto de 1024 tokens, puede gestionar intercambios breves de preguntas y respuestas sobre cultura rusa.

## Benchmarks y rendimiento

Resultados publicados en la model card segun la metodologia MERA 2.0 (las cifras de modelos comparables provienen del leaderboard MERA):

| Tarea MERA 2.0 | Zernyshko 1.10 (0,08B) | SmolLM-3B (3B) |
|---|---|---|
| Puntuacion global | 0,052 | 0,049 |
| NewReasoning (logica) | 0,146 | 0,049 |
| RUBIN (refranes) | 0,263 | 0,092 |
| Humor | 0,041 | 0,018 |
| Enantiosemia | 0,058 | 0,032 |
| LIMUR | 0,213 | 0,157 |
| Characters (personajes) | 0,177 | 0,129 |
| RussianRegions (regiones) | 0,031 | 0,024 |

Comparaciones adicionales citadas en la model card:

| Modelo | Parametros | Tarea | Zernyshko 1.10 | Competidor |
|---|---|---|---|---|
| GFusion-10B-A1.8B | ~10B (1,8B activos) | NewReasoning | 0,146 | 0,057 |
| GFusion-10B-A1.8B | ~10B (1,8B activos) | Humor | 0,041 | 0,035 |
| A-vibe 8B | 8B | RUBIN | 0,263 | 0,251 |
| Qwen3.5-4B | 4B | SAGE (gramatica) | 0,257 | 0,038 |
| Qwen3.5-4B | 4B | RUBIN | 0,263 | 0,259 |
| Qwen3.5-9B | 9B | SAGE (gramatica) | 0,257 | 0,121 |
| gemma-4-E4B-it | ~4B | SAGE (gramatica) | 0,257 | 0,124 |
| gemma-4-E4B-it | ~4B | Characters | 0,177 | 0,075 |

Evolucion interna de la linea Zernyshko:

| Metrica | 1.6 | 1.9 | 1.10 |
|---|---|---|---|
| MERA 2.0 | 0,049 | 0,048 | 0,052 |
| Puntuacion (SAGE) | 0,267 | 0,335 | 0,409 |
| Ortografia (SAGE) | 0,062 | 0,102 | 0,149 |

No se han publicado resultados de benchmarks estandar internacionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp16 (83 M de parametros, ~167 MB de pesos) y del orden de 0,1-0,2 GB en cuantizacion GGUF Q4, mas el overhead del runtime y la cache KV para 1024 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; funciona en CPU sin problema. Una RTX 4090 o A100 no aportan ventaja practica frente a una GPU integrada.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, integradas Intel/AMD) e incluso en telefonos moviles segun la model card.
- Opciones de despliegue: transformers con `trust_remote_code=True`, llama.cpp, Ollama y LM Studio mediante el GGUF de DICPlay/RusMind-Zernyshko-1.10-GGUF. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera generacion en tiempo real incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MERA 2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Zernyshko 1.10 | 83 M | 1024 | 0,052 | RusMind License (comercial con contrato) | Hugging Face (safetensors + GGUF) |
| SmolLM-3B | 3B | no disponible en la informacion | 0,049 | no disponible en la informacion | Hugging Face |
| Qwen3.5-4B | 4B | no disponible en la informacion | no disponible (SAGE 0,038) | no disponible en la informacion | Hugging Face |
| gemma-4-E4B-it | ~4B | no disponible en la informacion | no disponible (SAGE 0,124) | no disponible en la informacion | Hugging Face |

La comparativa se limita a las cifras citadas en la model card; no se dispone de datos verificables de contexto, licencia o rendimiento global de los competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta ruso; no hay capacidades multilingues documentadas.
- Rendimiento global bajo en terminos absolutos (0,052 en MERA 2.0), adecuado solo para tareas acotadas y no para razonamiento complejo o generacion de codigo.
- La propia model card recomienda la version 1.9 para conversacion general y preguntas sobre Rusia, lo que sugiere limitaciones de conocimiento factual en la 1.10.
- Riesgo de alucinacion elevado por el reducido numero de parametros y la falta de documentacion sobre datos de entrenamiento y alineacion.
- Licencia restrictiva: el uso comercial, la redistribucion de versiones modificadas y la integracion en productos requieren contrato escrito con DICPlay; la licencia no es de codigo abierto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; conviene auditar el repositorio antes de usarlo en produccion.
- No se documentan sesgos especificos, pero el entrenamiento centrado en ruso puede reflejar sesgos culturales y regionales del corpus.
- No se dispone de informacion sobre composicion del dataset, tokens de entrenamiento ni procesos de RLHF/DPO, lo que dificulta evaluar su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.10
- Version GGUF: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.10-GGUF
- Version 1.9 (recomendada para conversacion): https://huggingface.co/DICPlay/RusMind-Zernyshko-1.9
- Version 2.0.1 de la linea Zernyshko: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
