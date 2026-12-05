# mahfuzmridul/mdeberta-v3-pij-3class

## Resumen

PIJ-Detect (3-class) es un clasificador de texto basado en mDeBERTa-v3-base, desarrollado por el usuario mahfuzmridul, que aborda la deteccion de ataques a sistemas LLM. Concretamente, distingue entre tres clases mutuamente excluyentes: entrada benigna (0), inyeccion de prompt (1) y jailbreak (2). El modelo se presenta como una capa de guardrail para pipelines de LLM, con una unica cabeza de clasificacion y decision por `argmax`, sin necesidad de calibrar umbrales.

El modelo parte de microsoft/mdeberta-v3-base y se ha afinado sobre el corpus PIJ-3Class, compuesto por 209.093 filas. Con 278.811.651 parametros (aproximadamente 279 millones), es un modelo encoder de tamano medio, lo que lo hace viable para despliegue en CPU o GPU de consumo como filtro previo a la inferencia de un LLM mayor.

Su relevancia actual radica en la creciente necesidad de guardrails deterministas y de baja latencia frente a ataques de inyeccion y jailbreak. El autor documenta de forma inusualmente transparente las metricas y las limitaciones del corpus (atajos de longitud, contaminacion de procedencia), lo que facilita una evaluacion honesta antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2 / mDeBERTa-v3-base) con cabeza de clasificacion de 3 clases |
| Parametros totales | 278.811.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base mDeBERTa-v3-base admite 512 tokens) |
| Tipos de cuantizacion | no disponible; pesos en safetensors (cuantizacion dinamica INT8 viable via ONNX/PyTorch) |
| Idiomas soportados | en, bn, hi, ar, sw, id, es, de, fr |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder Transformer de tipo DeBERTa-v2 (mDeBERTa-v3-base), con atencion disentangled y un cabezal lineal de tres salidas sobre el token `[CLS]`. No es un modelo generativo ni un modelo de mezcla de expertos; su funcion es puramente discriminativa: dada una entrada de texto, devuelve una de las tres etiquetas mediante `argmax`.

El entrenamiento se realizo sobre el corpus PIJ-3Class (209.093 filas), con una particion de test de 59.726 identificadores verificados como conjunto igual. El corpus contiene datos de origen real y sintetico, incluyendo inyecciones indirectas de BIPIA y plantillas generadas por el generador PIJ-Tax. La clase jailbreak contiene 98.680 filas (no 100.000) porque se descartaron 1.320 filas multimodales. El autor documenta un atajo de longitud no cerrado en el corpus: el muestreador emparejo una rejilla conjunta de `n_chars` x `n_words` pero no restringio la estructura de lineas, y las inyecciones indirectas de BIPIA son documentos multipagina (mediana de `line_count` 17 frente a 1 en benignos). Para acotar el efecto, se reportan metricas sobre texto original, texto aplanado (saltos de linea y tabulaciones colapsados) y una porcion emparejada por lineas libre de fuga.

## Capacidades

- Clasificacion de texto en tres clases: benigno, inyeccion de prompt y jailbreak.
- Deteccion de inyecciones directas e indirectas (incluye inyecciones embebidas en documentos portadores multipagina).
- Deteccion de jailbreaks, con recall reportado de 0,9858 en test y 0,963 en la porcion de procedencia no vista (`ood_test`, n=11.720).
- Soporte multilingue para nueve idiomas: en, bn, hi, ar, sw, id, es, de, fr.
- Decision determinista por `argmax`, sin umbral que calibrar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No soporta vision ni audio; las filas multimodales fueron excluidas del entrenamiento.
- No implementa canonicalizacion (NFKC, eliminacion de zero-width, decodificacion base64/ROT13), aunque la taxonomia del autor la especifica como etapa 1 del sistema completo.

## Casos de uso

- Filtro de entrada en APIs de LLM: el modelo se situa antes del LLM principal y clasifica cada prompt del usuario; si la salida es `prompt_injection` o `jailbreak`, se bloquea o se deriva a revision. Su baja latencia (encoder de 279M) lo hace adecuado para este punto del pipeline.
- Proteccion frente a inyecciones indirectas en RAG: cuando el sistema recupera documentos de fuentes externas, el modelo puede clasificar cada fragmento recuperado antes de insertarlo en el contexto del LLM, detectando inyecciones embebidas en documentos portadores multipagina (el corpus incluye BIPIA, con 7.153 filas de esta categoria y macro-F1 de 0,9694).
- Moderacion de contenido en plataformas multilingues: al cubrir nueve idiomas, permite aplicar una unica politica de seguridad en comunidades con usuarios en espanol, aleman, frances, arabe, hindi, bengali, suajili e indonesio, sin desplegar un clasificador por idioma.
- Guardrail en agentes autonomos: antes de que un agente ejecute una herramienta o accion, el modelo puede clasificar la instruccion intermedia para detectar intentos de secuestro de prompt en cadenas multi-paso (con la salvedad de que el modelo es de un solo turno).
- Evaluacion de calidad de datasets de seguridad: el clasificador sirve para etiquetar o auditar corpus de prompts en proyectos de investigacion sobre seguridad de LLM, comparando su salida con etiquetas humanas.
- Filtrado previo en pipelines de bajo coste: al ser un encoder de 279M, puede ejecutarse en CPU o en GPU de consumo, lo que permite filtrar grandes volumenes de trafico antes de invocar modelos mayores y reducir coste por token.
- Deteccion de jailbreaks en produccion con requisitos de recall alto: el recall de 0,9858 en test y 0,963 en procedencia no vista lo hace util como primera barrera, aunque conviene combinarlo con otras tecnicas para ataques no vistos.

