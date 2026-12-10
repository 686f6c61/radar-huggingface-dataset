# Kiuyha/indobert-job-fraud-detection

## Resumen

IndoBERT Job Fraud Classifier (v1) es un modelo de clasificación de texto obtenido mediante fine-tuning de `indobenchmark/indobert-base-p2`, el checkpoint BERT base preentrenado en indonesio por el proyecto IndoBenchmark. Lo publica el usuario Kiuyha en Hugging Face y su tarea es detectar ofertas de empleo fraudulentas escritas en indonesio, un problema real en mercados laborales digitales donde abundan anuncios con esquemas de pago por adelantado, suplantación de empresas o solicitudes de datos sensibles.

El modelo es un encoder BERT de 124.442.882 parámetros (aproximadamente 124 millones, coherente con la arquitectura base de BERT) con una cabeza de clasificación binaria sobre la representación del token `[CLS]`. Se entrenó con longitud máxima de secuencia de 512 tokens, lo que limita su uso a textos cortos o de longitud media, típico de un anuncio de empleo.

Su relevancia es acotada pero concreta: es un clasificador especializado, ligero y desplegable en CPU, útil como componente de moderación en plataformas de empleo. La información pública es escasa (14 descargas, sin licencia declarada, sin idiomas declarados en los metadatos), por lo que debe tratarse como un artefacto experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional) con cabeza de clasificación; fine-tuning de `indobenchmark/indobert-base-p2` |
| Parametros totales | 124.442.882 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precisión completa; admisible cuantización dinámica a int8 vía PyTorch, no documentada por el autor) |
| Idiomas soportados | Indonesio (implícito por el modelo base y la tarea); no declarado en los metadatos |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT base, heredado de IndoBERT base phase 2, con 12 capas, atención multi-cabeza bidireccional y embeddings posicionales aprendidos; sobre la salida del token `[CLS]` se añade una capa densa de clasificación binaria (fraude / no fraude). El entrenamiento se realizó con AdamW, learning rate 2e-5, weight decay 0.01, warmup ratio del 10%, batch size 16, un máximo de 4 épocas con early stopping (paciencia 1 sobre macro-F1 de validación) y semilla 42.

El autor aplica balanceo de clases mediante ponderación de la función de pérdida y duplicación de la clase minoritaria por batch, lo que explica el recall perfecto reportado sobre la clase fraude. No se documenta el tamaño ni la composición del dataset de entrenamiento, ni si hubo aumento de datos, validación cruzada o limpieza específica del corpus. No se menciona RLHF, DPO ni ninguna técnica de alineación, algo esperable en un clasificador supervisado.

## Capacidades

- Clasificación binaria de texto: distingue ofertas de empleo fraudulentas de legítimas en indonesio.
- Procesamiento de documentos de hasta 512 tokens, suficiente para la mayoría de descripciones de puesto.
- Inferencia ligera: 124 millones de parámetros permiten ejecución en CPU con latencias de decenas de milisegundos por muestra.
- Salida de probabilidad por clase (logits + softmax), integrable en umbrales de decisión ajustables.
- No soporta generación de texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo de pensamiento.
- Capacidad multilingüe no declarada; su uso fuera del indonesio no está validado.

## Casos de uso

- Moderación de ofertas en portales de empleo: el modelo se sitúa delante del pipeline de publicación y marca anuncios con probabilidad alta de fraude para revisión humana, aprovechando su contexto de 512 tokens para cubrir descripciones completas.
- Filtro previo en APIs de agregación de empleo: se ejecuta en CPU sobre cada oferta entrante y descarta las sospechosas antes de indexarlas, reduciendo coste frente a un LLM generativo.
- Señal auxiliar en sistemas de confianza y reputación: la probabilidad de fraude se combina con reglas heurísticas (dominio del correo, pago por adelantado) para puntuar empresas y anunciantes.
- Investigación académica sobre fraude laboral en Indonesia: sirve como baseline reproducible para comparar con clasificadores multilingües o LLMs en la misma tarea.
- Etiquetado asistido de corpus: el modelo preanota grandes volúmenes de anuncios que luego se revisan manualmente, acelerando la construcción de datasets de fraude.
- Detección de campañas coordinadas: al aplicar el clasificador en lote sobre anuncios de un mismo anunciante se pueden agrupar patrones fraudulentos recurrentes.
- Integración en chatbots de soporte al candidato: cuando el usuario pega una oferta sospechosa, el modelo devuelve una alerta inmediata con la probabilidad estimada.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de test hold-out (no se especifica tamaño ni composición):

