# anujs/role-verifier-cuad-dates

## Resumen

role-verifier-cuad-dates es un cross-encoder de 142 millones de parametros derivado de cross-encoder/nli-deberta-v3-small, desarrollado por el usuario anujs y publicado como version de investigacion. No es un modelo generativo ni un extractor general: es un verificador binario que decide si una fecha marcada en un contrato corresponde al campo Agreement Date o Effective Date, a partir de una descripcion del campo y unos 400 caracteres de contexto contractual con el candidato delimitado por comillas angulares.

El modelo aborda un problema muy concreto del analisis de contratos: distinguir entre la fecha de firma del acuerdo y la fecha de entrada en vigor, dos campos que suelen aparecer en el mismo documento y que los sistemas de extraccion por reglas o por LLM tienden a confundir. La propuesta es un componente ligero de desambiguacion que se combina con un generador de candidatos basado en expresiones regulares sobre frases de fecha.

Es relevante ahora por su enfoque de "abstencion" y su comparacion honesta con LLM locales de 8-9B: segun las mediciones del autor, el verificador alcanza un F1 de 0,684-0,688 en el test oficial de CUAD, en linea con modelos generativos mucho mayores, con un coste de inferencia muy inferior. La licencia es CC BY 4.0, heredada de los datos CUAD sobre los que se entrena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en DeBERTa-v3-small (transformer encoder, clasificacion de pares) |
| Parametros totales | 141.896.450 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la entrada practica es descripcion + ~400 caracteres de contexto) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Modelo base | cross-encoder/nli-deberta-v3-small (revision fa28048, Apache-2.0) |
| Dataset de entrenamiento | theatticusproject/cuad (CUAD v1) |
| Tarea | text-classification (2 clases: 1 = el candidato tiene el rol descrito) |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

Se trata de un cross-encoder: la descripcion del campo y el fragmento de contrato con el candidato marcado se procesan conjuntamente como un par de secuencias, y la cabeza de clasificacion emite dos logits (el label 1 indica que el candidato cumple el rol descrito). Al ser un cross-encoder y no un bi-encoder, no produce embeddings reutilizables: cada par requiere una pasada completa por el modelo, lo que limita su uso a verificacion puntual sobre candidatos ya generados.

El entrenamiento parte del split oficial de train de CUAD v1, dividido al 80% por contrato (326 contratos, semilla 0), lo que da 16.768 pares con solo 1.000 positivos. Se usan cuatro descripciones de entrenamiento por campo, disjuntas de las descripciones de evaluacion, con 2 epocas, learning rate 3e-5 y batch de 16, entrenado en una Apple M5 Pro (MPS) en 2.061 segundos. Los candidatos se generan con una regex amplia de frases de fecha, incluyendo plantillas en blanco del tipo "____ day of ____, 2015", implementada en el repositorio nlu-regex. No se documenta RLHF, DPO ni decodificacion especulativa; es un fine-tuning supervisado de clasificacion.

## Capacidades

- Clasificacion binaria de roles de fecha en contratos: distingue Agreement Date frente a Effective Date para un candidato dado.
- Verificacion condicionada por descripcion: acepta una descripcion en lenguaje natural del campo y comprueba si el candidato la satisface.
- Manejo de plantillas de fecha incompletas o en blanco gracias al generador de candidatos por regex.
- Integracion como etapa de verificacion en pipelines de extraccion de informacion legal.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Desambiguacion de fechas en revision de contratos: dado un candidato de fecha extraido por regex, el verificador decide si es la fecha de firma o la de entrada en vigor, reduciendo falsos positivos en el pipeline de extraccion.
- Preprocesado para revision legal asistida: se usa como filtro barato antes de enviar fragmentos a un LLM mayor, reservando el modelo generativo solo para los casos ambiguos.
- Extraccion de metadatos contractuales a escala: con 142M de parametros, se puede ejecutar sobre miles de contratos en CPU o GPU consumer para poblar bases de datos de vencimientos y vigencias.
- Control de calidad de anotaciones: verificar etiquetas de fecha en conjuntos de datos legales anotados manualmente y detectar discrepancias entre anotadores.
- Investigacion en extraccion de informacion con abstencion: sirve como linea base reproducible para estudiar umbrales de confianza y tasas de falsos positivos en campos ausentes.
- Enrutamiento en sistemas RAG legales: usar la salida del verificador para decidir si un fragmento recuperado contiene realmente el campo solicitado antes de responder.
- Evaluacion comparativa de extractores: emplear el modelo como juez binario de candidatos generados por otros sistemas (reglas, GLiNER, LLM) en experimentos de extraccion.

## Benchmarks y rendimiento

Resultados medidos localmente por el autor sobre el test oficial de CUAD (102 contratos, coincidencia por solapamiento, umbrales calibrados en una porcion del train). No son comparables al leaderboard de CUAD, que usa 41 categorias y AUPR.

