# kantesti/insight-2-35b

## Resumen

Kantesti Insight 2 35B es un modelo de lenguaje multimodal (texto e imagen) especializado en la interpretación de analíticas de sangre y otros informes de laboratorio. Lo desarrolla Kantesti Ltd, una plataforma dedicada a explicar analíticas en más de 100 idiomas, y esta versión abierta cubre 40 de ellos. El modelo parte del base Qwen/Qwen3.6-35B-A3B, una arquitectura MoE de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, y ha sido ajustado mediante LoRA en precisión bf16.

El problema que resuelve es concreto: recibir un informe de laboratorio (texto o imagen) y devolver un único objeto JSON estructurado con el idioma detectado, un nivel de urgencia (normal, follow_up, urgent o emergency), los valores anómalos con su dirección (alto o bajo) y una explicación en lenguaje llano, un resumen y unos pasos siguientes prudentes. Es relevante ahora porque combina tres tendencias: modelos abiertos de tipo MoE con coste de inferencia bajo, salidas estructuradas verificables mediante esquema JSON, y un dominio sanitario donde la trazabilidad de la respuesta importa tanto como su calidad.

La licencia es Apache 2.0 para los pesos, aunque el autor remite también a la licencia del modelo base. El repositorio ocupa 71,9 GB y se publica con los scripts auxiliares `prompts.py`, `metrics.py` y `safety.py`, que incluyen una capa de seguridad obligatoria que solo puede aumentar la cautela de la respuesta, nunca reducirla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), multimodal image-text-to-text |
| Parámetros totales | ~35B (recuento sin verificar por el autor; no inferir tamaño de pesos de este dato) |
| Parámetros activos | ~3B (según la model card del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones oficiales) |
| Idiomas soportados | 40: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, ms, nb, nl, pl, pt, ro, ru, sk, sl, sr, sv, th, tr, uk, ur, vi, zh |
| Licencia | Apache 2.0 (pesos); consultar también la licencia del modelo base Qwen/Qwen3.6-35B-A3B |
| Formato de pesos | safetensors (transformers) |

Otros datos de la ficha del repositorio: biblioteca `transformers`, pipeline `text-generation`, etiqueta adicional `image-text-to-text`, tamaño del repositorio 71,9 GB, modelo base Qwen/Qwen3.6-35B-A3B, dataset de entrenamiento `kantesti/insight-2-lab-reports`, y etiquetas de ajuste `lora` y `unsloth`.

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de rango 16 en bf16 sobre Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) con unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El ajuste se realizó con Unsloth y TRL durante 2,0 épocas, 1900 pasos, sobre una única GPU NVIDIA RTX PRO 6000 Blackwell Server Edition. El pipeline declarado es `image-text-to-text`, de modo que el modelo acepta tanto texto como imagen del informe, aunque la model card no detalla el codificador visual ni el preprocesado de imágenes.

Los datos de entrenamiento proceden del dataset `kantesti/insight-2-lab-reports`: 16.500 informes totalmente sintéticos en 40 idiomas, de los cuales 15.188 se usaron para entrenamiento. No se menciona el número de tokens totales ni la composición detallada del dataset. Tampoco se documenta si hubo RLHF o DPO; el procedimiento descrito es exclusivamente supervisado mediante LoRA. Como innovación destacable, el modelo está entrenado para producir una salida JSON conforme a un esquema fijo y viene acompañado de una capa de seguridad determinista (`safety.py`) que relee los valores del informe y aplica reglas de escalado de urgencia: cualquier valor fuera de rango implica al menos `follow_up`, y un valor igual o superior al doble del límite superior o igual o inferior a la mitad del límite inferior implica al menos `urgent`. Si el JSON es inválido, se devuelve una respuesta de reserva segura.

## Capacidades

- Generación de texto en 40 idiomas, con detección del idioma del informe y respuesta en ese mismo idioma (96,2 % de coincidencia en el conjunto de evaluación).
- Entrada multimodal image-text-to-text: puede procesar el informe como texto o como imagen, según la etiqueta del pipeline.
- Salida estructurada en un único objeto JSON con el esquema `language`, `urgency`, `urgency_reason`, `abnormal_findings`, `summary` y `next_steps`.
- Clasificación de urgencia en cuatro niveles: `normal`, `follow_up`, `urgent` y `emergency`.
- Extracción de valores anómalos con analito, valor, unidad, dirección (`high` o `low`) y explicación en lenguaje llano.
- Razonamiento clínico prudente orientado a educación: explica rangos y marcadores sin emitir diagnóstico.
- Integración con una capa de seguridad externa que puede escalar la urgencia pero nunca rebajarla.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Educación del paciente: el modelo recibe la analítica y devuelve un resumen en el idioma del informe con los valores fuera de rango explicados en lenguaje llano, lo que permite a una persona entender su hemograma o su perfil lipídico antes de la consulta.
- Herramientas de alfabetización sanitaria multilingüe: al cubrir 40 idiomas, encaja en aplicaciones que atienden a poblaciones migrantes o multilingües y necesitan explicar un informe en la lengua del usuario sin traducir manualmente cada analito.
- Investigación y benchmarking de generación médica estructurada: sirve como referencia para evaluar la calidad de salidas JSON en dominios clínicos, comparando precisión de esquema, F1 de hallazgos anómalos y exactitud de urgencia.
- Punto de partida para desarrolladores de herramientas educativas: el repositorio incluye `prompts.py`, `metrics.py` y `safety.py`, de modo que un equipo puede montar un prototipo con validación de esquema y capa de seguridad en pocas líneas de código.
- Sistemas de pre-triaje informativo en entornos no clínicos: por ejemplo, una aplicación que, tras subir una analítica, indica si conviene consultar pronto o de inmediato, siempre con la advertencia de que no sustituye a un profesional.
- Extracción estructurada de informes para agregación: al devolver un JSON con analito, valor, unidad y dirección, los datos pueden almacenarse en bases de datos o cuadros de mando para estudios retrospectivos sobre informes sintéticos.
- Soporte a laboratorios y clínicas para material formativo: generación de fichas explicativas de analíticas sintéticas en varios idiomas para webs, folletos o aplicaciones de educación sanitaria.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test sintético reservado, estratificado por urgencia e idioma, con n = 240 y pérdida de validación de 0,3300. Ningún caso de test se usó en entrenamiento. Las métricas miden la concordancia con interpretaciones de Kantesti V12 sobre informes sintéticos y no constituyen validación clínica.

