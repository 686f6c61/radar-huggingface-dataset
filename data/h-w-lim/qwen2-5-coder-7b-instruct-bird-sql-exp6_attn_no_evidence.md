# h-w-lim/qwen2.5-coder-7b-instruct-bird-sql-exp6_attn_no_evidence

## Resumen

Este repositorio contiene un adaptador LoRA, no un modelo completo, entrenado sobre `unsloth/Qwen2.5-Coder-7B-Instruct` mediante SFT (supervised fine-tuning) con la libreria Unsloth y el ecosistema TRL/PEFT. El identificador del repositorio (`...bird-sql-exp6_attn_no_evidence`) sugiere un experimento de ajuste fino orientado a la generacion de SQL sobre el benchmark BIRD, concretamente una variante de atencion sin evidencia adicional, aunque el autor no documenta esta hipotesis en la model card. El modelo base Qwen2.5-Coder-7B-Instruct es un transformer denso de 7.620 millones de parametros desarrollado por Alibaba Qwen, especializado en codigo y con una ventana de contexto nativa de 32.768 tokens ampliable a 131.072.

El interes de esta publicacion es limitado como artefacto de produccion: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, publicado el 13 de diciembre de 2026, con una model card que es la plantilla por defecto de Hugging Face sin rellenar (todos los campos aparecen como "More Information Needed"). El repositorio ocupa 0,1 GB, coherente con un adaptador LoRA de rango bajo y no con pesos completos en precision completa.

La relevancia practica reside en el modelo base subyacente, Qwen2.5-Coder-7B-Instruct, que es un referente abierto para tareas de generacion de codigo y SQL. Cualquier evaluacion de este adaptador debe hacerse contra ese punto de partida y con la cautela de que no hay datos de entrenamiento, hiperparametros ni resultados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) con adaptador LoRA sobre atencion; el adaptador se aplica sobre el modelo base |
| Parametros totales | 7.620 millones en el modelo base; el adaptador LoRA ocupa 0,1 GB (rango y alpha no disponibles) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-Coder-7B-Instruct; extension a 131.072 tokens mediante RoPE scaling (no verificado para este adaptador) |
| Tipos de cuantizacion | No disponible en el repositorio; el modelo base admite GPTQ, AWQ, GGUF (Q2 a Q8) y bitsandbytes (4 y 8 bits) en sus releases oficiales |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen2.5 declara soporte para mas de 29 idiomas, con enfasis en ingles y chino |
| Licencia | No disponible en el repositorio; el modelo base Qwen2.5-Coder-7B-Instruct se distribuye bajo Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |
| Libreria | PEFT 0.22.0, entrenado con Unsloth y TRL |
| Tipo de ajuste | SFT (supervised fine-tuning) con LoRA |
| Modelo base | unsloth/Qwen2.5-Coder-7B-Instruct |
| Fecha de publicacion | 2026-12-13 |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE. El modelo base incorpora atencion con query/key/value bias y fue preentrenado por Alibaba Qwen sobre un corpus de codigo y texto de gran escala (el informe tecnico de Qwen2.5-Coder reporta 5,5 billones de tokens de entrenamiento en la variante 7B, aunque este dato corresponde al modelo base y no al adaptador). Posteriormente se alineo mediante SFT y optimizacion por preferencias.

Sobre esa base, este repositorio aplica un ajuste LoRA con la libreria Unsloth, que implementa kernels Triton optimizados para reducir el consumo de memoria y acelerar el entrenamiento de adaptadores de bajo rango. El nombre del experimento (`exp6_attn_no_evidence`) apunta a una ablacion centrada en la atencion del modelo y en la ausencia de evidencia esquematica como contexto de entrada, tipico de pipelines Text-to-SQL sobre BIRD. No obstante, la model card no documenta el dataset de entrenamiento, el numero de pasos, el rango del adaptador, la tasa de aprendizaje ni si se congelaron capas. Tampoco hay informacion sobre el preprocesado ni sobre la composicion del corpus.

La unica innovacion tecnica verificable es el uso de Unsloth para el entrenamiento eficiente del adaptador. No hay evidencia de decodificacion especulativa, atencion lineal ni mecanismos hibridos.

## Capacidades

- Generacion de texto y codigo en lenguajes de programacion convencionales, heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Generacion de consultas SQL, presumiblemente especializada hacia el esquema del benchmark BIRD segun el nombre del experimento (no confirmado por el autor).
- Razonamiento multi-paso sobre esquemas de bases de datos, limitado por la ventana de contexto del modelo base.
- Soporte de tool calling y function calling heredado de Qwen2.5-Coder-Instruct, sujeto a que el ajuste LoRA no haya degradado esta capacidad (no verificado).
- Capacidades conversacionales multi-turno del modelo base, con plantilla de chat Qwen.
- Capacidades multilingues del modelo base (mas de 29 idiomas declarados por Qwen), aunque el ajuste puede haber sesgado la distribucion hacia ingles tecnico.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido con etiquetas think en este adaptador.

## Casos de uso

