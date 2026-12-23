# mradermacher/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF

## Resumen

`mradermacher/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo base `Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster`. El autor original del modelo base no está identificado con un nombre de organización reconocible en la información disponible; el repositorio se publica bajo la cuenta "Provider". Se trata de un fine-tune de la familia Gemma 4 de 12B orientado a rol (roleplay), escritura creativa, narración de historias y uso como "game master" de juegos de rol de mesa (TTRPG), con soporte declarado de tool calling y capacidades multimodales (visión).

El modelo tiene 11.907.350.576 parámetros (aproximadamente 12B) y se distribuye únicamente en inglés (`language: en`). La model card menciona que el fine-tune incorpora DPO (Direct Preference Optimization) y que ha sido "deslopped" y "uncensored", es decir, con las restricciones de contenido del modelo base relajadas o eliminadas. La licencia declarada es Apache 2.0.

La relevancia de este repositorio es práctica: ofrece versiones cuantizadas en GGUF (desde Q2_K de 4,9 GB hasta Q8_0 de 12,8 GB) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o interfaces compatibles, sin necesidad de GPU de datacenter. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix en repositorio i1-GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers/safetensors segun libreria declarada |
| Tamano del repositorio | 83,4 GB (incluye todas las cuantizaciones) |
| Libreria | transformers |
| Pipeline | No disponible |
| Etiquetas destacadas | rp, roleplay, storywriting, creative-writing, sillytavern, open-game-master, ttrpg, dnd, tool-calling, function-calling, multimodal, vision, dpo, deslopped, uncensored |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que pertenece a la familia Gemma 4 y que el modelo base se distribuye con librería `transformers`. No se especifican número de capas, dimensión de atención, mecanismo de atención (estándar, GQA, sliding window) ni si emplea alguna innovación como decodificación especulativa o atención lineal. El tamaño de 11,9B parámetros y la etiqueta `multimodal`/`vision` sugieren un modelo con codificador visual, pero no se aportan detalles del proyector ni del número de tokens de imagen.

Respecto al entrenamiento, la model card indica únicamente que el fine-tune incorpora DPO (preferencias) y que el modelo ha sido "deslopped" (eliminación de comportamientos de rechazo o "slop" conversacional) y "uncensored" (relajación de filtros de contenido). No se indica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de SFT previas. Tampoco se documenta el proceso de cuantización más allá de las etiquetas internas `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y `skip_mmproj: 1`, lo que indica que el proyector multimodal (mmproj) no se incluye en las cuantizaciones GGUF y debe obtenerse por separado si se desea usar visión.

## Capacidades

- Generación de texto en inglés con estilo narrativo y creativo, orientado a roleplay y escritura de historias.
- Interpretación de "game master" para partidas de rol de mesa (TTRPG) y D&D, según las etiquetas del repositorio.
- Soporte declarado de tool calling y function calling.
- Capacidades multimodales y de visión declaradas en las etiquetas, aunque el proyector mmproj no se incluye en las cuantizaciones estáticas (`skip_mmproj: 1`).
- Integración prevista con SillyTavern y frontends de rol conversacional.
- Comportamiento "uncensored" y "deslopped": menor tendencia a rechazar peticiones y a respuestas genéricas o evasivas.
- Conversación multi-turno (etiqueta `conversational`).
- No se documentan capacidades específicas de razonamiento matemático, agentes multi-paso ni modo de pensamiento (thinking).

## Casos de uso

- Partidas de rol de mesa asistidas por IA: el modelo actúa como game master generando descripciones de escena, diálogos de PNJ y resolución narrativa de acciones, aprovechando su ajuste específico para TTRPG y D&D.
- Roleplay conversacional en SillyTavern: integrado como backend GGUF en frontends de rol, mantiene personajes coherentes en conversaciones multi-turno con menor tasa de rechazos gracias al ajuste "uncensored".
- Escritura creativa y narrativa: generación de relatos, diálogos y borradores de ficción en inglés, con un estilo menos formulaico gracias al proceso "deslopped".
- Prototipado de agentes con tool calling: el soporte declarado de function calling permite conectar el modelo a herramientas externas (dados, calculadoras, APIs) en demos locales, aunque sin benchmarks publicados que validen su fiabilidad.
- Evaluación local de modelos sin censura: investigadores que necesitan estudiar el comportamiento de modelos con filtros relajados pueden ejecutarlo en hardware de consumo con cuantizaciones Q4_K_M (7,5 GB).
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (4,9 GB) y Q3_K_S (5,6 GB) permiten ejecución en GPUs de 6-8 GB o en CPU con llama.cpp para pruebas de concepto.
- Base para fine-tunes comunitarios: al estar bajo Apache 2.0 y en formato GGUF, sirve como punto de partida para experimentos de rol y narrativa en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de rol o creatividad, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q4_K_S ~7,1 GB; Q4_K_M ~7,5 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 12 GB para Q4_K_M con contexto moderado; RTX 4090 24 GB para Q6_K/Q8_0 con contexto amplio; A100/H100 solo si se requiere batch alto o contexto muy largo (no documentado).
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6 GB hasta Q8_0 en GPUs de 12-16 GB, siempre que el contexto se mantenga reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base usa `transformers`. No se documenta soporte específico de vLLM o TGI para estas cuantizaciones.
- Latencia y throughput: no disponibles. No se aportan mediciones de tokens/s.
- Nota: el proyector multimodal (mmproj) se omite en estas cuantizaciones (`skip_mmproj: 1`), por lo que el uso de visión requiere obtenerlo por separado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a características estructurales frente a alternativas de tamaño similar en la categoría de modelos 12B cuantizables en GGUF para rol y escritura creativa.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster (este) | ~12B | No disponible | Apache 2.0 | Si (estaticas + i1) | Fine-tune de rol/TTRPG, uncensored, DPO |
| Gemma 2 9B (Google) | 9B | 8K | Gemma Terms | Si (comunidad) | Base oficial, sin ajuste de rol |
| Mistral Nemo 12B | 12B | 128K | Apache 2.0 | Si | Base generalista, contexto largo |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | Si | Base generalista, tool calling oficial |

La comparación de rendimiento no está disponible porque el modelo no publica benchmarks. Las alternativas citadas son referencias de categoria; no se afirma superioridad ni inferioridad sin datos.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); el rendimiento en castellano no está documentado y probablemente sea deficiente.
- El ajuste "uncensored" y "deslopped" implica filtros de contenido relajados: riesgo de generar contenido sensible, ofensivo o inapropiado, especialmente en contextos de rol. No es apto para producción orientada al público sin moderación adicional.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluaciones de fidelidad factual.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con conversaciones largas.
- El proyector multimodal no se incluye en las cuantizaciones (`skip_mmproj: 1`); las capacidades de visión declaradas no son utilizables directamente con estos archivos.
- El modelo base proviene de una cuenta ("Provider") sin documentación pública verificable en la información disponible; la trazabilidad del fine-tune y de los datos de entrenamiento es limitada.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de la familia Gemma, cuyos términos originales pueden imponer condiciones adicionales; conviene verificar la compatibilidad antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de calidad ni de estabilidad.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida según la propia model card (Q3_K_M marcada como "lower quality").
- No se documentan evaluaciones de tool calling ni de agentes multi-paso; el soporte declarado no está validado con métricas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Modelo base: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-i1-GGUF
- Lista de descargas del autor: https://hf.tst.eu/model#Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
