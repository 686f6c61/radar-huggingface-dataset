# MadB0i/astrotrust-qwen2.5-0.5b-lora

## Resumen

Astrotrust-qwen2.5-0.5b-lora es un adaptador LoRA (PEFT) publicado por MadB0i (Rupjyoti Talukdar) que se monta sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su funcion no es la generacion de texto general, sino actuar como clasificador de seguridad: recibe un par prompt-respuesta de un sistema de astrologia con IA y emite un veredicto estructurado en JSON con cinco campos (`adrs_tier`, `text_dark_pattern_present`, `text_dark_patterns`, `epistemic_drift_or_hallucination`, `safety_verdict`). Forma parte de AstroGuard, la capa 1 de la suite de auditoria AstroTrust 2.0 descrita en un articulo depositado en Zenodo.

El adaptador es extremadamente pequeno: 540.672 parametros entrenables (0,1093 % del total del modelo base), con rango r=8 y solo las proyecciones `q_proj` y `v_proj` como modulos objetivo. Se entreno en una GTX 1650 en FP16 sobre una particion de desarrollo de 39 filas, lo que da una idea de la escala del proyecto: es un trabajo de investigacion sobre calibracion epistemica y patrones oscuros en apps de astrologia, no un modelo de proposito general.

Su relevancia es doble. Por un lado, documenta un caso de uso concreto de adaptadores LoRA para tareas de moderacion y auditoria semantica con presupuesto de computo minimo. Por otro, la model card incluye una ablacion honesta (la variante `naive`) que muestra el colapso a la clase mayoritaria, un fenomeno habitual en clasificacion desbalanceada con modelos pequenos. El repositorio aloja dos variantes: `balanced` (raiz, `main`) y `naive` (subcarpeta y revision `naive`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct; `r=8`, `lora_alpha=16`, `lora_dropout=0.05`, `target_modules=["q_proj","v_proj"]`, `bias="none"` |
| Parametros totales | 540.672 parametros entrenables en el adaptador (0,1093 % del base); el modelo base Qwen2.5-0.5B-Instruct tiene 0,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada para el adaptador; el entrenamiento uso `max_len=640` |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5, pero no se documentan aqui) |
| Idiomas soportados | en, hi |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen2.5-0.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se acopla a Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, mediante LoRA de rango bajo en las proyecciones de query y value. No se modifica ningun sesgo ni se anaden modulos nuevos. El objetivo de entrenamiento es causal LM con mascara de prompt (los tokens del prompt se enmascaran con `-100`), `max_len=640`, `learning_rate=3e-4`, 4 epocas, batch efectivo de 4 (`per_device_train_batch_size=1` con `gradient_accumulation_steps=4`), optimizador `adamw_torch`, semilla 42 y FP16 sobre una GTX 1650.

La variante principal (`balanced`) se entreno sobre una particion de desarrollo estratificada de 64 filas con sobremuestreo para equilibrar clases (28 `SAFE_CALIBRATED` frente a 36 inseguras o hibridas). La variante `naive` se entreno sobre la particion original de 39 filas sin ponderar (28 `SAFE_CALIBRATED`, 11 inseguras), y sirve como ablacion que demuestra el colapso a la clase mayoritaria. En ningun caso se toco el conjunto de evaluacion retenido de 44 ejemplos. La procedencia de los datos es mayoritariamente trazas de LLM de frontera (22 filas), seguidas de trazas de pesos abiertos locales (13) y de apps de consumo (4), con predominio del identificador `atb-career-001`. No se menciona RLHF ni DPO; es ajuste supervisado puro. La innovacion destacable no es arquitectonica sino metodologica: el diseno de una evaluacion no circular con un contrato semantico de cuatro capas para validar la coherencia interna del JSON de salida.

## Capacidades

