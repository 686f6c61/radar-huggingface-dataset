# mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF es la version cuantizada con imatrix del modelo Prompt-Omni-Qwen3.5-9B-Uncensored, desarrollado originalmente por el usuario master-is-six y cuantizado por mradermacher. Se trata de un modelo multimodal (VLM) de aproximadamente 9 mil millones de parametros (8.953.803.264 exactamente), construido sobre la arquitectura Qwen3.5 y afinado para eliminar los mecanismos de rechazo (abliteration), de modo que responde a practicamente cualquier peticion sin filtros de seguridad. Su proposito principal es el prompt engineering y la generacion de prompts para imagenes, con enfasis en un modo dual de funcionamiento sin censura.

La relevancia de este modelo radica en su combinacion de capacidades de vision, contexto conversacional y ausencia de rechazos, lo que lo hace atractivo para flujos de trabajo creativos, generacion de prompts detallados e investigacion sobre comportamiento de modelos sin alineamiento restrictivo. La licencia Apache 2.0 facilita su uso comercial, y la disponibilidad de cuantizaciones GGUF con imatrix permite ejecutarlo en hardware de consumo.

El repositorio ocupa 112 GB e incluye un amplio abanico de cuantizaciones (desde IQ1_S de 3 GB hasta Q6_K), lo que cubre desde entornos con muy poca VRAM hasta configuraciones de mayor calidad. Es importante senalar que la model card no proporciona detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3.5; detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (formato i1/imatrix) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal basado en Qwen3.5 con capacidades de vision (se indica explicitamente que es un modelo de vision y que los archivos mmproj, si existen, estan en el repositorio estatico). El modelo base ha sido sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y post-entrenamiento orientado a un comportamiento "zero-refusal" y "dual-mode-uncensored". No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

La innovacion tecnica destacable en este repositorio es el uso de cuantizaciones con imatrix (importance matrix), que mejoran la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas equivalentes. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar. No se dispone de informacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Capacidades de vision (procesamiento de imagenes), segun los tags multimodal y vlm.
- Generacion y refinamiento de prompts para imagenes (prompt engineering, image-prompt).
- Comportamiento sin censura (uncensored, abliterated, zero-refusal): responde sin rechazos en practicamente cualquier tematica.
- Modo dual sin censura (dual-mode-uncensored), segun los tags del autor.
- Soporte de ingles y chino.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agentico multi-paso.
- No se documenta modo thinking, audio ni otras capacidades especiales.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Generacion de prompts para modelos de difusion: el modelo puede transformar descripciones vagas en prompts detallados y estructurados para generadores de imagenes, aprovechando su especializacion en image-prompt y su capacidad de vision para analizar referencias visuales.
- Analisis y descripcion de imagenes sin restricciones: al ser un VLM sin filtros de rechazo, resulta util para catalogar, describir o etiquetar contenido visual que otros modelos rechazarian, en contextos de investigacion o archivo.
- Investigacion sobre alineamiento y abliteration: sirve como objeto de estudio para comparar el comportamiento de un modelo abliterated frente a su version alineada, evaluando diferencias en tasas de rechazo y calidad de respuesta.
- Prototipado creativo y escritura sin restricciones: escritores y creadores pueden usarlo para explorar narrativas o contenido sensible sin las interrupciones de los filtros de seguridad convencionales.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones desde 3 GB (IQ1_S) hasta 6,4 GB (Q5_K_S), puede ejecutarse en GPUs consumer mediante llama.cpp u Ollama para tareas de inferencia privada.
- Traduccion y generacion bilingue ingles-chino: el soporte declarado de ambos idiomas permite tareas de traduccion y generacion en esos pares linguisticos.
- Evaluacion de robustez de sistemas de moderacion: al generar contenido sin rechazos, puede emplearse para probar clasificadores y filtros de contenido en pipelines de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB para cuantizaciones IQ1/IQ2, 4-6 GB para IQ3/Q4, 5,5-6,5 GB para Q4_K_M y Q5_K_S, y en torno a 7-8 GB para Q6_K (mas overhead de contexto y del proyector multimodal mmproj).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100/H100 para el modelo base en precision completa o para servir a multiples usuarios.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones bajas (IQ2/IQ3) hasta 12-16 GB con cuantizaciones altas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored (este) | ~9B | no disponible | Si | Apache 2.0 | Abliterated, zero-refusal, foco en prompt engineering |
| Qwen3.5-9B (base, referencia) | ~9B | no disponible | Si | no disponible en esta ficha | Modelo base alineado; rechaza contenido sensible |
| mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF | ~9B | no disponible | Si | Apache 2.0 | Mismas capacidades, cuantizaciones estaticas (sin imatrix) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated y zero-refusal, no aplica filtros de seguridad: puede generar contenido danino, ilegal o sensible sin advertencia, lo que exige supervision humana en produccion.
- Riesgo elevado de alucinacion, especialmente en tareas factuales, agravado por la falta de benchmarks publicados.
- La model card no documenta la longitud de contexto, los datos de entrenamiento ni el proceso de alineamiento, lo que dificulta evaluar su fiabilidad.
- Soporte linguistico limitado a ingles y chino; el rendimiento en castellano no esta verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros conlleva responsabilidad legal sobre el contenido generado.
- Las cuantizaciones muy bajas (IQ1_S, IQ1_M, Q2_K) degradan notablemente la calidad; el autor las describe como "for the desperate".
- El repositorio ocupa 112 GB; conviene descargar solo la cuantizacion necesaria.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines agenticos sin validacion previa.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
