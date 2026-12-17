# mradermacher/Mythos-nano-heretic-i1-GGUF

## Resumen

Mythos-nano-heretic-i1-GGUF es la coleccion de cuantizaciones GGUF, generadas con imatrix por el usuario mradermacher, del modelo richardyoung/Mythos-nano-heretic. Se trata de un modelo de aproximadamente 3.086 millones de parametros (3,08 B) construido sobre la arquitectura Qwen2 y afinado para razonamiento, matematicas y generacion de codigo. La variante "heretic" es un modelo con los mecanismos de rechazo eliminados (abliterated/decensored), liberado por Richard J. Young para investigacion en seguridad de IA, red-teaming y evaluacion.

El modelo esta pensado para entornos donde se necesita un LLM pequeño, ejecutable en hardware de consumo, con capacidades de razonamiento y codigo, y sin las restricciones de rechazo habituales de los modelos alineados. Su relevancia actual radica en que permite desplegar localmente un modelo conversacional de 3 B con cuantizaciones que van desde 0,9 GB (IQ1_S) hasta aproximadamente 2,1 GB (Q4_1), lo que lo hace viable en GPUs de gama media y en CPU.

La ficha describe la coleccion GGUF publicada por mradermacher; los detalles de entrenamiento y arquitectura provienen del modelo base richardyoung/Mythos-nano-heretic, del que no se dispone de model card completa en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun tags del modelo) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,08 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (formato i1, con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien existe version estatica en mradermacher/Mythos-nano-heretic-GGUF) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atencion completa y normalizacion RMSNorm, segun los tags publicados (`qwen2`, `transformers`). El modelo base ha sido afinado por Richard J. Young para tareas de razonamiento, matematicas y codigo (`reasoning`, `math`, `code`), y posteriormente sometido a un proceso de eliminacion de rechazos ("heretic", "abliterated", "decensored") que reduce la tendencia del modelo a negarse a responder peticiones.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. La cuantizacion i1 de mradermacher utiliza ficheros imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precision, y se ofrece tambien un fichero `Mythos-nano-heretic.imatrix.gguf` (0,1 GB) para que el usuario genere sus propias cuantizaciones. El modelo base original esta sujeto a un acceso con gating (formulario de solicitud de acceso), mientras que esta coleccion GGUF se publica bajo licencia MIT.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno (`conversational`).
- Razonamiento y resolucion de problemas matematicos (tag `reasoning`, `math`).
- Generacion y asistencia de codigo (tag `code`).
- Modelo sin rechazos ("uncensored", "abliterated"): no aplica filtros de rechazo aprendidos por alineacion, lo que permite respuestas directas en contextos de investigacion y red-teaming.
- Compatible con endpoints de inferencia (`endpoints_compatible`) y con el ecosistema transformers/GGUF.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo permite estudiar comportamientos sin filtros de rechazo en un entorno controlado, evaluando como responde un modelo abliterated a prompts adversarios y comparandolo con la version alineada.
- Evaluacion academica de tecnicas de abliteration: util para cursos y trabajos que analizan el efecto de eliminar direcciones de rechazo en modelos pequeños, gracias a su tamano reducido (3 B) y su licencia MIT.
- Generacion de codigo en local: con cuantizaciones Q4_K_M (2,0 GB) o Q5_K_M, puede ejecutarse en portatiles con GPU de 4-8 GB para autocompletado y asistencia de codigo en entornos sin conexion.
- Asistencia matematica en aplicaciones educativas: el tag `math` y el entrenamiento en razonamiento lo hacen adecuado para tutoria de problemas paso a paso en ingles, siempre con supervision humana.
- Chat conversacional local en ingles: despliegue en estaciones de trabajo o servidores pequeños mediante llama.cpp u Ollama para prototipos de asistentes personales sin dependencia de la nube.
- Experimentacion con cuantizaciones de baja precision: la disponibilidad de cuantizaciones desde IQ1_S (0,9 GB) hasta Q6_K permite estudiar el compromiso calidad/tamano y validar pipelines de cuantizacion imatrix propios usando el fichero imatrix incluido.
- Integracion en pipelines de evaluacion automatizada: al ser compatible con endpoints y con el formato GGUF, puede conectarse a frameworks de evaluacion tipo lm-evaluation-harness para medir degradacion por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1 GB (IQ1_S, 0,9 GB de pesos) y aproximadamente 2,5 GB (Q6_K), sumando overhead de contexto y KV cache. Las cuantizaciones recomendadas Q4_K_M (2,0 GB) e IQ4_XS (1,8 GB) requieren del orden de 2,5-3 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente; en GPUs de datacenter (A100, H100) el modelo queda infrautilizado y solo tiene sentido para servir muchas instancias en paralelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU con llama.cpp gracias al tamano reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la version original en transformers puede servirse con vLLM o TGI si se dispone de los pesos sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mythos-nano-heretic-i1-GGUF | 3,08 B | no disponible | MIT | GGUF en HF (esta coleccion) | Base Qwen2 abliterated, solo ingles |
| Modelo base richardyoung/Mythos-nano-heretic | 3,08 B | no disponible | MIT (segun metadatos) | HF con gating | Pesos originales sin cuantizar |
| Qwen2.5-3B | 3,09 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 / Qwen License | HF, ampliamente disponible | Modelo generalista multilingue, alineado |
| Llama-3.2-3B | 3,21 B | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | HF | Multilingue, alineado, con restricciones de uso |

La comparativa con Qwen2.5-3B y Llama-3.2-3B se ofrece como referencia de categoria (modelos de aproximadamente 3 B); los datos de contexto de esos modelos provienen de su documentacion publica y no de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: al eliminar los mecanismos de rechazo, puede generar contenido inapropiado, peligroso o ilegal; el autor lo libera exclusivamente para investigacion en seguridad de IA y red-teaming, y exige un uso legal y responsable.
- Solo ingles: el modelo esta entrenado y etiquetado unicamente para ingles (`en`), por lo que el rendimiento en castellano u otros idiomas sera degradado.
- Riesgo de alucinacion: como todo LLM de 3 B, la fiabilidad factual es limitada; no debe usarse como fuente de verdad sin verificacion.
- La eliminacion de rechazos puede degradar capacidades de instruccion y coherencia en comparacion con el modelo original alineado.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, Q2_K_S) tienen calidad muy reducida, segun advierte el propio autor en la tabla de cuants; para uso practico se recomienda Q4_K_M o superior.
- El modelo base original tiene gating en Hugging Face; esta coleccion GGUF se distribuye bajo MIT, pero el uso comercial de un modelo abliterated conlleva riesgos legales y reputacionales que deben evaluarse.
- No hay datos publicados de contexto maximo, benchmarks ni rendimiento; cualquier despliegue en produccion requiere evaluacion propia.
- Licencia MIT en los metadatos de esta coleccion; conviene verificar los terminos del modelo base antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mythos-nano-heretic-i1-GGUF
- Modelo base: https://huggingface.co/richardyoung/Mythos-nano-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Mythos-nano-heretic-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Mythos-nano-heretic-i1-GGUF
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
- CV del autor del modelo base: https://cv.deepneuro.ai
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
