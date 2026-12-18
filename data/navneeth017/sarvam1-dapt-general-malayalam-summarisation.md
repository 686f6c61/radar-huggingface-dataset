# Navneeth017/sarvam1-dapt-general-malayalam-summarisation

## Resumen

`sarvam1-dapt-general-malayalam-summarisation` es un ajuste fino del modelo base `sarvamai/sarvam-1` (arquitectura Llama, 2.525 millones de parametros) orientado a la generacion de resumenes abstractivos en malayalam. Lo publica el usuario Navneeth017 como artefacto asociado al articulo *Malayalam Summarisation and Paraphrasing through Domain-Adaptive Pretraining* (SPELLL 2026), donde se evalua si el preentrenamiento adaptado al dominio (DAPT) aporta mejoras medibles en tareas de resumen en un idioma de bajos recursos como el malayalam.

El modelo se ha entrenado sobre un split de 39.743 documentos y se evalua sobre 837 documentos reservados, obteniendo ROUGE-1 de 34,58, ROUGE-2 de 13,19, ROUGE-L de 32,63, chrF de 33,47 y BERTScore de 88,21. Su relevancia es fundamentalmente metodologica: el hallazgo central del articulo es que ninguna de las variantes de DAPT documentadas produce una ganancia estadisticamente distinguible frente al control sin DAPT (bootstrap emparejado, IC del 95 %), lo que lo convierte en una referencia util para investigadores que trabajan en idiomas de bajos recursos y quieren calibrar expectativas sobre tecnicas de adaptacion de dominio.

Se distribuye bajo la Sarvam AI Research License, con uso restringido a investigacion y sin permiso comercial sin autorizacion escrita de Sarvam AI. No es un producto oficial de Sarvam AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo causal de solo decodificador) |
| Parametros totales | 2.525.087.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malayalam (ml) |
| Licencia | Sarvam AI Research License (uso no comercial / investigacion) |
| Formato de pesos | safetensors |
| Modelo base | sarvamai/sarvam-1 |
| Tamano del repositorio | 5,1 GB |
| Pipeline | text-generation |
| Plantilla de chat | `[INST] ... [/INST]` incluida (`chat_template.jinja`) |

## Arquitectura y entrenamiento

El modelo parte de `sarvamai/sarvam-1`, un transformer causal de tipo Llama con 2.525 millones de parametros en precision completa, y se somete a un proceso de ajuste fino supervisado sobre la tarea de resumen abstractivo en malayalam. El entrenamiento utiliza el split de 39.743 documentos del articulo, con la perdida aplicada unicamente sobre el resumen generado (no sobre el prompt de instruccion), y emplea la plantilla de chat `[INST] ... [/INST]` incluida en el repositorio. La parte publica del conjunto de datos esta disponible como `Navneeth017/malayalam-abstractive-summarisation`.

El articulo evalua explicitamente el efecto del DAPT (domain-adaptive pretraining) como tratamiento experimental frente a un control sin DAPT dentro de la misma familia de modelos. La conclusion reportada es que ninguna de las variantes de DAPT produce una diferencia estadisticamente significativa en las metricas de resumen (bootstrap emparejado con intervalo de confianza del 95 %). No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en malayalam, orientada especificamente a resumen abstractivo de articulos y documentos.
- Instruccion mediante plantilla de chat `[INST] ... [/INST]`, con prompt de instruccion de resumen seguido del articulo en malayalam.
- Generacion de resumenes con perdida restringida al resumen, lo que favorece respuestas concisas y centradas en el contenido.
- Capacidad multilingue limitada al malayalam (etiqueta de idioma `ml`).
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de agente multi-paso en la informacion proporcionada.
- El modelo base sarvam-1 es un modelo de proposito general; este ajuste hereda su arquitectura, pero su uso esperado es la tarea de resumen.

## Casos de uso

- Resumen automatico de noticias en malayalam: el modelo puede condensar articulos periodisticos en un resumen abstractivo de pocas frases, usando el prompt de instruccion y la plantilla de chat incluida; es adecuado porque ha sido ajustado especificamente sobre pares articulo-resumen en ese idioma.
- Investigacion academica en procesamiento de idiomas de bajos recursos: sirve como punto de partida reproducible para replicar el experimento de DAPT del articulo SPELLL 2026 y comparar variantes de adaptacion de dominio con el control sin DAPT.
- Generacion de resumenes de documentos administrativos o legales en malayalam: el modelo puede procesar textos largos en ese idioma y producir un resumen extractivo-abstractivo; conviene validar la fidelidad factual por el riesgo de alucinacion.
- Construccion de datasets de resumen en malayalam: el modelo puede generar resumenes candidatos que luego se filtran y revisan manualmente para ampliar corpus de entrenamiento, aprovechando su ajuste sobre la tarea.
- Evaluacion comparativa de tecnicas de adaptacion de dominio: al ser un artefacto derivado de sarvam-1 con un tratamiento DAPT concreto, permite medir el efecto de ese tratamiento frente a otros modelos de la misma familia.
- Demostraciones y prototipos de resumen en aplicaciones educativas o de accesibilidad para hablantes de malayalam, siempre en contexto no comercial dado el tipo de licencia.
- Analisis de parafrasis y resumen conjunto: el articulo cubre ambas tareas, por lo que el modelo puede servir de base para experimentos de parafraseo en malayalam aunque el ajuste publicado se centre en resumen.

