# conanWinner/phobert-vsfc-absa

## Resumen

PhoBERT VSFC ABSA es un modelo de clasificación de texto en vietnamita especializado en análisis de sentimiento basado en aspectos (ABSA, *aspect-based sentiment analysis*) sobre comentarios de estudiantes. Lo desarrolla el usuario conanWinner y parte de `vinai/phobert-base`, el encoder RoBERTa preentrenado para vietnamita de VinAI Research. El modelo resuelve una tarea concreta: dada una frase de un estudiante, detectar cuáles de 11 aspectos menciona (habilidad docente, comportamiento, material, equipamiento, etc.) y la polaridad de cada uno (negativa, neutra o positiva).

Técnicamente no es un `AutoModelForSequenceClassification` estándar: incorpora una consulta aprendida por aspecto y cross-attention sobre los estados de los tokens que alimenta dos cabezas, una de detección de aspecto y otra de polaridad. Es la configuración E5 del estudio del autor. Cuenta con 138,5 millones de parámetros y un repositorio de 0,6 GB en safetensors.

Su relevancia es acotada y muy específica: demuestra una arquitectura multi-tarea ligera para ABSA en un dominio educativo vietnamita, con métricas publicadas (F1 de aspecto 87,35 en test) pero con un caveat importante: las etiquetas de aspecto fueron generadas por un LLM con revisión humana parcial, por lo que las puntuaciones miden acuerdo con esas etiquetas, no con anotación humana doble e independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa/PhoBERT base) con consultas aprendidas por aspecto y cross-attention; cabezas de aspecto y polaridad |
| Parametros totales | 138.560.270 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de PhoBERT base; no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (pesos safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre `vinai/phobert-base`, un encoder tipo RoBERTa entrenado para vietnamita. Sobre las representaciones del encoder, el modelo aprende una consulta (*query*) por cada uno de los 11 aspectos; mediante cross-attention sobre los estados de los tokens se generan representaciones específicas por aspecto que alimentan dos cabezas: una de detección de aspecto y otra de polaridad. Esta es la configuración E5 del estudio del autor, comparada con un baseline de *mean pooling* sobre PhoBERT.

Los datos proceden de UIT-VSFC (Nguyen et al., 2018), corpus de comentarios de estudiantes vietnamitas. Las etiquetas de aspecto fueron producidas por un LLM (gpt-oss-120b) con revisión humana parcial: los revisores rechequearon aproximadamente el 10 % de los pares viendo las etiquetas del LLM, y 51 frases adicionales fueron propuestas por Claude y revisadas por una persona. No hay doble anotación independiente. El checkpoint publicado es un reentrenamiento con la misma configuración, datos y semilla 43 (la de mejor F1 de pares en validación entre tres ejecuciones originales), bajo torch 2.14.1+cu130; las predicciones de validación y test almacenadas son idénticas a las de la ejecución original con esa semilla.

## Capacidades

- Detección multi-etiqueta de 11 aspectos en comentarios de estudiantes en vietnamita: `ky_nang_giang_day`, `hanh_vi`, `de_xuat`, `bai_tap`, `chuong_trinh_hoc`, `kien_thuc`, `kinh_nghiem`, `cung_cap_tai_lieu`, `thiet_bi_day_hoc`, `cham_diem`, `noi_chung`.
- Clasificación de polaridad por aspecto (negativa, neutra, positiva).
- Procesamiento de frases individuales; requiere segmentación de palabras con `underthesea`, que el propio `ABSAPredictor` realiza.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al vietnamita.
- No dispone de modo de razonamiento ni etiquetas think; no procesa visión ni audio.

## Casos de uso

- Análisis automático de encuestas de satisfacción docente: procesar en lote los comentarios abiertos de UIT-VSFC o corpus similares y agregar la polaridad por aspecto para detectar áreas problemáticas (por ejemplo, equipamiento o currículo) sin leer manualmente cada respuesta.
- Cuadros de mando de calidad educativa: alimentar un panel que muestre la distribución de sentimiento por aspecto a lo largo de un semestre, usando la salida multi-etiqueta del modelo para segmentar quejas por categoría.
- Triaje de comentarios para revisión humana: el modelo marca los comentarios con polaridad negativa en aspectos críticos (habilidad docente, evaluación) para que el equipo los revise primero, reduciendo el volumen de lectura.
- Extracción de temas en texto libre: usar la detección de aspectos como etiquetado débil para organizar grandes volúmenes de feedback estudiantil antes de un análisis cualitativo.
- Investigación en ABSA vietnamita: servir como baseline reproducible (configuración E5, semilla 43) para comparar arquitecturas de cross-attention frente a mean pooling en este dominio.
- Monitorización de comentarios en plataformas internas: integrar el predictor en un servicio que clasifique en tiempo real los comentarios recibidos y los enrute al departamento correspondiente según el aspecto detectado.

## Benchmarks y rendimiento

Micro F1 sobre los splits reetiquetados de UIT-VSFC del autor, con umbral de aspecto 0,55 seleccionado en validación.

| Metrica | Checkpoint, validacion | Checkpoint, test | E5 del estudio, test (3 semillas) |
|---|---|---|---|
| Tarea A, F1 de aspecto | 87,55 | 87,35 | 87,58 ± 0,22 |
| Tarea B, F1 de pares (aspecto, polaridad) | 80,43 | 79,75 | 79,80 ± 0,06 |

El estudio señala que la ventaja de E5 sobre *mean pooling* en PhoBERT (+0,48 F1 de pares) tuvo un intervalo de confianza del 95 % de [-0,01, +0,91], es decir, evidencia insuficiente de diferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,5 GB en fp32 para 138,5 M de parámetros, más el overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para volúmenes moderados. Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060/4090) es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: al ser una arquitectura personalizada, `pipeline()` y `AutoModelForSequenceClassification` no la cargan; es necesario usar `ABSAPredictor` del repositorio (con torch, transformers, safetensors y underthesea). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conanWinner/phobert-vsfc-absa | 138,5 M | no disponible | ABSA vietnamita (11 aspectos) | MIT | Hugging Face |
| vinai/phobert-base | ~135 M | no disponible | Encoder base vietnamita | MIT | Hugging Face |
| Modelos ABSA genericos multilingues | no disponible | no disponible | ABSA multilingue | variable | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ABSA en la información proporcionada; la única comparación documentada es interna al estudio del autor (E5 frente a *mean pooling* sobre PhoBERT).

