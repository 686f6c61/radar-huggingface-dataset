# Hailay/VEXMLM-TiQuAD

## Resumen

VEXMLM-TiQuAD es un modelo de respuesta extractiva a preguntas (extractive question answering) especializado en tigriña, una lengua semítica de escritura ge'ez hablada principalmente en Eritrea y el norte de Etiopía. Lo desarrolla Hailay Kidu Teklehaymanot (autor del repositorio `Hailay`) y se construye mediante fine-tuning del checkpoint `Hailay/VEXMLM`, un XLM-R con vocabulario ampliado para lenguas de escritura ge'ez. El modelo resuelve la tarea de localizar el fragmento exacto de un contexto que responde a una pregunta formulada en tigriña, un escenario prácticamente desatendido por los modelos multilingües generalistas.

La relevancia del modelo es doble. Por un lado, aplica una estrategia de expansión de vocabulario (30.000 subtokens ge'ez fusionados en el SentencePiece original, hasta 280.002 entradas) que reduce la fragmentación de tokens en lenguas de bajos recursos. Por otro, publica cinco checkpoints independientes (semillas 42 a 46) con resultados reproducibles bit a bit, algo poco habitual en modelos de lenguas de bajos recursos y que permite medir la varianza del fine-tuning en lugar de reportar una única ejecución.

El modelo se presenta como tarea suplementaria y diagnóstica dentro del artículo VEXMLM, aceptado en el taller LM4UC de IJCAI 2026. Su conjunto de evaluación, TiQuAD, contiene 926 preguntas de desarrollo, una cifra considerablemente más estable que las 67 preguntas de TIGQA. La arquitectura es `XLMRobertaForQuestionAnswering` con pesos en safetensors y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`XLMRobertaForQuestionAnswering`), base XLM-R con vocabulario ampliado |
| Parametros totales | no disponible (derivados de `xlm-roberta-base`, aproximadamente 278 M, no confirmado en la informacion) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia en fine-tuning) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16/fp32) |
| Idiomas soportados | Tigriña (`ti`); el modelo base cubre ademas amharico |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 280.002 subtokens |
| Tarea | question-answering (extractiva) |
| Dataset de fine-tuning | TiQuAD (926 preguntas de desarrollo) |
| Checkpoints publicados | 5 (semillas 42, 43, 44, 45, 46) |
| Tamano del repositorio | 6,0 GB |

## Arquitectura y entrenamiento

El modelo parte de `Hailay/VEXMLM`, un XLM-R cuyo tokenizador SentencePiece se ha extendido con 30.000 tokens específicos de escritura ge'ez, alcanzando un vocabulario de 280.002 subtokens, tras un preentrenamiento MLM continuado. Sobre esa base se aplica un fine-tuning completo (todos los parámetros entrenables) para la cabeza de question answering, que produce logits de inicio y fin sobre el contexto de entrada.

La configuración de fine-tuning es única y fija: longitud máxima de 256 tokens, batch size 32, 4 épocas, learning rate 2e-5 con decaimiento lineal y 10 % de warmup, weight decay 0,01, gradient clipping 1,0, optimizador AdamW (β₁ 0,9, β₂ 0,999, ε 1e-8) y precisión bf16 sobre una única NVIDIA A100-PCIE-40GB. Las ejecuciones son reproducibles bit a bit mediante `enable_full_determinism`, `CUBLAS_WORKSPACE_CONFIG=:4096:8` y `dataloader_num_workers=0`. No se realizó búsqueda de hiperparámetros ni se aplicaron técnicas de RLHF o DPO; el entrenamiento es puramente supervisado sobre pares pregunta-contexto-respuesta.

## Capacidades

- Respuesta extractiva a preguntas en tigriña: devuelve el span del contexto que responde a la pregunta, no texto generado libremente.
- Manejo de contextos de hasta 256 tokens, suficiente para pasajes cortos y párrafos de documentación.
- Robustez a escritura ge'ez gracias al vocabulario ampliado, con menor fragmentación de tokens que XLM-R estándar.
- Reproducibilidad multi-semilla: cinco checkpoints independientes permiten estimar la varianza del modelo y hacer ensemble si se desea.
- Integración directa con `transformers` mediante `AutoTokenizer` y `AutoModelForQuestionAnswering`, con carga por subcarpeta (`subfolder="seed-42"`).
- Compatibilidad con endpoints de inferencia de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento. No es un modelo generativo.

## Casos de uso

