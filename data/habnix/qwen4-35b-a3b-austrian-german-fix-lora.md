# habnix/Qwen4-35B-A3B-Austrian-German-Fix-LoRA

## Resumen

Qwen4-35B-A3B Austrian-German-Fix-LoRA es un adaptador LoRA de rango 16 desarrollado por el usuario habnix para corregir la fuga de idioma (language leak) del modelo base Qwen4-35B-A3B cuando responde en alemán. El problema que aborda es concreto: el modelo original mezcla palabras inglesas dentro de frases alemanas ("werdenmuch", "gilt nicht als automatically illegal"), inserta caracteres chinos y genera pseudopalabras con apariencia alemana. El adaptador reduce esas inserciones con especial atención al alemán austríaco estándar (de-AT).

Técnicamente se trata de un adaptador PEFT entrenado con ORPO que actúa únicamente sobre las proyecciones de atención y atención lineal, y que está diseñado para apilarse con el Multilingual-Fix v3.1 de LPFchan, que opera sobre la capa de salida. El autor reporta que, combinado con LPF v3.1, reduce de 92 a 15 las respuestas con fuga en un benchmark de 180 respuestas sobre una cuantización IQ3_XXS en una RTX 4080. Es relevante porque es, según el autor, el único fix público orientado específicamente al alemán austríaco para este modelo, y porque publica la receta completa incluyendo las rondas de entrenamiento que fracasaron.

El adaptador tiene 22.179.840 parámetros entrenables y un tamaño de repositorio de 0,1 GB. Se distribuye en safetensors (formato PEFT) y también como GGUF para su uso en llama.cpp. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer con atención lineal del modelo base Qwen4-35B-A3B; rango 16, solo proyecciones de atención y atención lineal |
| Parametros totales | 22.179.840 (parámetros del adaptador, según safetensors) |
| Parametros activos | no disponible (el adaptador no es MoE; el modelo base sí lo es, pero no se detalla en la información) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B; no especificada) |
| Tipos de cuantizacion | GGUF (medido con IQ3_XXS de ISTA-DASLab, tensores de bajo bit modificados a Q8_0); BF16 en vLLM; safetensors PEFT |
| Idiomas soportados | de (alemán, con foco en de-AT austríaco) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que modifica exclusivamente las proyecciones de atención y de atención lineal del modelo base. Se entrenó con ORPO (Odds Ratio Preference Optimization), un método de alineación que combina la pérdida de preferencia con la de modelado de lenguaje sin necesidad de un modelo de referencia separado. El conjunto de entrenamiento consta de 1.007 prompts, de los cuales 916 solicitan respuestas en de-AT, e incluye 449 correcciones de uso austríaco ("Januar" → "Jänner", "Treppe" → "Stiege", "Puderzucker" → "Staubzucker"). El dataset no se ha publicado.

El autor documenta explícitamente que las rondas 2 y 3 de entrenamiento, con 13 veces más datos, produjeron bucles de repetición y no funcionaron, por lo que solo se publica la ronda 1. La innovación principal no es arquitectónica sino de receta: el adaptador se diseña para apilarse con el Multilingual-Fix v3.1 de LPFchan (que actúa sobre la capa de salida) y se integra en la cuantización IQ3_XXS de ISTA-DASLab para Strata, con los tensores de bajo bit modificados a Q8_0. El adaptador también carga como LoRA en tiempo de ejecución en llama.cpp y se ejecutó en vLLM en BF16 durante la evaluación en H200.

## Capacidades

- Corrección de fuga de idioma en alemán: reduce inserciones de palabras inglesas, caracteres chinos y pseudopalabras alemanas en las respuestas.
- Alemán austríaco estándar (de-AT): el entrenamiento incorpora vocabulario y usos propios de Austria.
- Compatibilidad con apilamiento: funciona junto al Multilingual-Fix v3.1 de LPFchan, que cubre la capa de salida.
- Despliegue en llama.cpp como LoRA en tiempo de ejecución (probado solo a nivel de carga) y en vLLM en BF16.
- Integración en cuantizaciones GGUF de bajo bit (IQ3_XXS con tensores modificados a Q8_0).
- Generación de texto en alemán heredando las capacidades del modelo base Qwen4-35B-A3B (razonamiento, código, matemáticas, tool calling), aunque la información proporcionada no detalla esas capacidades para el adaptador.
- No se documentan capacidades de visión, audio ni modo thinking específicas del adaptador.

## Casos de uso

- Asistencia al cliente en alemán austríaco: el adaptador reduce las inserciones de inglés y caracteres extranjeros en respuestas multi-turno, lo que mejora la coherencia lingüística en entornos de atención al público austríaco.
- Generación de documentación técnica en de-AT: útil para equipos que redactan manuales o textos legales en alemán austríaco y necesitan evitar mezclas de idioma en la salida.
- Despliegue en hardware de consumo: al integrarse en la cuantización IQ3_XXS, permite ejecutar el modelo base en una GPU de 16 GB (RTX 4080) manteniendo la corrección lingüística.
- Chatbot de soporte legal o administrativo austríaco: el autor evaluó preguntas trampa y resultados de casos legales, lo que sugiere su uso en dominios donde la precisión terminológica en de-AT es crítica.
- Localización de contenido para el mercado austríaco: sustitución de términos alemanes estándar por equivalentes austríacos ("Jänner", "Stiege", "Staubzucker") en textos generados.
- Investigación sobre mitigación de language leak: la receta publicada, incluyendo las rondas fallidas, sirve como referencia para estudiar fuga de idioma en modelos multilingües.
- Evaluación comparativa de fixes lingüísticos: el adaptador se puede usar como baseline en experimentos con langleak-bench frente a otros LoRA correctivos.

