# bosss1212/ayurai-saksi

## Resumen

AyurAI-Sākṣī es un paquete (bundle) de código y pesos orientado a soporte a la decisión clínica en ayurveda, desarrollado por el usuario bosss1212 y ganador del hackathon AyushTech Innovate en Techfest 2026 (IIT Bombay). No es una red neuronal única: combina varios modelos de arquitecturas distintas (AyurParam 2.9B en GGUF Q4_K_M, MiniCheck-Flan-T5-Large, multilingual-e5-small, bge-reranker-base, SAM 2.1 Hiera Tiny, VisionPsy2-850M y un clasificador de color de lengua) con un corpus de 9.031 pasajes sánscritos y lógica Python propia.

El sistema resuelve un problema concreto: dado un cuadro sintomático de un paciente, recupera versos ayurvédicos clásicos, redacta una explicación del proceso de enfermedad (Samprāpti) y verifica cada afirmación contra su verso fuente. Las afirmaciones sin respaldo se marcan y la respuesta se retiene si menos del 60% de las afirmaciones están sustentadas. Está pensado para revisión por un Vaidya registrado, no como diagnóstico autónomo.

Su relevancia radica en el enfoque de verificación de evidencia (evidence-aware) aplicado a un dominio especializado y de bajo recurso, con salvaguardas explícitas de seguridad y trazabilidad de citas. El repositorio ocupa 8,5 GB y los metadatos del Hub declaran 2.860.673.024 parámetros de pesos completos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Paquete multi-modelo (no es una red fusionada): AyurParam 2.9B, MiniCheck-Flan-T5-Large, multilingual-e5-small, bge-reranker-base, SAM 2.1 Hiera Tiny, VisionPsy2-850M y clasificador de color de lengua |
| Parámetros totales | 2.860.673.024 (metadatos del Hub, pesos completos del paquete) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF) para AyurParam; el resto de componentes en sus formatos originales |
| Idiomas soportados | Inglés (en), hindi (hi), sánscrito (sa) |
| Licencia | other / mixed-see-licences (uso no comercial para el paquete completo) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El sistema es un pipeline orquestado en Python con seis etapas: comprobación de seguridad mediante reglas fijas, extracción de hallazgos y ranking de condiciones candidatas, recuperación de versos por búsqueda léxica y semántica con reordenación mediante reranker, razonamiento y redacción con AyurParam, verificación de cada afirmación con MiniCheck y revisión final por el Vaidya. El análisis de fotos de lengua se ejecuta por separado y solo informa de observaciones visibles.

Los modelos integrantes conservan sus pesos originales y no fueron reentrenados para este paquete. AyurParam (base bharatgenai/AyurParam) se usa cuantizado en Q4_K_M para extraer hallazgos y redactar el razonamiento; MiniCheck-Flan-T5-Large puntúa cada afirmación frente a su verso; multilingual-e5-small y bge-reranker-base gestionan la recuperación y el orden de los versos; SAM 2.1 Hiera Tiny segmenta la lengua en la imagen; VisionPsy2-850M (Tether AI Research) describe la foto en lenguaje llano; y un clasificador específico determina el color de la lengua. El corpus de versos contiene 9.031 pasajes, 111 glosas en inglés en borrador y embeddings en caché. No se detallan datos de entrenamiento, número de tokens, composición de dataset ni uso de RLHF/DPO.

## Capacidades

- Extracción de hallazgos clínicos a partir de la queja del paciente y ranking de condiciones candidatas.
- Recuperación semántica y léxica de versos ayurvédicos clásicos, con reordenación mediante reranker.
- Redacción de explicaciones del proceso de enfermedad (Samprāpti) a partir de los versos recuperados.
- Verificación de afirmaciones contra versos fuente, con detección de citas inventadas y citas mal reproducidas.
- Retención automática de la respuesta cuando menos del 60% de las afirmaciones están respaldadas.
- Comprobación de seguridad por reglas fijas que detiene el caso ante emergencias detectadas.
- Análisis de imágenes de lengua: segmentación con SAM 2.1 y clasificación de color.
- Descripción de imágenes en lenguaje llano mediante VisionPsy2-850M.
- Soporte multilingüe en inglés, hindi y sánscrito.
- Salida estructurada con estados (`READY_FOR_REVIEW`, `WITHHELD_CONSULT_VAIDYA`, `HALTED`, `NO_CANDIDATE`) y detalle por afirmación verificado.
- No se documenta soporte de tool calling, function calling ni modo agente multi-paso.

## Casos de uso

