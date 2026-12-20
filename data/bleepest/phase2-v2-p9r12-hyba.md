# Bleepest/phase2-v2-p9r12-hyba

## Resumen

Bleepest/phase2-v2-p9r12-hyba es un artefacto de interpretabilidad mecanística, no un modelo de lenguaje generativo. Se trata de un lector de activaciones de posición única ("single-position activation reader") desarrollado por el autor Bleepest para el Looped Lens Challenge, una competición centrada en extraer predicciones legibles de los estados internos de modelos con arquitecturas de bucle. El artefacto está construido específicamente para el modelo base thinkingmachines/Inkling-2-Mini y depende de código externo (la "Phase 2 lens code") para funcionar.

El repositorio ocupa 1,5 GB y contiene dos ficheros de pesos (vision.safetensors y text.safetensors) junto con tablas de enrutamiento de tokens, adaptadores en FP32 para CPU y tablas de limpieza de vocabulario. No incluye el backbone del modelo, datos de entrenamiento, ni estado del optimizador. Su función es leer las activaciones de Inkling-2-Mini en nueve visitas concretas (27, 29, 36, 42, 43, 44, 45, 46 y 47) y producir predicciones sobre contenido adyacente o la respuesta eventual del modelo.

La relevancia es acotada: sirve a investigadores que trabajan en interpretabilidad de modelos con bucles recurrentes y que participan en el reto mencionado. No es un modelo desplegable para generación de texto, código o visión en producción, y su licencia MIT cubre la contribución de Bleepest, no los términos del modelo base ni de las fuentes de datos citadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de activaciones sobre Inkling-2-Mini (arquitectura del backbone no disponible) |
| Parametros totales | No disponible (el repo de 1,5 GB no contiene el backbone) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los adaptadores se distribuyen en CPU FP32 y los portadores nativos en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT (contribución de Bleepest); el modelo base y las fuentes de datos conservan sus propios términos |
| Formato de pesos | safetensors (vision.safetensors y text.safetensors) |

## Arquitectura y entrenamiento

El artefacto implementa un lector de activaciones de posición única que opera en nueve visitas del modelo base Inkling-2-Mini (27, 29, 36, 42, 43, 44, 45, 46 y 47). Cada llamada utiliza únicamente la posición suministrada en esa visita. Los lectores de texto transforman el estado actual y los bloques precedentes; los lectores de imagen combinan tres lectores de activaciones por visita usando la normalización final y la cabeza de salida de Mini. Las predicciones de color y de carácter o forma pueden reservar hasta dos posiciones en el top diez.

En las nueve visitas, el adaptador NoB0 CodaRegRMS excluye b0 de sus características y sustituye el condicionamiento de primer bloque por Film(3, 1024), con un diag_h diagonal aprendido y un target_h_rms[3] por régimen. El sufijo usa stop=24 en todas las visitas. Las probabilidades logarítmicas se mezclan con DirectRegFiLM (P8R5_R2B_Pure_lr15) con mix_alpha constante de 0,20 para Direct. Los lectores de visión y las tablas de enrutamiento provienen de Bleep R4V1 (MIT) y el fichero de visión completo de R5T1-Opt, que obtuvo un 96,67% en el Dataset A. Los tensores de imagen específicos por visita omiten la visita 39.

El entrenamiento utilizó generación de prompts offline con Qwen3.5-397B-A17B y Thinking Machines Lab Inkling-2-Small (para b5_text, excluido en el reentrenamiento de la Fase 8). No se destilaron logits de profesores externos; todos los objetivos KL de subpreguntas provinieron de Inkling-2-Mini. Qwen2.5-VL-32B-Instruct actuó como profesor offline de color, sin ejecutarse en inferencia. Los prompts offline de WildSWE-v1 se extrajeron de WildChat-4.8M, SWE-smith-trajectories, self-oss-instruct-sc2-exec-filter-50k, hermes-function-calling-v1 y glaive-function-calling-v2. Fuentes adicionales citadas incluyen LVIS, COCO, COCO-Stuff, TextOCR, Open Images, CLEVR, DocVQA, UltraChat, Tulu 3, OASST, TyDi QA, FineWeb-Edu, 2WikiMultihopQA, MuSiQue, MQuAKE, PopQA, Wikidata5M, GSM8K, SVAMP, MathQA, CRUXEval, ChartQA, DROP, HotpotQA y varias versiones de Open Multilingual WordNet.

## Capacidades

- Lectura de activaciones en posiciones concretas de nueve visitas del modelo Inkling-2-Mini.
- Predicción de contenido adyacente o de la respuesta eventual del modelo base en la posición suministrada.
- Lectura de imagen mediante combinación de tres lectores de activaciones por visita con la normalización final y la cabeza de salida de Mini.
- Predicción de color y de carácter o forma, con reserva de hasta dos posiciones en el top diez.
- Carga perezosa de vision.safetensors para posiciones de imagen y text.safetensors para posiciones de texto.
- Conservación de tipos originales en portadores BF16 nativos y en tablas enteras y booleanas.
- Adaptadores en CPU FP32 y dos vectores de referencia de enrutamiento de tokens derivados de Mini.
- No es un modelo generativo: no produce texto libre, código, matemáticas ni visión de extremo a extremo por sí mismo.

## Casos de uso

