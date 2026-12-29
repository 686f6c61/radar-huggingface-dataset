# nancyahmed114/arabizi-sentiment-lora-nilechat2

## Resumen

`arabizi-sentiment-lora-nilechat2` es un adaptador LoRA de clasificacion de sentimientos en tres clases (negativo, neutro, positivo) para texto en arabizi egipcio, es decir, arabe dialectal egipcio escrito con caracteres latinos y digitos. Lo publica el usuario nancyahmed114 sobre el modelo base MBZUAI-Paris/Nile-Chat-4B, un modelo de 4.000 millones de parametros especializado en arabe y dialectos arabes.

El adaptador resuelve un problema concreto: el arabizi no tiene ortografia estandar ni normalizacion, y los clasificadores de sentimiento entrenados en arabe formal o en arabe escrito con alfabeto arabe rinden mal sobre el. Segun la model card, el ajuste eleva el Macro F1 de 0,810 a 0,979 y la exactitud de 0,815 a 0,978 respecto al modelo base, con un adaptador muy pequeno (repo de 0,3 GB) y entrenado en 3 epocas con LoRA (r=8, alpha=16) sobre cuantizacion 4-bit NF4.

Su relevancia practica radica en el coste: es un adaptador PEFT que se monta sobre el base ya cuantizado, por lo que se puede desplegar en GPU de consumo y reutilizar el conocimiento linguistico del modelo base en lugar de entrenar un clasificador desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only: MBZUAI-Paris/Nile-Chat-4B |
| Parametros totales | No disponible para el adaptador; el modelo base declara 4B en su identificador (MBZUAI-Paris/Nile-Chat-4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se entrenó y se documenta sobre el base en 4-bit NF4 con BitsAndBytes (bnb_4bit_quant_type='nf4', compute dtype bfloat16); no se enumeran otros formatos |
| Idiomas soportados | ar (arabe; la tarea concreta es arabizi egipcio) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Tamano del repositorio | 0,3 GB |
| Configuracion LoRA | r=8, alpha=16, target=q_proj+v_proj |
| Etiquetas | 0 = negative, 1 = neutral, 2 = positive |
| Libreria | peft (tags: peft, safetensors) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA aplicado sobre las proyecciones de consulta y valor (`q_proj`, `v_proj`) de MBZUAI-Paris/Nile-Chat-4B con rango r=8 y alpha=16, lo que reduce los parametros entrenables a una fraccion minima del modelo base. El ajuste se realizo en 3 epocas con early stopping (paciencia=3) sobre el modelo base cargado en cuantizacion 4-bit NF4 mediante BitsAndBytes, con dtype de computo bfloat16.

El desbalance de clases se abordo con muestreo ponderado por frecuencia inversa, calculado automaticamente a partir del recuento de clases del conjunto de entrenamiento. La model card no documenta el numero de tokens, la composicion del dataset, la fuente de las etiquetas ni si hubo anotacion humana o generada, y tampoco indica si se aplico RLHF o DPO (no seria esperable en un ajuste supervisado de clasificacion).

## Capacidades

- Clasificacion de sentimiento en 3 clases (negativo, neutro, positivo) de texto en arabizi egipcio (dialecto egipcio escrito en alfabeto latino con digitos para letras arabes).
- Inferencia sobre el modelo base cuantizado en 4-bit NF4 junto con el adaptador, sin necesidad de cargar el modelo base en precision completa.
- Reutilizacion del conocimiento multilingue y dialectal del base Nile-Chat-4B mediante PEFT, con un unico adaptador montable.
- Integracion con el ecosistema `transformers` + `peft` (carga en dos pasos: `AutoModelForCausalLM` + `PeftModel.from_pretrained`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Moderacion y analisis de redes sociales en Egipto: clasificar comentarios y publicaciones escritas en arabizi egipcio, donde los modelos entrenados en arabe formal fallan por la falta de normalizacion ortografica. La exactitud documentada de 0,978 en la tarea hace viable filtrar sentimiento negativo a escala.
- Monitorizacion de reputacion de marca: procesar menciones de producto en Facebook, X o TikTok escritas en transcripcion latina del egipcio para obtener un indice de sentimiento diario por clase.
- Analisis de encuestas y formularios con texto libre: convertir respuestas abiertas en arabizi a una etiqueta de sentimiento para agregar resultados sin etiquetado manual.
- Atencion al cliente: preclasificar mensajes entrantes en canales de chat para enrutar quejas (negativo) frente a consultas neutras y refuerzos positivos.
- Investigacion sociolinguistica: construir series temporales de polaridad sobre corpus de dialecto egipcio y comparar la evolucion de lexico y carga valorativa por terminologia.
- Pipeline de evaluacion de datos: usar el adaptador como filtro de calidad en conjuntos de datos arabes antes de entrenar modelos generativos, descartando o reequilibrando ejemplos por polaridad.
- Punto de partida para reajuste: al ser un adaptador LoRA pequeno, sirve como inicializacion barata para nuevas tareas de dialecto egipcio (emocion, sarcasmo, intencion) sobre el mismo base.

## Benchmarks y rendimiento

Unicos datos publicados en la model card (tarea de 3 clases, arabizi egipcio):

| Metrica | Baseline (Nile-Chat-4B) | Fine-tuned (adaptador LoRA) |
|---|---|---|
| Macro F1 | 0,810 | 0,979 |
| Accuracy | 0,815 | 0,978 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares) ni datos sobre el tamano del conjunto de evaluacion, por lo que las cifras deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4B en 4-bit NF4 ocupa del orden de 2-3 GB de pesos, mas el adaptador (repo de 0,3 GB) y el margen de activaciones y cache KV; con bfloat16 en lugar de 4-bit se situaria aproximadamente en 8-9 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 3090 y A10G son suficientes para inferencia.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas (por ejemplo RTX 3060 Ti/3070/4060 Ti 16 GB, RTX 4070) usando la cuantizacion 4-bit NF4 documentada en la model card.
- Opciones de despliegue: la documentacion solo muestra la ruta `transformers` + `peft` + BitsAndBytes. Alpha en `llama.cpp`/Ollama requiere conversion a GGUF y fusionar el adaptador (merge) con el base, algo no documentado por el autor y a validar por el usuario. vLLM exige multiplicacion de adaptadores LoRA (`--enable-lora`) y disponibilidad del arquitectura del base en vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| arabizi-sentiment-lora-nilechat2 (este) | Adaptador LoRA sobre base 4B | Adaptador de 0,3 GB sobre base 4B | No disponible | Macro F1 0,979 / Accuracy 0,978 | No disponible | Hugging Face (205 descargas, 1 like) |
| MBZUAI-Paris/Nile-Chat-4B (baseline) | Transformer decoder-only | 4B | No disponible | Macro F1 0,810 / Accuracy 0,815 | No disponible | Hugging Face |
| Otros clasificadores de arabizi | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos en la informacion proporcionada para comparar con otros clasificadores especificos de sentimiento en arabizi.

## Limitaciones y advertencias

- Es un adaptador de clasificacion, no un modelo generativo autocontenido: requiere cargar siempre el modelo base MBZUAI-Paris/Nile-Chat-4B, y las etiquetas devueltas dependen del prompt y del mapeo 0/1/2 a texto que use el usuario (la model card no prescribe la plantilla de prompt exacta).
- La model card no informa del conjunto de datos de entrenamiento, del de evaluacion ni de como se repartieron; las cifras de F1 y exactitud pueden estar sobreajustadas al dominio de entrenamiento.
- Las metricas se midieron en 4-bit NF4; el comportamiento puede variar si se ejecuta el base en otras precisiones.
- La licencia no se especifica, ni para el adaptador ni para el base. El uso comercial queda por tanto sin claridad juridica: hay que consultar la licencia de MBZUAI-Paris/Nile-Chat-4B antes de desplegar.
- Ambito de idioma muy acotado: arabizi egipcio. No hay garantias para otros dialectos arabes en transcripcion latina ni para arabe escrito con alfabeto arabe.
- Riesgo de alucinacion y falsos neutros: al ser una tarea de clasificacion sobre un modelo de lenguaje recurre a una cabeza generativa, no a una capa de clasificacion entrenada de forma especifica, por lo que puede haber salidas no conformes con el esquema de etiquetas.
- Tamano de la muestra de la metricas y posible desbalance de clases no documentados: la Macro F1 reportada no sustituye una evaluacion propia en el dominio objetivo.
- Solo 205 descargas y 1 like: ecosistema y soporte muy limitados, sin mantenimiento documentado mas alla del 2026-12-26.

## Enlaces

- Hugging Face: https://huggingface.co/nancyahmed114/arabizi-sentiment-lora-nilechat2
- Modelo base: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