## Benchmarks y rendimiento

| Configuracion | Script / palabras / hilo (180 respuestas, menor es mejor) | Respuestas con caracteres chinos (de 58) | Respuestas alemanas con inserciones inglesas (de 52) |
|---|---:|---:|---:|
| Original sin fix | 57 / 92 / 92 | 7 | 17 |
| Max77788990 + LPF v3.1 | 13 / 28 / 28 | 0 | 3 |
| r1 + LPF v3.1 (RTX 4080, IQ3_XXS) | 6 / 15 / 18 | 0 | 2 (más 3 borderline) |
| Original sin fix (H200, BF16) | 67 / 85 / 85 | no disponible | no disponible |
| Max77788990 + LPF v3.1 (H200) | 6 / 13 / 13 | no disponible | no disponible |
| r1 + LPF v3.1 (H200, una sola ejecución) | 1 / 1 / 4 | no disponible | no disponible |
| r1 + LPF v3.1 (H200, seis semillas, 540 respuestas) | 3 / 11 / 18 | no disponible | no disponible |

El autor advierte que el resultado de 1 / 1 / 4 en H200 está favorecido por selección (r1 fue el mejor de diez candidatos sobre exactamente esas respuestas). Frente al original, todas las columnas son significativas (Fisher exacto, p < 0,001). Frente a Max77788990 + LPF, solo la columna de palabras extranjeras es borderline significativa (8,3 % frente a 15,6 %, p = 0,050); script e hilo dan p = 0,16. En H200 la diferencia fue más clara (palabras p = 0,002; seis semillas agrupadas p = 0,003). En rendimiento, r1 + LPF decodificó 152,8 tok/s frente a 136,1 tok/s de Max77788990 + LPF en la RTX 4080 (+12 %) sobre 10 prompts alemanes, sin que el autor establezca la causa.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,1 GB; la VRAM real la determina el modelo base Qwen4-35B-A3B. Con la cuantización IQ3_XXS de ISTA-DASLab cabe en una GPU de 16 GB (RTX 4080), que es el entorno medido por el autor.
- GPU recomendadas: RTX 4080 (16 GB) para la build IQ3_XXS; H200 para BF16 en vLLM (entorno de evaluación del autor).
- Cabe en GPU de consumo: sí, al menos en la RTX 4080 con IQ3_XXS; no se documentan otros modelos de consumo.
- Opciones de despliegue: llama.cpp (LoRA en tiempo de ejecución, solo probado a nivel de carga), vLLM (BF16), GGUF con cuantización IQ3_XXS modificada a Q8_0 en los tensores de bajo bit.
- Latencia y throughput: 152,8 tok/s en RTX 4080 con r1 + LPF v3.1 sobre 10 prompts alemanes; no se reportan cifras de latencia ni de throughput para H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (180 respuestas, script/palabras/hilo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r1 + LPF v3.1 (este) | 22,2 M (adaptador) | no disponible | 6 / 15 / 18 (RTX 4080); 3 / 11 / 18 (H200, 6 semillas) | apache-2.0 | Hugging Face |
| Max77788990 German-Fix LoRA + LPF v3.1 | mismo rango y targets, parámetros no disponibles | no disponible | 13 / 28 / 28 (RTX 4080); 6 / 13 / 13 (H200) | no disponible en la información | Hugging Face |
| Cold-ServeLabs Ungarbled-v2 + LPF v3.1 | no disponible | no disponible | 4 / 15 / 17 (RTX 4080); H200 sin diferencia significativa | no disponible en la información | Hugging Face |
| Original sin fix | modelo base Qwen4-35B-A3B | no disponible | 57 / 92 / 92 (RTX 4080); 67 / 85 / 85 (H200) | apache-2.0 (modelo base) | Hugging Face |

Ungarbled-v2 cubre alemán, francés, japonés y polaco, tuvo ligeramente menos inserciones inglesas y necesitó menos tokens de thinking; r1 se centra solo en alemán austríaco.

## Limitaciones y advertencias

- No elimina por completo las pseudopalabras alemanas: el autor indica que estaban en los datos de entrenamiento pero no se reducen de forma medible.
- Los resultados frente a Max77788990 + LPF son en su mayoría borderline (script e hilo p = 0,16); solo la columna de palabras extranjeras alcanza p = 0,050.
- El resultado de H200 (1 / 1 / 4) está sesgado por selección: r1 fue el mejor de diez candidatos sobre esas mismas respuestas.
- El adaptador se midió siempre junto a LPF v3.1; no se evaluó r1 de forma aislada.
- La afirmación sobre uso de alemán austríaco se basa solo en los datos de entrenamiento, no en una medición de que las respuestas usen de-AT con más frecuencia o corrección.
- El dataset de entrenamiento no se publica, lo que limita la reproducibilidad completa.
- Las rondas 2 y 3 con 13 veces más datos produjeron bucles de repetición; solo la ronda 1 es utilizable.
- El adaptador solo cubre alemán; no corrige fugas en otros idiomas.
- Riesgo de alucinación y sesgos: no documentados específicamente para el adaptador; heredados del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene sus propias condiciones que deben verificarse por separado.
- La carga como LoRA en tiempo de ejecución en llama.cpp solo se probó a nivel de carga, no en inferencia completa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/habnix/Qwen4-35B-A3B-Austrian-German-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Multilingual-Fix v3.1 de LPFchan (revisión 837e02a1): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/blob/837e02a1cc57e119f808bac3df839692c0aa8ae8/qwen4-35b-a3b-multilingual-fix.gguf
- German-Fix LoRA de Max77788990: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Ungarbled-v2 de Cold-ServeLabs: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Repositorio de receta e integración: https://github.com/christianhaberl/qwen4-ista-langfix
