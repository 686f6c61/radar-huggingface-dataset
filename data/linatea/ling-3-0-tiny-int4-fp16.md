# LinaTea/Ling-3.0-Tiny-INT4-FP16

## Resumen

Ling-3.0-Tiny-INT4-FP16 es una version cuantizada del modelo inclusionAI/Ling-3.0-tiny, publicada por el usuario LinaTea en Hugging Face. Se trata de un checkpoint empaquetado en INT4 con escalas FP16 (formato W4A16) sobre la arquitectura BailingMoE3 (tipo bailing_hybrid), con 24 capas que combinan 18 capas KDA y 6 capas MLA. El modelo base tiene 7.900 millones de parametros totales y aproximadamente 1.300 millones activos por token, con una ventana de contexto de 131.072 tokens.

La relevancia de esta publicacion radica en que reduce el peso del checkpoint a aproximadamente 4,8 GiB mediante cuantizacion INT4 con entrenamiento consciente de la cuantizacion (QAT) y cuantizacion Q4_0 de la cache KV, lo que facilita su despliegue en GPUs de gama alta para consumidores y en entornos con VRAM limitada. La model card advierte de que el proceso de QAT se ejecuto a escala reducida (32 pasos sobre fragmentos de codigo Python), por lo que se recomienda evaluacion adicional en tareas reales.

