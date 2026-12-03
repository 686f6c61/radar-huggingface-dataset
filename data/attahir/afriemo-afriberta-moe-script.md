# Attahir/AfriEMO-Afriberta-MOE-Script

## Resumen

AfriEmo-LS-MoE es un modelo de clasificación multi-etiqueta de emociones para 15 lenguas africanas, desarrollado por el autor Attahir y publicado en Hugging Face bajo licencia MIT. Se construye sobre el codificador multilingüe AfriBERTa-large (castorini/afriberta_large) y añade una arquitectura de mezcla de expertos (MoE) cuyo enrutamiento se basa en el sistema de escritura de cada lengua, no en su familia lingüística. El modelo predice seis categorías emocionales mediante activación sigmoide sobre representaciones contextuales compartidas.

La propuesta investiga si la similitud ortográfica (sistemas etíope, árabe y latino) constituye una señal útil para especializar cabezas de clasificación en detección de emociones multilingüe. Sobre el conjunto AfriEmo (56.308 instancias, 15 lenguas), la configuración LS-MoE alcanza un Macro-F1 medio del 39,5 %, idéntico al ajuste fino multilingüe convencional y superior al resto de variantes MoE evaluadas (Language-Wise, Language-Family, Family-Script y Random).

El modelo tiene 125.630.976 parámetros totales, un repositorio de 0,5 GB y está pensado para extracción de características y clasificación de texto, no para generación. Es relevante ahora porque aborda un hueco real: la escasez de recursos y modelos especializados para lenguas africanas de bajos recursos, ofreciendo una base reproducible y abierta para investigación en emoción multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (AfriBERTa-large) con cabezas de clasificación MoE enrutadas por sistema de escritura |
| Parametros totales | 125.630.976 |
| Parametros activos | no disponible (el enrutamiento es determinista por script; no se especifica el reparto exacto por experto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | amh, ary, hau, ibo, kin, orm, pcm, por, som, swa, tir, vmw, xho, yor, zul (15 lenguas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un codificador compartido AfriBERTa-large que extrae representaciones contextuales para todas las lenguas. Sobre él se sitúan cabezas de clasificación independientes (expertos), seleccionadas por un enrutador determinista basado en metadatos de lengua y sistema de escritura. Los tres grupos de script son: etíope (amhárico, tigriña), árabe/latino (árabe marroquí) y latino (el resto de lenguas). A diferencia de un MoE con gating aprendido, el enrutamiento es fijo durante entrenamiento y evaluación, por lo que los expertos no compiten por tokens.

La tarea se formula como clasificación multi-etiqueta de seis emociones con activación sigmoide y Macro-F1 como métrica principal. El entrenamiento se realiza sobre el dataset AfriEmo (56.308 instancias, 15 lenguas). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un encoder de clasificación, no se aplican técnicas de alineación generativa.

## Capacidades

- Clasificación multi-etiqueta de emociones (seis categorías) sobre texto en 15 lenguas africanas.
- Extracción de características y embeddings contextuales multilingües (pipeline feature-extraction / text-classification).
- Manejo de textos con múltiples emociones simultáneas gracias a la formulación sigmoide multi-etiqueta.
- Cobertura de lenguas con sistemas de escritura diversos (etíope, árabe, latino).
- Integración con la librería transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo.

## Casos de uso

- Moderación de contenido en plataformas africanas: clasificar comentarios en swahili, hausa o yoruba según emociones detectadas para priorizar revisiones humanas.
- Análisis de sentimiento y emoción en redes sociales: procesar publicaciones multilingües y agregar señales emocionales por región o lengua.
- Investigación en lingüística computacional africana: usar el modelo como línea base reproducible para experimentos de emoción multilingüe.
- Monitorización de opinión pública: detectar emociones predominantes en encuestas abiertas o foros en lenguas de bajos recursos.
- Enrutamiento de atención al cliente: etiquetar tickets multilingües por carga emocional para dirigirlos al equipo adecuado.
- Anotación asistida de corpus: preetiquetar grandes volúmenes de texto en AfriEmo para acelerar el etiquetado humano.
- Estudios de salud mental y bienestar: señalar textos con posibles emociones negativas en comunidades con lenguas poco cubiertas por modelos comerciales.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre AfriEmo con AfriBERTa-large (Macro-F1 medio, %):

| Configuracion | Macro-F1 (%) |
|---|---|
| Multilingual Fine-Tuning (MFT) | 39,5 |
| Language-Wise MoE (LW-MoE) | 34,1 |
| Language-Script MoE (LS-MoE) | 39,5 |
| Language-Family MoE (LF-MoE) | 37,3 |
| Family-Script MoE (FS-MoE) | 37,0 |
| Random-MoE | 36,7 |

Resultados por lengua para LS-MoE (Macro-F1, %):

| Lengua | Macro-F1 (%) |
|---|---|
| Amharic | 59,2 |
| Moroccan Arabic | 12,2 |
| Hausa | 67,7 |
| Igbo | 54,6 |
| Kinyarwanda | 47,3 |
| Oromo | 58,0 |
| Nigerian Pidgin | 49,2 |
| Mozambican Portuguese | 24,9 |
| Somali | 39,1 |
| Swahili | 23,2 |
| Tigrinya | 44,5 |
| Makhuwa | 19,5 |
| Xhosa | 30,3 |
| Yoruba | 35,4 |
| Zulu | 26,9 |
| Media | 39,5 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos más activaciones; en fp16/bf16 ronda los 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- GPU recomendadas para producción de alto throughput: A100, H100 o L4; para desarrollo, cualquier GPU con 4 GB o más.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, y exportación a ONNX; llama.cpp y Ollama no aplican de forma nativa por ser un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (125 M parámetros) se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriEmo-LS-MoE | 125,6 M | no disponible | Clasificación multi-etiqueta de emociones (15 lenguas) | MIT | Hugging Face |
| AfriBERTa-large (base) | ~126 M | 512 (típico en BERT) | Encoder multilingüe africano | MIT | Hugging Face |
| XLM-RoBERTa-large | ~560 M | 512 | Encoder multilingüe general | MIT | Hugging Face |
| mBERT | ~178 M | 512 | Encoder multilingüe general | Apache 2.0 | Hugging Face |

La comparación de rendimiento directo con XLM-RoBERTa o mBERT en AfriEmo no está disponible en la información proporcionada. El modelo base AfriBERTa-large está especializado en lenguas africanas, lo que lo hace más adecuado para este dominio que encoders multilingües generales.

## Limitaciones y advertencias

- Rendimiento muy desigual por lengua: Macro-F1 del 12,2 % en árabe marroquí y del 19,5 % en makhuwa frente al 67,7 % en hausa; no es fiable en todas las lenguas por igual.
- LS-MoE no supera al ajuste fino multilingüe convencional (ambos 39,5 %), por lo que la ventaja del enrutamiento por script no está demostrada.
- El enrutamiento es determinista y depende de metadatos de lengua; errores en la identificación de lengua degradan la predicción.
- Riesgo de sesgo derivado del dataset AfriEmo y de la distribución de anotaciones; no se documentan análisis de sesgo.
- Solo seis categorías emocionales; no cubre emociones fuera de ese conjunto.
- Modelo discriminativo: no genera texto ni soporta instrucciones; no debe usarse como chatbot.
- Aunque la licencia es MIT, conviene revisar las condiciones del dataset AfriEmo y del modelo base para uso comercial.
- Con 42 descargas y 0 likes, la validación comunitaria es mínima; tratar como modelo de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/Attahir/AfriEMO-Afriberta-MOE-Script
- Modelo base: https://huggingface.co/castorini/afriberta_large
- Dataset AfriEmo: https://huggingface.co/datasets/Tadesse/AfriEmo
- Repositorio AfriBERTa: https://github.com/castorini/afriberta
