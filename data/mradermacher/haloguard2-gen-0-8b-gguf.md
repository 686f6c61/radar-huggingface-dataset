# mradermacher/HaloGuard2-Gen-0.8B-GGUF

## Resumen

HaloGuard2-Gen-0.8B-GGUF es la colección de cuantizaciones en formato GGUF del modelo HaloGuard2-Gen-0.8B, desarrollado por astroware y cuantizado por mradermacher. Se trata de un modelo especializado en tareas de seguridad y moderación: clasificación constitucional, detección de *prompts* maliciosos, identificación de *prompt injection* y *jailbreaks*, y aplicación de *guardrails* en aplicaciones con LLM.

El modelo está optimizado para actuar como filtro de entrada y salida en pipelines de IA generativa, con soporte declarado para 49 idiomas, entre ellos el español. Su naturaleza de "guard" (clasificador y generador de moderación) y su tamaño compacto lo hacen adecuado para desplegarse como una capa de seguridad de baja latencia delante o detrás de un modelo generativo principal.

La relevancia actual radica en el auge de los sistemas agénticos y de las aplicaciones de chat expuestas a usuarios finales, donde la detección de inyecciones de *prompt* y de intentos de evasión de *guardrails* se ha convertido en un requisito operativo. El repo incluye cuantizaciones desde Q2_K (0,6 GB) hasta f16 (2,1 GB), además de suplementos multimodales mmproj, lo que permite ajustar el equilibrio entre calidad y consumo de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, según la librería `transformers` declarada) |
| Parametros totales | 1.006.672.704 (aproximadamente 0,8 B según nombre comercial) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | 49 idiomas: en, zh, ja, ko, hi, bn, ta, te, mr, gu, kn, ne, ar, fa, ur, es, fr, de, pt, it, ru, tr, he, uk, cs, pl, nl, sv, ro, el, hu, fi, da, no, th, vi, id, tl, ms, my, sw, zu, am, ha, yo, ig, so |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (estáticos); el modelo base se distribuye en formato Hugging Face |
| Modelo base | astroware/HaloGuard2-Gen-0.8B |
| Cuantizador | mradermacher |
| Tamano del repositorio | 9,9 GB |
| Descargas | 422 |
| Compatible con endpoints | Sí (etiqueta `endpoints_compatible`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención, ni si emplea atención completa o variantes eficientes). Los metadatos únicos del repositorio indican que es un modelo de tipo transformer con peso total de 1.006.672.704 parámetros, empaquetado como modelo conversacional. El nombre comercial "0.8B" y el recuento real (aproximadamente 1,0 B) son consistentes con un modelo pequeño optimizado para inferencia de baja latencia.

Tampoco se han publicado en la información proporcionada los datos de entrenamiento: número de *tokens*, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento. La model card solo declara etiquetas relacionadas con su funcionalidad (`guard`, `safety`, `moderation`, `constitutional-classifier`, `prompt-guard`, `prompt-injection`, `jailbreak-detection`, `guardrails`, `llm-security`), lo que sugiere un ajuste fino supervisado orientado a clasificación de seguridad y respuesta estructurada. La presencia de archivos `mmproj` indica que el modelo base tiene componentes multimodales (proyección de visión u otra modalidad), aunque la naturaleza exacta no está documentada en la card.

La cuantización GGUF es estática, realizada con `convert_type: hf` y `output_tensor_quantised: 1`. El cuantizador advierte de que las cuantizaciones ponderadas con imatrix no están disponibles en el momento de la publicación.

## Capacidades

- Clasificación de seguridad y moderación de contenido: detección de material inseguro, tóxico o no conforme a políticas.
- Detección de *prompt injection*: identificación de instrucciones maliciosas incrustadas en entradas de usuario o en contenido recuperado.
- Detección de *jailbreak* y intentos de evasión de *guardrails*.
- Clasificación constitucional: evaluación de respuestas frente a conjuntos de reglas o principios.
- Generación de respuestas de moderación (modelo conversacional con etiqueta `conversational`).
- Soporte multilingüe declarado en 49 idiomas, incluyendo español, inglés, chino, japonés, coreano, árabe, hindi y varios idiomas africanos e indios.
- Compatibilidad con la librería `transformers` y con el formato GGUF para motores de inferencia local.
- Suplementos multimodales (`mmproj`) que permiten procesar entradas de tipo visión junto con el modelo, aunque no se detallan las capacidades concretas.
- No se declara soporte explícito de *tool calling*, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Filtrado previo de entradas de usuario en chatbots: el modelo clasifica cada mensaje antes de pasarlo al LLM generativo principal, bloqueando intentos de *jailbreak* o contenido prohibido con una latencia baja gracias a su tamaño compacto.
- Protección frente a *prompt injection* en aplicaciones RAG: se envía el texto recuperado de documentos externos al guard antes de insertarlo en el contexto del LLM, evitando que instrucciones maliciosas ocultas en la web o en bases de conocimiento controlen el comportamiento del modelo.
- Moderación de salida en comunidades y foros: el modelo etiqueta respuestas generadas por el LLM o mensajes de usuarios según categorías de seguridad, permitiendo revisiones previas a la publicación.
- Auditoría de conversaciones multi-turno: al ser un modelo conversacional, puede revisar transcripciones completas para detectar patrones de escalada o manipulación a lo largo de varios turnos.
- Clasificación conforme a políticas internas (clasificador constitucional): adaptado a normativas corporativas o a marcos regulatorios, se emplea para comprobar que las respuestas cumplen un conjunto de principios definido por la organización.
- Despliegue en el borde o en entornos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (0,7–0,8 GB) permiten ejecutar el filtro en CPU o en GPUs de gama baja, integrándolo en servicios de *edge computing* o en gateways de API sin apenas coste de infraestructura.
- Monitorización de referencias multilingües: al cubrir 49 idiomas, se usa en plataformas globales para aplicar un mismo criterio de seguridad en idiomas que normalmente carecen de modelos de moderación específicos.
- Generación de etiquetas de seguridad para datasets: el modelo puede anotar grandes volúmenes de texto con categorías de riesgo para construir datasets filtrados antes del entrenamiento o la evaluación de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye métricas de MMLU, HumanEval, GSM8K, evaluación de detección de *prompt injection* ni tasas de falso positivo/negativo, que serían los indicadores habituales para un modelo de seguridad. Tampoco se han publicado comparativas de latencia o *throughput*.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño del archivo en disco, sin contar el *overhead* del contexto):
  - Q2_K: 0,6 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: 0,6–0,7 GB
  - IQ4_XS: 0,7 GB
  - Q4_K_S: 0,7 GB
  - Q4_K_M: 0,8 GB
  - Q5_K_S / Q5_K_M: 0,8–0,9 GB
  - Q6_K: 0,9 GB
  - Q8_0: 1,2 GB
  - f16: 2,1 GB
  - mmproj: 0,2–0,3 GB adicionales si se usa la modalidad multimodal