## Limitaciones y advertencias

- Las etiquetas de aspecto fueron generadas por un LLM con revisión humana parcial (≈10 % de los pares) y sin doble anotación independiente; las métricas miden acuerdo con esas etiquetas, no calidad absoluta frente a anotación humana.
- Dominio único: feedback de estudiantes. El rendimiento fuera de ese dominio no está validado.
- La polaridad neutra, así como los aspectos `de_xuat`, `chuong_trinh_hoc` y `noi_chung`, son las áreas más débiles según el estudio.
- El modelo no debe usarse para evaluar a profesores individuales; así lo indica explícitamente el autor.
- Arquitectura personalizada: no es compatible con `pipeline()` ni con `AutoModelForSequenceClassification`, lo que complica su integración en stacks estándar.
- Requiere segmentación de palabras con `underthesea`; un preprocesado incorrecto degrada la calidad de la predicción.
- Solo vietnamita; no hay soporte multilingüe.
- Licencia MIT, que permite uso comercial, pero conviene verificar las condiciones de UIT-VSFC para los datos subyacentes (no se incluye texto en el repositorio).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos o negativos en la detección de aspectos, especialmente con el umbral fijado en 0,55.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conanWinner/phobert-vsfc-absa
- Código y etiquetas: https://github.com/conanWinner/vku-student-feedback-absa
- Modelo base: https://huggingface.co/vinai/phobert-base
- Paper UIT-VSFC (Nguyen et al., KSE 2018): doi:10.1109/kse.2018.8573337
- Paper PhoBERT (Nguyen y Nguyen, Findings of EMNLP 2020): doi:10.18653/v1/2020.findings-emnlp.92
