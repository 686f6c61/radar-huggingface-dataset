# Attahir/AfribEMO-Multilingual

## Resumen

AfriEmo-AfriBERTa-Large-MFT es un modelo de clasificación de emociones multilingüe desarrollado por el autor Attahir, especializado en 15 lenguas africanas (entre ellas amhárico, hausa, swahili, yoruba, zulú y portugués mozambiqueño). El modelo parte del encoder multilingüe AfriBERTa-large de castorini y aplica un ajuste fino multilingüe completo (Full Multilingual Fine-Tuning, MFT) sobre el corpus combinado del dataset AfriEmo, que contiene 56.308 instancias. La tarea es clasificación multi-etiqueta de emociones en seis categorías, usando activación sigmoide y evaluada mediante Macro-F1.

El modelo resuelve el problema de la detección de emociones en lenguas africanas de bajos recursos, un ámbito poco cubierto por los modelos multilingües generalistas. Su relevancia actual radica en que forma parte de un estudio comparativo sobre especialización lingüística mediante Mixture-of-Experts frente al ajuste fino multilingüe convencional, y sirve como línea base de referencia (baseline) para esa comparación.

Arquitectura transformer encoder de tipo XLM-RoBERTa adaptada a lenguas africanas (AfriBERTa-large), con 125.635.590 parámetros totales, un único encoder compartido y una única cabeza de clasificación. El repositorio ocupa 0,5 GB y los pesos están en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (AfriBERTa-large, familia XLM-RoBERTa) |
| Parámetros totales | 125.635.590 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización dinámica posible vía PyTorch) |
| Idiomas soportados | multilingual, amh, ary, hau, ibo, kin, orm, pcm, por, som, swa, tir, vmw, xho, yor, zul |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un transformer encoder multilingüe estándar con encoder compartido. AfriBERTa-large actúa como extractor de representaciones contextuales para texto en lenguas africanas. Sobre él se adjunta una única cabeza de clasificación compartida por las 15 lenguas, que produce logits para seis categorías emocionales; la activación sigmoide permite predicción multi-etiqueta. A diferencia de las cinco configuraciones MoE investigadas en el mismo estudio (Language-Wise, Language-Script, Language-Family, Family-Script y Random-MoE), esta configuración no usa cabezas expertas separadas por lengua, familia o escritura: todos los idiomas comparten encoder y cabeza durante entrenamiento y evaluación.

El entrenamiento consiste en un ajuste fino completo (full fine-tuning) sobre el corpus unificado del dataset AfriEmo (56.308 instancias en 15 lenguas). No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF/DPO (no procede en una tarea de clasificación). La innovación metodológica destacable es la comparación controlada entre ajuste fino multilingüe y enrutamiento por expertos, con Macro-F1 como métrica principal promediada por etiqueta.

## Capacidades

- Clasificación multi-etiqueta de emociones en seis categorías sobre texto en 15 lenguas africanas.
- Producción de probabilidades por emoción mediante activación sigmoide (permite múltiples emociones simultáneas en una misma entrada).
- Representaciones contextuales multilingües compartidas entre lenguas del mismo encoder.
- Cobertura de lenguas de varias familias y escrituras (amhárico, tigriña, árabe marroquí, hausa, igbo, kinyarwanda, oromo, pidgin nigeriano, portugués mozambiqueño, somalí, swahili, makhuwa, xhosa, yoruba, zulú).
- No soporta tool calling ni function calling: es un modelo de clasificación, no generativo.
- No soporta razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Moderación de contenido en plataformas africanas: clasificar automáticamente el tono emocional de comentarios y publicaciones en lenguas como swahili, hausa o yoruba para detectar contenido hostil o de riesgo.
- Análisis de opinión y sentimiento en redes sociales: procesar tuits y mensajes en varias lenguas africanas simultáneamente con una única pasada del encoder compartido.
- Investigación en lingüística computacional africana: servir como línea base reproducible (Macro-F1 39,5 %) para comparar con arquitecturas MoE especializadas.
- Monitorización de atención al cliente: etiquetar emociones en conversaciones multilingües de soporte en países con varias lenguas oficiales (por ejemplo, Kenia con swahili e inglés, o Nigeria con hausa, igbo y yoruba).
- Estudios de salud mental y bienestar: detección temprana de señales emocionales negativas en foros y comunidades en línea en lenguas de bajos recursos.
- Análisis de medios y comunicación política: clasificar la carga emocional de discursos y noticias en portugués mozambiqueño, amhárico o somalí para estudios de opinión pública.
- Enriquecimiento de datasets: pre-etiquetar grandes corpus africanos con emociones para acelerar el etiquetado humano posterior.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el dataset AfriEmo (Macro-F1 por lengua, configuración MFT con AfriBERTa-large):

