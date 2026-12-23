# Data-Dumpster-Fire/scihigh-scifive-copycoverage

## Resumen

SciHigh-SciFive-CopyCoverage es un modelo T5-base (encoder-decoder, 222,9 millones de parametros) afinado para generar *research highlights* —los enunciados breves tipo vineta que resumen las contribuciones principales de un articulo cientifico— a partir de un abstract en ingles. Lo desarrollan Saisaravanan S y Neeraja R, del Departamento de Ingenieria Informatica y de la Computacion del Sri Sivasubramaniya Nadar College of Engineering (Chennai, India), y se presenta como nota de trabajo en la pista SciHigh de FIRE 2026 (Kolkata, diciembre de 2026).

El modelo parte de `razent/SciFive-base-Pubmed_PMC` y se afina sobre la particion MixSub liberada por la pista SciHigh (10.000 pares abstract-highlights de entrenamiento). Su aportacion tecnica es el objetivo de entrenamiento: una distribucion pointer-generator que mezcla el softmax del vocabulario con una distribucion de copia sobre los tokens de la fuente, mas una penalizacion de cobertura (coverage loss) para reducir repeticiones. Es relevante ahora porque la generacion automatica de highlights cientificos es una tarea de resumen abstractivo poco cubierta con modelos abiertos y de tamano manejable, y porque el modelo se distribuye en safetensors con la libreria `transformers`.