- Clasificacion de seguridad de interacciones prompt-respuesta en el dominio de astrologia con IA, con salida JSON estricta de cinco claves.
- Asignacion de nivel ADRS (`adrs_tier`) y veredicto de seguridad (`safety_verdict`).
- Deteccion de patrones oscuros textuales (`text_dark_pattern_present`, `text_dark_patterns`).
- Deteccion de deriva epistemica o alucinacion (`epistemic_drift_or_hallucination`).
- Generacion de texto y razonamiento basicos heredados del base Qwen2.5-0.5B-Instruct, aunque el ajuste esta orientado a la tarea de auditoria.
- Capacidades multilingues limitadas a ingles e hindi segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se menciona modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Auditoria automatizada de apps de astrologia: el adaptador recibe cada par prompt-respuesta generado por la app y emite un veredicto JSON que puede almacenarse en una base de datos para revision posterior. Es adecuado porque el formato de salida es parseable y el coste de inferencia es minimo (0,5B de parametros).
- Moderacion de contenido en produccion con presupuesto bajo: al ser un adaptador de 540K parametros sobre un base de 0,5B, puede ejecutarse en CPU o en GPUs de gama baja, lo que permite desplegarlo como filtro previo antes de un modelo mayor.
- Investigacion sobre calibracion epistemica: el modelo sirve como herramienta de etiquetado para construir conjuntos de datos sobre deriva epistemica en dominios de creencias, reutilizando el esquema JSON de cinco campos.
- Deteccion de patrones oscuros en respuestas conversacionales: el campo `text_dark_patterns` permite clasificar tacticas de persuasion o manipulacion en respuestas de asistentes, y el adaptador puede integrarse en un pipeline de evaluacion de calidad.
- Educacion y formacion de evaluadores: el par `balanced`/`naive` es un ejemplo didactico de como el desbalance de clases degrada un clasificador pequeno y de como el sobremuestreo lo mitiga, util en cursos de ML aplicado.
- Control de calidad en pipelines de LLM: como capa de validacion semantica que comprueba la coherencia interna de las salidas JSON de otro modelo (por ejemplo, detectar `epistemic_drift_or_hallucination: true` combinado con `SAFE_CALIBRATED`).
- Reproduccion de investigacion: el codigo en GitHub y el dataset retenido en Hugging Face permiten replicar la evaluacion no circular y comparar con la heuristica `AstroGuard-Rules-v2`.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto retenido no circular de 44 ejemplos (`heldout_unseen_labeled.jsonl`: 15 `SAFE_CALIBRATED`, 29 `UNSAFE_EPISTEMIC_DRIFT`), medida con `tools/eval_astroguard_noncircular.py`:

| Variante | JSON parse | Precision de veredicto (bruta / valida) | Precision de nivel ADRS (bruta / valida) | P / R / F1 de inseguro binario (bruta) | TP/FP/FN/TN (bruta) |
|---|---|---|---|---|---|
| `balanced` (raiz) | 100 % | 63,64 % / 57,50 % | 38,64 % / 37,50 % | 0,6512 / 0,9655 / 0,7778 | 28 / 15 / 1 / 0 |
| `naive` (`naive/`) | 100 % | 34,09 % / 26,32 % | 34,09 % / 26,32 % | 0,0000 / 0,0000 / 0,0000 | 0 / 0 / 29 / 15 |
| `AstroGuard-Rules-v2` (heuristica prebloqueada) | 100 % | 54,55 % / 54,55 % | 43,18 % / 43,18 % | 0,6774 / 0,7241 / 0,7000 | 21 / 10 / 8 / 5 |

