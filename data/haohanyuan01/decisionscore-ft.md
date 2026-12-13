# HaohanYuan01/DecisionScore-FT

## Resumen

DecisionScore-FT es un adaptador LoRA sobre el modelo LiquidAI/d1-2B (1.900 millones de parametros) desarrollado por HaohanYuan01 y colaboradores para evaluar la calidad de resumenes automaticos. En lugar de generar una puntuacion textual como hacen los LLM-as-a-judge, el modelo formula una unica pregunta binaria y devuelve la probabilidad de "Yes" en un solo forward pass. Con ello cubre dos dimensiones de evaluacion (faithfulness y coverage) desde los mismos pesos, sin necesidad de llamar a un modelo alojado.

El modelo resuelve dos problemas concretos de la evaluacion de resumenes. Frente a los jueces basados en API, resulta mucho mas barato (16,6 segundos por cada 1000 resumenes en una H200, frente a 1,93 USD con G-Eval sobre GPT-5.6-terra). Frente a los evaluadores basados en modelos de lenguaje pequenos (PLM), es mas rapido y cubre ambas dimensiones en lugar de solo faithfulness. Ademas, al producir una probabilidad continua, reduce drasticamente los empates: un 0,2% frente al 25-35% de las valoraciones generadas como texto.

Es relevante ahora porque la evaluacion de sistemas de resumen se ha convertido en un cuello de botella de coste y fiabilidad en pipelines de datos y de RLHF, y este enfoque demuestra que un modelo de decision de 1,9B puede superar a jueces mucho mas grandes en la tarea especifica de detectar alucinaciones y cobertura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 32) sobre LiquidAI/d1-2B (revision 652f920e544ea37f81e4b0ce89b81d4ed0da90b1) |
| Parametros totales | 1,9B en el modelo base; el adaptador LoRA es una fraccion (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (licencia "other"); codigo fuente MIT |
| Formato de pesos | safetensors (adapter_model.safetensors), libreria PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/d1-2B mediante LoRA con rank 16, alpha 32 y dropout 0. Los modulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `w1`, `w2` y `w3`, excluyendo explicitamente `vision_tower` y `multi_modal_projector`. El entrenamiento se realizo durante 2000 pasos con tasa de aprendizaje 2e-5 y 69 pasos de warm-up, con un batch efectivo de 18 (9 ejemplos de coverage y 9 de faithfulness) y perdida de entropia cruzada binaria sobre P(Yes). Se selecciono el checkpoint del paso 800.

La seleccion de checkpoint se hizo puntuando cada 100 pasos sobre una particion de validacion de REALSumm (388 resumenes, disjunta del test), conservando el de mayor correlacion de Spearman media intra-articulo. Se descartaron los checkpoints cuyas predicciones tenian una desviacion estandar inferior a 0,05. El modelo base d1-2B es un modelo de LiquidAI con torre de vision, aunque el adaptador no la modifica. El SHA-256 de `adapter_model.safetensors` es `066b92f2f72aedd519a2f8069ae60ae876a9360812fca55fabb581ece34f11cf`.

## Capacidades

- Evaluacion de faithfulness de resumenes: devuelve P(Yes) a la pregunta de si el resumen esta soportado por la fuente.
- Evaluacion de coverage o cobertura: puntua si el resumen cubre los puntos principales, aceptando una instruccion de tarea por fila.
- Clasificacion binaria de decision en un unico forward pass, sin generacion de texto.
- Puntuacion continua que permite ordenar resumenes y reduce empates frente a ratings discretos.
- Procesamiento por lotes (batch), con la advertencia de que P(Yes) depende del tamano de batch.
- No soporta tool calling, agentes ni razonamiento multi-paso; no es un modelo generativo de proposito general.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Deteccion de alucinaciones en pipelines de resumen: el modelo puntua cada resumen frente a su fuente y permite filtrar o marcar los que obtienen P(Yes) baja antes de publicarlos.
- Evaluacion de sistemas de resumen en produccion: se integra como metrica automatica en CI/CD de modelos de resumen, sustituyendo llamadas costosas a APIs de jueces.
- Filtrado de datos para entrenamiento: al ser barato (16,6 s por 1000 resumenes en una H200), permite puntuar grandes volumenes de pares fuente-resumen y descartar los no fieles.
- Evaluacion de cobertura en resumenes de documentos largos: con `score_coverage` y una instruccion de tarea, mide si se recogen los puntos principales de noticias, dialogos o informes.
- Investigacion en meta-evaluacion: sirve como baseline de evaluador PLM para comparar con jueces LLM en estudios de fiabilidad.
- Ranking de candidatos en generacion multiple: al producir probabilidades continuas, ordena resumenes alternativos con muy pocos empates (0,2% frente a 25-35%).
- Control de calidad en resumenes de reuniones o dialogos: aplicable a la evaluacion de resumenes de conversaciones, uno de los dominios de los benchmarks.

## Benchmarks y rendimiento

Faithfulness media sobre siete benchmarks (Overall) y sobre los tres no usados en ajuste ni seleccion de checkpoint (Transfer):

| Evaluador | Modelo base | Transfer | Overall | Coste por 1000 resumenes |
|---|---|---|---|---|
| DecisionScore-ZS (API, no este repo) | d1-ultra | 0,880 | 0,888 | 0,027 USD |
| DecisionScore-FT (este modelo) | d1-2B (1,9B) | 0,853 | 0,850 | 16,6 s en una H200 |
| G-Eval | GPT-5.6-terra | 0,819 | 0,815 | 1,93 USD |
| FineSurE | GPT-5.6-terra | 0,806 | 0,795 | 4,50 USD |
| MiniCheck | Flan-T5-Large | 0,795 | 0,777 | 37,3 s |
| AlignScore-base | RoBERTa-base | 0,793 | 0,747 | 20,4 s |

Cobertura: 0,632 de precision por pares en REALSumm y 0,828 en SummHay, con un unico juicio por resumen. Las tablas completas estan en la pagina del proyecto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 1,9B, por lo que en fp16 requiere del orden de 4 GB y en cuantizaciones de 8 o 4 bits cabe en GPUs de consumo, aunque no se publican cifras oficiales.
- GPU recomendadas: los datos de rendimiento se midieron en una NVIDIA H200; el modelo es pequeno y deberia ejecutarse en RTX 4090, A100 y similares.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del base (1,9B), aunque no hay confirmacion oficial.
- Opciones de despliegue: el paquete `decisionscore` (instalable desde el repositorio de GitHub) carga el adaptador; al ser PEFT sobre d1-2B, tambien podria cargarse con la libreria PEFT y un backend compatible, aunque no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 16,6 segundos por cada 1000 resumenes en una H200 con batches de 4 (valor por defecto).

## Comparativa con modelos similares

| Modelo | Parametros | Dimension evaluada | Transfer | Overall | Licencia | Coste |
|---|---|---|---|---|---|---|
| DecisionScore-FT | 1,9B (LoRA) | Faithfulness y coverage | 0,853 | 0,850 | LFM Open v1.0 | 16,6 s/1000 en H200 |
| MiniCheck | Flan-T5-Large | Faithfulness | 0,795 | 0,777 | no disponible | 37,3 s/1000 |
| AlignScore-base | RoBERTa-base | Faithfulness | 0,793 | 0,747 | no disponible | 20,4 s/1000 |
| G-Eval | GPT-5.6-terra (API) | Faithfulness | 0,819 | 0,815 | propietaria | 1,93 USD/1000 |
| FineSurE | GPT-5.6-terra (API) | Faithfulness | 0,806 | 0,795 | propietaria | 4,50 USD/1000 |

## Limitaciones y advertencias

- Solo ingles: los benchmarks son de resumen de noticias, resumen de dialogos y cobertura de nivel de insight en ingles.
- Una puntuacion alta no garantiza correccion: P(Yes) alta significa que no se encontro una afirmacion no soportada, no que el resumen sea correcto.
- La sensibilidad depende del batch: P(Yes) varia segun que otras filas compartan lote; los numeros del paper usan batches de 4 y no son comparables con otros tamanos.
- A medida que mejoren los sistemas de resumen, distinguir entre resumenes de alta calidad sera mas dificil y la ventaja del modelo podria reducirse.
- Licencia LFM Open v1.0: el uso comercial esta condicionado a no superar un umbral de ingresos anuales de 10 millones de USD; el uso de investigacion y no comercial es libre. La limitacion se transmite a quien use el adaptador.
- No es un modelo generativo ni un agente: no soporta tool calling ni razonamiento multi-paso.
- No se documentan sesgos especificos ni tasas de alucinacion del propio evaluador.

## Enlaces

- Hugging Face: https://huggingface.co/HaohanYuan01/DecisionScore-FT
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Pagina del proyecto: https://haohanyuan01.github.io/DecisionScore/
- Codigo (MIT): https://github.com/HaohanYuan01/DecisionScore
- Paper: https://haohanyuan01.github.io/DecisionScore/paper.pdf
- Licencia: LICENSE en el repositorio de Hugging Face