| Sistema | Recall | Falsos positivos en campos ausentes | F1 | Ambas fechas correctas |
|---|---|---|---|---|
| Reglas por palabras clave | 0,564 | 0,293 | 0,615 | 30/195 |
| GLiNER2.5-base | 0,335 | 0,756 | 0,313 | 13/195 |
| GLiFormer 0.4B v1.5 | 0,213 | 0,927 | 0,204 | 6/195 |
| Este verificador, t = 0,01 | 0,714 | 0,691 | 0,684 | 103/195 |
| Este verificador, t = 0,45 (FP calibrado <= 0,10) | 0,593 | 0,228 | 0,688 | 80/195 |

Comparacion con LLM locales (medida localmente, solo descripcion d1):

| Sistema | Recall | FP en campos ausentes | F1 |
|---|---|---|---|
| Este verificador, t = 0,45 | 0,583 | 0,244 | 0,686 |
| qwen3.5:9b, extraccion de contrato completo (primeros 60k caracteres) | 0,681 | 0,439 | 0,679 |
| ministral-3:8b, extraccion de contrato completo | 0,650 | 0,171 | 0,677 |
| Claude Haiku 5.5 (referencia alojada), extraccion | 0,736 | 0,244 | 0,752 |

El autor indica que los intervalos de confianza bootstrap se solapan entre el verificador y los LLM locales de 8-9B.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,57 GB solo de pesos (142M parametros); en fp16 alrededor de 0,28 GB. Con overhead de activaciones y tokenizador, cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere A100 ni H100. Funciona en CPU sin problema para volumenes moderados.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (RTX 3060, RTX 4060, RTX 4090, integradas con suficiente memoria compartida) e incluso en Apple Silicon via MPS, como demuestra el entrenamiento en M5 Pro.
- Opciones de despliegue: transformers con AutoModelForSequenceClassification, ONNX Runtime, Hugging Face Inference Endpoints o Text Embeddings Inference en modo cross-encoder. No se documentan pesos GGUF para llama.cpp u Ollama, al ser un modelo de clasificacion y no generativo.
- Latencia y throughput: no disponibles de forma oficial; el entrenamiento completo de 2 epocas sobre 16.768 pares tardo 2.061 segundos en MPS, lo que da una idea del orden de magnitud del coste por par.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| role-verifier-cuad-dates | 142M | no disponible (~400 caracteres de contexto practico) | 0,684-0,688 | CC BY 4.0 | Hugging Face |
| GLiNER2.5-base | no disponible | no disponible | 0,313 | no disponible | Hugging Face |
| GLiFormer 0.4B v1.5 | 0,4B | no disponible | 0,204 | no disponible | Hugging Face |
| qwen3.5:9b (extraccion completa) | 9B | 60k caracteres en la prueba | 0,679 | no disponible | Local (Ollama) |
| ministral-3:8b (extraccion completa) | 8B | no disponible | 0,677 | no disponible | Local |
| Claude Haiku 5.5 (referencia alojada) | no disponible | no disponible | 0,752 | propietaria | API |

## Limitaciones y advertencias

- Cobertura restringida a dos campos: solo Agreement Date y Effective Date; no es un extractor general de contratos ni cubre las 41 categorias de CUAD.
- Abstencion debil: ningun umbral mantuvo los falsos positivos en campos ausentes cerca del 10% con un recall util; en t = 0,45 el FP es 0,228 y el recall baja a 0,593.
- Fuga en el generador de candidatos: el autor reconoce que ajusto la regex de fechas en parte observando fallos del test, lo que puede inflar ligeramente los resultados.
- Solo ingles: no se ha evaluado en contratos en castellano ni en otros idiomas.
- Riesgo de alucinacion bajo en sentido estricto (es un clasificador), pero puede producir falsos positivos sistematicos en plantillas de fecha ambiguas o incompletas.
- Licencia CC BY 4.0: permite uso comercial con atribucion obligatoria a The Atticus Project (CUAD) y al autor; los pesos son derivados de CUAD y heredan ese requisito.
- Sesgos no evaluados: no se documenta analisis de sesgo por jurisdiccion, tipo de contrato o idioma legal.
- Resultados no comparables al leaderboard oficial de CUAD; las cifras son mediciones locales del autor con protocolo propio.
- Modelo de investigacion con 31 descargas y 0 likes en el momento de la consulta: sin validacion externa ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anujs/role-verifier-cuad-dates
- Repositorio de codigo y experimentos (nlu-regex): https://github.com/asadani/nlu-regex
- Informe detallado de resultados (REPORT.md): https://github.com/asadani/nlu-regex/blob/master/next_v2/experiment/REPORT.md
- Script de preparacion de CUAD (cuad_prep.py): https://github.com/asadani/nlu-regex/blob/master/next_v2/experiment/cuad_prep.py
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-small
- Dataset CUAD: https://huggingface.co/datasets/theatticusproject/cuad
- Paper de CUAD (NeurIPS 2021 Datasets and Benchmarks): https://arxiv.org/abs/2103.06268
