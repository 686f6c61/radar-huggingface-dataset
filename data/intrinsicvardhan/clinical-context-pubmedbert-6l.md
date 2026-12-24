# intrinsicvardhan/clinical-context-pubmedbert-6l

## Resumen

`clinical-context-pubmedbert-6l` es un clasificador de contexto clínico en inglés desarrollado por el usuario intrinsicvardhan. Dado un fragmento de texto clínico y el span de caracteres de una entidad biomédica, el modelo determina si el texto afirma que esa entidad está presente, ausente (negada) o incierta (matizada o posible). Es un artefacto de investigación orientado a tareas de detección de negación y estado de aserción, no a decisiones clínicas.

Se trata de un estudiante destilado de 6 capas (la mitad de profundidad) obtenido a partir de `intrinsicvardhan/clinical-context-pubmedbert` (12 capas), que a su vez parte de `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext`. Con 66,4 millones de parámetros, se presenta como una alternativa aproximadamente dos veces más rápida en CPU que su profesor, con un coste de rendimiento medido de -0,027 macro-F1 en el split de test.

Su relevancia actual radica en que aborda una pieza concreta del pipeline de extracción de información clínica (el estado de aserción de entidades) con evaluación pre-registrada, intervalos de confianza y comparación formal de no-inferioridad frente al profesor. El repositorio es pequeño (0,3 GB) y el modelo se distribuye con licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (PubMedBERT/BERT base) con 6 de 12 capas del encoder (capas 0, 2, 4, 6, 8 y 10), marcador `[E]` y cabeza lineal de clasificación |
| Parametros totales | 66.368.259 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_length` de 192 tokens durante el entrenamiento (configurable en `config.json`) |
| Tipos de cuantizacion | Dinámica int8 aplicada a capas lineales (`torch.ao.quantization.quantize_dynamic`), con pesos de 253 MB a 132 MB y caída de -0,025 macro-F1 en dev |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `model.safetensors` (más `config.json` y `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT derivado de PubMedBERT, reducido a la mitad de profundidad: conserva únicamente las capas 0, 2, 4, 6, 8 y 10 del encoder original. La clasificación se realiza pasando el estado oculto en la posición del marcador `[E]` (insertado en el span de la entidad) por una capa lineal que produce tres etiquetas: `present`, `absent` y `uncertain`. No es un modelo compatible con `transformers.AutoModel`; se carga mediante el módulo personalizado `ContextClassifier` del paquete `clinical-insights-pipeline`.

El entrenamiento se basó en destilación de conocimiento desde el profesor de 12 capas, con una pérdida combinada `α·T²·KL(profesor/T ‖ estudiante/T) + (1−α)·cross-entropy(gold)`, con T = 2,0 y α = 0,9. Las salidas del profesor son sus logits in-sample sobre el split de entrenamiento. Los datos provienen de MACCROBAT2020 (CC BY 4.0), concretamente 8.979 ejemplos de entrenamiento en alcance, divididos por documento. La configuración fue AdamW, tasa de aprendizaje 3e-05, batch size 16, longitud máxima 192, 8 épocas con selección de la mejor época en dev (época 5), semilla 0 y una única ejecución sobre una NVIDIA Tesla T4. La elección de hiperparámetros (señal del profesor in-sample frente a out-of-fold, T ∈ {1, 2, 4} × α ∈ {0,5, 0,9} con 3 semillas, y dos estudiantes más pequeños descartados) se documenta en `docs/distillation_plan.md` del repositorio.

## Capacidades

- Clasificación de estado de aserción de entidades clínicas en tres clases: presente, ausente (negación) y incierta (hedging o posibilidad).
- Detección de negación binaria evaluada frente a NegEx (macro-F1 binaria de 0,965 en test).
- Procesamiento de contexto clínico en inglés, orientado a frases o fragmentos con el span de la entidad indicado por posición de caracteres.
- Distinción de menciones inciertas (por ejemplo, diagnósticos diferenciales o hallazgos posibles), aunque es precisamente la clase donde más difiere del profesor.
- Inferencia en CPU y GPU, con soporte de cuantización dinámica int8 para despliegue en entornos con recursos limitados.
- Integración como componente de un pipeline de extracción de entidades: no genera texto libre, no hace tool calling ni soporta agentes.

