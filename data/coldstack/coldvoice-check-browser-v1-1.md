# Coldstack/coldvoice-check-browser-v1.1

## Resumen

ColdVoice Check Browser v1.1 es un clasificador de texto disenado para detectar si un documento ha sido generado por inteligencia artificial. Lo desarrolla Coldstack y se distribuye como un modelo ONNX cuantizado en INT8 de 32,50 MB, destilado del modelo profesor Coldstack/coldvoice-check-large-v1.1 (395M de parametros) sobre la base de BAAI/bge-small-en-v1.5 (33M de parametros). Su proposito es ofrecer deteccion de texto sintetico ejecutable directamente en el navegador, sin enviar el texto a ningun servidor.

La relevancia del modelo reside en su perfil de despliegue: funciona con la libreria transformers.js sobre WebGPU o WebAssembly, lo que permite integrarlo en aplicaciones web con coste cero de computo en servidor y sin subir el contenido del usuario a infraestructura externa. Esto lo hace adecuado para entornos con requisitos de privacidad estrictos, como plataformas educativas o herramientas de edicion.

Arquitectonicamente es un transformer BERT pequeno (heredero de bge-small-en-v1.5) adaptado a una tarea de clasificacion binaria con una unica logit de salida, calibrada mediante escalado de temperatura. Solo soporta ingles y su ventana de contexto efectiva es de 512 tokens por pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: BAAI/bge-small-en-v1.5), cabeza de clasificacion de secuencia |
| Parametros totales | 33M (modelo base bge-small-en-v1.5); profesor de 395M usado en destilacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncacion configurada en el tokenizer) |
| Tipos de cuantizacion | INT8 (onnx/model_quantized.onnx, 32,50 MB); dtype q8 en transformers.js |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (modelo cuantizado); tokenizer compatible con transformers.js y tokenizers |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT de 33M de parametros, derivado de BAAI/bge-small-en-v1.5, al que se anade una cabeza de clasificacion de secuencia con una unica logit. Se ha obtenido mediante destilacion desde el profesor Coldstack/coldvoice-check-large-v1.1, de 395M de parametros, y posteriormente se ha cuantizado a INT8 para reducir el peso a 32,50 MB y permitir inferencia en navegador. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de mencionar conjuntos de evaluacion como ELLIPSE (ensayos de hablantes no nativos) y transcripciones de habla humana previas a 2022.

La innovacion principal no esta en la arquitectura sino en el pipeline de calibracion y despliegue: la logit se transforma con escalado de temperatura escalar (`p_ai = sigmoid(logit / 4.425)`) y se definen dos umbrales operativos (0,25 y 0,973832) que separan las categorias "parece humano", "incierto" y "senal fuerte de escritura sintetica". El modelo se evalua sobre pesos cuantizados reales, no sobre el modelo en precision completa, lo que aporta garantias sobre el comportamiento en produccion.

## Capacidades

- Clasificacion binaria de texto como humano o generado por IA, con probabilidad calibrada.
- Deteccion de textos procesados por humanizadores comerciales (10 herramientas evaluadas en el benchmark publico de diciembre de 2026).
- Deteccion especifica de salidas de StealthGPT y UndetectedGPT segun los resultados reportados.
- Inferencia en navegador mediante transformers.js con WebGPU o WebAssembly, sin subida de texto a servidores.
- Ejecucion en CPU de escritorio y en workers Node/Python con ONNX Runtime.
- Baja tasa de falsos positivos sobre textos humanos: 0,31% en el holdout general, 0,00% en transcripciones de habla y 0,20% en ensayos de no nativos.
- No soporta tool calling, agentes, vision ni audio; es exclusivamente un clasificador de texto.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Moderacion de contenido en plataformas educativas: integrado en el navegador del estudiante o del corrector, permite marcar ensayos sospechosos de generacion automatica sin que el texto salga del dispositivo, lo que reduce riesgos de privacidad y cumplimiento.
- Herramientas de edicion y escritura asistida: el modelo puede senalar parrafos con alta probabilidad de origen sintetico para que el autor los revise, usando el umbral alto (0,973832) para minimizar falsos positivos sobre escritura humana.
- Verificacion de originalidad en publicaciones: como filtro previo en flujos editoriales, clasifica articulos recibidos y deriva a revision manual solo los casos con senal fuerte, reduciendo carga operativa.
- Deteccion de granjas de contenido: en pipelines de ingesta de noticias o foros, el modelo puede puntuar lotes de documentos en CPU a aproximadamente 27 ms por documento, lo que permite procesar volumenes altos sin GPU.
- Extension de navegador o plugin de correo: al ejecutarse con WebGPU/WASM, puede incorporarse como funcionalidad cliente que avisa al usuario antes de enviar un texto sospechoso de ser generado por IA.
- Investigacion sobre deteccion de IA: su naturaleza abierta (Apache-2.0) y su tamano reducido lo hacen util como linea base reproducible en estudios de deteccion y para comparar contra detectores comerciales.
- Analisis de humanizadores: permite evaluar la eficacia de herramientas de reescritura, ya que la model card reporta tasas de deteccion del 95,5% sobre 10 humanizadores comerciales.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el holdout no visto de 5.124 documentos, evaluados con los pesos INT8 cuantizados:

| Conjunto de evaluacion | Documentos | Resultado |
|---|---|---|
| Holdout multi-dominio bloqueado (AUROC) | 4.261 | 0,99735 AUROC (96,36% balanced accuracy) |
| Tasa de falsos positivos en humanos (>= tau_high = 0,973832) | 2.236 | 0,31% (7 / 2.236) |
| Transcripciones de habla humana (pre-2022) FPR | 336 | 0,00% (0 / 336) |
| Ensayos de no nativos (ELLIPSE, pre-2022) FPR | 500 | 0,20% (1 / 500) |
| 10 humanizadores comerciales (>= 0,50) | 330 | 95,5% |
| StealthGPT (>= 0,50 / >= tau_high) | 33 | 100,0% / 69,7% estricto |
| UndetectedGPT (>= 0,50) | 33 | 90,9% |
| Latencia mediana en CPU | - | ~27 ms/documento |

Las cifras de detectores comerciales citadas como comparacion (Pangram 20,4% y GPTZero 38,6% en StealthGPT; 15,6% y 28,2% en UndetectedGPT) provienen del benchmark publico AI Humanizer Benchmark (CC-BY-4.0, ciclo de diciembre de 2026). No se han publicado resultados en benchmarks academicos estandar como MMLU o HumanEval, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM/RAM: el modelo INT8 ocupa 32,50 MB, por lo que cabe en cualquier dispositivo con unas pocas decenas de MB de memoria libre.
- GPU: no requiere GPU dedicada; funciona en CPU. En navegador puede acelerarse con WebGPU en GPUs integradas o discretas (por ejemplo, RTX 4090, Apple Silicon, iGPU modernas).
- Consumer GPU: si, cualquier GPU consumer es suficiente; de hecho, la CPU basta para la mayoria de flujos.
- Despliegue: transformers.js en navegador (WebGPU o WASM), ONNX Runtime en Python o Node, y cualquier runtime compatible con ONNX.
- Latencia: aproximadamente 27 ms por documento en CPU segun el autor; en WebGPU la latencia sera menor, aunque no se reportan cifras concretas.
- Throughput: no disponible de forma explicita, pero la latencia indicada sugiere decenas de documentos por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColdVoice Check Browser v1.1 | 33M | 512 tokens | Deteccion de texto IA, ONNX INT8 | Apache-2.0 | Hugging Face, transformers.js |
| Coldstack/coldvoice-check-large-v1.1 | 395M | no disponible | Deteccion de texto IA, modelo profesor | no disponible en la informacion | Hugging Face |
| Detectores comerciales (Pangram, GPTZero) | no disponible | no disponible | Deteccion de texto IA, API cerrada | propietaria | API de pago |

La comparacion con detectores comerciales se limita a los porcentajes de deteccion reportados en el benchmark de humanizadores; no se dispone de datos de parametros, contexto ni licencia de esos sistemas. Frente al modelo profesor, la version browser sacrifica precision en deteccion de parrafos concretos dentro de ensayos largos mixtos, segun advierte el propio autor.

## Limitaciones y advertencias

- Las salidas son senales probabilisticas de escritura, no prueba de autoria; el autor advierte explicitamente de que no deben usarse como evidencia unica en decisiones academicas, legales o laborales.
- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado ni garantizado.
- Contexto limitado a 512 tokens: los documentos mas largos se truncan, lo que puede degradar la deteccion en textos extensos o mixtos.
- Para deteccion precisa de parrafos concretos dentro de ensayos largos, el autor recomienda el modelo profesor de 395M.
- Riesgo de falsos negativos ante reescrituras o humanizadores no cubiertos por el benchmark; las cifras de deteccion de humanizadores provienen de un ciclo concreto (diciembre de 2026) y pueden variar con nuevas herramientas.
- La calibracion depende de aplicar el escalado de temperatura (division por 4.425) y los umbrales documentados; usarla sin calibrar altera la interpretacion de la probabilidad.
- No se detalla la composicion del dataset de entrenamiento, lo que dificulta auditar sesgos; los conjuntos de evaluacion incluyen textos de no nativos y habla, pero no se reportan analisis de sesgo por genero, origen o dominio.
- Licencia Apache-2.0 permite uso comercial, pero se debe consultar el archivo NOTICE para terminos de atribucion y marcas.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el modelo se creo en diciembre de 2026; la validacion externa por terceros es aun limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coldstack/coldvoice-check-browser-v1.1
- Modelo profesor: https://huggingface.co/Coldstack/coldvoice-check-large-v1.1
- Adaptador rewriter: https://huggingface.co/Coldstack/coldvoice-rewrite-v2-9b
- Sitio de ColdStack: https://coldstack.dev
- ColdVoice: https://coldstack.dev/voice
- Repositorio GitHub: https://github.com/coldstack-dev/coldstack
- Benchmark de humanizadores: https://github.com/ai-humanizer-benchmark/ai-humanizer-benchmark
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
