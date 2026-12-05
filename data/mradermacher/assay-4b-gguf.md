# mradermacher/assay-4b-GGUF

## Resumen

Assay-4b es un modelo de clasificación de texto y toma de decisiones calibrada, desarrollado originalmente por Berk (repositorio base `Berk/assay-4b`) y cuantizado a formato GGUF por mradermacher. Con 4.022.468.096 parámetros (~4.000 millones), está diseñado para producir salidas estructuradas con calibración explícita y soporte de predicción conformal, lo que lo orienta a tareas donde la fiabilidad de la confianza importa tanto como la etiqueta predicha. La versión aquí documentada es una distribución de cuantizaciones estáticas generadas con llama.cpp a partir de los pesos originales en transformers.

El modelo se presenta como un "decision-model" especializado en clasificación de texto y salida estructurada, no como un modelo generativo de propósito general. Su relevancia actual radica en la creciente demanda de componentes que no solo clasifiquen, sino que reporten incertidumbre calibrada, algo crítico en pipelines de moderación, enrutamiento o verificación automatizada donde un falso positivo con alta confianza resulta caro.

La licencia Apache 2.0 y el soporte de GGUF lo hacen desplegable en entornos con recursos limitados, aunque su idioma declarado es únicamente inglés y no se dispone de información pública sobre arquitectura interna, datos de entrenamiento o benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base en transformers; pesos cuantizados para llama.cpp) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base original en safetensors/transformers |
| Tamano del repo | 36,4 GB (conjunto completo de cuantizaciones) |
| Pipeline | text-classification |
| Etiquetas | assay, decision-model, calibrated, conformal-prediction, structured-output, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de información pública en la documentación proporcionada sobre la arquitectura interna del modelo base `Berk/assay-4b`: no se especifica si emplea un transformer denso estándar, una variante con atención lineal u otra disposición, ni se detalla el número de capas, dimensión oculta o cabezas de atención. El dato objetivo disponible es el recuento de parámetros (4,02 B) y su encuadre como modelo de clasificación de texto con salida estructurada.

Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. Las etiquetas de la model card (`calibrated`, `conformal-prediction`, `decision-model`) sugieren un entrenamiento orientado a producir probabilidades calibradas y posiblemente predicciones con garantías conformales, pero se trata de una inferencia a partir de las etiquetas, no de un dato confirmado en la documentación. La cuantización fue realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, generando cuantizaciones estáticas (sin imatrix/weighted) para su uso con llama.cpp.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, por lo que su función principal es asignar etiquetas a entradas textuales.
- Salida estructurada: la etiqueta `structured-output` indica que el modelo puede producir respuestas en formatos parseables (por ejemplo, JSON), adecuadas para integración en sistemas.
- Calibración de confianza: la etiqueta `calibrated` apunta a que las probabilidades emitidas buscan ser fiables, no solo ordenadas.
- Predicción conformal: la etiqueta `conformal-prediction` sugiere soporte para conjuntos de predicción con cobertura estadística garantizada, aunque no se detalla la implementación.
- Toma de decisiones: el encuadre como `decision-model` lo orienta a tareas de enrutamiento o veredicto binario/multiclase.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse a través de infraestructura de inferencia estándar.
- Multilingüismo: limitado al inglés según la model card.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la documentación.
- Visión, audio o modo thinking: no disponibles.

## Casos de uso

