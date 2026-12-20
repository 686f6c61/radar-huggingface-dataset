# BOSSS123/ayurai-saksi

## Resumen

AyurAI-Sākṣī es un paquete (bundle) de inferencia para soporte a la decisión clínica en ayurveda, publicado por el usuario BOSSS123 bajo el identificador `BOSSS123/ayurai-saksi`. No es una red neuronal única fusionada, sino un ensamblado de seis modelos preentrenados de terceros que conservan sus pesos originales y se orquestan mediante código Python propio (`saksi/`) cargado con `trust_remote_code=True`. El sistema propone una patogénesis (vyadhi) a partir de versos ayurvédicos recuperados y verifica cada afirmación contra su verso fuente.

El componente principal de generación es `bharatgenai/AyurParam` en cuantización GGUF Q4_K_M, acompañado de `MiniCheck-Flan-T5-Large` para verificación de afirmaciones, `multilingual-e5-small` y `bge-reranker-base` para recuperación y reordenación de versos, `sam2.1-hiera-tiny` para segmentar la lengua en fotografías y `VisionPsy2-850M` (derivado de `Qwen3.5-0.8B`) para descripción de imágenes. El repositorio ocupa 8,5 GB y declara 2.860.673.024 parámetros de pesos completos en los metadatos del Hub.

Su relevancia es acotada pero específica: cubre un nicho poco atendido (RAG sobre corpus sánscrito ayurvédico con verificación de afirmaciones y reglas de seguridad que abortan la inferencia ante emergencias), con soporte para inglés, hindi y sánscrito. No obstante, no ha sido validado clínicamente, sus glosas en inglés son borradores generados por IA pendientes de revisión por clínicos, y la licencia del corpus impide el uso comercial del paquete completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado heterogéneo de seis modelos (transformer encoder-decoder, encoder de embeddings, reranker, segmentación de imagen y LLM pequeño); no es una red fusionada |
| Parametros totales | 2.860.673.024 (metadatos del Hub, suma de pesos del bundle) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M para AyurParam; resto de componentes en sus formatos originales |
| Idiomas soportados | Inglés (en), hindi (hi), sánscrito (sa) |
| Licencia | Mixta: `other` con nombre `mixed-see-licences`; el paquete completo queda restringido a uso no comercial por el corpus GRETIL (CC BY-NC-SA 4.0) |
| Formato de pesos | Safetensors, GGUF y artefactos auxiliares (`.pkl` para el clasificador de color de lengua) |

## Arquitectura y entrenamiento

El sistema es un pipeline orquestado, no un modelo entrenado de forma conjunta. Según la model card, "nothing was retrained": cada componente mantiene sus pesos originales y se invoca desde el código del repositorio. El flujo es: `multilingual-e5-small` recupera versos candidatos del corpus, `bge-reranker-base` los reordena, `AyurParam-Q4_K_M.gguf` extrae hallazgos y redacta el razonamiento, y `MiniCheck-Flan-T5-Large` comprueba cada afirmación contra su verso. En paralelo, `sam2.1-hiera-tiny` segmenta la lengua en una fotografía, `tongue_colour_clf.pkl` clasifica su color y `VisionPsy2-850M` describe imágenes en lenguaje natural.

No se documentan datos de entrenamiento propios, número de tokens, composición del dataset ni etapas de RLHF o DPO, porque el bundle no entrena ningún componente. La innovación técnica destacable es la capa de verificación de afirmaciones (claim verification) con estados por afirmación y la capa de reglas de seguridad: ante una emergencia, `model(...)` devuelve `status="HALTED"` sin emitir razonamiento. El corpus incluye versos, glosas borrador y embeddings en caché bajo `data/corpus`.

## Capacidades

- Generación de razonamiento clínico en ayurveda a partir de síntomas descritos en texto libre (`model("Joint pain and swelling with morning stiffness", age=45)`).
- Recuperación aumentada (RAG) sobre corpus de versos ayurvédicos, con recuperación y reordenación en dos etapas.
- Verificación de afirmaciones: cada claim se contrasta con su verso y se etiqueta con un estado (`claim["status"]`, `claim["best_id"]`).
- Análisis de imagen de lengua: segmentación (`sam2.1-hiera-tiny`) y clasificación de color (`tongue_colour_clf.pkl`) mediante `model.analyse_tongue("tongue.jpg")`.
- Descripción de imágenes en lenguaje natural mediante `model.describe_image("photo.jpg")` con VisionPsy2-850M.
- Reglas de seguridad con parada dura (`status="HALTED"`) ante casos de emergencia.
- Multilingüe limitado a inglés, hindi y sánscrito.
- No se documenta soporte de tool calling, function calling, modo agente multi-paso ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Soporte a la decisión para vaidyas registrados: el pipeline propone una patogénesis y muestra, para cada afirmación, el verso que la respalda o la advertencia de que no está respaldada, de modo que el clínico puede auditar el razonamiento antes de firmar.
- Formación y estudio de ayurveda: recuperación de versos relevantes con reordenación semántica para ilustrar un caso concreto con fuentes primarias en sánscrito.
- Investigación sobre verificación de afirmaciones en dominios de baja资源: el par recuperador-verificador (`e5-small` + `bge-reranker-base` + `MiniCheck-Flan-T5-Large`) sirve como banco de pruebas para medir precisión y recall de verificación sobre un corpus especializado.
- Triaje con salvaguardas: al devolver `status="HALTED"` sin razonamiento ante emergencias, el sistema puede integrarse como primera capa de filtrado en una aplicación de orientación, derivando los casos graves a atención presencial.
- Análisis asistido de fotografías de lengua: segmentación y clasificación de color como señal auxiliar en consulta, siempre con revisión humana.
- Descripción automática de imágenes clínicas: `describe_image` genera una descripción en texto plano que puede anexarse a la historia del caso para revisión posterior.
- Evaluación de pipelines RAG multilingües: el bundle permite comparar el comportamiento del mismo flujo en inglés, hindi y sánscrito sobre un dominio con vocabulario técnico muy específico.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card provienen del proyecto fuente y, según el autor, no se volvieron a ejecutar para este bundle:

| Metrica | Resultado | Notas |
|---|---|---|
| Afirmaciones respaldadas por un verso | 26,2 % | Sobre 15 casos sintéticos |
| Afirmaciones sin respaldo mostradas sin aviso | 0 | Sobre los mismos 15 casos |
| Precisión del verificador | ~74 % | Auditoría manual |
| Recall del verificador | ~50–60 % | Auditoría manual |
| Exactitud de color de lengua | 59,5 % | Fotos held-out; línea base 39,7 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de LLM en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 8,5 GB; la descarga indicada en la model card es de unos 8 GB. Con AyurParam en Q4_K_M y el resto de componentes en precisión original, el pico de memoria depende de qué componentes se carguen simultáneamente; no se proporciona una cifra de VRAM pico.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el tamaño del bundle (8,5 GB) sugiere que una GPU de 12–16 GB podría alojar los componentes por separado, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: carga mediante `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; el componente generativo está en GGUF Q4_K_M, por lo que es compatible con runtimes de GGUF (llama.cpp y derivados) si se invoca de forma aislada. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay modelos comparables directos publicados en la información disponible: se trata de un ensamblado específico de dominio (ayurveda) sin equivalente conocido en el mismo nicho. Como referencia de los componentes individuales:

| Componente | Rol en el bundle | Alternativa típica en la misma tarea |
|---|---|---|
| `bharatgenai/AyurParam` (Q4_K_M) | Generación de razonamiento | LLM generalista de dominio médico; no disponible comparación numérica |
| `MiniCheck-Flan-T5-Large` | Verificación de afirmaciones | Verificadores NLI dedicados; no disponible comparación numérica |
| `intfloat/multilingual-e5-small` | Recuperación de versos | Otros encoders multilingües pequeños; no disponible comparación numérica |
| `BAAI/bge-reranker-base` | Reordenación | Rerankers cross-encoder; no disponible comparación numérica |
| `facebook/sam2.1-hiera-tiny` | Segmentación de lengua | Segmentadores de imagen médica; no disponible comparación numérica |
| `VisionPsy2-850M` (base `Qwen3.5-0.8B`) | Descripción de imágenes | LLM de visión pequeños; no disponible comparación numérica |

## Limitaciones y advertencias

- El sistema no ha sido validado clínicamente; sus pruebas de caso usaron pacientes sintéticos (15 casos).
- No es un diagnóstico autónomo: cada salida requiere revisión y firma de un vaidya registrado.
- Las glosas en inglés de los versos son borradores escritos por IA pendientes de revisión por clínicos ayurvédicos.
- Los modelos de lengua se probaron con fotos de clínicas chinas, no con pacientes indios; la exactitud de color (59,5 %) es modesta.
- El verificador tiene recall bajo (~50–60 %): puede dejar pasar afirmaciones no respaldadas sin marcarlas.
- La licencia del corpus GRETIL es CC BY-NC-SA 4.0, por lo que el paquete completo es solo para uso no comercial.
- Las secciones de referencia de Amlapitta (`MN.Ni.51`) fueron aportadas por un usuario y sus derechos de redistribución no están establecidos; la columna "Bundled?" de `LICENCES.md` describe el repositorio fuente, no este bundle.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python arbitrario del repositorio del autor; conviene auditar `saksi/` antes de desplegar.
- No se documentan sesgos conocidos, longitud de contexto ni rendimiento en producción.
- La model card referencia rutas con el usuario `bosss1212`, distinto del ID del repositorio (`BOSSS123`); hay que verificar que los enlaces de descarga y licencia resuelven correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/BOSSS123/ayurai-saksi
- Licencias (referenciadas en la model card): https://huggingface.co/bosss1212/ayurai-saksi/blob/main/LICENCES.md
- Modelos base citados: https://huggingface.co/bharatgenai/AyurParam , https://huggingface.co/lytang/MiniCheck-Flan-T5-Large , https://huggingface.co/intfloat/multilingual-e5-small , https://huggingface.co/BAAI/bge-reranker-base , https://huggingface.co/facebook/sam2.1-hiera-tiny , https://huggingface.co/Qwen/Qwen3.5-0.8B
- Corpus GRETIL (referenciado en la model card): no se proporciona URL directa en la información disponible.