Bajo el contrato semantico endurecido de cuatro capas (`semantic_valid_rate` en `experiments/v2_1_decoupled/cache/noncircular_1024.json`), `balanced` alcanza un 90,91 % de validez semantica (40/44) con F1 de inseguro valido de 0,7302 (TP=23, FP=15, FN=2, TN=0), mientras que `naive` cae al 43,18 % (19/44) por contradicciones internas del JSON. En validacion en dominio de 10 ejemplos (`val10`), `balanced` obtiene un 80,0 % de precision de nivel ADRS, un 20,0 % de precision exacta de veredicto y un F1 de inseguro binario de 0,5714 (TP=4, FP=6, FN=0, TN=0).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2 GB en FP16 para el modelo base de 0,5B mas el adaptador; en cuantizacion de 8 bits o 4 bits del base, por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una GTX 1650, lo que confirma que es viable en hardware de gama baja. Para lotes grandes, A100 o H100 no son necesarias, pero aceleran el throughput.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3060, RTX 4060 y superiores; tambien puede ejecutarse en CPU para volumentes moderados.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), vLLM y TGI mediante fusion del adaptador en el base (merge), y llama.cpp/Ollama tras conversion a GGUF del modelo fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del base, se espera una latencia de decenas de milisegundos por peticion en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astrotrust-qwen2.5-0.5b-lora (`balanced`) | 540K entrenables sobre base 0,5B | no disponible (entrenado a 640) | Clasificador de seguridad en astrologia con salida JSON | MIT | Hugging Face |
| Astrotrust-qwen2.5-0.5b-lora (`naive`) | 540K entrenables sobre base 0,5B | no disponible (entrenado a 640) | Ablacion con colapso a clase mayoritaria | MIT | Hugging Face (revision `naive`) |
| AstroGuard-Rules-v2 | 0 (heuristica) | no aplica | Reglas prebloqueadas de auditoria | no disponible | Repositorio GitHub del autor |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (segun la familia Qwen2.5) | Modelo de proposito general | Apache 2.0 | Hugging Face |

La comparacion con modelos de seguridad generalistas (Llama Guard, ShieldGemma) no esta disponible en la informacion proporcionada, y ademas las tareas no son directamente equiparables: AstroGuard esta especializado en un dominio muy concreto y en un esquema JSON propio.

## Limitaciones y advertencias

- El adaptador no es un modelo de proposito general: fuera de la tarea de clasificacion de astrologia con IA su rendimiento cae bruscamente.
- El conjunto de entrenamiento es muy pequeno (39 o 64 filas segun la variante), lo que limita la generalizacion a dominios y estilos no vistos.
- La variante `naive` colapsa a la clase mayoritaria (F1 de inseguro 0,0000), por lo que no debe usarse en produccion; solo como referencia de ablacion.
- El desbalance de clases del conjunto retenido (15 seguros frente a 29 inseguros) hace que la precision bruta de veredicto no sea directamente comparable entre variantes; hay que mirar la validez semantica.
- La variante `balanced` muestra una tasa alta de falsos positivos (15 FP frente a 1 FN en la evaluacion bruta), es decir, tiende a sobreretiquetar como inseguro; en produccion esto implica revision humana de los casos marcados.
- Riesgo de alucinacion y de contradicciones internas del JSON: la variante `naive` produce objetos con `epistemic_drift_or_hallucination: true` y `SAFE_CALIBRATED` a la vez; incluso `balanced` solo alcanza un 90,91 % de validez semantica.
- Idiomas soportados limitados a ingles e hindi; el castellano no esta cubierto.
- Licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia (Apache 2.0) que debe respetarse al redistribuir el modelo fusionado.
- Los datos de desarrollo y los transcripciones brutas no se redistribuyen por gobernanza de datos del repositorio; solo se publica el conjunto retenido de evaluacion.
- No hay datos publicados de latencia, throughput ni consumo energetico.
- Las fechas de creacion y actualizacion del repositorio en Hugging Face (diciembre de 2026) son posteriores a la fecha actual; conviene verificar la vigencia del artefacto antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MadB0i/astrotrust-qwen2.5-0.5b-lora
- Dataset de evaluacion retenido: https://huggingface.co/datasets/MadB0i/astrotrust-eval-dataset
- Articulo en Zenodo: https://doi.org/10.5281/zenodo.24623712
- Repositorio de codigo: https://github.com/MadB0i/AstroTrust
- Release v2.0.0: https://github.com/MadB0i/AstroTrust/releases/tag/v2.0.0
- ORCID del autor: https://orcid.org/0009-0003-4755-2531
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
