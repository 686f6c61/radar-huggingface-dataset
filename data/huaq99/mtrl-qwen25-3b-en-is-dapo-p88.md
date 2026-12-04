# huaq99/mtrl-qwen25-3b-en-is-dapo-p88

## Resumen

mtrl-qwen25-3b-en-is-dapo-p88 es un adaptador LoRA de traduccion automatica ingles-islandes desarrollado por el usuario huaq99, construido sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Forma parte de una serie de actualizaciones incrementales (P64, P88, P96) dentro de un proyecto de investigacion sobre traduccion automatica, y se distribuye como adaptador PEFT que debe cargarse sobre el checkpoint exacto del modelo base fijado por el autor.

El modelo resuelve la tarea de traduccion de documentos multidisciplinares del ingles al islandes. Segun la model card, se evaluo sobre 198 documentos reconstruidos del proyecto WMT26, obteniendo BLEU 21,606 y chrF++ 40,831 con decodificacion voraz por segmentos. Estos son metricas de corpus, no una clasificacion humana oficial.

Su relevancia es acotada: se trata de un artefacto de investigacion con 16 descargas, sin likes, orientado a reproducir un pipeline concreto de ajuste fino con DAPO (un algoritmo de optimizacion por preferencias) sobre un modelo de 3B parametros. No es un modelo generalista ni un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | 3B en el modelo base; tamano del adaptador no disponible (repo de 0,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | ingles (en), islandes (is) |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Pipeline | translation |
| Modelo base | Qwen/Qwen2.5-3B-Instruct (revision aa8e72537993ba99e69dfaafa59ed015b17504d1) |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros con atencion causal estandar. El adaptador es de tipo LoRA, entrenado con PEFT, y modifica los pesos del modelo base sin alterar su arquitectura. La model card indica que el entrenamiento utiliza DAPO (un metodo de optimizacion de preferencias) y que el estado del optimizador y del generador de numeros aleatorios se conserva en el archivo de experimentos local del autor, lo que sugiere un proceso de entrenamiento por etapas con continuacion desde checkpoints previos (P64 hacia P88, y de ahi hacia P96).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni los hiperparametros del ajuste LoRA (rango, alpha, dropout). La evaluacion se realizo con decodificacion voraz segmento a segmento sobre 198 documentos reconstruidos del proyecto WMT26, lo que indica un enfoque orientado a traduccion de documentos completos mas que a frases aisladas.

## Capacidades

- Traduccion de texto del ingles al islandes, incluyendo documentos multidisciplinares (el proyecto se denomina "multidomain").
- Traduccion a nivel de documento con decodificacion por segmentos, segun la metodologia de evaluacion descrita.
- Hereda del modelo base Qwen2.5-3B-Instruct capacidades generales de generacion de texto, razonamiento y codigo, aunque el ajuste LoRA esta especializado en traduccion y puede degradar el rendimiento en otras tareas.
- Soporte de tool calling y function calling: no confirmado para este adaptador; disponible en el modelo base pero no verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este adaptador.
- Capacidades multilingues: limitadas a ingles e islandes segun la model card; el base soporta mas idiomas, pero el adaptador no declara cobertura adicional.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Traduccion de documentacion tecnica al islandes: el adaptador esta entrenado sobre documentos multidisciplinares del WMT26, por lo que puede emplearse para localizar manuales y guias tecnicas manteniendo terminologia consistente a nivel de segmento.
- Localizacion de contenido web y marketing: con BLEU 21,6 y chrF++ 40,8 sobre corpus de evaluacion, es adecuado para borradores que requieran revision humana posterior, no para publicacion directa.
- Investigacion en traduccion automatica de bajos recursos: sirve como punto de partida reproducible para experimentos con DAPO y LoRA sobre islandes, un idioma con pocos recursos paralelos.
- Generacion de corpus paralelos sinteticos: puede traducir grandes volumenes de texto ingles a islandes para aumentar datos de entrenamiento de otros sistemas.
- Evaluacion comparativa de metodos de ajuste: al ser parte de una serie (P64, P88, P96), permite estudiar el efecto de continuar el entrenamiento por etapas sobre la calidad de traduccion.
- Prototipado de asistentes bilingues en islandes: integrado en un pipeline de transformers con PEFT, puede servir para demos internas de atencion al cliente en islandes, siempre con supervision humana.
- Traduccion de documentacion de software open source: util para proyectos que quieran ofrecer version en islandes sin coste de traduccion profesional, aceptando la necesidad de revision.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WMT26 (198 documentos reconstruidos, en-is) | BLEU | 21,606 |
| WMT26 (198 documentos reconstruidos, en-is) | chrF++ | 40,831 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (COMET, METEOR, evaluacion humana). La model card advierte que son metricas de corpus con decodificacion voraz por segmentos y no una clasificacion humana oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en float32 ocupa aproximadamente 12 GB (3B parametros x 4 bytes), tal como se carga en el ejemplo de la model card con `torch_dtype=torch.float32`. En float16 o bfloat16 baja a unos 6 GB, mas el overhead del adaptador (repo de 0,5 GB).
- GPU recomendadas: A100, H100 o L40S para mayor throughput; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en precision completa o media.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas usando cuantizacion (por ejemplo, 4 bits con bitsandbytes) o precision media; en float32 requiere al menos 12-16 GB.
- Opciones de despliegue: transformers + PEFT (metodo oficial de la model card), vLLM (previa fusion del adaptador en el base con `merge_and_unload`), llama.cpp u Ollama (requiere conversion a GGUF tras fusionar el adaptador), TGI (tambien tras fusion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mtrl-qwen25-3b-en-is-dapo-p88 | 3B (base) + LoRA | no disponible | Traduccion en-is con DAPO | qwen-research | Hugging Face (16 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3B | no disponible | Modelo generalista multilingue | qwen-research | Hugging Face (ampliamente usado) |
| Modelos de traduccion dedicados en-is (por ejemplo, OPUS-MT) | variable (tipicamente 50M-1B) | no disponible | Traduccion neuronal supervisada | variable (MIT, CC-BY, etc.) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial. Cualquier despliegue en produccion requiere revisar los terminos de la licencia del modelo base Qwen2.5-3B-Instruct y obtener autorizacion si procede.
- Es un adaptador LoRA, no un modelo autonomo: debe cargarse sobre la revision exacta del base (aa8e72537993ba99e69dfaafa59ed015b17504d1) con PEFT; usar otra revision puede romper la reproducibilidad.
- Especializado solo en ingles-islandes: no se garantiza calidad en otras direcciones ni en otros pares de idiomas.
- Riesgo de alucinacion y de omision de contenido en traduccion de documentos largos, especialmente con decodificacion por segmentos sin contexto global.
- Metricas de evaluacion limitadas: BLEU 21,6 y chrF++ 40,8 son valores moderados; no hay evaluacion humana ni COMET publicados en la informacion disponible.
- Sin datos sobre sesgos: no se documenta la composicion del dataset ni sesgos conocidos.
- Artefacto de investigacion con muy poca traccion (16 descargas, 0 likes): no hay garantia de mantenimiento ni soporte.
- El estado del optimizador y del generador aleatorio no se distribuye en el repo (queda en el archivo local del autor), lo que limita la reproduccion exacta del entrenamiento.
- No se confirma que las capacidades del base (tool calling, agentes) se conserven tras el ajuste LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huaq99/mtrl-qwen25-3b-en-is-dapo-p88
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio transformers: https://github.com/huggingface/transformers
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales del autor.
