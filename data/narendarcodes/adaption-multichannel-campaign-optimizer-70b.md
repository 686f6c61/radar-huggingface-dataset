# narendarcodes/adaption-multichannel-campaign-optimizer-70b

## Resumen

Adaption Multichannel Campaign Optimizer 70B es un adaptador LoRA publicado por el usuario narendarcodes sobre el modelo base `meta-llama/Llama-3.3-70B-Instruct`, entrenado mediante la plataforma AutoScientist de Adaption Labs. Su objetivo es resolver un problema concreto de analitica de marketing: dado un cuadro de metricas de campanas (gasto, ingresos, impresiones, clics, conversiones), el modelo razona sobre los datos y emite decisiones de optimizacion fundamentadas, como reasignar presupuesto, evaluar la significancia estadistica de un test A/B, diagnosticar fugas en un embudo o recomendar desplazamientos de inversion entre canales.

El modelo no se presenta como un LLM de proposito general, sino como un especialista de dominio afinado con SFT y LoRA de rango 64 sobre todos los modulos lineales del 70B. La propuesta tecnica clave es la trazabilidad: el autor declara haber configurado cadenas de razonamiento estructuradas y restricciones de validacion ("blueprints") para que el modelo extraiga variables, declare la formula objetivo, muestre el calculo paso a paso y, si faltan datos, se abstenga en lugar de inventar metricas.