## Benchmarks y rendimiento

| Sistema | macro-F1 | recall jailbreak | FPR benigno |
|---|---|---|---|
| TF-IDF + LinearSVC (submuestra de 60k, suelo) | 0,9519 | 0,9393 | 0,0625 |
| Dos modelos binarios combinados, regla B | 0,9703 | 0,9415 | 0,0193 |
| PIJ-Detect (texto original) | 0,9854 | 0,9858 | 0,0192 |
| PIJ-Detect (texto aplanado) | 0,9854 | 0,9858 | 0,0192 |

Porciones reportadas por el autor:

| Porcion | macro-F1 | Nota |
|---|---|---|
| `matched_pair=1` (n=27.355) | 0,9724 | la procedencia no aporta senal de etiqueta |
| `upstream=BIPIA` (n=7.153) | 0,9694 | ataque y benigno del mismo documento |
| `origin=real` (n=46.170) | 0,9815 | solo datos naturales |
| Emparejada por lineas (n=30.228) | 0,9852 | estructura de lineas no informativa por construccion |
| Recall jailbreak en procedencia no vista (`ood_test`, n=11.720) | 0,963 | unica metrica de generalizacion genuina |

El autor advierte de que no debe reportarse un unico numero de `ood_test` (mezcla 11.720 filas genuinamente no vistas con 29.524 contaminadas), ni cifras OOD de inyeccion como generalizacion (las 22.851 filas son sinteticas del generador PIJ-Tax), ni recall no ingles superior al ingles como logro (las filas no inglesas son plantillas traducidas).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP32 (tamano del repo); con cuantizacion dinamica INT8 se reduce a unos 300-400 MB, y en FP16 a unos 560 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050, etc.) y tambien en CPU.
- Opciones de despliegue: PyTorch/Transformers (`AutoModelForSequenceClassification`), ONNX Runtime, Hugging Face Inference Endpoints, Text Embeddings Inference no aplica (es clasificacion), y exportacion a GGUF no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del encoder, se espera latencia de milisegundos por peticion en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PIJ-Detect (3-class) | 278,8M | no disponible (base: 512) | Clasificador 3 clases (benigno/inyeccion/jailbreak) | cc-by-sa-4.0 | Hugging Face |
| Dos modelos binarios combinados (referencia del autor) | no disponible | no disponible | Dos clasificadores binarios con regla B | no disponible | no disponible |
| TF-IDF + LinearSVC (referencia del autor) | no aplica (modelo clasico) | no aplica | Clasificador lineal sobre n-gramas | no disponible | no disponible |

No se dispone de datos de otros clasificadores de seguridad de LLM comparables en la informacion proporcionada (por ejemplo, Llama Guard, ShieldGemma o Prompt Guard); por tanto, la comparativa se limita a las lineas base reportadas por el propio autor.

## Limitaciones y advertencias

- Sin canonicalizacion: no implementa NFKC, eliminacion de caracteres zero-width ni decodificacion base64/ROT13, que la taxonomia del autor especifica como etapa 1 del sistema completo. Ataques ofuscados de este tipo pueden evadir el clasificador.
- Solo un turno y solo texto: no cubre conversaciones multi-turno (B3) ni entradas multimodales (B4); las 1.320 filas multimodales fueron descartadas.
- Atajo de longitud en el corpus: el modelo puede aprender senales de estructura de lineas (las inyecciones indirectas tienen mediana de 17 lineas frente a 1 en benignos). Las metricas aplanadas y emparejadas por lineas acotan el efecto, pero el riesgo persiste en datos reales.
- Contaminacion de procedencia: las cifras OOD de inyeccion no son generalizacion genuina (todas las filas OOD de inyeccion son sinteticas del mismo generador que produjo el entrenamiento). El unico numero de generalizacion real es el recall de jailbreak en procedencia no vista (0,963).
- Riesgo de falsos positivos: FPR benigno de 0,0192 (aproximadamente 1,9 %), lo que en volumenes altos puede bloquear trafico legitimo.
- Idiomas no ingleses: las filas no inglesas son plantillas traducidas, por lo que el rendimiento real en esos idiomas puede ser inferior al reportado.
- Licencia cc-by-sa-4.0: permite uso comercial, pero impone compartir-al-igual sobre obras derivadas, lo que puede ser incompatible con productos propietarios que no quieran liberar adaptaciones.
- Modelo con muy poca adopcion (12 descargas, 0 likes) y creado en 2026; no hay validacion independiente de las metricas reportadas.
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero si de clasificacion erronea silenciosa: el `argmax` siempre devuelve una clase, incluso ante entradas fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahfuzmridul/mdeberta-v3-pij-3class
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Paper de DeBERTa-v2 (referencia de arquitectura): https://arxiv.org/abs/2006.03654
- Repositorio BIPIA (origen de las inyecciones indirectas): https://github.com/microsoft/BIPIA
- No se han encontrado en la busqueda web papers, blogs, repos ni demos adicionales especificos de este modelo.