El repositorio almacena unicamente los pesos cuantizados empaquetados y las escalas FP16 de 9.066 capas lineales, junto con tensores no cuantizados en FP16 (embeddings, lm_head, normas, router MoE y parametros especificos de KDA y MLA). No existe copia completa en BF16 o FP16 de los pesos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoE3 (bailing_hybrid): 24 capas, 18 KDA + 6 MLA, mezcla de expertos |
| Parametros totales | 7.900 millones (7,9B) |
| Parametros activos | Aproximadamente 1.300 millones (1,3B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | INT4 con signo, grupo 32 en dimension K, escalas FP16 (W4A16); Q4_0 en cache KV; activaciones en FP16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (model_int4.safetensors), con qweight en uint8 y weight_scale en FP16; requiere load_int4.py para reconstruir los pesos |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura BailingMoE3, una mezcla de expertos hibrida con 24 capas: 18 capas KDA (atencion de estado recurrente) y 6 capas MLA (atencion multi-cabeza latente). El checkpoint cuantizado almacena 9.066 capas lineales cuantizadas a INT4 con signo (rango [-8, 7]) y tamanos de grupo de 32 en la dimension de entrada K; cada matriz se empaqueta como qweight en uint8 de forma [N, K/2] con dos valores por byte y weight_scale en FP16 de forma [N, K/32]. Los tensores no cuantizados (embeddings, lm_head, normas, router MoE, convolucion y parametros A_log/dt_bias de KDA, normas MLA) permanecen en FP16.

El proceso de QAT incluyo cuantizacion simulada en las 9.066 capas lineales (excepto lm_head) con straight-through estimator (STE), manteniendo los pesos maestros en FP16. Ademas, se aplico cuantizacion Q4_0 simulada a K y V en la ruta de atencion MLA eager; las capas KDA, por usar estado recurrente, no se trataron como KV. El entrenamiento se realizo durante 32 pasos con longitud de secuencia 128, batch size 1, optimizador Adafactor (lr=1e-5), gradient checkpointing y precision FP16 sobre una RTX 6000D (85 GiB), con un tiempo aproximado de 212 segundos. El corpus de QAT consistio en 64 fragmentos de entrenamiento y 12 de evaluacion (128 tokens cada uno) extraidos de archivos fuente de Python del entorno local de miniconda, lo que constituye un ajuste a escala de prueba y especifico de dominio.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (el QAT se realizo sobre fragmentos de Python, aunque a escala reducida).
- Soporte de arquitectura MoE con activacion de aproximadamente 1,3B parametros por token.
- Ventana de contexto de 131.072 tokens para tareas de contexto largo.
- Capacidades derivadas del modelo base (BailingMoE3) no detalladas en la informacion disponible; la model card no enumera explicitamente tool calling ni agentes.
- Soporte de plantilla de chat via chat_template.jinja.

## Casos de uso

- Generacion de codigo en entornos con VRAM limitada: el checkpoint INT4 de unos 4,8 GiB permite ejecutar un modelo de 7,9B totales (1,3B activos) en GPUs de consumo, con el QAT orientado a fragmentos de codigo Python.
- Asistente conversacional bilingue ingles-chino: el modelo soporta ambos idiomas y dispone de plantilla de chat para conversaciones multi-turno con contexto de hasta 131.072 tokens.
- Procesamiento de documentos largos: el contexto de 131.072 tokens permite resumir o analizar documentos extensos dentro de una sola ventana sin fragmentacion.
- Prototipado e investigacion en cuantizacion: sirve como referencia reproducible de un pipeline W4A16 con QAT y Q4_0 KV, incluyendo scripts de carga (load_int4.py) y reportes de validacion.
- Despliegue en servidores con VRAM restringida (por ejemplo, instancias con 8-16 GiB): la reduccion a INT4 facilita servir el modelo con menor huella de memoria frente a la version FP16.
- Evaluacion comparativa de cuantizacion: los reportes incluidos (wikitext2_valid_report.json, wikitext2_test_report.json) permiten comparar perdidas y perplejidad frente al modelo base FP16.

## Benchmarks y rendimiento

Resultados de perplejidad y perdida sobre fragmentos retenidos de codigo Python (12 fragmentos de 128 tokens, 1.536 tokens):

| Configuracion | Loss | PPL | Delta vs FP16 base |
|---|---:|---:|---:|
| FP16 base | 2,0258 | 7,582 | — |
| W4A16 PTQ | 2,0838 | 8,035 | +0,0580 |
| W4A16 PTQ + Q4_0 KV | 2,0741 | 7,957 | +0,0483 |
| W4A16 QAT + Q4_0 KV (evaluacion en proceso) | 2,0757 | 7,970 | +0,0499 |
| W4A16 QAT + Q4_0 KV (checkpoint empaquetado recargado con load_int4.py) | 2,0422 | 7,708 | +0,0164 |

Resultados sobre WikiText-2, split de validacion (16.384 tokens, 32 fragmentos de 512 tokens):

| Configuracion | Loss | PPL | Delta vs FP16 base |
|---|---:|---:|---:|
| FP16 base | 2,5393 | 12,671 | — |
| Packed W4A16 QAT, FP16 KV | 2,5072 | 12,271 | -0,0321 loss / -3,16% PPL |
| Packed W4A16 QAT, Q4_0 KV | 2,5061 | 12,257 | -0,0332 loss / -3,27% PPL |

Resultados sobre WikiText-2, split de test (16.384 tokens, 32 fragmentos de 512 tokens, usado solo tras congelar el modelo):

| Configuracion | Loss | PPL | Delta vs FP16 base |
|---|---:|---:|---:|
| FP16 base | 2,7002 | 14,883 | — |
| Packed W4A16 QAT, FP16 KV | 2,7107 | 15,040 | +0,0105 loss / +1,05% PPL |
| Packed W4A16 QAT, Q4_0 KV | 2,7199 | 15,179 | +0,0197 loss / +1,99% PPL |

La model card aclara que estas medidas son perdidas brutas de modelado del lenguaje y no los resultados oficiales de benchmark en modo Thinking del modelo base. El tamano de evaluacion (16K tokens) es ruidoso a este nivel de diferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,8 GiB para los pesos empaquetados INT4, mas la cache KV (cuantizada a Q4_0) y activaciones en FP16; se recomienda al menos 8-12 GiB de VRAM en funcion de la longitud de contexto.
- GPU recomendadas: la model card cita una RTX 6000D (85 GiB) para el entrenamiento QAT; para inferencia basta una GPU de consumo como RTX 4090 o superior, aunque no se han publicado requisitos minimos oficiales.
- Cabe en GPU de consumo: si, dado el peso de unos 4,8 GiB, es viable en GPUs con 8 GiB o mas, segun la longitud de contexto empleada.
- Opciones de despliegue: la model card documenta el uso con transformers mediante un cargador personalizado (load_int4.py) y AutoModelForCausalLM.from_config con codigo remoto parcheado. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: existe un run_test_report.json con prueba de carga, generacion y throughput, pero los valores concretos no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-Tiny-INT4-FP16 (este) | 7,9B totales / ~1,3B activos | 131.072 | INT4 W4A16 + Q4_0 KV | MIT | Hugging Face (LinaTea) |
| inclusionAI/Ling-3.0-tiny (base) | 7,9B totales / ~1,3B activos | 131.072 | FP16/BF16 (no detallado) | no disponible en la informacion | Hugging Face (inclusionAI) |

No se dispone en la informacion proporcionada de datos suficientes para comparar con otros modelos de la misma categoria (por ejemplo, otros MoE pequenos cuantizados a INT4), por lo que esta comparativa se limita al modelo base.

## Limitaciones y advertencias

- El QAT se ejecuto a escala de prueba (32 pasos, 64 fragmentos de Python de 128 tokens), por lo que no constituye una recuperacion amplia de calidad para instrucciones o dominios generales; se recomienda evaluacion aguas abajo.
- Las evaluaciones de perplejidad se basan en 1.536 y 16.384 tokens, lo que introduce ruido en las diferencias observadas.
- El checkpoint no contiene copia FP16/BF16 de los pesos cuantizados; requiere el cargador load_int4.py y codigo remoto parcheado para su uso.
- Solo soporta ingles y chino.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero al deriva de inclusionAI/Ling-3.0-tiny, cuyas condiciones no se detallan en la informacion disponible.
- El repositorio fue renombrado de LinaTea/Ling-3.0-Tiny-INT4-FP16 a LinaTea/Ling-3.0-Tiny-INT4-QAT segun la model card.
- Los resultados reportados no equivalen a los benchmarks oficiales en modo Thinking del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/LinaTea/Ling-3.0-Tiny-INT4-FP16
- Modelo base: inclusionAI/Ling-3.0-tiny (referenciado como base_model en la model card)
- No se han proporcionado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
