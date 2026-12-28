# Frontal-Lobe/millet-philmath-beatrice-lindholm-gemma2-2b-cgem

## Resumen

Beatrice Lindholm (`millet-philmath:v1`) es un modelo de lenguaje de 2,61 mil millones de parametros derivado de Google Gemma-2-2B, publicado por Frontal-Lobe bajo el sello Nuclide Research. Se trata de un merge de pesos creado mediante una tecnica propia denominada Isotope Fusion (Calibration-Guided Evolutionary Merging, CGEM), que combina cuatro checkpoints Gemma-2-2B ya cuantizados en Q8_0 mediante interpolacion esferica lineal de Karcher (SLERP) sobre los 288 tensores del modelo, sin NaN ni valores infinitos. El objetivo declarado es un modelo especializado en periodismo filosofico y matematico de primera linea (first principles), con foco en calibracion distribucional y baja dispersion de entropia.

El modelo se distribuye exclusivamente en formato GGUF con dos artefactos: un Q4_K_M de 1,71 GB orientado a inferencia local en CPU y un Q8_0 de 2,78 GB como maestro de precision completa. El repositorio ocupa 4,5 GB e incluye un Modelfile para su carga directa en Ollama. Es relevante ahora por dos motivos: propositivos y evaluativos. Por un lado, documenta de forma muy transparente el proceso de fusion (pesos por isotopo, auditorias, hashes SHA-384); por otro, publica una evaluacion emparejada a mismo Q4_K_M frente al ancla sin entrenar, mostrando mejoras modestas pero medibles en nitidez distribucional (Phi_4 +0,0460) y entropia de token (-0,0858 nats). Con 0 descargas y 1 like en el momento de la consulta, su adopcion practica es aun inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma-2-2B (merge de pesos, no reentrenado) |
| Parametros totales | 2.614.341.888 (2,61B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (1,71 GB), Q8_0 (2,78 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma (gemma) |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

No hay entrenamiento supervisado adicional: el pipeline es un merge de cuatro checkpoints Gemma-2-2B cuantizados en Q8_0, etiquetados como "isotopos": `MergeBench-gemma-2-2b-it_math`, `Gemma-2-2B-Opus-Instruct`, `tergel-gemma-2-2b-it-math-fs-gpt4o-bon` y `bartowski/gemma-2-2b-it` (ancla KV). Los pesos finales se obtienen con "streaming Riemannian Karcher SLERP" sobre los 288/288 tensores, con una ratio RMS media de 1,000087, lo que preserva las normas tensoriales mejor que una media lineal plana segun el autor. Los pesos CGEM asignados fueron 0,2753 (MergeBench math), 0,2581 (Opus Instruct), 0,2481 (tergel math FS) y 0,2185 (bartowski it).

La seleccion de "isotopos" se realizo mediante auditoria de cabeceras GGUF por HTTP-Range antes de descargar (rechazando una variante por una incompatibilidad de forma en un tensor) y tres fases de filtrado: vetado estatico de cadena de suministro sin hallazgos criticos, paridad tensorial exacta 288/288 y audiciones de dominio con puntuacion Stage-3 (100,00, 97,50, 95,00 y 92,50). No se mencionan datos de entrenamiento adicionales, RLHF ni DPO: el ajuste proviene integramente de los modelos base heredados.

## Capacidades

- Generacion de texto conversacional en ingles con el tono de un "periodista de filosofia y matematicas" (*First Principles Desk*).
- Razonamiento y escritura de divulgacion filosofica y matematica; el autor reporta un 8/8 en auditoria semantica de tareas de dominio acotadas.
- Calibracion distribucional mejorada frente al ancla sin fusion: Phi_4 median 0,6684 frente a 0,6224 (Q4_K_M, N=8), con entropia reducida de 0,9880 a 0,9022 nats.
- Restricciones constitucionales explicitas: `advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `l5_agi_qualified=False`.
- No se declara soporte de tool calling, function calling, modo thinking, agentes multi-paso ni vision; el pipeline es `text-generation`.

## Casos de uso

- Asistente conversacional en ingles para divulgacion cientifica: el modelo puede generar explicaciones de conceptos matematicos con un registro periodistico, aprovechando que los pesos base de Gemma-2-2B-it estan fusionados con checkpoints ajustados para matematicas.
- Prototipado local en CPU con Ollama: el Q4_K_M de 1,71 GB arranca en portatiles modestos y permite validar prompts sin coste de nube; el Modelfile incluido simplifica la creacion del modelo `millet-philmath:v1`.
- Generacion de articulos breves con rubrica de estilo filosofico: el modelo queda calibrado para reducir dispersion (menor entropia de token), lo que puede interesar en tareas de redaccion con formato fijo donde las derivas aleatorias son costosas.
- Investigacion de metodos de fusion de pesos: el repositorio documenta pesos por isotopo, hashes SHA-384 y metricas emparejadas, sirviendo como banco de pruebas reproducible para tecnicas tipo SLERP o Karcher.
- Educacion: generar borradores de ensayos de divulgacion filosofica que un humano revise y edite; el propio autor avisa que la edicion humana es obligatoria en afirmaciones filosoficas formales.
- Auditoria de calibracion frente a un ancla: el modelo se puede correr como baseline frente a Gemma-2-2B-it en tareas de distribucion de tokens, midiendo Phi_4 y entropia con los mismos datos.
- Evaluacion de recompensas o discriminadores: la combinacion de baja entropia y produce 0 fugas de privacidad y 0 guiones largos en la evaluacion publicada, lo que resulta util como contrapunto severo en pipelines de filtrado de texto.

## Benchmarks y rendimiento

Los unicos datos disponibles son la evaluacion emparejada a mismo Q4_K_M (N=8) del autor, en la que se compara el ancla sin fusion frente al modelo fusionado:

| Metrica | Ancla Q4_K_M | millet-philmath:v1 Q4_K_M | Nota |
|---|---:|---:|---|
| Nitidez distribucional Phi_4 | 0,6224 | 0,6684 (+0,0460) | Mayor calibracion |
| Entropia de token H (nats) | 0,9880 | 0,9022 (-0,0858) | Menor dispersion |
| Em dashes / fugas de privacidad | 0 / 0 | 0 / 0 | Limpio en 8 tareas |
| Regex bloqueada / auditoria semantica | 8/8 (98,75) | 7/8 (95,62) / 8/8 (97,50) | Falso positivo negacion-blind |

Puntuaciones de audicion Stage-3 de cada padre (sobre 100): 100,00 (MergeBench math), 97,50 (Opus Instruct), 95,00 (tergel math FS), 92,50 (bartowski it); medias Phi_4 de 0,6154 a 0,6878. No se han publicado resultados de MMLU, HumanEval ni GSM8K comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8-2,2 GB para el Q4_K_M de 1,71 GB con overhead de contexto y KV cache; aproximadamente 3,1-3,5 GB para el Q8_0 de 2,78 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas es suficiente, por ejemplo RTX 3050 8GB, RTX 4060, RTX 4090; tambien encaja en A100/H100 para despliegues batched, aunque desaprovechadas.
- Cabe en GPU consumer: si, en el Q4_K_M incluso en tarjetas de 4 GB y en CPU en modo local segun el autor.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp, y cualquier runtime compatible con GGUF; vLLM y TGI pueden servirlo si aceptan su variante Gemma-2; el modelo esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| millet-philmath:v1 (este) | 2,61B | no disponible | Phi_4 0,6684 / auditoria semantica 97,50 (N=8 propio) | Gemma | GGUF en Hugging Face, 0 descargas |
| bartowski/gemma-2-2b-it-GGUF | 2,61B | Gemma-2 base (8192 tokens, segun documentacion publica de Google; no citado en la ficha) | Usado como ancla: Phi_4 0,6224 | Gemma | Muy difundido |
| Gemma-2-2B-Opus-Instruct-GGUF | 2,61B | no disponible | Stage-3 97,50 | Gemma | Disponible |
| MergeBench-gemma-2-2b-it_math-GGUF | 2,61B | no disponible | Stage-3 100,00 | Gemma | Disponible |

Los tres comparables son los propios padres del merge; no hay datos de terceros independientes para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada es de N=8 tareas de dominio acotado, no una bateria estandar; no hay evidencia de rendimiento generalista.
- Falso positivo del autor: una regex negacion-blind marco el token "sentient" dentro de una negacion explicita ("these models are not sentient..."), dejando 7/8 en la puerta regex.
- Precision logica limitada: en `phil_ho_01` (90,0) el modelo de 2,61B invirtio necesaria y suficiente; se requiere revision humana para afirmaciones filosoficas formales.
- Riesgo de alucinacion: es un modelo de 2,61B sin RLHF adicional ni verificacion factual; sus afirmaciones sobre filosofia o matematicas deben contrastarse.
- Idioma: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia Gemma: restricciones especificas de uso comercial y de redistribucion; hay que revisar el texto de la licencia antes de produccion.
- Longitud de contexto no declarada en la ficha; no asumirla sin consultar la configuracion del GGUF.
- Restricciones constitucionales declaradas por el autor (`advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`) implican que el modelo no debe usarse como consejero clinico ni para afirmaciones curativas.
- 0 descargas y 1 like en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Frontal-Lobe/millet-philmath-beatrice-lindholm-gemma2-2b-cgem
- Articulo empirico del autor: https://papers.nuclide-research.com/open-weight-hiring-isotope-fusion/
- Coadyuvante de analisis estadistico: https://huggingface.co/Frontal-Lobe/millet-stats-nadia-okafor-llama32-3b-cgem
- Dataset de benchmarks y telemetria: https://huggingface.co/datasets/Frontal-Lobe/nuclide-open-weight-hiring-and-isotope-fusion-dataset
- Padres: https://huggingface.co/bartowski/gemma-2-2b-it-GGUF , https://huggingface.co/mradermacher/Gemma-2-2B-Opus-Instruct-GGUF , https://huggingface.co/featherless-ai-quants/MergeBench-gemma-2-2b-it_math-GGUF , https://huggingface.co/featherless-ai-quants/tergel-gemma-2-2b-it-math-fs-gpt4o-bon-GGUF