## Casos de uso

- Construcción de pipelines de extracción de información clínica: tras un NER biomédico que detecte entidades (enfermedades, fármacos, procedimientos), este modelo determina si cada mención se afirma, se niega o se califica como incierta, lo que permite filtrar hallazgos ausentes antes de poblar una base estructurada.
- Normalización de informes de alta o notas clínicas en entornos de investigación: identificar sistemáticamente diagnósticos negados ("no evidence of pneumothorax") para no contabilizarlos como hallazgos positivos en estudios retrospectivos.
- Procesamiento por lotes en CPU en entornos sin GPU: con 52 ms por entidad en fp32 y 22 ms en int8 a batch 1 (Xeon a 2,00 GHz, 4 hilos), es adecuado para anotar corpus grandes donde el coste de GPU no está justificado y la latencia por elemento no es crítica.
- Componente de vigilancia de literatura biomédica: al estar entrenado sobre MACCROBAT2020 y derivar de PubMedBERT, puede aplicarse a resúmenes de PubMed para separar afirmaciones positivas de hipótesis o negaciones en extracción de evidencia.
- Anotación asistida en creación de datasets clínicos: preetiquetado de menciones en corpus con revisión humana posterior, aprovechando que el modelo expone puntuaciones por clase.
- Despliegue en dispositivos o servidores modestos: con cuantización int8 los pesos bajan a 132 MB, lo que permite ejecutarlo en contenedores pequeños o entornos edge con CPU.
- Evaluación comparativa de destilación: como referencia reproducible (plan pre-registrado, semilla fija, scripts en el repositorio) para investigadores que estudian el compromiso velocidad-fidelidad en destilación de encoders biomédicos.

## Benchmarks y rendimiento

Split de test (1.786 ejemplos en alcance, 30 documentos no vistos), puntuado una sola vez en CPU con plan pre-registrado:

| Modelo | Macro-F1 test (IC 95 %) | F1 absent | F1 uncertain | NegEx macro-F1 binaria |
|---|---|---|---|---|
| Profesor (12 capas) | 0,826 (0,758–0,885) | 0,879 | 0,615 | 0,972 |
| Este modelo | 0,799 (0,732–0,866) | 0,865 | 0,549 | 0,965 |
| Este modelo, int8 dinámico | 0,776 (0,709–0,849) | 0,858 | 0,490 | 0,967 |

Comparaciones pre-registradas (modelo menos profesor, bootstrap emparejado por documento en MACCROBAT y por frase en NegEx; no inferior significa cota inferior > -0,03):

| Hipótesis | Comparación | Diferencia (IC 95 %) | Veredicto |
|---|---|---|---|
| H1 | Este modelo, test MACCROBAT (primaria) | -0,027 (-0,105 a +0,046) | Inconcluyente |
| H2 | int8, test MACCROBAT | -0,049 (-0,129 a +0,030) | Inconcluyente |
| H3 | Este modelo, NegEx (binaria) | -0,008 (-0,016 a +0,000) | No inferior |
| H4 | int8, NegEx (binaria) | -0,005 (-0,013 a +0,003) | No inferior |

Split de dev (1.748 ejemplos), resultados optimistas porque la configuración y la época se eligieron sobre dev: macro-F1 0,884, accuracy 0,981.

| Etiqueta | Precisión | Recall | F1 | Soporte |
|---|---|---|---|---|
| present | 0,991 | 0,989 | 0,990 | 1605 |
| absent | 0,871 | 0,923 | 0,896 | 117 |
| uncertain | 0,857 | 0,692 | 0,766 | 26 |

Velocidad en CPU (Intel Xeon a 2,00 GHz, 4 hilos; ms por entidad):

| | Profesor, fp32 / int8 | Este modelo, fp32 / int8 |
|---|---|---|
| Batch 1 | 104 / 43 | 52 / 22 |
| Batch 32 | 86 / 71 | 44 / 37 |

## Requisitos de hardware