## Benchmarks y rendimiento

Resultados reportados en el articulo para el conjunto de test de 837 documentos reservados:

| Metrica | Valor |
|---|---|
| ROUGE-1 | 34,58 |
| ROUGE-2 | 13,19 |
| ROUGE-L | 32,63 |
| chrF | 33,47 |
| BERTScore | 88,21 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numericas frente a alternativas en la misma tabla del articulo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 5-6 GB para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB de VRAM para secuencias moderadas.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 3-4 GB; con 4 bits, alrededor de 2-3 GB (estimaciones basadas en el tamano de 2.525 millones de parametros; no se documentan cuantizaciones oficiales en el repositorio).
- GPU recomendadas: cabe en GPU de consumo como RTX 3090, RTX 4090 o RTX 4080; para despliegue en servidor, A100, H100 o L40S ofrecen margen sobrado.
- Tambien puede ejecutarse en GPU de gama media como RTX 3060 de 12 GB en fp16 con secuencias cortas, o en cuantizacion de 8/4 bits en GPU de 8 GB.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"` (documentado en la model card); vLLM, TGI, llama.cpp u Ollama son compatibles a nivel de arquitectura Llama, aunque no se documenta su uso en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Navneeth017/sarvam1-dapt-general-malayalam-summarisation` | 2.525 M | no disponible | Resumen abstractivo en malayalam (DAPT + SFT) | Sarvam AI Research License (no comercial) | Hugging Face, 18 descargas |
| `sarvamai/sarvam-1` (modelo base) | 2.525 M (mismo backbone) | no disponible | Modelo generalista en idiomas indios | Sarvam AI Research License | Hugging Face, modelo oficial de Sarvam AI |
| Modelos de resumen multilingues tipo mT5 o IndicBART | no disponible en la informacion | no disponible | Resumen multilingue / indico | variable segun modelo | Hugging Face |

La comparativa con alternativas concretas no esta documentada en la informacion disponible; los modelos de la fila mT5/IndicBART se citan como categoria general y no como datos verificados en la ficha.

## Limitaciones y advertencias

- Licencia no comercial: la Sarvam AI Research License restringe el uso a investigacion; cualquier uso comercial requiere permiso escrito de Sarvam AI. No es un producto oficial de Sarvam AI.
- El hallazgo central del articulo es negativo: el DAPT no produce mejoras estadisticamente significativas frente al control sin DAPT, por lo que no debe asumirse que este ajuste supere al modelo base en resumen.
- Riesgo de alucinacion inherente a los modelos generativos de 2.5B: los resumenes pueden introducir contenido no presente en el articulo original, especialmente en documentos largos o con terminologia especializada.
- Cobertura linguistica limitada al malayalam; no se garantiza un comportamiento correcto en otros idiomas ni en code-switching.
- Longitud de contexto no documentada: no se especifica la ventana maxima soportada, lo que dificulta planificar el truncado de articulos largos.
- Entrenado sobre un split de 39.743 documentos y evaluado sobre 837; el tamano reducido del conjunto de test limita la generalizacion de las metricas reportadas.
- No se documentan cuantizaciones oficiales ni recetas de despliegue en produccion; las estimaciones de VRAM son calculadas a partir del numero de parametros.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo derivado de un backbone entrenado en idiomas indios, puede heredar sesgos del modelo base.
- El repositorio tiene un numero muy bajo de descargas (18) y ninguna valoracion, lo que reduce la evidencia externa sobre su robustez en uso real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/sarvam1-dapt-general-malayalam-summarisation
- Modelo base sarvam-1: https://huggingface.co/sarvamai/sarvam-1
- Dataset de resumen en malayalam: https://huggingface.co/datasets/Navneeth017/malayalam-abstractive-summarisation
- Articulo SPELLL 2026: https://doi.org/10.1007/978-3-032-47180-2_15
- Licencia (LICENSE.md en el repositorio del modelo): https://huggingface.co/Navneeth017/sarvam1-dapt-general-malayalam-summarisation/blob/main/LICENSE.md