| Lengua | Macro-F1 (%) |
|---|---:|
| Amhárico | 63,8 |
| Árabe marroquí | 14,2 |
| Hausa | 69,0 |
| Igbo | 52,1 |
| Kinyarwanda | 44,6 |
| Oromo | 54,4 |
| Pidgin nigeriano | 49,7 |
| Portugués mozambiqueño | 22,8 |
| Somalí | 41,5 |
| Swahili | 26,0 |
| Tigriña | 43,2 |
| Makhuwa | 20,2 |
| Xhosa | 32,0 |
| Yoruba | 32,9 |
| Zulú | 26,4 |
| **Media** | **39,5** |

Comparación entre configuraciones evaluadas en el mismo estudio (AfriBERTa-large sobre AfriEmo):

| Configuración | Macro-F1 medio (%) |
|---|---:|
| Multilingual Fine-Tuning (MFT) | 39,5 |
| Language-Wise MoE (LW-MoE) | 34,1 |
| Language-Script MoE (LS-MoE) | 39,5 |
| Language-Family MoE (LF-MoE) | 37,3 |
| Family-Script MoE (FS-MoE) | 37,0 |
| Random-MoE | 36,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,5 GB para los pesos (125,6 M de parámetros); en fp16, unos 0,25 GB. El consumo real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece holgura para lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante), e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), pipeline de text-classification, ONNX Runtime, TorchScript; vLLM y TGI no están orientados a clasificación de texto de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 125 M de parámetros, se espera una latencia de milisegundos por secuencia en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriEmo-AfriBERTa-Large-MFT | 125,6 M | no disponible | Clasificación multi-etiqueta de emociones (15 lenguas africanas) | MIT | Hugging Face |
| AfriBERTa-large (base) | ~125 M | no disponible | Encoder multilingüe preentrenado | MIT (según repositorio original) | Hugging Face |
| XLM-RoBERTa-base | ~278 M | 512 tokens | Clasificación y encoder multilingüe general | MIT | Hugging Face |

No se dispone de resultados de benchmarks comparables de otros modelos de clasificación de emociones africanas en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy desigual entre lenguas: Macro-F1 de 14,2 % en árabe marroquí, 20,2 % en makhuwa y 22,8 % en portugués mozambiqueño frente a 69,0 % en hausa o 63,8 % en amhárico. La media del 39,5 % es modesta y refleja un problema de bajos recursos.
- Riesgo de sesgo por desequilibrio de datos: las lenguas con menos instancias en AfriEmo obtienen peores resultados, lo que puede infrarepresentar emociones en esas comunidades.
- Clasificación multi-etiqueta con seis categorías fijas: no cubre emociones fuera de ese conjunto ni matices culturales específicos.
- Es un modelo de clasificación, no generativo: no puede usarse para generación de texto, diálogo ni razonamiento; cualquier uso fuera de clasificación de emociones no está soportado.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones del dataset AfriEmo y del modelo base AfriBERTa-large.
- No se documentan sesgos demográficos ni de género específicos; se recomienda validación en el dominio de destino antes de producción.
- Longitud de contexto no documentada: entradas largas pueden truncarse sin aviso; conviene fijar max_length explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/AfribEMO-Multilingual
- Modelo base AfriBERTa-large: https://huggingface.co/castorini/afriberta_large
- Dataset AfriEmo: https://huggingface.co/datasets/Tadesse/AfriEmo