- VRAM/inferencia en fp32: entre aproximadamente 0,27 GB de pesos (253 MB) y menos de 1 GB de memoria total, dado que el contexto máximo es de 192 tokens y el tamaño de lote es pequeño.
- Inferencia en int8 dinámico: pesos de 132 MB, por debajo de 0,5 GB de memoria total en la mayoría de configuraciones.
- Cabe en CPU y en cualquier GPU consumer con bajo consumo de VRAM (incluso GPUs integradas); la model card reporta todas las mediciones en CPU.
- GPUs utilizadas en entrenamiento: una NVIDIA Tesla T4 para la ejecución de destilación.
- Entrenamiento/evaluación reportados: Kaggle Intel Xeon a 2,00 GHz con 4 hilos, torch 2.16.0+cpu.
- Opciones de despliegue: carga mediante el paquete `clinical-insights-pipeline` (`ContextClassifier.load(...)`); la model card no documenta exportación a vLLM, llama.cpp, Ollama ni TGI, y el modelo no se carga con `transformers.AutoModel`.
- Latencia reportada: 52 ms por entidad en fp32 y 22 ms en int8 a batch 1; 44 ms y 37 ms a batch 32.
- Throughput implicado: aproximadamente 19 entidades/s en fp32 y 45 entidades/s en int8 a batch 1 en CPU (calculado a partir de la latencia reportada).

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Macro-F1 MACCROBAT (test) | NegEx binaria | Licencia |
|---|---|---|---|---|---|---|
| Profesor: intrinsicvardhan/clinical-context-pubmedbert | No disponible en la información | 12 | 192 (entrenamiento) | 0,826 | 0,972 | No disponible |
| Este modelo (intrinsicvardhan/clinical-context-pubmedbert-6l) | 66,4 M | 6 | 192 (entrenamiento) | 0,799 | 0,965 | CC BY 4.0 |
| Base: microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext | No disponible en la información | 12 | No disponible | No disponible (no es clasificador de aserción) | No disponible | No disponible |

No se dispone de datos en la información proporcionada sobre otros clasificadores de negación/aserción comparables (por ejemplo, NegEx puro u otros modelos clínicos) más allá de los reportados en la model card.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que no debe usarse para decisiones clínicas.
- La hipótesis primaria de no-inferioridad frente al profesor resultó inconcluyente (-0,027 macro-F1, IC 95 % -0,105 a +0,046). El autor recomienda usar el profesor salvo que la velocidad en CPU predomine sobre la detección de menciones inciertas.
- Subdetección sistemática de la clase `uncertain`: en test predijo 22 inciertas frente a las 36 del profesor y las 29 reales, con 14 aciertos frente a 20 del profesor. Con menos de 30 ejemplos inciertos por split, la diferencia puede depender de unas pocas frases.
- Volumen de la clase minoritaria (`uncertain`) muy bajo (26 en dev, 29 en test), lo que hace que las métricas de esa clase tengan alta varianza.
- La cuantización int8 dinámica reduce el rendimiento (macro-F1 de 0,776 en test, -0,049 frente al profesor, no inferior en NegEx) y cambia 7 de 1.748 etiquetas en dev.
- Solo inglés; no se declara soporte multilingüe.
- Entrenado únicamente sobre MACCROBAT2020: la generalización a otros dominios clínicos, idiomas o esquemas de anotación no está evaluada.
- Requiere el span de la entidad como entrada (inicio y fin en caracteres) y no funciona como modelo de texto libre; además, necesita el paquete `clinical-insights-pipeline` para cargarse.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de uso derivadas del dataset MACCROBAT2020 (también CC BY 4.0) y del modelo base.
- Riesgo de alucinación no aplicable en el sentido generativo (es un clasificador), pero sí de errores de clasificación en textos ambiguos o negaciones complejas.
- No hay descargas ni likes registrados en el Hub en el momento de la consulta; no existe evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/intrinsicvardhan/clinical-context-pubmedbert-6l
- Modelo profesor: https://huggingface.co/intrinsicvardhan/clinical-context-pubmedbert
- Modelo base (PubMedBERT): https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Repositorio de código, experimentos y evaluación: https://github.com/aadityadas-procDNA/clinical-insights-pipeline (licencia MIT)
