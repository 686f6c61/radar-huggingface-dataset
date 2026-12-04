# anujs/role-verifier-cuad-dates

## Resumen

role-verifier-cuad-dates es un cross-encoder de 141,9 millones de parametros especializado en una tarea muy acotada de extraccion de informacion sobre contratos: decidir si una fecha marcada en el texto corresponde a la «Agreement Date» o a la «Effective Date». Lo desarrolla el usuario anujs como publicacion de investigacion y se obtiene por fine-tuning de cross-encoder/nli-deberta-v3-small. No es un modelo generativo ni un extractor general, sino un verificador binario que recibe un par de cadenas (descripcion del campo y unos 400 caracteres de contexto contractual con el candidato marcado) y devuelve dos logits.

El interes del modelo es metodologico: aborda el problema de la abstención en extraccion de informacion juridica, es decir, la capacidad de no aceptar candidatos erroneos cuando el campo no esta presente en el contrato. Se entrena sobre el split oficial de CUAD v1 y se evalua con un protocolo de coincidencia por solapamiento sobre 102 contratos de test. Con 17 descargas y ninguna interaccion, su relevancia practica es limitada, pero sirve como referencia reproducible para comparar verificadores pequenos frente a LLMs locales de 8-9B en tareas de extraccion contractual.

La arquitectura es un transformer encoder DeBERTa-v2 en configuracion cross-encoder, con licencia CC BY 4.0 heredada de CUAD y del modelo base Apache-2.0. Su alcance queda restringido a dos campos de fecha y al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v2 (cross-encoder), fine-tuning de cross-encoder/nli-deberta-v3-small (revision fa28048) |
| Parametros totales | 141.896.450 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada descrita es de unos 400 caracteres de contexto contractual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 (pesos derivados de CUAD; modelo base Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en DeBERTa-v2: recibe el par (descripcion del campo, contexto con el candidato delimitado por comillas angulares) y produce dos logits de clasificacion, donde la etiqueta 1 indica que el candidato desempena el rol descrito. Los candidatos se generan con una expresion regular amplia de frases de fecha que incluye plantillas en blanco como `____ day of ____, 2015`, implementada en el repositorio nlu-regex (`next_v2/experiment/cuad_prep.py`).

El entrenamiento usa el split oficial de train de CUAD v1: 326 contratos separados al 80% por contrato con semilla 0, lo que da 16.768 pares con 1.000 positivos. Se emplean cuatro descripciones de entrenamiento por campo, disjuntas de las descripciones de evaluacion. La configuracion es de 2 epocas, learning rate 3e-5 y batch de 16, ejecutada en una Apple M5 Pro con backend MPS durante 2.061 segundos. No se menciona RLHF, DPO ni decodificacion especulativa; es un fine-tuning supervisado de clasificacion.

## Capacidades

- Clasificacion binaria de roles de fecha en contratos: distingue Agreement Date frente a Effective Date.
- Verificacion de candidatos preextraidos mediante expresion regular, no extraccion end-to-end.
- Manejo de plantillas de fecha incompletas o en blanco en el texto contractual.
- Procesamiento de contexto contractual corto (unos 400 caracteres por par).
- Salida de logits con umbral ajustable para calibrar el compromiso entre recall y falsos positivos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Verificacion de fechas en pipelines de revision contractual: tras una extraccion por regex de posibles fechas, el modelo filtra cuales corresponden realmente a la Agreement Date o a la Effective Date antes de pasarlas a un revisor humano.
- Calibracion de umbrales en sistemas de extraccion juridica: los logits permiten fijar un umbral (por ejemplo, t = 0.45 para falsos positivos de aproximadamente 0,10) segun la tolerancia al error del flujo de trabajo.
- Baseline de investigacion en abstención: sirve como referencia reproducible para estudiar cuando un verificador debe rechazar un candidato en lugar de aceptarlo.
- Prefiltrado barato antes de un LLM: al ser un modelo de 142M, puede descartar candidatos evidentemente erroneos y reducir el numero de llamadas a modelos mayores en un pipeline de extraccion.
- Auditoria de contratos en lote: aplicado sobre plantillas con fechas en blanco, permite localizar que contratos contienen fechas efectivas explicitas y cuales no.
- Comparacion metodologica frente a LLMs locales: util para evaluar si un modelo pequeno entrenado supera a modelos de 8-9B con extraccion de contrato completo en una tarea acotada.

## Benchmarks y rendimiento

Resultados medidos localmente sobre el test oficial de CUAD (102 contratos, coincidencia por solapamiento, umbrales elegidos en una porcion de calibracion del train). El autor advierte que no son comparables al leaderboard de CUAD, que usa 41 categorias y AUPR.

| Sistema | Recall | Falsos positivos en campos ausentes | F1 | Ambas fechas correctas |
|---|---|---|---|---|
| Reglas por palabras clave | 0.564 | 0.293 | 0.615 | 30/195 |
| GLiNER2.5-base | 0.335 | 0.756 | 0.313 | 13/195 |
| Este verificador, t = 0.01 | 0.714 | 0.691 | 0.684 | 103/195 |
| Este verificador, t = 0.45 (FP calibrados ≤ 0.10) | 0.593 | 0.228 | 0.688 | 80/195 |

Comparacion con LLMs locales (solo descripcion d1, anadida el 2026-12-01):

| Sistema | Recall | Falsos positivos en ausentes | F1 |
|---|---|---|---|
| Este verificador, t = 0.45 | 0.583 | 0.244 | 0.686 |
| qwen3.5:9b, extraccion de contrato completo (primeros 60k caracteres) | 0.681 | 0.439 | 0.679 |
| ministral-3:8b, extraccion de contrato completo | 0.650 | 0.171 | 0.677 |
| Claude Haiku 5.5 (referencia alojada), extraccion | 0.736 | 0.244 | 0.752 |

Los intervalos de confianza bootstrap se solapan entre el verificador y los LLMs locales de 8-9B, segun el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 141,9M de parametros en fp32 el peso ronda los 0,57 GB, y en fp16 unos 0,28 GB, a lo que hay que sumar memoria de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo se entreno en una Apple M5 Pro con MPS, lo que indica que corre en hardware de consumo.
- Cabe en GPU de consumo: si, incluidas GTX 1060, RTX 3060, RTX 4090 y Apple Silicon.
- Opciones de despliegue: al ser un modelo de clasificacion con safetensors, se puede servir con transformers en Python, con Text Embeddings Inference (TGI) para clasificacion o con ONNX Runtime; no se documentan integraciones con vLLM ni llama.cpp.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo duro 2.061 s en MPS, lo que sugiere inferencia por debajo de decenas de milisegundos por par en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| role-verifier-cuad-dates | 141,9M | No disponible | Clasificacion binaria de rol de fecha en contratos | CC BY 4.0 | Hugging Face |
| cross-encoder/nli-deberta-v3-small (base) | ~141M | No disponible | Inferencia de lenguaje natural (NLI) | Apache-2.0 | Hugging Face |
| GLiNER2.5-base | No disponible | No disponible | Extraccion de entidades zero-shot | No disponible | No disponible |
| qwen3.5:9b | ~9B | No disponible | LLM generativo local, extraccion completa | No disponible | Local |
| ministral-3:8b | ~8B | No disponible | LLM generativo local, extraccion completa | No disponible | Local |

En F1 sobre esta tarea, el verificador (0,686) queda practicamente empatado con qwen3.5:9b (0,679) y ministral-3:8b (0,677), y por debajo de Claude Haiku 5.5 (0,752). Su ventaja es el coste computacional: 142M frente a 8-9B parametros.

## Limitaciones y advertencias

- Cubre unicamente dos campos (Agreement Date y Effective Date); no es un extractor general de contratos.
- La abstención es debil: ningun umbral mantuvo los falsos positivos en test cerca del 10% con un recall util.
- Existe una pequena fuga en el generador de candidatos: la expresion regular de fechas se diseno en parte observando fallos del conjunto de test.
- Solo funciona en ingles y sobre contextos de unos 400 caracteres; no procesa documentos completos.
- Licencia CC BY 4.0: el uso comercial es posible con atribucion a CUAD y al autor, pero los pesos son derivados de CUAD y arrastran ese requisito de atribucion.
- Los resultados no son comparables al leaderboard oficial de CUAD (41 categorias, AUPR).
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos en la clasificacion, especialmente con umbrales bajos.
- Publicacion de investigacion con 17 descargas y 0 likes: no hay garantia de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anujs/role-verifier-cuad-dates
- Codigo y experimentos (nlu-regex): https://github.com/asadani/nlu-regex
- Informe de resultados (REPORT.md): https://github.com/asadani/nlu-regex/blob/master/next_v2/experiment/REPORT.md
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-small
- Dataset CUAD: https://huggingface.co/datasets/theatticusproject/cuad
- Paper CUAD (NeurIPS 2021 Datasets and Benchmarks): no disponible como enlace directo en la informacion proporcionada