- Búsqueda de respuestas en documentación oficial en tigriña: dado un fragmento de un manual administrativo o legal, el modelo localiza la frase exacta que responde a una consulta del usuario, lo que permite construir un sistema de FAQ extractivo sin generación.
- Asistencia a la ciudadanía con corpus normativos: integrado en un pipeline de recuperación (retrieval) más QA extractivo, se usa para responder preguntas sobre formularios, requisitos o plazos a partir de textos oficiales en tigriña.
- Anotación asistida de corpus: el modelo propone spans de respuesta sobre textos no anotados, que revisores humanos validan, acelerando la creación de nuevos conjuntos de evaluación para lenguas de bajos recursos.
- Evaluación comparativa de tokenizadores: sirve como referencia para medir el impacto de la expansión de vocabulario ge'ez frente a XLM-R sin extender, en condiciones controladas y con cinco semillas.
- Extracción de entidades y datos en textos periodísticos: localización de respuestas factuales (fechas, lugares, cargos) en noticias en tigriña para tareas de verificación o resumen estructurado.
- Investigación en lingüística computacional semítica: banco de pruebas reproducible para estudiar la varianza del fine-tuning en lenguas de bajos recursos, con checkpoints por semilla y scripts de exportación de métricas.
- Despliegue en entornos con recursos limitados: al ser un encoder de aproximadamente 278 M de parámetros y contexto de 256 tokens, puede servirse en CPU o en GPU de gama media para cargas de baja concurrencia.

## Benchmarks y rendimiento

Resultados sobre el split de desarrollo de TiQuAD, media ± desviación típica sobre cinco semillas (42 a 46), configuración con hash `ce27cc194946`:

| Metrica | Resultado |
|---|---|
| Exact Match | 50,24 ± 0,48 |
| F1 | 58,90 ± 0,66 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla, ni métricas de TIGQA para este checkpoint. El autor indica que las comparaciones del artículo son de una sola semilla y que TiQuAD es una tarea diagnóstica suplementaria, no un benchmark principal del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp16/bf16 para un checkpoint individual; en torno a 2,2 GB en fp32. El repositorio completo ocupa 6,0 GB porque contiene cinco checkpoints.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. El fine-tuning se realizó en una A100-PCIE-40GB, pero la inferencia no requiere esa clase de hardware.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060, RTX 4090 y similares, con margen amplio.
- Opciones de despliegue: `transformers` con PyTorch (ruta oficial), Hugging Face Inference Endpoints (tag `endpoints_compatible`), TorchServe o FastAPI con `pipeline("question-answering")`. Para CPU, `transformers` con cuantización dinámica de PyTorch; no se publican pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño y longitud de secuencia (256 tokens), se espera latencia de milisegundos en GPU moderna, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | EM / F1 en TiQuAD | Licencia |
|---|---|---|---|---|---|
| VEXMLM-TiQuAD | no disponible (~278 M) | 256 | Tigriña | 50,24 / 58,90 | Apache 2.0 |
| XLM-R base sin extensión de vocabulario | ~278 M | 512 | Multilingüe | no disponible | MIT |
| VEXMLM (base, sin fine-tuning QA) | no disponible | 512 | Amharico, tigriña | no disponible | Apache 2.0 |
| mBERT | ~178 M | 512 | Multilingüe | no disponible | Apache 2.0 |

No se han publicado en la información disponible resultados de estos modelos alternativos sobre TiQuAD, por lo que la comparación cuantitativa directa no es posible. La ventaja documentada de VEXMLM-TiQuAD frente a XLM-R estándar es la reducción de la fragmentación de tokens ge'ez, no una mejora medida en este conjunto.

## Limitaciones y advertencias

- El fine-tuning se realizó exclusivamente en tigriña sobre TiQuAD; el rendimiento en otros idiomas, dominios o esquemas de etiquetado no está caracterizado.
- El modelo base cubre amhárico y tigriña; otras lenguas de escritura ge'ez (tigré, geez litúrgico) no formaron parte del preentrenamiento.
- El texto de preentrenamiento es de origen no documentado y licencia desconocida; incluye traducciones religiosas junto a prosa web general, por lo que el modelo puede reflejar esas distribuciones y sus sesgos.
- Estudio de configuración única: no hubo búsqueda de hiperparámetros y las comparaciones de línea base del artículo son de una sola semilla.
- Riesgo de alucinación estructural: al ser extractivo, no inventa texto, pero puede devolver un span incorrecto o sin relación con la pregunta cuando la respuesta no está en el contexto o supera los 256 tokens.
- Contexto limitado a 256 tokens: pasajes más largos requieren truncado o segmentación previa, con pérdida potencial de la respuesta.
- Uso comercial permitido por la licencia Apache 2.0, pero la procedencia incierta de los datos de preentamiento introduce un riesgo legal no resuelto que conviene evaluar antes de un despliegue en producción.
- No es un modelo conversacional ni generativo: no debe emplearse para diálogo abierto, resumen o traducción.
- El repositorio contiene cinco checkpoints; cargar la carpeta raíz sin especificar `subfolder` no corresponde a un modelo único y puede fallar o dar resultados inesperados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hailay/VEXMLM-TiQuAD
- Modelo base: https://huggingface.co/Hailay/VEXMLM
- Repositorio oficial con código de fine-tuning y evaluación: https://github.com/hailaykidu/VEXMLM
- Artículo citado: Teklehaymanot, Yadeta y Nejdl, "Vocabulary Expansion for Low-Resource African Languages: A Case Study in Amharic and Tigrinya", LM4UC Workshop, IJCAI 2026 (sin enlace directo disponible en la información proporcionada)
