# aitf-komdigi/KomdigiPNP-PJOclassification-4B-SFT

## Resumen

KomdigiPNP-PJOclassification-4B-SFT es un ajuste fino supervisado del modelo base Qwen3-4B-Base, desarrollado por el equipo AITF Tim 1 (vinculado al ecosistema Komdigi). Su proposito es concreto y acotado: detectar promocion de apuestas online (judi online, en indonesio) en comentarios de redes sociales en bahasa Indonesia. Para cada comentario, el modelo emite un objeto JSON con tres campos: `label` (JUDOL o BUKAN_JUDOL), `reasoning` (justificacion breve) y `confidence_score` (entero de 0 a 100).

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B-Base y se ha especializado mediante QLoRA NF4 (rank 16, alpha 32) sobre un dataset propio de 16.650 comentarios extraidos de YouTube, Instagram, TikTok y Facebook, balanceado al 50 % entre clases. El resultado es un clasificador generativo que combina la etiqueta con una explicacion en lenguaje natural, lo que facilita la revision humana y la auditoria de moderacion.

Su relevancia actual radica en el caso de uso: la moderacion automatizada de contenido de juego ilegal en plataformas sociales de Indonesia, un problema regulatorio activo. No es un modelo de proposito general, sino un componente de pipeline de moderacion con un formato de salida estrictamente definido y un contexto de trabajo de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con QLoRA NF4 |
| Parametros totales | no disponible (el nombre indica 4B; el recuento no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (limite usado en entrenamiento e inferencia) |
| Tipos de cuantizacion | Pesos publicados en merged_16bit (BF16); entrenamiento en QLoRA NF4 |
| Idiomas soportados | Indonesio (id) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged_16bit, BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only denso de la familia Qwen3. Sobre el se aplica un ajuste fino supervisado con QLoRA en cuantizacion NF4, con adaptadores de rank 16, alpha 32 y dropout 0. El entrenamiento cubre 2 epochs, 1.666 pasos de optimizador, batch efectivo de 16 (batch 4 x acumulacion de gradiente 4), learning rate 2e-4 y semilla 42, con una longitud maxima de secuencia de 2.048 tokens. Se ejecuto en una NVIDIA A100-SXM4-40GB y alcanzo una perdida media de entrenamiento de 0,369678.

El formato de entrenamiento es ChatML con la perdida calculada solo sobre la respuesta del asistente. El dataset AITF Tim 1 `v8-r1` contiene 16.650 comentarios balanceados: 13.318 para entrenamiento, 1.666 para validacion y 1.666 para test, con 8.325 ejemplos JUDOL y 8.325 BUKAN_JUDOL en total. La innovacion tecnica principal no esta en la arquitectura, sino en la formulacion de la tarea: clasificacion binaria expresada como generacion de JSON estructurado con justificacion y puntuacion de confianza, lo que permite trazabilidad de cada decision.

## Capacidades

- Clasificacion binaria de comentarios en indonesio en las categorias JUDOL y BUKAN_JUDOL.
- Generacion de justificacion textual (`reasoning`) que explica la decision de etiquetado.
- Emision de una puntuacion de confianza entera (0-100) por prediccion.
- Salida en JSON estructurado, apta para consumo programatico directo.
- Procesamiento de comentarios con metadatos de plataforma (por ejemplo, `[Platform: youtube]`).
- Manejo de conversaciones multi-turno mediante plantilla de chat ChatML.
- Desactivacion del modo de razonamiento interno (`enable_thinking=False`) para respuestas directas y deterministas con `do_sample=False`.

## Casos de uso

- Moderacion automatizada de comentarios en YouTube, Instagram, TikTok y Facebook: el modelo clasifica cada comentario y devuelve la etiqueta con justificacion, integrándose en un pipeline que escala a miles de comentarios por hora.
- Filtrado previo a revision humana: los comentarios marcados como JUDOL con alta `confidence_score` se enrutan a colas de moderacion prioritaria, reduciendo la carga manual.
- Auditoria y trazabilidad regulatoria: el campo `reasoning` documenta por que se etiqueto un comentario, lo que facilita la defensa ante reclamaciones o auditorias de cumplimiento.
- Analisis de tendencias de promocion de juego ilegal: agregando predicciones por plataforma y periodo se pueden detectar campanas coordinadas de spam de marcas de apuestas.
- Construccion de datasets de moderacion: el modelo puede pre-etiquetar grandes volumenes de comentarios que luego se revisan y se usan para reentrenar clasificadores mas ligeros.
- Integracion en APIs de trust and safety: al devolver JSON validado, se puede exponer como endpoint de clasificacion dentro de una plataforma de gestion de contenido.
- Deteccion de promocion encubierta: el criterio de etiqueta contempla la insercion de marcas de apuestas en comentarios aparentemente normales, un patron que los filtros por palabras clave no capturan.

## Benchmarks y rendimiento

| Metrica | Validacion (1.666) | Test (1.666) |
|---|---:|---:|
| Exactitud | 99,40 % | 99,64 % |
| F1-macro | 99,43 % | 99,67 % |
| Precision JUDOL | 99,88 % | 99,64 % |
| Recall JUDOL | 99,04 % | 99,64 % |
| JSON valido | 1.665/1.666 (99,94 %) | 1.665/1.666 (99,94 %) |

Calidad del razonamiento (sobre 3.330 predicciones validas de val y test, cobertura del 99,94 %):

| Metrica | Valor |
|---|---:|
| BLEU | 0,3705 |
| ROUGE-1 | 0,6495 |
| ROUGE-2 | 0,4317 |
| ROUGE-L | 0,6009 |
| BERTScore-F1 | 0,8506 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 8,1 GB, por lo que se necesita una GPU con al menos 10-12 GB de memoria libre para cargar los pesos completos.
- Cuantizacion adicional (4 bits u 8 bits) permitiria reducir el requisito a aproximadamente 3-5 GB, aunque no se han publicado pesos GGUF ni cuantizados en el repositorio.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (usada en entrenamiento); para inferencia son suficientes tarjetas consumer de gama alta como RTX 4090 (24 GB) o RTX 3090 (24 GB), e incluso RTX 4070 Ti (12 GB) en BF16 ajustado.
- Despliegue: compatible con transformers, text-generation-inference (TGI) y endpoints compatibles segun los tags del repositorio. No se han publicado pesos GGUF, por lo que llama.cpp y Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles. La generacion esta limitada a un maximo de 288 tokens nuevos y usa decodificacion greedy (`do_sample=False`), lo que mantiene la latencia acotada, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiPNP-PJOclassification-4B-SFT | 4B (segun nombre) | 2.048 | Clasificacion de apuestas en indonesio | no disponible | Hugging Face |
| Qwen3-4B-Base | 4B | 32.768 (tipico en Qwen3) | Modelo base generalista | Apache 2.0 (Qwen3) | Hugging Face |
| Clasificadores BERT indonesios (IndoBERT, etc.) | 110M-340M | 512 | Clasificacion de texto | variable | Hugging Face |

La comparativa con clasificadores BERT es la mas relevante en coste: un modelo tipo IndoBERT ocupa ordenes de magnitud menos memoria y es mas rapido, pero no genera justificacion ni puntuacion de confianza. Frente a Qwen3-4B-Base, este ajuste sacrifica generalidad y contexto largo a cambio de una tarea muy especializada con formato de salida fijo. No se dispone de comparaciones publicadas con otros sistemas de moderacion de juego online.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en bahasa Indonesia; su uso en otros idiomas no esta validado.
- La ventana de contexto efectiva es de 2.048 tokens, insuficiente para comentarios o hilos largos.
- El dataset de evaluacion proviene de la misma distribucion que el de entrenamiento (mismo pipeline AITF Tim 1 `v8-r1`); las metricas del 99 % pueden no generalizar a plataformas, jergas o campanas nuevas.
- El criterio de etiqueta excluye explicitamente terminos aislados como gacor, maxwin o WD cuando no hay evidencia suficiente de promocion, lo que puede generar falsos negativos en promociones muy sutiles.
- Riesgo de alucinacion en el campo `reasoning`: el texto justificativo es generado, no verificado contra evidencia externa.
- Se ha observado un unico caso de salida JSON invalida por split (1 de 1.666); en produccion conviene validar el JSON y aplicar reintentos o fallback.
- La licencia no esta declarada en la model card; no se puede asumir uso comercial sin consultar al autor.
- El modelo no debe usarse como unico arbitro de moderacion: se recomienda combinarlo con revision humana y con las politicas de cada plataforma.
- No se han publicado pesos cuantizados ni mediciones de latencia o throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiPNP-PJOclassification-4B-SFT
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