- Investigación en interpretabilidad mecanística de modelos con bucles: el artefacto permite inspeccionar qué predicciones son legibles desde estados intermedios en visitas concretas, lo que ayuda a estudiar cómo evoluciona la representación interna a lo largo de las iteraciones del bucle.
- Participación en el Looped Lens Challenge: se usa junto con el código de la Fase 2 y el modelo Inkling-2-Mini para generar las lecturas que evalúa el reto, aprovechando que las visitas 27 a 47 están cubiertas.
- Auditoría de representaciones de texto: los lectores de texto que transforman el estado actual y los bloques precedentes permiten analizar qué información es linealmente accesible en una posición dada sin ejecutar generación completa.
- Análisis de representaciones multimodales: los lectores de visión combinados con la normalización final de Mini permiten estudiar qué atributos de color, carácter o forma son recuperables de las activaciones en posiciones de imagen.
- Estudio de la dinámica de enrutamiento de tokens: los dos vectores de referencia de enrutamiento derivados de Mini, normalizados para comparación con el estado de bloque suministrado, sirven para analizar cómo se seleccionan tokens en cada visita.
- Reproducción de experimentos de destilación interna: al no haberse destilado logits de profesores externos y provenir todos los objetivos KL de subpreguntas de Inkling-2-Mini, el artefacto permite reproducir pipelines de entrenamiento de lectores sin dependencias de servicios privados.
- Docencia y formación en interpretabilidad: como ejemplo práctico de cómo se construye un lector de activaciones con adaptadores específicos por visita, mezcla de probabilidades logarítmicas y tablas de enrutamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente que el fichero de visión completo de R5T1-Opt, del que este artefacto hereda el fichero de visión, obtuvo un 96,67% en el Dataset A, pero no se detallan las métricas de este artefacto concreto ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,5 GB, pero requiere cargar el backbone Inkling-2-Mini, cuyo tamaño no se especifica en la información proporcionada.
- GPU recomendadas: no disponibles. El artefacto declara adaptadores en CPU FP32 y portadores nativos BF16, lo que sugiere que la inferencia puede ejecutarse en CPU para los adaptadores, pero el backbone condiciona el requisito real.
- Cabe en GPU consumer: no disponible; depende del backbone Inkling-2-Mini.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. El artefacto se usa con el código de la Fase 2 del Looped Lens Challenge y carga perezosa de los safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros lectores de activaciones comparables ni métricas que permitan una comparación cuantitativa. El único punto de referencia citado es R5T1-Opt (96,67% en Dataset A), del que este artefacto hereda el fichero de visión, pero no se ofrecen resultados propios para contrastar.

## Limitaciones y advertencias

- No es un modelo generativo: no debe desplegarse como sustituto de un LLM en tareas de texto, código, matemáticas o visión de extremo a extremo.
- Las predicciones pueden describir contenido adyacente o la respuesta eventual del modelo; no establecen una explicación causal del razonamiento del modelo, según advierte la propia model card.
- Depende de código externo (la Phase 2 lens code) y del modelo base thinkingmachines/Inkling-2-Mini; sin ellos el artefacto no es funcional.
- El repositorio excluye el backbone, los registros de entrenamiento, las imágenes, los elementos de evaluación, el estado del optimizador y las credenciales, por lo que no es autocontenido.
- La licencia MIT cubre la contribución de Bleepest, pero el modelo base (Apache 2.0 según la model card) y las fuentes de datos citadas conservan sus propios términos; los reconocimientos identifican fuentes sin resolver cómo aplican sus términos a los parámetros aprendidos.
- Los tensores de imagen específicos por visita omiten la visita 39, lo que introduce una asimetría en la cobertura de visitas para imagen frente a texto.
- El uso de Qwen2.5-VL-32B-Instruct como profesor offline de color y de Qwen3.5-397B-A17B para generación de prompts offline implica dependencias de entrenamiento que no se ejecutan en inferencia, pero condicionan la reproducibilidad completa.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al no ser un modelo generativo, el riesgo se traslada a la interpretación de las lecturas, que pueden reflejar sesgos del modelo base.
- Soporte de idiomas: no disponible; la model card no declara idiomas soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bleepest/phase2-v2-p9r12-hyba
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Bleep R4V1: https://huggingface.co/Bleepest/phase2-v2-r4v1/tree/df8b7ab0c98df944088732cb4ee249b72f7b3337
- R5T1-Opt: https://huggingface.co/Bleepest/phase2-v2-r5t1-opt/tree/1ee0eb9c95cd1841f142f16e132fb5592ee91694
- Qwen2.5-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct
- Qwen3.5-397B-A17B: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Inkling-2-Small: https://huggingface.co/thinkingmachines/Inkling-2-Small
- WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- SWE-smith-trajectories: https://huggingface.co/datasets/SWE-bench/SWE-smith-trajectories
- self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Visual Genome: https://visualgenome.org/
- Open Images: https://storage.googleapis.com/openimages/web/factsfigures.html
- LVIS: https://www.lvisdataset.org/
- ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- DROP: https://huggingface.co/datasets/ucinlp/drop
- HotpotQA: https://hotpotqa.github.io/
- CMUdict: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- Open Dutch WordNet: https://github.com/omwn/omw-data/tree/main/wns/nld
- OpenWN-PT: https://github.com/omwn/omw-data/tree/main/wns/por
- MultiWordNet: https://github.com/omwn/omw-data/tree/main/wns/ita
- Wikidata5M (entidades): https://huggingface.co/datasets/Vijaysr4/en_wikidata_5M_entities
- Wikidata label maps: https://huggingface.co/datasets/hell0ks/wikidata-label-maps-2025-en-ko
- Wikidata descripciones: https://huggingface.co/datasets/derenrich/wikidata-en-descriptions