- Soporte a la decisión clínica en consulta ayurvédica: el sistema recibe la queja del paciente y la edad, recupera versos relevantes y devuelve un borrador con afirmaciones verificadas y estado `READY_FOR_REVIEW` para que el Vaidya lo revise y firme. Es adecuado porque separa la generación de la verificación y retiene la respuesta si la evidencia es insuficiente.
- Formación y docencia en ayurveda: los estudiantes pueden introducir un cuadro sintomático y obtener un borrador de Samprāpti con citas a versos concretos, lo que permite estudiar el razonamiento clínico y comprobar cada afirmación contra la fuente.
- Auditoría de citas en textos ayurvédicos: MiniCheck puntúa cada afirmación frente a su verso y marca citas inventadas o mal reproducidas, lo que sirve para revisar materiales docentes o publicaciones antes de su difusión.
- Triage inicial con salvaguardas: las reglas fijas de seguridad detienen el caso ante emergencias detectadas (`HALTED`), de modo que el sistema puede usarse como primera capa de cribado en entornos con supervisión profesional.
- Análisis de imágenes de lengua: el pipeline segmenta la lengua con SAM 2.1, clasifica su color y describe la foto en lenguaje llano, lo que aporta observaciones objetivas al expediente sin emitir diagnóstico.
- Investigación en verificación de evidencia en dominios de bajo recurso: el paquete sirve como banco de pruebas para estudiar precisión y recall de verificadores (MiniCheck) sobre un corpus sánscrito con glosas en inglés, y para medir el impacto de umbrales de respaldo en la retención de respuestas.
- Integración en pipelines RAG especializados: los componentes de recuperación (multilingual-e5-small y bge-reranker-base) y el corpus con embeddings en caché pueden reutilizarse en aplicaciones de búsqueda semántica sobre literatura ayurvédica.

## Benchmarks y rendimiento

Los datos de evaluación proceden del proyecto fuente y no se volvieron a ejecutar para este paquete.

| Medida | Resultado |
|---|---|
| Afirmaciones respaldadas por un verso | 26,2% (15 casos sintéticos) |
| Afirmaciones sin respaldo mostradas sin aviso | 0% (15 casos sintéticos) |
| Precisión del verificador | Aproximadamente 74% (auditoría manual) |
| Recall del verificador | Aproximadamente 50–60% |
| Precisión de clasificación de color de lengua | 59,5% en fotos reservadas (línea base 39,7%) |

## Requisitos de hardware

- Tamaño del repositorio: 8,5 GB, que incluye pesos de todos los componentes, corpus y embeddings en caché.
- Inferencia: el componente principal (AyurParam 2.9B) se distribuye en GGUF Q4_K_M, por lo que su huella en VRAM es reducida; el resto de modelos (MiniCheck-Flan-T5-Large, multilingual-e5-small, bge-reranker-base, SAM 2.1 Hiera Tiny, VisionPsy2-850M) añaden carga adicional. No se publican cifras exactas de VRAM.
- GPU recomendadas: no disponible. Por tamaño de los componentes, el paquete es compatible con GPU de consumo, pero no se especifica un modelo concreto.
- Despliegue: se usa la librería `transformers` con `trust_remote_code=True`, ya que el pipeline es código Python del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la información proporcionada, ya que AyurAI-Sākṣī es un paquete multi-modelo especializado en ayurveda y verificación de evidencia, no un modelo único de propósito general.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyurAI-Sākṣī | Paquete multi-modelo (RAG + verificación) | 2.860.673.024 (pesos completos del paquete) | No disponible | other / mixed-see-licences (no comercial) | Hugging Face |
| bharatgenai/AyurParam | Modelo base de razonamiento ayurvédico | 2.9B | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B | LLM de propósito general | 0,8B | No disponible | No disponible | Hugging Face |
| BAAI/bge-reranker-base | Reranker | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El sistema no ha sido validado clínicamente; las pruebas de casos usaron pacientes sintéticos.
- Las glosas en inglés de los versos son borradores escritos por IA y están pendientes de revisión por clínicos ayurvédicos.
- El verificador puede rechazar versos correctos para condiciones que los textos nombran de forma distinta, como Anidrā y Vātarakta.
- Los modelos de lengua se probaron con fotos de clínicas chinas, no con pacientes indios.
- La licencia del paquete completo es no comercial, porque el corpus de versos (GRETIL, CC BY-NC-SA 4.0) lo es.
- Las secciones de referencia de Amlapitta (`MN.Ni.51`) fueron aportadas por un usuario y sus derechos de redistribución no están establecidos.
- VisionPsy2-850M es Apache-2.0; los avisos están en `models/VisionPsy2-850M/ATTRIBUTIONS.md`.
- `LICENCES.md` es el registro del proyecto fuente; su columna "Bundled?" describe ese repositorio, no este paquete.
- No es un diagnóstico autónomo: toda salida requiere revisión y firma de un Vaidya registrado.
- Riesgo de alucinación mitigado parcialmente por la verificación, pero el recall del verificador es del 50–60%, por lo que pueden pasar afirmaciones sin respaldo.
- No se dispone de datos sobre sesgos, longitud de contexto ni rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bosss1212/ayurai-saksi
- Licencias del paquete: https://huggingface.co/bosss1212/ayurai-saksi/blob/main/LICENCES.md
- Código del proyecto fuente: https://github.com/sudarsan2507-hue/Ayurai-saski
- Hackathon AyushTech Innovate (Techfest 2026, IIT Bombay): https://techfest.org/competitions/ayushtech
- Modelo base AyurParam: https://huggingface.co/bharatgenai/AyurParam
- Modelo base MiniCheck-Flan-T5-Large: https://huggingface.co/lytang/MiniCheck-Flan-T5-Large
- Modelo base multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo base bge-reranker-base: https://huggingface.co/BAAI/bge-reranker-base
- Modelo base SAM 2.1 Hiera Tiny: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