Conviene subir las expectativas: el componente de copia y cobertura actua **solo durante el entrenamiento**. El repositorio contiene un `T5ForConditionalGeneration` estandar, sin gate de copia en inferencia, y sin evaluacion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5-base encoder-decoder (transformer denso) |
| Parametros totales | 222.903.552 (aprox. 223,3 M con la cabeza de copia usada en entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens de entrada / 100 tokens de salida |
| Tipos de cuantizacion | no disponible (repo en safetensors fp32/fp16; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible (el README deja la eleccion de licencia como TODO; el articulo es CC BY 4.0) |
| Formato de pesos | safetensors (repo de 0,9 GB); `pg_head.pt` adicional, no necesario para inferencia |

## Arquitectura y entrenamiento

La base es SciFive-base-PubMed_PMC, un T5-base (12 capas de encoder y 12 de decoder, atencion con 12 cabezas) preentrenado con el corpus biomedico PubMed/PMC. Sobre esa base se anade, unicamente en entrenamiento, un mecanismo pointer-generator: en cada paso de decodificacion la distribucion final es P(w) = p_gen · P_vocab(w) + (1 − p_gen) · P_copy(w), donde P_copy(w) es la masa de atencion cruzada de la ultima capa de decoder (promediada sobre cabezas) sobre las posiciones fuente que contienen w, y p_gen es una compuerta aprendida por una pequena red feed-forward (256 unidades ocultas, tanh y sigmoide) a partir del estado del decoder y del contexto de atencion. El vector de cobertura c_t acumula la atencion pasada y la perdida de cobertura L_cov penaliza la atencion repetida sobre las mismas posiciones fuente. La perdida total es NLL + λ_cov · L_cov con λ_cov = 1.0 y sin label smoothing.

Los datos son la particion MixSub de la pista SciHigh: 10.000 instancias de entrenamiento, 1.985 de validacion y 1.840 de test (highlights de test enmascarados en el momento del envio). MixSub procede de 19.785 articulos de ScienceDirect de 2020 con abstract y highlights escritos por autores. Los abstracts promedian unas 148 palabras (percentil 95: 293) y los highlights de referencia unas 52 palabras (percentil 95: 82). El preprocesado antepone el prefijo "summarize: " al abstract y trunca entradas de mas de 384 tokens y objetivos de mas de 100 tokens.

El ajuste se hizo en una unica GPU NVIDIA RTX 4050 de portatil con 6 GB de VRAM: batch 2 con acumulacion de gradientes de 8 (lote efectivo 16), learning rate 3e-5, 2 epocas, AdamW con decaimiento lineal, weight decay 0,01, precision fp16, 1.250 pasos de optimizador, semilla 42 y 2 h 7 min de tiempo total. La seleccion de checkpoint se hizo por early stopping (paciencia 2) sobre ROUGE-L de validacion, eligiendo el checkpoint de la epoca 2. Los hiperparametros se fijaron de antemano, sin busqueda.

## Capacidades

- Generacion de resumen abstractivo en ingles: convierte un abstract cientifico en una lista de enunciados breves tipo vineta (research highlights).
- Control de repeticion: la decodificacion recomendada con `no_repeat_ngram_size=4` (bloqueo de 4-gramas) reduce las repeticiones; el autor lo marca como "run 2" y muy recomendable.
- Decodificacion por haz: configuracion recomendada `num_beams=4`, `max_length=100`.
- Dominio cientifico y biomedico: hereda del preentrenamiento SciFive sobre PubMed/PMC, por lo que maneja vocabulario tecnico.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso explicito, vision, audio ni modo "thinking".
- Capacidad multilingue: solo ingles.
- Al ser un T5 text2text-generation, acepta cualquier instruccion con prefijo de tarea, aunque el unico prefijo validado es "summarize: ".

## Casos de uso

- Borrador de highlights para autores: dado un abstract en ingles, el modelo produce una primera version de los puntos clave que el autor revisa y edita antes de enviar el articulo. Adecuado porque la tarea es exactamente la de entrenamiento y el coste de inferencia es bajo (223 M de parametros).
- Apoyo a revisores y editores de revistas: generar un resumen estructurado rapido de las contribuciones declaradas para triage de manuscritos, siempre con revision humana.
- Investigacion en resumen abstractivo cientifico: linea base reproducible para comparar objetivos de entrenamiento (NLL puro frente a pointer-generator + coverage) sobre MixSub/SciHigh.
- Estudio de control de repeticion en decodificacion: el modelo permite comparar configuraciones de decodificacion (sin bloqueo de n-gramas frente a `no_repeat_ngram_size=4`) y medir su efecto en ROUGE, METEOR y BERTScore.
- Indexacion asistida de literatura: pre-generar candidatos de highlights para portales internos de documentacion cientifica, con un paso posterior de validacion humana antes de publicar metadatos.
- Extraccion de contribuciones para revision sistematica: procesar lotes de abstracts de un area concreta y agrupar los highlights generados para identificar temas recurrentes, dado el bajo coste por documento.
- Prototipado en entornos con recursos limitados: al caber en una GPU de 6 GB y en CPU con cuantizacion no documentada, sirve para demos docentes o pipelines de investigacion sin infraestructura de datacenter.

## Benchmarks y rendimiento

El README solo incluye puntuaciones de **validacion** en porcentaje y la informacion disponible se corta antes de mostrar la tabla completa. Los datos disponibles indican que se evalua con ROUGE (F1), METEOR y BERTScore, pero no se han publicado en la informacion proporcionada los valores numericos concretos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 a 2 GB en fp32/fp16 para los 223 M de parametros mas el estado de decodificacion con haz de 4; el modelo se entreno en una GPU de 6 GB, lo que confirma que cabe con holgura.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio autor uso una RTX 4050 de portatil (6 GB). Para lotes grandes o servicio concurrente, A100 o H100 son sobredimensionadas pero utiles para throughput.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas (RTX 3050, 3060, 4050, 4060, etc.) y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (referencia oficial), Text Generation Inference (el repo lleva el tag `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime que cargue safetensors de T5; no se documentan recetas de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible. El coste de entrenamiento (2 h 7 min para 1.250 pasos en una RTX 4050 con haz de 4 en validacion) sugiere inferencia del orden de decenas o centenas de milisegundos por abstract en GPU consumer, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SciHigh-SciFive-CopyCoverage (este) | 222,9 M | 384 entrada / 100 salida | Highlights cientificos | no disponible | Hugging Face, safetensors |
| razent/SciFive-base-Pubmed_PMC | ~223 M | 512 (T5-base) | Resumen biomedico generico | no disponible en la informacion | Hugging Face |
| T5-base (google-t5) | 223 M | 512 | Text2text general | Apache 2.0 | Hugging Face |
| BART-large-CNN | ~406 M | 1024 | Resumen de noticias en ingles | MIT | Hugging Face |

Frente a SciFive-base-Pubmed_PMC, este modelo anade el afinado especifico de highlights con MixSub y el objetivo de copia/cobertura, a costa de una ventana de entrada mas corta (384 frente a 512). Frente a T5-base generico, la ventaja es el dominio cientifico y la tarea concreta; la desventaja es la falta de licencia declarada y la ausencia de evaluacion humana. Frente a BART-large-CNN, es mas pequeno y de dominio cientifico, aunque no esta entrenado para resumen de noticias.

## Limitaciones y advertencias

- El gate de copia y la penalizacion de cobertura solo actuan en entrenamiento; en inferencia el modelo es un T5 estandar, por lo que sin `no_repeat_ngram_size=4` las salidas son a menudo repetitivas.
- No se realizo evaluacion humana y los autores no reclaman aptitud para indexacion; el uso previsto es borrador con revision humana.
- Riesgo de alucinacion: como todo modelo abstractivo, puede generar afirmaciones no presentes en el abstract; no debe usarse para publicar highlights sin verificacion.
- Licencia no declarada en el repositorio (el README deja la eleccion como TODO y remite a los terminos del modelo base); antes de uso comercial hay que comprobar la licencia de `razent/SciFive-base-Pubmed_PMC`.
- Solo ingles; no hay soporte multilingue.
- Ventana de entrada limitada a 384 tokens, lo que trunca abstracts largos (el percentil 95 ronda las 293 palabras, pero algunos superan el limite).
- Entrenado con 10.000 ejemplos y 2 epocas en una GPU de 6 GB: la cobertura de dominios cientificos es la de MixSub (articulos ScienceDirect de 2020), con posible sesgo hacia ese estilo editorial.
- El checkpoint se selecciono por ROUGE-L de validacion; no hay garantia de que sea optimo para otras metricas como BERTScore o METEOR.
- El repositorio tiene muy poca traccion (83 descargas, 0 likes) y no hay demo publica ni evaluacion en test disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Data-Dumpster-Fire/scihigh-scifive-copycoverage
- Modelo base: https://huggingface.co/razent/SciFive-base-Pubmed_PMC
- Paper de SciFive (arXiv:2106.03598): https://arxiv.org/abs/2106.03598
- Referencia arXiv:2601.11582 (citada en los tags; no verificada en la informacion disponible): https://arxiv.org/abs/2601.11582
- Pista SciHigh, FIRE 2026 (Kolkata, 17-20 de diciembre de 2026): no disponible
- Repositorio de codigo: no disponible
