# Navneeth017/sarvam1-dapt-malayalam-summarisation

## Resumen

`sarvam1-dapt-malayalam-summarisation` es un ajuste fino del modelo base `sarvamai/sarvam-1` (arquitectura Llama, 2.525 millones de parametros) desarrollado por Navneeth017 para la tarea de resumen abstractivo en malayalam. El modelo se obtiene mediante preentrenamiento adaptado al dominio (DAPT) con datos culturales y un posterior ajuste fino supervisado sobre el conjunto de datos `Navneeth017/malayalam-abstractive-summarisation`, que contiene 39.743 documentos de entrenamiento y 837 documentos de test.

El trabajo forma parte de la publicacion *Malayalam Summarisation and Paraphrasing through Domain-Adaptive Pretraining* (SPELLL 2026). Su relevancia radica en que aborda una tarea y un idioma de bajos recursos (malayalam, codigo `ml`) con un modelo de ~2,5B de parametros, y ademas documenta un hallazgo metodologico importante: ninguno de los tratamientos DAPT evaluados en la familia de modelos produce una mejora estadisticamente distinguible frente al control sin DAPT (bootstrap emparejado, IC al 95 %).

El modelo se distribuye bajo la Sarvam AI Research License, orientada exclusivamente a investigacion y uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (causal LM) |
| Parametros totales | 2.525.087.744 (~2,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | Malayalam (`ml`) |
| Licencia | Sarvam AI Research License (uso no comercial / investigacion; uso comercial requiere permiso escrito de Sarvam AI) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado de `sarvamai/sarvam-1`, un transformer causal tipo Llama con 2.525 millones de parametros. El proceso de entrenamiento combina dos fases: primero, preentrenamiento adaptado al dominio (DAPT) con datos culturales en malayalam, y despues un ajuste fino supervisado sobre 39.743 documentos de entrenamiento del corpus de resumen abstractivo. El ajuste se realizo con la plantilla de chat `[INST] ... [/INST]` incluida en el repositorio (`chat_template.jinja`), aplicando la funcion de perdida unicamente sobre el resumen generado, no sobre el prompt.

La innovacion principal del trabajo no es arquitectonica, sino metodologica: el paper evalua sistematicamente distintos tratamientos DAPT y concluye que ninguno de ellos produce una ganancia estadisticamente distinguible frente al control sin DAPT dentro de la misma familia de modelos (bootstrap emparejado con IC del 95 %). El modelo se evalua sobre un conjunto de test de 837 documentos reservados.

## Capacidades

- Generacion de texto en malayalam con plantilla conversacional `[INST] ... [/INST]`.
- Resumen abstractivo de articulos y documentos en malayalam.
- Instrucciones de resumen mediante prompt (instruccion de resumir + articulo en malayalam).
- Generacion autoregresiva estandar con `max_new_tokens` configurable.
- Soporte de chat template via `apply_chat_template`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Resumen de articulos de prensa en malayalam: el modelo recibe el texto completo como prompt y devuelve un resumen abstractivo; es adecuado porque fue ajustado especificamente sobre pares articulo-resumen en ese idioma.
- Investigacion academica en PLN de bajos recursos: sirve como punto de partida reproducible para estudios comparativos sobre DAPT, dado que el paper documenta el control sin DAPT y las metricas del split de test.
- Prototipado de sistemas de resumen documental en malayalam: integrable con `transformers` (`AutoTokenizer`, `AutoModelForCausalLM`) para pipelines de procesamiento por lotes de documentos.
- Generacion de resumenes para boletines o informes internos en malayalam: el modelo puede condensar documentos largos en resumenes de hasta 256 tokens nuevos.
- Evaluacion de metricas de resumen (ROUGE, chrF, BERTScore): el modelo y el split de test permiten reproducir la evaluacion del paper sobre 837 documentos.
- Linea base para experimentos de parafraseo en malayalam: el paper cubre conjuntamente resumen y parafraseo, por lo que el modelo sirve como referencia en ese dominio.
- Analisis de sesgo y calidad en generacion de texto en malayalam: util en estudios de evaluacion de modelos de ~2,5B en idiomas de bajos recursos.

## Benchmarks y rendimiento

Resultados reportados en el paper sobre el conjunto de test de 837 documentos:

| Metrica | Valor |
|---|---|
| ROUGE-1 | 33,32 |
| ROUGE-2 | 12,08 |
| ROUGE-L | 31,20 |
| chrF | 33,63 |
| BERTScore | 88,18 |

No se han publicado resultados comparativos frente a modelos alternativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 5-6 GB para los pesos de 2,5B, mas memoria para el contexto y el estado de generacion.
- En cuantizacion de 8 bits: alrededor de 2,5-3 GB de VRAM; en 4 bits: aproximadamente 1,5-2 GB (estimacion segun el numero de parametros; no hay cuantizaciones publicadas en el repositorio).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4070, RTX 4090) para fp16; A100/H100 solo si se requiere alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card); vLLM, llama.cpp, Ollama y TGI son compatibles en principio con pesos tipo Llama, aunque no se documenta conversion a GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `Navneeth017/sarvam1-dapt-malayalam-summarisation` | ~2,5B | No disponible | Sarvam AI Research License (no comercial) | Resumen abstractivo en malayalam |
| `sarvamai/sarvam-1` | ~2,5B | No disponible | Sarvam AI Research License | Modelo base multilingue (malayalam) |
| `ai4bharat/IndicBART` | ~0,2B | No disponible | No disponible | Resumen y traduccion en lenguas indicas |

El modelo derivado hereda la arquitectura y el tamano del base `sarvam-1`, diferenciandose por el ajuste fino especifico para resumen en malayalam. No se dispone de datos de rendimiento comparativos con `IndicBART` u otros modelos de resumen en lenguas indicas en la informacion proporcionada.

## Limitaciones y advertencias

- El propio paper concluye que las mejoras atribuibles a DAPT no son estadisticamente distinguibles del control sin DAPT; el beneficio del ajuste debe interpretarse con cautela.
- Licencia restrictiva: Sarvam AI Research License, solo para investigacion y uso no comercial. El uso comercial requiere permiso escrito de Sarvam AI.
- El modelo no es un producto oficial de Sarvam AI.
- Soporte limitado a un unico idioma (malayalam); no hay evidencia de generalizacion a otros idiomas.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de pipelines con documentos largos.
- Riesgo de alucinacion inherente a modelos generativos de ~2,5B; en tareas de resumen puede introducir contenido no presente en el articulo fuente.
- El conjunto de entrenamiento publico es solo una parte del split total de 39.743 documentos, lo que puede afectar la reproducibilidad exacta.
- Descargas y adopcion muy bajas (7 descargas, 0 likes en el momento de la consulta), sin validacion comunitaria.
- No se han publicado cuantizaciones (GGUF, AWQ, GPTQ) en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/sarvam1-dapt-malayalam-summarisation
- Modelo base: https://huggingface.co/sarvamai/sarvam-1
- Dataset: https://huggingface.co/datasets/Navneeth017/malayalam-abstractive-summarisation
- Paper (SPELLL 2026): https://doi.org/10.1007/978-3-032-47180-2_15
