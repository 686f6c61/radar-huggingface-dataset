# Horizon-Labs/multilingual-toxicity-small

## Resumen
`Horizon-Labs/multilingual-toxicity-small` es un clasificador multietiqueta de toxicidad en texto desarrollado por Horizon-Labs. Reutiliza las siete etiquetas del conocido clasificador Detoxify (`toxicity`, `severe_toxicity`, `obscene`, `threat`, `insult`, `identity_attack` y `sexual_explicit`) y las extiende a 34 idiomas, entre ellos el castellano. Está construido sobre `jhu-clsp/mmBERT-small`, un modelo de tipo encoder con arquitectura ModernBERT de 140,6 millones de parámetros y ventana de contexto de 512 tokens.

El modelo aborda la moderación de comentarios en plataformas multilingües: permite sustituir el valor por defecto en inglés de Detoxify o de LLM Guard por un único clasificador que cubre decenas de idiomas con la misma interfaz. Se entrenó sobre Civil Comments (CC0) y traducciones del mismo corpus, y se distribuye con licencia Apache-2.0 y pesos en safetensors y ONNX, incluyendo una versión int8 de 268 MB para CPU y navegador (transformers.js).

Su relevancia actual radica en que ofrece una alternativa ligera y de código abierto para pipelines de moderación en producción: 1.684 descargas, integración verificada con LLM Guard 0.3.16 (probada sobre el modelo base de la familia, con la misma arquitectura y etiquetas) y una variante de mayor tamaño, `multilingual-toxicity-base` (308M), para casos que requieran más precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT / mmBERT-small (encoder transformer) |
| Parametros totales | 140.644.231 (141M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (según la configuración de uso con LLM Guard: `max_length=512`) |
| Tipos de cuantizacion | ONNX int8 para embeddings (268 MB, diferencia media de 0,0009 frente a fp32 sobre 448 textos de prueba); también disponible en fp32 (safetensors/ONNX) y q8 para transformers.js |
| Idiomas soportados | Multilingüe: 34 idiomas, entre ellos en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ro, sv, da, fi, hu, el, tr, ar, he, fa, hi, bn, ur, zh, ja, ko, vi, th, id, sw, am, tt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (incluye `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento
El modelo es un encoder transformer de la familia ModernBERT, concretamente una destilación o variante pequeña denominada `mmBERT-small` del repositorio `jhu-clsp/mmBERT-small`. La cabeza de clasificación es multi-etiqueta con activación sigmoide independiente por etiqueta, igual que en Detoxify, de modo que cada una de las siete categorías recibe una probabilidad independiente y no mutuamente excluyente.

El entrenamiento se realizó sobre `google/civil_comments` (conjunto en inglés bajo licencia CC0) y `Horizon-Labs/civil-comments-multilingual`, que aporta traducciones a los idiomas de destino. Los benchmarks empleados para evaluación se reservaron exclusivamente para medir rendimiento y se eliminaron del conjunto de entrenamiento los textos que coincidían con ellos. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades
- Clasificación multi-etiqueta de toxicidad en texto con siete etiquetas independientes: `toxicity`, `severe_toxicity`, `obscene`, `threat`, `insult`, `identity_attack` y `sexual_explicit`.
- Detección multilingüe en 34 idiomas, con especial cobertura de lenguas europeas, árabe, hebreo, persa, hindi, bengalí, urdu, chino, japonés, coreano, vietnamita, tailandés, indonesio, suajili, amárico y tártaro.
- Uso directo en pipelines de `transformers` (clasificación de texto con `top_k=None`).
- Compatibilidad con `transformers.js` para inferencia en navegador (cuantización q8).
- Integración con los escáneres de toxicidad de LLM Guard, tanto en entrada como en salida, sustituyendo el modelo inglés por defecto.
- Exportación ONNX para ejecución en CPU y despliegue en entornos sin GPU.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio: es exclusivamente un clasificador.

## Casos de uso
- Moderación de comentarios en foros y redes sociales: el modelo asigna probabilidades independientes a cada etiqueta y permite aplicar un umbral configurable (por defecto `toxicity >= 0.5`) para ocultar, marcar o escalar comentarios; su naturaleza multietiqueta permite distinguir insultos de amenazas o ataques a la identidad en una sola pasada.
- Filtrado de entradas en aplicaciones de chat multilingües: integrado en LLM Guard como escáner de entrada, intercepta prompts abusivos en castellano, alemán, ruso o inglés antes de que lleguen al LLM, manteniendo la misma interfaz de Detoxify que el equipo ya conoce.
- Moderación de respuestas generadas por LLM: el escáner de salida de LLM Guard evalúa la respuesta del modelo antes de mostrarla al usuario, lo que reduce el riesgo de que el LLM reproduzca lenguaje ofensivo por imitación del prompt.
- Sistemas de ticketing y soporte al cliente: permite clasificar automáticamente el tono de las reclamaciones entrantes en múltiples idiomas para priorizar o derivar a equipos de escalado, con coste de cómputo bajo al ejecutarse en CPU con el modelo int8.
- Detección en el navegador con transformers.js: aplicaciones web que necesitan filtrar contenido generado por usuarios sin enviar el texto a un servidor pueden cargar la versión q8 (268 MB) y ejecutar la inferencia localmente, lo que ayuda a cumplir requisitos de privacidad.
- Análisis de corpus de investigación: con AUC media de 0,988 en Civil Comments (seis etiquetas) y ROC AUC de 0,835 en TextDetox (15 idiomas), el modelo sirve para etiquetar grandes volúmenes de comentarios con fines de estudio, monitorización de comunidades o construcción de datasets de moderación.
- Pre-filtrado en pipelines de anotación humana: los casos con puntuaciones intermedias pueden enviarse a revisores humanos, mientras que los de baja toxicidad se descartan, lo que reduce el coste de anotación.

## Benchmarks y rendimiento

| Modelo | Licencia | Civil Comments, AUC media (6 etiquetas) | Civil Comments, AUC de toxicity | TextDetox (15 idiomas), AUC | TextDetox, F1 @ 0.5 | Etiquetas |
|---|---|---|---|---|---|---|
| **Este modelo** (141M) | Apache-2.0 | 0,988 | 0,972 | 0,835 | 0,547 | 7 etiquetas Detoxify, multilingüe |
| Horizon-Labs/multilingual-toxicity-base (308M) | Apache-2.0 | 0,988 | 0,971 | 0,854 | 0,433 | 7 etiquetas Detoxify, multilingüe |
| unitary/unbiased-toxic-roberta (125M) | Apache-2.0 | 0,985 | 0,969 | 0,588 | 0,086 | 7 etiquetas Detoxify (+ identidad), inglés |
| unitary/toxic-bert (110M) | Apache-2.0 | 0,946 | 0,926 | 0,623 | 0,142 | 6 etiquetas, inglés |
| s-nlp/roberta_toxicity_classifier (125M) | Open R | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota metodológica: la evaluación en Civil Comments se realizó sobre 20.000 comentarios aleatorios del test en inglés, con etiquetas binarizadas a partir de 0,5 y media calculada sobre las seis etiquetas con al menos 20 positivos (`severe_toxicity` no alcanza ese umbral). La evaluación en TextDetox emplea 1.000 textos equilibrados por idioma en 15 lenguas.

## Requisitos de hardware
- Inferencia en CPU con ONNX int8 (268 MB): adecuado para servidores de moderación sin GPU; el modelo int8 se desvía 0,0009 en promedio respecto a fp32 sobre 448 textos de prueba.
- VRAM estimada: al tratarse de un encoder de 141M, la inferencia en fp32 ocupa aproximadamente entre 0,6 y 1 GB incluyendo overhead de activaciones; el modelo int8 reduce sustancialmente la huella de memoria.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar el modelo holgadamente; para alto throughput se recomienda A100, H100 o L4 en entornos de servidor, o RTX 4090/3090 en estaciones de trabajo.
- Cabe en GPU de consumo: sí, en GPUs consumer modestas (GTX 1660, RTX 3060 o superiores) sin problemas de memoria.
- Opciones de despliegue: `transformers` en Python, `transformers.js` en navegador, ONNX Runtime en CPU, integración con LLM Guard, Text Embeddings Inference (TEI) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la documentación proporcionada.

## Comparativa con modelos similares

| Criterio | multilingual-toxicity-small | multilingual-toxicity-base | unbiased-toxic-roberta | toxic-bert |
|---|---|---|---|---|
| Parámetros | 141M | 308M | 125M | 110M |
| Idiomas | 34 (multilingüe) | Multilingüe | Inglés | Inglés |
| Contexto | 512 tokens | No disponible | No disponible | No disponible |
| Civil Comments AUC media | 0,988 | 0,988 | 0,985 | 0,946 |
| TextDetox AUC (15 idiomas) | 0,835 | 0,854 | 0,588 | 0,623 |
| TextDetox F1 @ 0,5 | 0,547 | 0,433 | 0,086 | 0,142 |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 | Apache-2.0 |

El modelo obtiene la mayor puntuación F1 en TextDetox a umbral 0,5, mientras que la variante base logra mejor AUC en ese mismo benchmark a cambio de duplicar aproximadamente el número de parámetros. Frente a los modelos solo en inglés, la diferencia en TextDetox es sustancial (0,835 frente a 0,588 de unbiased-toxic-roberta), lo que confirma la mejora multilingüe.

## Limitaciones y advertencias
- Las puntuaciones en textos no ingleses tienden a ser más bajas que en inglés (véase el F1 de TextDetox a 0,5), por lo que puede ser necesario rebajar el umbral para contenido multilingüe y calibrarlo con datos propios.
- Riesgo de falsos positivos y negativos inherente a la clasificación: el umbral de 0,5 es una recomendación genérica que debe ajustarse a cada plataforma.
- Sesgos potenciales heredados del corpus Civil Comments (predominantemente inglés y de una única plataforma) y de traducciones automáticas no auditadas; no se detallan análisis de sesgo por grupo demográfico.
- El modelo detecta comentarios tóxicos, no solicitudes dañinas a un LLM (armas, autolesiones); para ese caso Horizon-Labs recomienda `content-safety-guard-small`.
- No cubre específicamente discurso de odio con identificación del grupo objetivo; para ello se recomienda `multilingual-hate-speech-base`.
- Licencia Apache-2.0 permisiva para uso comercial, pero se recomienda revisar los términos de los datasets fuente (Civil Comments es CC0; las traducciones de `Horizon-Labs/civil-comments-multilingual` figuran sin detalle adicional en la información disponible).
- No se documentan latencias ni throughputs, por lo que el dimensionamiento de producción debe medirse en el entorno real.
- La integración verificada con LLM Guard 0.3.16 se comprobó sobre el modelo base, no sobre esta variante; la equivalencia se basa en compartir arquitectura y etiquetas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-toxicity-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante de mayor tamaño: https://huggingface.co/Horizon-Labs/multilingual-toxicity-base
- Guard de seguridad de contenido: https://huggingface.co/Horizon-Labs/content-safety-guard-small
- Detección de discurso de odio: https://huggingface.co/Horizon-Labs/multilingual-hate-speech-base
- Repositorio Detoxify (referencia de etiquetas): https://github.com/unitaryai/detoxify
- Modelo de referencia en inglés: https://huggingface.co/unitary/unbiased-toxic-roberta
- Alternativa en inglés: https://huggingface.co/unitary/toxic-bert
- Alternativa en inglés: https://huggingface.co/s-nlp/roberta_toxicity_classifier
- Dataset empleado: https://huggingface.co/datasets/google/civil_comments
- Dataset multilingüe: https://huggingface.co/datasets/Horizon-Labs/civil-comments-multilingual
- Dataset de evaluación TextDetox: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
- LLM Guard: https://github.com/protectai/llm-guard
