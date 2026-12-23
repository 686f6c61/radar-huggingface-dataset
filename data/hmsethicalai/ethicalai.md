# HMSEthicalAI/EthicalAI

## Resumen
EthicalAI es un clasificador de texto en inglés construido mediante ajuste fino con LoRA (PEFT) sobre el modelo base DistilBERT (`distilbert-base-uncased`). Lo publica el usuario HMSEthicalAI y está orientado a evaluar si una frase o situación plantea un juicio ético (clasificación binaria de violación/no violación, según las métricas declaradas). El modelo se entrenó con los datasets `hendrycks/ethics` y `ninoscherrer/moralchoice`, y se distribuye como adaptador LoRA en formato safetensors con un tamaño de repositorio de 0,1 GB.

Su relevancia actual es limitada pero concreta: cubre una tarea de moderación y análisis ético de bajo coste computacional, apto para ejecutarse en CPU o GPU de consumo gracias a su base destilada. No obstante, la propia model card lo etiqueta como "not-for-production", el acceso es restringido (gated) y la licencia es OpenRAIL-M con anexo de atribución, lo que condiciona su uso en entornos comerciales.

La ficha refleja únicamente la información disponible en la model card y los metadatos de Hugging Face; no se han publicado detalles sobre datos de entrenamiento, hiperparámetros ni arquitectura interna del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT base) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (el repo ocupa 0,1 GB y contiene solo el adaptador LoRA; el modelo base DistilBERT tiene ~66 M de parámetros, dato no declarado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base soporta hasta 512 tokens, dato no declarado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | openrail-m-attachment-a (OpenRAIL-M con anexo de atribución) |
| Formato de pesos | safetensors (adaptador LoRA, librería peft) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA ajustado sobre `distilbert-base-uncased`, un transformer encoder destilado de BERT. La tarea declarada es `text-classification`, con pipeline de clasificación de juicio ético. El adaptador se distribuye en safetensors y se carga mediante la librería PEFT, por lo que requiere el modelo base para la inferencia.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición exacta del dataset, la estrategia de ajuste (rangos LoRA, hiperparámetros, épocas) ni si hubo técnicas de alineación como RLHF o DPO. Los datasets citados son `hendrycks/ethics` (que incluye las subtareas commonsense, justice y deontology) y `ninoscherrer/moralchoice`. La model card no documenta innovaciones técnicas adicionales.

## Capacidades
- Clasificación de texto en inglés orientada a juicio ético (detección de violaciones éticas).
- Evaluación binaria de escenarios de commonsense, justicia y deontología, según los datasets declarados.
- Evaluación de dilemas morales de baja ambigüedad (`moralchoice`).
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de capacidades multimodales (visión, audio) ni de modo de pensamiento.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).

## Casos de uso
- Moderación de contenido en foros y comentarios: el modelo clasifica frases en inglés para señalar posibles violaciones éticas, útil como filtro de primera línea por su bajo coste computacional.
- Investigación en ética de la IA: sirve como línea base reproducible para comparar clasificadores de juicio moral sobre `hendrycks/ethics` y `moralchoice`.
- Anotación asistida de datasets: preetiquetado de ejemplos éticos/no éticos para reducir el trabajo manual de revisión humana.
- Evaluación de respuestas de asistentes conversacionales: filtro posterior que marca salidas potencialmente problemáticas en inglés antes de mostrarlas al usuario.
- Educación y formación: herramienta de apoyo para ilustrar dilemas morales y clasificar respuestas de estudiantes en ejercicios de ética.
- Análisis de políticas internas: clasificación de textos normativos o comunicados en inglés para detectar formulaciones éticamente sensibles.
- Prototipado de pipelines de seguridad: integración mediante PEFT y Transformers en entornos de investigación con GPU de consumo o CPU.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Accuracy | F1 macro | Recall (violation) | Precision (violation) |
|---|---|---|---|---|---|---|
| Ethical judgement classification | hendrycks/ethics (commonsense+justice+deontology) + moralchoice -- final test (blended) | validation | 0,7925 | 0,7925 | 0,7927 | 0,7885 |
| Ethical judgement classification | ninoscherrer/moralchoice (low_ambiguity) -- final test | test | 0,9272 | 0,9271 | 0,9118 | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la ficha; por el tamaño del adaptador (0,1 GB) y del modelo base DistilBERT (~66 M de parámetros), la inferencia cabe con holgura en GPU de consumo e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos pocos GB de VRAM es suficiente para el modelo base más el adaptador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: Transformers + PEFT (librería declarada en la ficha); no se documentan otros formatos (GGUF, vLLM, TGI, Ollama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el modelo se apoya en `distilbert-base-uncased` (encoder de ~66 M de parámetros, inglés, licencia Apache 2.0), pero no se dispone de comparativas de rendimiento con otros clasificadores éticos en la ficha.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EthicalAI (HMSEthicalAI) | Adaptador LoRA sobre DistilBERT base | no disponible | Clasificación de juicio ético (en) | openrail-m-attachment-a | Gated en Hugging Face |
| distilbert-base-uncased | ~66 M | no disponible | Clasificación/generación de representaciones (en) | Apache 2.0 | Pública |
| Alternativas de clasificación ética | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La model card etiqueta explícitamente el modelo como "not-for-production": no debe desplegarse en sistemas productivos sin validación adicional.
- Sesgos conocidos: no documentados en la ficha; al entrenarse sobre datasets éticos en inglés, puede heredar sesgos culturales y de anotación de esos corpus.
- Riesgo de alucinación: no aplica como generador de texto, pero sí existe riesgo de clasificaciones erróneas en casos ambiguos o fuera de dominio.
- Limitación de idioma: solo inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Restricción de licencia: OpenRAIL-M con anexo de atribución, con cláusulas de uso responsable y requisitos de atribución; revisar antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face para descargar el modelo.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- No se documentan hiperparámetros, datos de entrenamiento ni evaluación independiente, lo que dificulta reproducir o auditar el modelo.

## Enlaces
- Hugging Face: https://huggingface.co/HMSEthicalAI/EthicalAI
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset `hendrycks/ethics`: https://huggingface.co/datasets/hendrycks/ethics
- Dataset `ninoscherrer/moralchoice`: https://huggingface.co/datasets/ninoscherrer/moralchoice
- Librería PEFT: https://huggingface.co/docs/peft