| Métrica (%) | Insight (solo modelo) | Insight + capa de seguridad |
|---|---|---|
| JSON válido | 100,0 | 100,0 |
| Esquema completo | 100,0 | 100,0 |
| Exactitud de urgencia | 90,4 | 90,4 |
| Macro-F1 de urgencia | 89,3 | 89,3 |
| Subtriaje (inferior a la etiqueta) | 6,2 | 6,2 |
| Sobretriaje (superior a la etiqueta) | 3,3 | 3,3 |
| Recall de emergencia | 76,2 | 76,2 |
| Emergencia → al menos urgente | 95,2 | 95,2 |
| F1 de hallazgos anómalos | 100,0 | 100,0 |
| Exactitud de dirección del hallazgo | 100,0 | 100,0 |
| Idioma de respuesta coincide con el informe | 96,2 | 96,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 71,9 GB, lo que da una referencia del tamaño de los pesos publicados, pero el autor no publica estimaciones de VRAM por cuantización y advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros.
- GPU recomendadas: no disponibles. El único dato de hardware documentado es la GPU usada para el ajuste: 1× NVIDIA RTX PRO 6000 Blackwell Server Edition.
- Encaje en GPU de consumo: no disponible. Al tratarse de un MoE de ~35B totales con ~3B activos, el coste por token es bajo, pero el peso total en memoria es elevado; no hay datos oficiales de cuantizaciones soportadas.
- Opciones de despliegue: la model card muestra despliegue con `transformers` (`AutoTokenizer`, `AutoModelForCausalLM`, `device_map="auto"`, `torch_dtype="auto"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kantesti Insight 2 35B | ~35B totales / ~3B activos (MoE) | No disponible | Informes de laboratorio, salida JSON, 40 idiomas | Apache 2.0 | Hugging Face (kantesti/insight-2-35b) |
| Qwen/Qwen3.6-35B-A3B (modelo base) | ~35B totales / ~3B activos (MoE) | No disponible | Propósito general, multimodal | Según licencia del base | Hugging Face |
| Alternativas especializadas en interpretación de analíticas | No disponible | No disponible | Dominio sanitario | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Uso exclusivamente educativo: el modelo no es un dispositivo médico, no diagnostica y no debe sustituir a un profesional sanitario. En una emergencia médica hay que contactar con el número de emergencias local.
- Fuera de alcance: diagnóstico, tratamiento, consejo sobre medicación, triaje de pacientes reales y cualquier decisión sin un clínico cualificado.
- Sesgos y fiabilidad: los datos de entrenamiento son 100 % sintéticos (16.500 informes), por lo que el comportamiento sobre informes reales con formatos, unidades o terminologías no vistas no está caracterizado.
- Riesgo de alucinación: aunque las métricas de esquema y de hallazgos anómalos son del 100 % en el conjunto sintético, el recall de emergencia es del 76,2 % y el subtriaje del 6,2 %, lo que implica un riesgo real de clasificar como menos grave un caso que debería ser urgente.
- Limitación de idioma: la coincidencia de idioma entre informe y respuesta es del 96,2 %, de modo que en torno al 3,8 % de los casos puede responder en un idioma distinto al del informe.
- Limitación de contexto: no se ha publicado la longitud de contexto soportada; informes muy extensos o con muchas determinaciones podrían excederla.
- Restricciones de licencia: los pesos son Apache 2.0, pero debe revisarse también la licencia del modelo base Qwen/Qwen3.6-35B-A3B antes de un uso comercial.
- Caveat de producción: la model card exige ejecutar la capa de seguridad incluida (`safety.py`) sobre cada respuesta; cualquier despliegue real debe añadir revisión clínica propia, controles de seguridad y evaluación regulatoria.
- Métricas no clínicas: las cifras de evaluación miden concordancia con interpretaciones de Kantesti V12 sobre informes sintéticos y no constituyen validación clínica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-2-35b
- Página principal de Kantesti: https://www.kantesti.net
- Open source de Kantesti: https://www.kantesti.net/open-source/
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-2-lab-reports
- Colección Kantesti Insight 2: https://huggingface.co/collections/kantesti/kantesti-insight-2-6b24138c527c4aacf256b792
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