- Moderación de contenido: el modelo puede clasificar textos entrantes en categorías de riesgo y, gracias a su calibración declarada, adjuntar un nivel de confianza que permita a un sistema humano revisar solo los casos límite, reduciendo la carga de revisión manual.
- Enrutamiento de consultas en atención al cliente: dado un mensaje de usuario, asignarlo a un departamento o flujo concreto; la salida estructurada facilita el parseo directo por el orquestador sin postprocesado frágil.
- Verificación de salidas de otros modelos: usar el modelo como clasificador de validez o toxicidad sobre respuestas generadas por un LLM mayor, aprovechando su tamaño reducido para desplegarlo como guardarraíl de baja latencia.
- Clasificación de documentos en pipelines ETL: etiquetar tickets, correos o incidencias en categorías operativas dentro de un flujo de ingesta, con despliegue local en CPU o GPU modesta mediante llama.cpp.
- Detección de intención en asistentes conversacionales: identificar la intención del turno del usuario y derivar a la herramienta adecuada; su naturaleza de clasificador lo hace más barato que invocar un LLM generativo para esta tarea.
- Filtrado previo en sistemas de recuperación: decidir si un fragmento recuperado es relevante para la consulta antes de pasarlo a un modelo generador, reduciendo coste y alucinaciones en la fase de generación.
- Control de calidad en anotación: preetiquetar datos para revisión humana, usando la confianza calibrada para priorizar qué ejemplos necesitan revisión experta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: ~1,8 GB de pesos.
  - Q3_K_S / Q3_K_M / Q3_K_L: ~2,0–2,3 GB.
  - IQ4_XS: ~2,4 GB.
  - Q4_K_S / Q4_K_M: ~2,5–2,6 GB (recomendadas por el autor por velocidad).
  - Q5_K_S / Q5_K_M: ~2,9–3,0 GB.
  - Q6_K: ~3,4 GB.
  - Q8_0: ~4,4 GB.
  - f16: ~8,2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar Q4_K_M; una RTX 3060 de 12 GB o superior permite Q8_0 con holgura. Para f16 se recomienda una GPU de 12 GB o más (RTX 4070, RTX 4080, A10). Para despliegue de alto throughput, A100 o H100 son válidas aunque sobredimensionadas para 4 B parámetros.
- Cabe en GPU consumer: sí, en todas las cuantizaciones hasta Q8_0; f16 requiere GPU de gama media-alta o ejecución en CPU.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), servidores compatibles con endpoints (la etiqueta `endpoints_compatible` lo indica), y el modelo base original vía transformers. vLLM y TGI no están confirmados para esta cuantización GGUF en la documentación.
- Latencia y throughput: no disponibles. Para un modelo de 4 B en Q4_K_M sobre GPU consumer cabe esperar decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, se puede contrastar con clasificadores basados en BERT de tamaño similar (por ejemplo, DeBERTa-v3-large, ~435 M de parámetros) o con LLMs pequeños de 3–4 B usados como clasificadores (Phi-3-mini, Llama-3.2-3B), pero no hay datos de rendimiento de Assay-4b que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Assay-4b (este) | ~4,02 B | no disponible | Apache 2.0 | GGUF, safetensors | Clasificación calibrada, solo inglés |
| DeBERTa-v3-large | ~435 M | 512 tokens | MIT | safetensors | Clasificador encoder, mucho más pequeño |
| Llama-3.2-3B | ~3,2 B | 128k tokens | Llama 3.2 Community | GGUF, safetensors | Generativo, no especializado en calibración |
| Phi-3-mini | ~3,8 B | 4k/128k tokens | MIT | GGUF, safetensors | Generativo, requiere prompting para clasificar |

## Limitaciones y advertencias

- Idioma: solo inglés declarado; su uso en castellano u otros idiomas no está validado y probablemente degrade la calidad.
- Arquitectura y entrenamiento no documentados: la ausencia de información sobre datos de entrenamiento impide evaluar sesgos de dominio o de composición del corpus.
- Riesgo de alucinación: al ser un clasificador, el riesgo se traduce en etiquetas erróneas con confianza alta; la calibración declarada debe validarse empíricamente en el dominio de destino antes de confiar en ella.
- Calibración no verificada: la etiqueta `calibrated` proviene del autor del modelo base; no se aportan métricas de calibración (ECE, Brier) en la documentación disponible.
- Cobertura conformal no especificada: no se detalla el método de predicción conformal ni las garantías de cobertura empírica.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base `Berk/assay-4b` por si añade restricciones adicionales.
- Cuantizaciones estáticas sin imatrix: el autor indica que no hay cuantizaciones ponderadas; las versiones de baja precisión (Q2_K, Q3_K_M) pueden degradar la calibración, algo especialmente sensible en un modelo cuyo valor reside en la fiabilidad de sus probabilidades.
- Contexto desconocido: no se puede planificar su uso en documentos largos sin confirmar la ventana de contexto del modelo base.
- Madurez: 119 descargas y 0 likes en el momento de la consulta; ecosistema y validación comunitaria muy limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/assay-4b-GGUF
- Modelo base: https://huggingface.co/Berk/assay-4b
- Página de descargas del cuantizador: https://hf.tst.eu/model#assay-4b-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
