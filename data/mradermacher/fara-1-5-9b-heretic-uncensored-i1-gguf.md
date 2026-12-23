# mradermacher/Fara-1.5-9B-Heretic-Uncensored-i1-GGUF

## Resumen
Fara-1.5-9B-Heretic-Uncensored-i1-GGUF es una colección de cuantizaciones GGUF publicada por mradermacher a partir del modelo multimodal `FerroLoop/Fara-1.5-9B-Heretic-Uncensored`, un modelo de visión-lenguaje orientado a tareas de computer-use, automatización de navegador y agentes web. El modelo base deriva de la familia Fara (magentic) y ha sido modificado mediante técnicas de "abliteration" y "uncensoring" (etiquetas heretic, decensored, abliterated), además de LoRA de "capability-healing" y "authorization-healing" para recuperar capacidades tras el proceso de eliminación de restricciones.

La relevancia de esta ficha radica en que se trata de una variante sin censura de un modelo de 9B con capacidades de visión y uso de ordenador, distribuida en formato GGUF con cuantizaciones ponderadas por imatrix (i1), lo que permite ejecutarla en hardware de consumo. El repositorio ocupa 112 GB y ofrece un abanico muy amplio de niveles de cuantización, desde IQ1_S (3,0 GB) hasta Q6_K (tamaño no especificado en el extracto disponible).

No se dispone de información sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-language; arquitectura interna no detallada) |
| Parametros totales | no disponible (el nombre indica 9B, pero no se confirma en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones ponderadas por imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (también disponibles cuantizaciones estáticas en el repositorio hermano) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (imatrix i1) y modelo base en transformers/safetensors |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo base. Por las etiquetas se deduce que se trata de un modelo multimodal de visión-lenguaje (vision-language) orientado a computer-use y automatización de navegador, construido sobre la familia Fara (magentic). El proceso de obtención incluye técnicas de abliteration/uncensoring (etiquetas heretic, decensored, abliterated) y ajustes LoRA de "capability-healing" y "authorization-healing", presumiblemente para restaurar capacidades tras la eliminación de restricciones de seguridad.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. Las cuantizaciones publicadas por mradermacher emplean ponderación por imatrix (i1), lo que suele mejorar la calidad respecto a cuantizaciones estáticas del mismo tamaño.

## Capacidades
- Generación de texto conversacional en inglés.
- Comprensión de imágenes (modelo vision-language; los ficheros mmproj, si existen, están en el repositorio estático).
- Computer-use y automatización de navegador (tags: computer-use, cua, web-agent, browser-automation).
- Uso como agente web y en entornos magentic.
- Capacidades de agente y razonamiento multi-paso (implícitas en los tags de agent y web-agent).
- Variante "uncensored"/"decensored": menor rechazo a solicitudes, con LoRA de recuperación de capacidades.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.

## Casos de uso
- Automatización de navegador web: el modelo puede actuar como agente que interpreta capturas de pantalla y decide acciones sobre la interfaz, adecuado por sus etiquetas de web-agent y browser-automation.
- Agentes de computer-use en escritorio: integración en pipelines que controlan ratón y teclado a partir de observaciones visuales, aprovechando su naturaleza vision-language.
- Investigación sobre seguridad y alineación: al ser una variante abliterated/uncensored, sirve para estudiar el comportamiento de modelos sin filtros y evaluar técnicas de capability-healing.
- Evaluación de cuantizaciones GGUF: el amplio rango de niveles (de IQ1_S a Q6_K) permite estudiar el compromiso calidad/tamaño en un modelo multimodal de ~9B.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (5,8 GB) o Q5_K_M (6,4 GB) permiten ejecutar el modelo en GPU de gama media-alta con llama.cpp u Ollama.
- Prototipado de asistentes de automatización de tareas web en entornos controlados donde se requiera menor censura en las respuestas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (según tamaño de fichero GGUF, sin contar overhead de contexto ni mmproj): IQ1_S ~3,0 GB; IQ2_M ~3,8 GB; IQ3_M ~4,6 GB; Q4_K_M ~5,8 GB; Q5_K_M ~6,4 GB; Q6_K (tamaño no especificado en el extracto).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, cuantizaciones Q4/Q5 caben en GPU de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090). No se confirma compatibilidad con A100/H100 en la documentación.
- Cabe en GPU de consumo: sí, al menos en cuantizaciones de hasta ~6,4 GB, siempre que se añada margen para el contexto y, en su caso, el proyector multimodal (mmproj).
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de modelos comparables explícitos en la información proporcionada. Como referencia estructural, se puede comparar con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fara-1.5-9B-Heretic-Uncensored-i1-GGUF (este) | no disponible (~9B por nombre) | no disponible | MIT | GGUF (i1) | Cuantizaciones ponderadas por imatrix |
| FerroLoop/Fara-1.5-9B-Heretic-Uncensored | no disponible (~9B por nombre) | no disponible | MIT | transformers/safetensors | Modelo base sin cuantizar |
| Fara-1.5-9B-Heretic-Uncensored-GGUF (estático) | no disponible | no disponible | MIT | GGUF (estático) | Cuantizaciones estáticas del mismo base |

No se dispone de información sobre alternativas de otras familias (por ejemplo, modelos vision-language de tamaño similar) en la documentación proporcionada.

## Limitaciones y advertencias
- Modelo "uncensored"/"abliterated": puede generar contenido que otros modelos rechazarían; requiere supervisión y políticas de uso adecuadas en producción.
- Riesgo de alucinación: no se han publicado evaluaciones; los modelos de 9B suelen tener mayor tasa de alucinación que modelos mayores.
- Idioma: solo inglés según el campo language; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no disponible; no se puede planificar su uso en tareas de contexto largo sin verificar este dato.
- Licencia MIT: permite uso comercial, pero el modelo base y sus derivados deben cumplir también las condiciones del modelo original (MIT).
- Las cuantizaciones de muy baja precisión (IQ1, IQ2) degradan notablemente la calidad; la propia model card advierte "for the desperate" en IQ1_S.
- Los ficheros mmproj para la parte de visión no están en este repositorio, sino en el repositorio estático; hay que descargarlos por separado para usar las capacidades multimodales.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de seguridad.

## Enlaces
- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Fara-1.5-9B-Heretic-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/FerroLoop/Fara-1.5-9B-Heretic-Uncensored
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Fara-1.5-9B-Heretic-Uncensored-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Fara-1.5-9B-Heretic-Uncensored-i1-GGUF
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
