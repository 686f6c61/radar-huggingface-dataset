# aayushujjwal/adaption_table_to_vega_lite

## Resumen

`adaption_table_to_vega_lite` es un adaptador LoRA (PEFT) sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, desarrollado por el usuario `aayushujjwal` mediante el flujo AutoScientist de Adaption Labs. Su proposito es convertir datos tabulares crudos y ruidosos (CSV o JSON) en especificaciones validas de Vega-Lite v5, con enlaces de columnas anclados al esquema de entrada y codificacion visual consciente de anomalias (valores ausentes, distribuciones sesgadas y categorias de alta cardinalidad).

El adaptador se entrena por SFT con LoRA de rango 64 sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del modelo base, que es un transformer de tipo `nemotron_h` de 120B de parametros totales y 12B activos (arquitectura MoE segun la nomenclatura del base). El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en safetensors, no el modelo completo.

Su relevancia es acotada: es un adaptador especializado de nicho, con 29 descargas y 0 likes en el momento de la consulta, orientado a pipelines de generacion automatica de graficos en entornos de analisis de datos. El propio autor reporta una ganancia de +39,1% en una suite de evaluacion ampliada, pero solo un 18% de win rate frente al modelo base en el slice retenido de `data-analysis-visualization`, lo que matiza el alcance real de la mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `nemotron_h`; el adaptador modifica `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros totales | No disponible para el adaptador; modelo base: 120B |
| Parametros activos | No disponible para el adaptador; modelo base: 12B (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; entrenamiento en BF16 con pesos maestros FP32; cuantizaciones del base no disponibles en la informacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (no se detalla el texto de la licencia) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Dropout LoRA | 0 |
| Libreria | peft |
| Tamano del repo | 0,1 GB |
| Modelo base | `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` |

## Arquitectura y entrenamiento

El adaptador se construye sobre `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16`, un modelo de la familia Nemotron con arquitectura `nemotron_h` y configuracion MoE (120B totales, 12B activos). El adaptador en si es un LoRA de rango 64 y alpha 128, sin dropout, aplicado a las cuatro proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Se entrena en precision mixta BF16, manteniendo los pesos entrenables como maestros FP32, y se guarda directamente desde esos maestros en FP32 sin cuantizacion.

El entrenamiento es SFT (supervised fine-tuning) con formato de datos `chat` y `train_on_inputs` en `false`, ejecutado mediante el flujo AutoScientist de Adaption Labs. Hiperparametros: 3 epocas, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,01, max_grad_norm 1, batch_size en `max`, `min_lr_ratio` 0,01 y 5 evaluaciones (`n_evals`). El dataset de entrenamiento tiene 19.320 filas adaptadas, con distribucion por dominio: `data-analysis-visualization` 52%, `code` 12%, `corporate-business` 10%, `math` 5%, `technology` 5%, `science` 4%, `how-to` 2%, `history` 2%, `market-analysis` 2%, `academic-education` 2%, `writing-editing-communication` 2% y `language` 1%. Existe un dataset semilla de instrucciones de 1.000 filas publicado en Kaggle. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de especificaciones Vega-Lite v5 validas en JSON a partir de tablas CSV o JSON.
- Enlace de columnas anclado al esquema de entrada (schema-grounded column binding), evitando referencias a campos inexistentes.
- Codificacion visual consciente de anomalias: manejo de valores ausentes sin fabricar datos, distribuciones sesgadas y categorias de alta cardinalidad.
- Seleccion de tipo de grafico (`chart_type`) acompanada de una justificacion breve (`rationale`).
- Generacion de objetos de datos embebidos (`data.values`) con valores nulos explicitos cuando la entrada los contiene.
- Soporte de plantilla de chat mediante `apply_chat_template` con `add_generation_prompt=True`.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Generacion automatica de graficos en cuadros de mando: el adaptador recibe un CSV de metricas mensuales y devuelve una especificacion Vega-Lite lista para renderizar en Vega/Vega-Lite, con campos tipados (`temporal`, `quantitative`, `nominal`) y tooltips.
- Analisis exploratorio asistido: dado un extracto tabular ruidoso, el modelo propone el tipo de grafico y justifica la eleccion, lo que acelera la iteracion de un analista sobre datasets desconocidos.
- Integracion en pipelines de BI: la salida JSON puede insertarse directamente en un frontend basado en Vega-Lite, evitando escribir especificaciones a mano para cada nueva fuente de datos.
- Tratamiento explicito de datos faltantes: en tablas con celdas vacias (como el ejemplo con `revenue_inr` nulo en `2026-03`), el adaptador emite `null` en lugar de inventar valores, lo que resulta adecuado para informes auditables.
- Prototipado de visualizaciones en notebooks: el adaptador permite pasar de un `pandas.DataFrame` serializado a CSV a una especificacion de grafico en una sola llamada, con `temperature=0.1` para reducir variabilidad.
- Educacion y documentacion tecnica: generar ejemplos de especificaciones Vega-Lite correctas a partir de tablas de ejemplo para tutoriales o tests de regresion de frontends de visualizacion.
- Validacion de esquemas en CI: usar el adaptador para producir especificaciones y comprobarlas contra el esquema Vega-Lite v5 en un pipeline de integracion, detectando regresiones en la generacion.

## Benchmarks y rendimiento

La model card reporta una ganancia global de +39,1% en una suite de evaluacion ampliada (sin detallar la metrica exacta ni los modelos comparados) y un win rate frente al modelo base en el slice retenido de `data-analysis-visualization`:

| Dominio | Win rate vs. modelo base |
|---|---|
| data-analysis-visualization | 18% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor aclara que la cifra de +39,1% refleja el rendimiento global del pipeline sobre la suite ampliada, mientras que el 18% corresponde a la comparacion directa cara a cara contra el modelo base en el conjunto retenido.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero requiere cargar el modelo base `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16` (120B totales, 12B activos) para inferencia.
- VRAM estimada para el base en BF16: no disponible en la informacion proporcionada; por el tamano de 120B, excede con holgura cualquier GPU de consumo.
- GPU recomendadas: no disponible en la informacion; por el tamano del base se requiere hardware de clase centro de datos (A100, H100 o similar), aunque el dato no se confirma en la ficha.
- No cabe en GPU de consumo (RTX 4090, etc.) en BF16 segun el tamano del modelo base.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `AutoModelForCausalLM.from_pretrained(..., torch_dtype=torch.bfloat16, device_map="auto")` y `peft.PeftModel.from_pretrained`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador se compara en la propia model card contra su modelo base:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_table_to_vega_lite (adaptador) | LoRA r=64 sobre base de 120B | No disponible | +39,1% en suite ampliada; 18% win rate en data-analysis-visualization | other | Hugging Face (29 descargas) |
| nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 (base) | 120B totales / 12B activos | No disponible | Referencia de comparacion | No disponible | Hugging Face |

No se conocen otros adaptadores equivalentes de table-to-Vega-Lite en la informacion disponible.

## Limitaciones y advertencias

- El adaptador esta entrenado unicamente en ingles; no hay evidencia de generalizacion a otros idiomas.
- El win rate frente al modelo base en el slice retenido es del 18%, lo que sugiere que la mejora no es uniforme y puede depender del dominio y del tipo de tabla.
- La licencia es `other` y no se detalla su texto; es necesario revisar las condiciones del modelo base y del adaptador antes de uso comercial.
- El adaptador depende del modelo base de 120B, por lo que el coste de despliegue es el del base, no el de los 0,1 GB del adaptador.
- Riesgo de alucinacion en la generacion de especificaciones Vega-Lite: aunque el entrenamiento enfatiza el anclaje al esquema, no hay garantia de que todas las salidas sean JSON validas ni conformes al esquema v5.
- No se documentan mecanismos de tool calling, agentes ni modo de pensamiento; el uso previsto es una unica generacion de especificacion.
- El modelo solo maneja tablas de entrada; no se documenta soporte para otros formatos de datos ni para vision.
- El repositorio tiene muy poca traccion (29 descargas, 0 likes) y fue creado y actualizado el mismo dia (2026-12-17), lo que limita la evidencia externa de calidad.
- No se especifica la longitud de contexto soportada, lo que impide garantizar el manejo de tablas grandes.

## Enlaces

- Hugging Face: https://huggingface.co/aayushujjwal/adaption_table_to_vega_lite
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Dataset semilla en Kaggle: https://www.kaggle.com/datasets/aayushujjwal/adaptive-table-to-vega-lite-instruction-dataset
- Pipeline y codigo en GitHub: https://github.com/Aayush-ujjwal/adaptive-vega-lite-generator
- Adaption Labs: https://adaptionlabs.ai