Es relevante ahora porque el repositorio es muy reciente (creado en julio de 2026, actualizado en diciembre de 2026) y porque ejemplifica un patron de despliegue cada vez mas comun: adaptadores pequenos (3,3 GB de repo) sobre modelos base grandes, con evaluacion automatizada declarada por el autor, aunque con muy poca traccion publica (16 descargas, 1 like) y sin benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 70B en el modelo base; reparto exacto del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.3 70B Instruct soporta contexto largo, pero el autor no lo declara) |
| Tipos de cuantizacion | No disponible (repo distribuido en safetensors; compatible con cuantizacion posterior del base, no declarada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), libreria `peft` |
| Modelo base | `meta-llama/Llama-3.3-70B-Instruct` |
| Metodo de entrenamiento | SFT con LoRA (r=64, alpha=128, dropout 0, target modules all-linear) |
| Dataset | `narendarcodes/adaption-multichannel-campaign-optimizer-dataset` (776 filas de entrenamiento tras limpieza de 1.072 generadas) |
| Tamano del repositorio | 3,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Llama 3.3 70B Instruct, una arquitectura transformer decoder-only. El entrenamiento se realizo con SFT y LoRA de rango 64 y alpha 128, dropout 0, aplicado a todos los modulos lineales (`q_proj`, `v_proj`, `k_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Los hiperparametros declarados son 3 epocas, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y max grad norm 1,0.

El autor declara que el pipeline se ejecuto en la plataforma AutoScientist de Adaption Labs, con un pipeline de datos adaptativo que elevo la puntuacion de calidad del dataset de 8,0 (grado B) a 9,6 (grado A), un 20,0% de mejora. Se aplicaron deduplicacion semantica y reformulacion de prompts para diversificar los formatos de informe de campana, cadenas de razonamiento estructuradas para mitigar alucinaciones y "blueprints" de validacion que fuerzan la extraccion de variables, la declaracion explicita de formulas (por ejemplo, ROAS = ingresos / gasto), el calculo secuencial y la decision final basada en el resultado. No se declara uso de RLHF ni DPO, ni el numero de tokens consumidos durante el entrenamiento.

## Capacidades

- Generacion de texto en ingles orientada a analisis de datos tabulares de marketing.
- Reasignacion compuesta de presupuesto: ordenar campanas por ROAS, identificar cual recortar y cual escalar, y justificar la decision.
- Evaluacion de significancia estadistica en tests A/B a partir de metricas de grupo de test y control.
- Diagnostico de fugas en embudos de conversion de varias etapas, con calculo del porcentaje de abandono por etapa.
- Analisis de atribucion entre canales: calculo de ROAS por canal y recomendacion de desplazamientos de presupuesto.
- Abstencion inteligente: rechazar la respuesta cuando la tabla carece de datos suficientes, en lugar de fabricar valores.
- Razonamiento paso a paso con extraccion previa de variables y verificacion cruzada antes de concluir.
- No se declara soporte de tool calling ni function calling.
- No se declara modo de agente ni razonamiento multi-paso mas alla de la cadena de calculo explicita.
- No se declara soporte de vision ni audio.
- Multilingue: solo ingles, segun el campo `language` de la model card.

## Casos de uso

- Reasignacion de presupuesto entre campanas: el modelo recibe una tabla con gasto, ingresos, impresiones, clics y conversiones de varias campanas y devuelve un ranking por ROAS con recomendacion de recorte y escalado. Es adecuado porque el entrenamiento se construyo especificamente sobre tareas de reasignacion compuesta con cadenas de calculo verificadas.
- Revision de resultados de tests A/B: se le entregan metricas de test y control y decide si el lift observado es estadisticamente significativo o ruido, mostrando el calculo intermedio para que un analista pueda auditarlo.
- Auditoria de embudos de conversion: con una tabla de cinco etapas, identifica la etapa con mayor fuga y calcula el porcentaje de abandono, lo que permite priorizar mejoras de producto o de creatividad.
- Atribucion entre canales de pago: calcula ROAS por canal a partir de datos de gasto multicanal y propone desplazamientos de inversion, util para equipos de performance marketing que consolidan informes semanales.
- Asistente de analisis para informes de agencia: integrado en una interfaz conversacional, un gestor de cuentas pega el export de la plataforma de anuncios y obtiene un diagnostico explicado, reduciendo el tiempo de preparacion de informes.
- Salvaguarda frente a metricas inventadas: al incorporar abstencion explicita, puede colocarse delante de un pipeline de reporting para que, cuando falte una columna critica, devuelva una negativa en vez de una cifra fabricada, evitando decisiones basadas en datos falsos.
- Formacion interna de equipos de marketing: sirve como tutor que muestra la formula y los pasos de calculo antes de la conclusion, lo que hace visible el razonamiento detras de una recomendacion de presupuesto.

## Benchmarks y rendimiento

La model card unicamente publica una evaluacion interna de preferencia automatizada, sin cifras de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Conjunto de evaluacion | Modelo base | Modelo adaptado |
|---|---|---|
| Sobre el dataset del autor | 18% | 83% |
| Categoria cruzada (held-out) | 23% | 77% |

No se han publicado resultados de benchmarks estandar en la informacion disponible, ni detalles del protocolo de evaluacion (tamano de muestra, metricas exactas, configuracion de decodificacion).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 70B en precision completa requiere del orden de 140 GB, muy por encima de una GPU de consumo; el repositorio solo contiene los pesos del adaptador (3,3 GB), por lo que es obligatorio cargar tambien el modelo base.
- GPU recomendadas: no declaradas por el autor. El despliegue practico de un base de 70B exige configuraciones multi-GPU de centro de datos (por ejemplo, A100 o H100 en configuraciones de 80 GB) o cuantizacion agresiva.
- GPU de consumo: no cabe en GPU de consumo en precision nativa; solo seria viable mediante cuantizacion del modelo base a 4 bits o inferior, opcion que el autor no documenta ni valida para este adaptador.
- Opciones de despliegue: la model card solo documenta carga con `transformers` y `peft`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Para servidores de inferencia seria necesario fusionar el adaptador con el modelo base o usar el soporte de adaptadores LoRA del motor, sin garantia declarada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay alternativas directamente comparables documentadas en la informacion proporcionada: se trata de un adaptador de dominio muy especifico, no de un modelo generalista de una familia conocida. Como referencia estructural, se compara con su propio modelo base y con el modelo base sin adaptar.

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaption Multichannel Campaign Optimizer 70B (LoRA) | 70B + adaptador LoRA | No disponible | 83% en dataset propio; 77% en held-out (evaluacion del autor) | Apache-2.0 | Hugging Face, 16 descargas |
| meta-llama/Llama-3.3-70B-Instruct (base) | 70B | No disponible en esta informacion | 18% y 23% en la misma evaluacion del autor | Licencia de Llama 3.3 (no Apache-2.0) | Ampliamente disponible |
| Otros adaptadores de analitica de marketing | No disponible | No disponible | No disponible | No disponible | No disponible |

Conviene senalar una discrepancia relevante: el adaptador declara Apache-2.0, mientras que el modelo base Llama 3.3 70B Instruct se distribuye bajo la licencia de Llama, cuyos terminos siguen aplicando al uso del modelo combinado.

## Limitaciones y advertencias

- Dominio muy estrecho: el adaptador esta entrenado exclusivamente para analisis de campanas de marketing en ingles; fuera de ese ambito el comportamiento puede degradarse respecto al modelo base.
- Dataset enteramente sintetico y pequeno: 776 filas de entrenamiento generadas de forma determinista en Python. Esto limita la diversidad de formatos de tabla, unidades y convenciones de metricas que el modelo ha visto.
- Riesgo de alucinacion: el autor afirma haber mitigado la fabricacion de metricas mediante blueprints y abstencion, pero no se aporta ninguna tasa de error cuantificada ni evaluacion independiente y los porcentajes publicados (83% y 77%) proceden de una evaluacion interna del propio autor.
- Evaluacion no reproducible con datos publicos: no se detalla el protocolo, el tamano del conjunto held-out ni la metrica exacta, por lo que las cifras deben tratarse como indicativas.
- Idioma: solo ingles. No hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Contexto: no se declara la longitud de contexto efectiva tras el ajuste; las tablas largas pueden exceder la ventana practica.
- Licencia: el adaptador declara Apache-2.0, pero el modelo base se rige por la licencia de Llama, que impone condiciones adicionales de uso, incluida la clausula de licencia comunitaria y restricciones para organizaciones de gran escala. Verificar antes de uso comercial.
- Despliegue: el repositorio solo contiene el adaptador; es imprescindible descargar el base de 70B, lo que eleva mucho los requisitos de infraestructura y memoria.
- Madurez: 16 descargas y 1 like, cero discusion visible; es un artefacto de hackathon sin validacion de la comunidad.
- No se documenta comportamiento con tool calling ni con integracion en agentes, por lo que no debe asumirse soporte en pipelines automatizados de accion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/narendarcodes/adaption-multichannel-campaign-optimizer-70b
- Dataset de entrenamiento: https://huggingface.co/datasets/narendarcodes/adaption-multichannel-campaign-optimizer-dataset
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Plataforma del autor del entrenamiento: https://www.adaptionlabs.ai/
