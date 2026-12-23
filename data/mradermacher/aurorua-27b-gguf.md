# mradermacher/AuroRUA-27B-GGUF

## Resumen

AuroRUA-27B-GGUF es la versión cuantizada en formato GGUF del modelo AuroRUA-27B, desarrollado originalmente por ruili3 y convertido a GGUF por mradermacher. Se trata de un modelo de visión-lenguaje orientado a robótica y agentes de manipulación robótica (robot-use-agent), diseñado para tareas de IA encarnada (embodied AI), tool use y transferencia sim-to-real en entornos como LIBERO y ManiSkill.

El modelo cuenta con aproximadamente 26,9 mil millones de parámetros y está etiquetado como vision-language-model y conversational, con soporte para agentes y uso de herramientas. La versión GGUF permite su despliegue en entornos con llama.cpp y herramientas compatibles, ofreciendo múltiples niveles de cuantización desde Q2_K hasta Q8_0, además de suplementos multimodales (mmproj) para el componente de visión.

Su relevancia radica en ser un modelo especializado en robótica y manipulación, un nicho donde la mayoría de modelos generalistas no ofrecen el mismo grado de especialización en tool use y control de agentes físicos. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (vision-language-model, transformer presumiblemente) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base AuroRUA-27B en la información proporcionada. Los metadatos lo describen como un vision-language-model con capacidades de agente, tool use y manipulación robótica, lo que implica un componente de codificación visual acoplado a un modelo de lenguaje de ~27B parámetros. La presencia de archivos mmproj (multi-modal supplement) en el repositorio GGUF confirma la existencia de un módulo de proyección multimodal separado.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Las etiquetas mencionan sim-to-real, LIBERO y ManiSkill, lo que sugiere entrenamiento o evaluación en entornos de simulación robótica, pero no se ofrecen detalles técnicos sobre el proceso. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal (visión-lenguaje).
- Soporte de tool calling / function calling (etiqueta tool-use).
- Capacidades de agente y razonamiento multi-paso (etiqueta agent).
- Manipulación robótica y robot-use-agent: planificación y ejecución de acciones de manipulación.
- Transferencia sim-to-real en entornos de simulación robótica (LIBERO, ManiSkill).
- Conversación multi-turno (etiqueta conversational).
- Capacidades de visión integradas mediante el módulo mmproj.
- Soporte multilingüe limitado al inglés (idioma declarado: en).

## Casos de uso

- Manipulación robótica en simulación: el modelo puede actuar como agente de control en entornos como LIBERO y ManiSkill, generando secuencias de acciones para tareas de manipulación de objetos y evaluando su transferencia a entornos reales (sim-to-real).
- Automatización de tareas de pick-and-place: integrado en un pipeline de robótica, el modelo interpreta instrucciones en lenguaje natural y la escena visual para planificar movimientos de agarre y colocación.
- Agente con tool use en flujos de automatización: gracias a su soporte de function calling, puede invocar herramientas externas (APIs de control robótico, planificadores de trayectorias) dentro de un bucle de razonamiento multi-paso.
- Investigación en embodied AI: sirve como base para experimentos de agentes encarnados que combinan percepción visual y acción motora, aprovechando la licencia Apache 2.0 para modificación y publicación de resultados.
- Asistente conversacional especializado en robótica: puede mantener conversaciones multi-turno en inglés para guiar operadores en tareas de configuración o diagnóstico de sistemas robóticos.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (15,7 GB) y Q4_K_M (16,9 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, facilitando prototipado local de agentes robóticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~11,2 GB de pesos, ~12-14 GB de VRAM total.
  - Q4_K_S / Q4_K_M: ~15,7-16,9 GB de pesos, ~18-20 GB de VRAM total.
  - Q8_0: ~28,7 GB de pesos, ~30-32 GB de VRAM total.
  - Añadir ~0,7-1,0 GB para el módulo mmproj en tareas multimodales.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, viable con Q4_K_S/M), RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, con cuantizaciones Q2_K a Q5_K_M en GPUs de 16-24 GB; Q8_0 requiere GPU profesional o configuración multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede desplegarse con transformers/vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El nicho de modelos vision-language especializados en robótica y manipulación (robot-use-agent) es reducido, y no se han facilitado datos de rendimiento que permitan una comparación rigurosa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AuroRUA-27B-GGUF | ~26,9 B | no disponible | apache-2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado principalmente en inglés y en entornos de simulación robótica, puede presentar sesgos hacia escenarios simulados y no generalizar bien a entornos reales diversos.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; en tareas de robótica, una planificación errónea puede traducirse en acciones físicas incorrectas, por lo que se recomienda supervisión y validación en simulación antes del despliegue real.
- Limitaciones de contexto o idioma: solo se declara inglés; la longitud de contexto no está documentada, lo que dificulta planificar tareas de largo horizonte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no documentadas aquí.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; las cuantizaciones son estáticas (no hay imatrix/weighted quants disponibles según el autor), lo que puede reducir la calidad en niveles bajos como Q2_K y Q3_K_M (marcado como "lower quality"). El tamaño total del repo (189,8 GB) implica múltiples archivos y requiere gestión de descargas parciales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AuroRUA-27B-GGUF
- Modelo base: https://huggingface.co/ruili3/AuroRUA-27B
- Página de descargas del cuantizador: https://hf.tst.eu/model#AuroRUA-27B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