- GPU recomendadas: el reducido tamaño permite ejecutar las cuantizaciones Q4 a Q8 en tarjetas consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090. Para f16 y despliegues con alto *throughput*, se recomienda A10G, L4, A100 o H100.
- Cabe en GPUs consumer: sí, todas las cuantizaciones Q2–Q8 caben en GPUs con 4 GB o más de VRAM; f16 requiere unos 2,5 GB efectivos con contexto.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, vLLM (con soporte GGUF experimental o convirtiendo de nuevo a safetensors), TGI (si se dispone de pesos no cuantizados) y la librería `transformers` sobre el modelo base. El repo está etiquetado como `endpoints_compatible`.
- Latencia y *throughput*: no disponibles. El tamaño compacto sugiere un *throughput* alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaloGuard2-Gen-0.8B (GGUF) | ~1,0 B | no disponible | Guard / moderación / detección de prompt injection | Apache-2.0 | Hugging Face (GGUF estáticos) |
| Llama Guard 3 (Meta) | no disponible en la información | no disponible | Guard / moderación | Licencia Llama | Hugging Face |
| ShieldGemma (Google) | no disponible en la información | no disponible | Guard / moderación | Licencia Gemma | Hugging Face |
| Granite Guardian (IBM) | no disponible en la información | no disponible | Guard / moderación | Apache-2.0 | Hugging Face |

La información disponible no incluye resultados comparativos de benchmarks entre HaloGuard2 y estas alternativas. Se recomienda al lector evaluar el modelo en su propio conjunto de datos de validación antes de ponerlo en producción.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks de seguridad ni tasas de acierto; no se conoce su eficacia real frente a referentes como Llama Guard 3 o ShieldGemma.
- La arquitectura interna y la longitud de contexto no están documentadas; no se puede garantizar el comportamiento con entradas largas (por ejemplo, documentos extensos en RAG).
- Riesgo de alucinación: al ser un modelo generativo etiquetado como `conversational`, podría emitir clasificaciones o justificaciones erróneas si el *prompt* de moderación no está cuidadosamente formateado.
- Riesgo de sesgo: no se ha publicado información sobre la composición del dataset de entrenamiento ni sobre la evaluación de sesgos en los 49 idiomas declarados. La cobertura multilingüe puede ser desigual en idiomas de bajos recursos (am, ha, yo, ig, so, zu).
- Aunque la licencia del repositorio es Apache-2.0, la licencia final efectiva depende del modelo base `astroware/HaloGuard2-Gen-0.8B`; deben revisarse ambos antes de un uso comercial.
- Las cuantizaciones bajas (Q2_K, Q3_K) pueden degradar significativamente la precisión en una tarea de clasificación, donde la diferencia entre aceptar y rechazar un *prompt* es crítica. Para producción se recomienda Q4_K_M o superior.
- El cuantizador advierte de que no se han publicado cuantizaciones ponderadas con imatrix, que suelen ofrecer mejor relación calidad/tamaño que las estáticas equivalentes.
- El tamaño del repositorio (9,9 GB) obliga a descargar solo el archivo GGUF deseado; conviene evitar clonar el repositorio completo.
- No se documenta soporte explícito de *tool calling* ni de agentes; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/HaloGuard2-Gen-0.8B-GGUF
- Modelo base: https://huggingface.co/astroware/HaloGuard2-Gen-0.8B
- Página de resumen de cuantizaciones de mradermacher: https://hf.tst.eu/model#HaloGuard2-Gen-0.8B-GGUF
- Guía de uso de GGUF referenciada por el cuantizador: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Preguntas frecuentes y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Comparativa gráfica de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Sitio del cuantizador (nethype GmbH): https://www.nethype.de/