| Metrica | Valor | Objetivo declarado |
|---|---|---|
| Accuracy | 0.9940 | >= 0.85 |
| Precision (fraude) | 0.9684 | >= 0.88 |
| Recall (fraude) | 1.0000 | >= 0.82 |
| Macro F1 | 0.9902 | >= 0.85 |

No se han publicado comparaciones con otros modelos en la información disponible. El recall de 1.0000 sobre la clase fraude, combinado con el balanceo agresivo por batch, sugiere un posible sobreajuste al conjunto de test o una distribución de datos poco representativa; conviene validar con datos externos antes de confiar en estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB de pesos más activaciones; en fp16 aproximadamente 0,25 GB; en int8 dinámico cerca de 0,13 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, T4, RTX 3060 en adelante); también funciona en CPU sin problema.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3080, RTX 3060 e incluso iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch + Transformers, TorchServe, FastAPI con `transformers.pipeline`, ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte el encoder (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiuyha/indobert-job-fraud-detection | 124,4 M | 512 | Clasificación binaria de fraude laboral (indonesio) | No disponible | Hugging Face, 14 descargas |
| indobenchmark/indobert-base-p2 | ~124 M | 512 | Modelo base preentrenado en indonesio | No disponible en la información | Hugging Face, ampliamente usado |
| XLM-RoBERTa base | ~278 M | 512 | Clasificación multilingüe (fine-tuning) | MIT | Hugging Face |
| mBERT (bert-base-multilingual-cased) | ~178 M | 512 | Clasificación multilingüe (fine-tuning) | Apache 2.0 | Hugging Face |

Frente a los modelos multilingües, IndoBERT ofrece un vocabulario y preentrenamiento específicos del indonesio, lo que suele traducirse en mejor rendimiento con menos datos en esa lengua; a cambio, limita el modelo a un único idioma. La ventaja principal de este checkpoint concreto es su especialización en la tarea, no su tamaño ni su contexto.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir permiso para uso comercial; hay que contactar con el autor antes de integrarlo en producción.
- Sin idiomas declarados en los metadatos: el uso fuera del indonesio no está validado y probablemente degrade mucho.
- Dataset de entrenamiento no documentado: se desconoce su tamaño, procedencia y posibles sesgos (por sector, región o tipo de empleador).
- Riesgo de alucinación bajo en sentido generativo, pero riesgo de falsos positivos y negativos por sobreajuste; el recall de 1.0000 en test es sospechosamente alto.
- El balanceo por duplicación de la clase minoritaria puede inflar métricas y desviar el umbral de decisión respecto a la distribución real.
- Limitado a 512 tokens: anuncios largos con información fraudulenta al final pueden truncarse y perder la señal.
- No es un modelo generativo: no puede explicar sus decisiones; requiere capas adicionales para ofrecer justificaciones.
- Estado de despliegue del autor: `deployed=false`, es decir, no está validado en producción ni por el propio autor.
- Fecha de creación futura en los metadatos (2026), lo que indica inconsistencias en la publicación que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiuyha/indobert-job-fraud-detection
- Modelo base IndoBERT: https://huggingface.co/indobenchmark/indobert-base-p2
- Repositorio IndoBenchmark: https://github.com/indobenchmark/indobenchmark-toolkit
- Paper de IndoBERT (IndoNLU): https://arxiv.org/abs/2009.05396
