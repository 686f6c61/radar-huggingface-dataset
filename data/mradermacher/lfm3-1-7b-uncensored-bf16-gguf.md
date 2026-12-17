# mradermacher/LFM3-1.7B-Uncensored-BF16-GGUF

## Resumen

LFM3-1.7B-Uncensored-BF16-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo GCSA-AiLab/LFM3-1.7B-Uncensored-BF16, un modelo de lenguaje de aproximadamente 1.728 millones de parametros derivado de la familia LFM3 y modificado mediante tecnicas de "abliteration" (etiqueta abliterix) para eliminar los mecanismos de rechazo del modelo original. El modelo esta orientado a despliegue en el borde (edge-deployment) y a conversacion en chino e ingles.

El repositorio no contiene pesos en formato transformers, sino exclusivamente ficheros GGUF en 12 niveles de cuantizacion (desde Q2_K de 0,9 GB hasta f16 de 3,6 GB), lo que permite ejecutar el modelo en hardware muy limitado, incluidos CPUs y GPUs de consumo. La licencia es lfm-open-license-v1.0, una licencia propia de la familia LFM que debe consultarse antes de cualquier uso comercial.

Su relevancia actual radica en que ofrece una alternativa de 1,7B parametros sin filtros de seguridad para investigacion sobre alineacion, estudios de robustez y despliegue local en dispositivos con poca memoria, aunque con caveats importantes derivados precisamente de la eliminacion de los rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (aproximadamente 1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh, en |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (exclusivamente; el repo base GCSA-AiLab/LFM3-1.7B-Uncensored-BF16 contiene los pesos BF16 originales) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base LFM3 ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico documentado es que el modelo deriva de GCSA-AiLab/LFM3-1.7B-Uncensored-BF16 y que ha sido sometido a un proceso de "abliteration" (etiqueta abliterix), una tecnica que identifica y neutraliza las direcciones del espacio de activaciones asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder a determinados contenidos.

El repositorio de mradermacher es un trabajo de cuantizacion estatico: convierte los pesos BF16 del modelo base a GGUF mediante herramientas tipo llama.cpp, sin reentrenamiento adicional. La model card indica que las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicacion. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en chino e ingles (etiqueta "conversational").
- Razonamiento y generacion de codigo: no hay documentacion especifica en la informacion proporcionada; debe asumirse capacidad generica de un modelo de 1,7B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a zh y en segun los metadatos.
- Modo "uncensored": el modelo ha sido modificado para reducir los rechazos, lo que constituye su rasgo diferencial frente al LFM3 original.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que los GGUF pueden servirse mediante endpoints compatibles con la API de transformers/OpenAI, aunque no se detalla.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del LFM3 original en conjuntos de prompts de evaluacion de rechazos, midiendo tasas de cumplimiento y degradacion de calidad.
- Despliegue local en dispositivos de borde: con cuantizaciones Q4_K_M de 1,2 GB puede ejecutarse en Raspberry Pi, moviles de gama alta o portatiles sin GPU dedicada mediante llama.cpp, ideal para asistentes offline con requisitos de memoria muy bajos.
- Generacion de texto en chino e ingles en entornos sin conexion: aplicaciones de escritorio o embebidas que necesitan un modelo conversacional bilingue zh/en sin depender de la nube.
- Evaluacion de robustez frente a jailbreaks: al carecer de mecanismos de rechazo, sirve como linea base para medir la eficacia de filtros externos (guardrails) en pipelines de moderacion.
- Prototipado rapido de chatbots: su tamano reducido permite iterar en local con latencia baja antes de escalar a modelos mayores, usando las cuantizaciones Q4_K_S o Q8_0 segun el equilibrio calidad/velocidad deseado.
- Experimentos academicos de destilacion o fine-tuning: los pesos BF16 del repo base y las cuantizaciones GGUF permiten servir como punto de partida para adaptaciones con LoRA en tareas especificas de bajo coste computacional.
- Servicio de inferencia en CPU con vLLM/llama.cpp: la etiqueta endpoints_compatible facilita integrarlo en servidores modestos para cargas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 0,9 GB para Q2_K, 1,2 GB para Q4_K_M, 1,5 GB para Q6_K, 1,9 GB para Q8_0 y 3,6 GB para f16, mas overhead de contexto KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 o superiores lo ejecutan con holgura. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluso integradas con memoria compartida) usando Q4_K_M o inferior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; la etiqueta endpoints_compatible sugiere soporte en plataformas de inferencia gestionada. vLLM y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-BF16-GGUF (este) | 1,7B | no disponible | lfm-open-license-v1.0 | GGUF | Variante abliterated, zh/en |
| GCSA-AiLab/LFM3-1.7B-Uncensored-BF16 | 1,7B | no disponible | lfm-open-license-v1.0 | safetensors (BF16) | Modelo base sin cuantizar |
| LFM3-1.7B original | 1,7B | no disponible | lfm-open-license-v1.0 | no disponible | Version con rechazos intactos; no referenciada en la informacion proporcionada |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la informacion proporcionada; la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- Riesgo de contenido inapropiado: al tratarse de una variante "uncensored" obtenida por abliteration, el modelo puede generar contenido que el LFM3 original rechazaria; no debe exponerse directamente a usuarios finales sin filtros externos.
- Sesgos conocidos: no documentados en la informacion proporcionada, pero heredados del modelo base y potencialmente amplificados por la eliminacion de rechazos.
- Riesgo de alucinacion: propio de un modelo de 1,7B; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de idioma: solo zh y en; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: lfm-open-license-v1.0 es una licencia propia ("other" en el Hub); es obligatorio revisar el fichero LICENSE antes de cualquier uso comercial.
- Caveat de produccion: las cuantizaciones Q2_K y Q3_K_M degradan notablemente la calidad (la propia model card marca Q3_K_M como "lower quality"); se recomienda Q4_K_M o superior para uso real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creacion indicada (2026-12-17) y la ausencia de pipeline declarado deben tenerse en cuenta al evaluar la madurez del artefacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-1.7B-Uncensored-BF16-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16
- Lista de descargas y vision general: https://hf.tst.eu/model#LFM3-1.7B-Uncensored-BF16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora: https://www.nethype.de/
