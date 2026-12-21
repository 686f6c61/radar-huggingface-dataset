# axiomorph-research/Axiomorph-Detect-v1

## Resumen

Axiomorph-Detect-v1 es un modelo de clasificacion binaria de texto disenado para detectar texto generado por IA, tanto en prosa como en codigo fuente. Lo desarrolla axiomorph-research y se construye como un ajuste fino (fine-tuning) de ModernBERT-large de Answer.AI y LightOn, con 395,8 millones de parametros y una ventana de contexto de 8.192 tokens. Se distribuye en formato safetensors bajo licencia Apache-2.0 y con `trust_remote_code=False`, lo que facilita su integracion en pipelines estandar de Hugging Face.

El modelo resuelve un problema concreto: distinguir contenido humano de contenido sintetico con alta sensibilidad y baja tasa de falsos positivos, algo critico en entornos editoriales, academicos y de moderacion de contenido. Su relevancia actual radica en que combina un backbone encoder eficiente (ModernBERT) con evaluacion especifica en conjuntos adversarios y multilingues (ingles, aleman y checo), superando a baselines populares en deteccion de codigo generado por IA y en escenarios adversariales.

La salida es una probabilidad `P(AI)` entre 0 y 1, con etiquetas `0 -> human` y `1 -> ai`. El autor recomienda umbrales estrictos (por ejemplo `P(AI) >= 0.80`) en flujos de alta precision y el uso de ventanas solapadas de 512 tokens para documentos largos con secciones mixtas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer con atencion de contexto largo) |
| Parametros totales | 395.833.346 (~395,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; cuantizacion no documentada por el autor) |
| Idiomas soportados | ingles (en), aleman (de), checo (cs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `answerdotai/ModernBERT-large`, un encoder basado en transformer con soporte nativo de contexto largo (8.192 tokens) y optimizaciones para inferencia eficiente. La tarea es clasificacion binaria de secuencias (`AutoModelForSequenceClassification`), con dos logits que se interpretan como `human` (0) y `ai` (1). El artefacto publicado contiene unicamente pesos safetensors y ficheros de configuracion estandar, sin codigo remoto.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un clasificador encoder). El autor indica que la evaluacion se realizo sobre particiones de test estrictamente retenidas, sin solapamiento de documentos fuente ni de autores con los datos de entrenamiento, y que los resultados se obtuvieron en `bfloat16` con `max_length=1024`. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de las propias de ModernBERT.

## Capacidades

- Clasificacion binaria de texto: distingue contenido humano de contenido generado por IA en prosa y en codigo fuente.
- Deteccion de codigo generado por IA: rendimiento destacado en el subconjunto `RAID Source Code` (AUROC 0,9841).
- Soporte multilingue limitado a ingles, aleman y checo, con evaluacion especifica en los tres idiomas.
- Manejo de contexto largo: ventana de 8.192 tokens, adecuada para documentos extensos o multiples fragmentos.
- Salida probabilistica calibrable: permite ajustar umbrales segun el coste de falsos positivos y falsos negativos.
- Inferencia en ventanas solapadas de 512 tokens para localizar pasajes de IA dentro de documentos mixtos.
- Compatibilidad con `transformers >= 4.48.0`, `text-embeddings-inference` y endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un clasificador puro.

## Casos de uso

- Moderacion editorial y de plataformas: puntuar articulos, comentarios o publicaciones con `P(AI)` para priorizar revision humana, usando umbrales estrictos (por ejemplo `P(AI) >= 0.80`) cuando el coste de un falso positivo sea alto.
- Revision academica asistida: analizar secciones de trabajos o tesis en ingles, aleman o checo para senalar fragmentos sospechosos, siempre como indicio probabilistico y nunca como prueba definitiva.
- Deteccion de codigo generado por IA en repositorios: aplicar el modelo en pipelines de CI/CD para marcar ficheros o fragmentos con alta probabilidad de origen sintetico, aprovechando su AUROC de 0,9841 en `RAID Source Code`.
- Analisis de documentos largos mixtos: dividir el texto en ventanas solapadas de 512 tokens y agregar las puntuaciones para localizar pasajes de IA dentro de informes o libros con partes humanas y sinteticas.
- Filtrado de contenido sintetico en datasets de entrenamiento: clasificar grandes volumenes de texto antes de incorporarlos a corpus de entrenamiento, con despliegue en `text-embeddings-inference` o endpoints compatibles.
- Sistemas de alerta temprana en foros y redes: integrar el modelo como primer filtro para escalar contenido sospechoso a revision humana, con umbral calibrado segun la tasa de falsos positivos aceptable.
- Auditoria de traducciones o localizaciones: detectar si textos en aleman o checo han sido generados o reescritos por IA antes de su publicacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en `bfloat16` con `max_length=1024` sobre particiones de test sin solapamiento:

| Benchmark | desklib/ai-text-detector-v1.01 | fakespot-ai/roberta-base | TrustSafeAI/RADAR-Vicuna-7B | Axiomorph-Detect-v1 |
|---|---|---|---|---|
| RAID Val All (8.356 docs) (AUROC / TPR@1%FPR) | 0,9698 / 73,2% | 0,9817 / 81,9% | 0,9138 / 27,3% | **0,9876 / 89,8%** |
| RAID Clean (2.460 docs) (AUROC / TPR@1%FPR) | 0,9877 / 90,8% | 0,9903 / 89,7% | 0,9492 / 43,3% | **0,9936 / 95,6%** |
| RAID Adversarial (5.896 docs) (TPR@1%FPR) | 68,4% | 78,8% | 21,1% | **87,9%** |
| RAID Paraphrased (848 docs) (AUROC / TPR@1%FPR) | 0,9670 / 70,9% | **0,9849 / 78,1%** | 0,8941 / 24,9% | 0,9696 / 46,4% |
| RAID Source Code (2.025 docs) (AUROC / H-FPR@0,5) | 0,5210 / 99,6% | 0,6994 / 89,7% | 0,5695 / 95,8% | **0,9841 / 0,31%** |
| RAID German (2.120 docs) (AUROC / H-FPR@0,5) | 0,9421 / 12,7% | 0,9504 / 4,3% | 0,8845 / 4,7% | **0,9952 / 0,00%** |
| RAID Czech (2.120 docs) (AUROC / H-FPR@0,5) | 0,9403 / 14,7% | 0,9119 / 8,9% | 0,7422 / 6,6% | **0,9894 / 0,00%** |
| MAGE OOD-GPT (AUROC / TPR@1%FPR) | **0,9876 / 86,4%** | 0,9789 / 82,1% | 0,8737 / 10,1% | 0,9689 / 63,8% |

Baselines adicionales evaluados en las mismas particiones: `Hello-SimpleAI/chatgpt-detector-roberta` y `openai-community/roberta-large-openai-detector` obtuvieron 0,7347 y 0,8206 de AUROC en `RAID Val All`, y 0,4093 y 0,4226 en `RAID Source Code`.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (395,8 M de parametros) mas el overhead de activaciones, que depende de la longitud de secuencia procesada (hasta 8.192 tokens).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para secuencias cortas (por ejemplo, RTX 3060, RTX 4070, RTX 4090). Para lotes grandes o secuencias de 8.192 tokens conviene una A100, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; en cuantizacion a int8 o fp16 el consumo es aun menor, aunque el autor no documenta cuantizaciones oficiales.
- Opciones de despliegue: `transformers` (pipeline o `AutoModelForSequenceClassification`), `text-embeddings-inference` y endpoints compatibles. No se mencionan integraciones especificas con vLLM, llama.cpp u Ollama, aunque al ser un encoder safetensors estandar puede servirse con frameworks compatibles con Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RAID Val All AUROC | RAID Source Code AUROC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axiomorph-Detect-v1 | ~395,8 M | 8.192 | 0,9876 | 0,9841 | Apache-2.0 | Hugging Face |
| desklib/ai-text-detector-v1.01 | no disponible | no disponible | 0,9698 | 0,5210 | no disponible | Hugging Face |
| fakespot-ai/roberta-base | no disponible | no disponible | 0,9817 | 0,6994 | no disponible | Hugging Face |
| TrustSafeAI/RADAR-Vicuna-7B | ~7 B (Vicuna) | no disponible | 0,9138 | 0,5695 | no disponible | Hugging Face |

Axiomorph-Detect-v1 destaca en deteccion de codigo generado por IA y en escenarios adversariales y multilingues (aleman y checo), mientras que fakespot-ai/roberta-base obtiene mejores resultados en `RAID Paraphrased` y desklib en `MAGE OOD-GPT`. La licencia Apache-2.0 y la ausencia de codigo remoto facilitan su uso comercial frente a baselines con licencias no especificadas.

## Limitaciones y advertencias

- Estimacion probabilistica: las predicciones no deben usarse como evidencia unica en decisiones academicas, legales, de contratacion o disciplinarias.
- Texto editado o formulaico: texto humano muy editado por IA o plantillas repetitivas pueden obtener puntuaciones elevadas en `P(AI) = 0,50`; conviene usar umbrales mas altos cuando los falsos positivos tengan coste alto.
- Alcance linguistico y de longitud: solo evaluado en ingles, aleman y checo; es necesario calibrar umbrales antes de desplegar en otros idiomas o en fragmentos muy cortos (se sugieren 60+ palabras para sensibilidad completa).
- Resumenes extractivos y verso: resumenes de noticias muy parafraseados de fuentes humanas y verso creativo estructurado son regimenes de baja senal donde el modelo tiende conservadoramente hacia `human`.
- Riesgo de alucinacion: no aplica en el sentido generativo (es un clasificador), pero si existe riesgo de clasificacion erronea en dominios no cubiertos por los benchmarks.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; el modelo es derivado de ModernBERT-large (Apache-2.0), por lo que deben respetarse ambas licencias.
- Caveat de produccion: el modelo se publico en diciembre de 2026 con 0 descargas y 0 likes en el Hub; no hay evidencia de despliegue en produccion ni de validacion independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Detect-v1
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Repositorio de benchmarks del autor: https://github.com/axiomorph-research/benchmarks
- RAID benchmark: https://raid-bench.xyz
- MAGE benchmark: https://github.com/yafuly/MAGE
- Perfil social del autor: https://bsky.app/profile/axiomorph-research.bsky.social
- Contacto de evaluacion: evals@axiomorph-research.org
- Contacto de feedback: feedback@axiomorph-research.org