- Evaluacion de investigacion en Text-to-SQL: cargar el adaptador sobre Qwen2.5-Coder-7B-Instruct y medir su ejecucion exacta sobre el split de validacion de BIRD, comparando contra el modelo base sin adaptador para aislar el efecto del ajuste LoRA.
- Reproduccion de ablaciones: el nombre del experimento indica una variante sin evidencia; util para estudiar como afecta la presencia de evidencia esquematica al rendimiento en generacion de SQL.
- Generacion asistida de consultas en entornos de analitica internos: con el esquema de la base de datos en el prompt, el modelo puede producir consultas SQL para exploracion de datos, siempre con revision humana.
- Prototipado de asistentes de BI: integrado en un pipeline que inyecte el DDL de las tablas en el contexto de 32.768 tokens del modelo base, puede traducir preguntas en lenguaje natural a SQL para dashboards internos.
- Fine-tuning incremental: al ser un adaptador PEFT, sirve como punto de partida para experimentos posteriores con merges de adaptadores o nuevos ciclos de SFT sobre dominios SQL especificos.
- Docencia e investigacion sobre PEFT: el repositorio ilustra el flujo Unsloth + TRL + PEFT para ajustar modelos de codigo de 7B en hardware modesto, util como material de referencia en cursos de fine-tuning.
- No recomendado para produccion directa sin evaluacion previa: la ausencia de benchmarks, licencia declarada y documentacion impide certificar su comportamiento fuera del laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de ejecucion exacta en BIRD, ni MMLU, HumanEval o GSM8K para el adaptador. Tampoco se aportan comparaciones contra el modelo base sin ajustar.

## Requisitos de hardware

- VRAM para inferencia del adaptador solo: despreciable (0,1 GB en disco); el coste real lo determina el modelo base.
- Modelo base en BF16/FP16: aproximadamente 15,2 GB de VRAM para los pesos, mas overhead de activaciones y cache KV; se recomienda entre 18 y 24 GB para contexto moderado.
- Cuantizacion 8 bits (bitsandbytes o GPTQ/AWQ): en torno a 8 GB de VRAM; cabe en RTX 3090, RTX 4080, RTX 4090 y A10G.
- Cuantizacion 4 bits (bitsandbytes NF4 o GGUF Q4_K_M): en torno a 4,5 a 5,5 GB de VRAM; cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB y GPUs consumer de gama media.
- GPU recomendadas para produccion: A100 40/80 GB, H100 80 GB o L40S para servir en BF16 con contexto largo; RTX 4090 para desarrollo y evaluacion.
- Despliegue: vLLM y TGI no cargan adaptadores LoRA de forma nativa en todos los casos, pero vLLM soporta adaptadores dinamicos; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base (`merge_and_unload`) y exportar a GGUF. Para investigacion, transformers + PEFT es la via directa.
- Latencia y throughput: no disponibles para este adaptador; en el modelo base 7B en BF16 sobre A100 se suele observar un throughput del orden de miles de tokens por segundo con batching, y decenas de tokens por segundo en GPUs consumer, pero son cifras orientativas del modelo base, no medidas sobre este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-Coder-7B-Instruct) | 7,62 B (base) + LoRA | 32.768 tokens (base) | SQL / BIRD (inferido) | No disponible (base Apache 2.0) | Repositorio con 0 descargas |
| Qwen2.5-Coder-7B-Instruct (base) | 7,62 B | 32.768 tokens, extensible a 131.072 | Codigo general | Apache 2.0 | Ampliamente distribuido, cuantizaciones oficiales |
| CodeLlama-7B-Instruct | 6,74 B | 16.384 tokens | Codigo general | Llama 2 Community License | Disponible en Meta y Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7 B (2,4 B activos, MoE) | 128.000 tokens | Codigo y matematicas | DeepSeek License | Disponible en Hugging Face |

La comparacion directa mas justa es contra el propio modelo base sin adaptador, ya que el adaptador no publica metricas propias. Frente a CodeLlama-7B-Instruct, el modelo base Qwen2.5-Coder-7B-Instruct suele obtener mejores resultados en benchmarks de codigo segun el informe tecnico de Qwen, aunque no se dispone de comparaciones especificas para este checkpoint.

## Limitaciones y advertencias

- Model card sin rellenar: todos los campos de documentacion estan como "More Information Needed"; no hay informacion sobre datos, hiperparametros ni evaluacion.
- Licencia no declarada en el repositorio: aunque el modelo base es Apache 2.0, la ausencia de licencia explicita en el adaptador genera incertidumbre legal para uso comercial.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion independiente.
- Riesgo de sobreajuste al esquema de BIRD: si el ajuste se hizo sobre un unico benchmark, el adaptador puede degradarse en esquemas SQL fuera de esa distribucion.
- Riesgo de alucinacion de tablas y columnas: comun en modelos Text-to-SQL; requiere validacion sintactica y de ejecucion antes de usar las consultas generadas.
- Idiomas no declarados: el sesgo hacia ingles tecnico del corpus SQL puede reducir el rendimiento en prompts en castellano.
- El adaptador no incluye los pesos del modelo base; es necesario descargar `unsloth/Qwen2.5-Coder-7B-Instruct` por separado y aplicar el merge o cargar via PEFT.
- Sin informacion sobre sesgos: no se documentan evaluaciones de sesgo ni de robustez adversarial.
- Fecha de creacion futura respecto a la mayoria de releases publicos (2026-12-13): conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/h-w-lim/qwen2.5-coder-7b-instruct-bird-sql-exp6_attn_no_evidence
- Modelo base en Unsloth: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct
- Modelo base oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Informe tecnico de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Benchmark BIRD (Text-to-SQL): https://bird-bench.github.io/
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto climatico citada en la model card: https://mlco2.github.io/impact
- Referencia Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
