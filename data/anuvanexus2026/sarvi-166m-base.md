# AnuvaNexus2026/SARVI-166M-Base

## Resumen

SARVI-166M-Base es un modelo de lenguaje de tipo base (no instruido) de 166.165.248 parámetros desarrollado por AnuvaNexus2026. Se ha entrenado desde cero, con tokenizador y pipeline de datos propios, partiendo de pesos aleatorios. Su propósito es cubrir el texto code-mixed romanizado que se escribe habitualmente en India: hinglish, banglish, tanglish y marathi-inglés, todos en caracteres latinos, además de inglés e hindi y bengalí en sus escrituras nativas (estos últimos con menor peso en el entrenamiento).

La arquitectura es un decoder estilo Llama con 20 capas, dimensión oculta de 768, 12 cabezas de atención, SwiGLU de 2048, RMSNorm, embeddings posicionales rotatorios y embeddings atados. La longitud de contexto es de 512 tokens. El modelo ha leído aproximadamente 576 millones de tokens procedentes de Sangraha (AI4Bharat) y DravidianCodeMix, en dos rondas de entrenamiento de 9.000 pasos cada una, sobre una única NVIDIA T4 en Kaggle durante 19,5 horas en total.

Es relevante para quien necesite una base pequeña, entrenable en hardware de consumo, especializada en variantes romanizadas del subcontinente indio, donde los modelos multilingües generalistas de tamaño similar rinden mal. No es un modelo conversacional ni sigue instrucciones: está pensado para ser afinado (fine-tuning completo o LoRA) y ya incluye una plantilla de chat con los tokens correspondientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (20 capas, hidden 768, 12 cabezas, SwiGLU 2048, RMSNorm, RoPE, embeddings atados) |
| Parámetros totales | 166.165.248 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors fp16; compatible con cuantizaciones estándar de transformers/llama.cpp, no confirmado por el autor) |
| Idiomas soportados | Inglés, hindi, bengalí, tamil y marathi (estos tres últimos principalmente en forma romanizada); hinglish, banglish, tanglish y marathi-inglés en caracteres latinos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tokenizador | Byte-level BPE, 32.000 tokens |
| Tamaño del repositorio | 0,3 GB |
| Datos de entrenamiento | ~576 M tokens (Sangraha y DravidianCodeMix) |
| Descargas / likes | 165 / 3 |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso con el layout estándar de Llama: 20 capas, dimensión oculta 768, 12 cabezas de atención, FFN SwiGLU con dimensión intermedia 2048, RMSNorm, rotary position embeddings y embeddings de entrada/salida atados. El tokenizador es un byte-level BPE de 32.000 tokens entrenado sobre los datos de la primera ronda. No emplea mezcla de expertos ni mecanismos de atención lineal; es una arquitectura convencional optimizada para ser pequeña y fácil de afinar.

El entrenamiento se dividió en dos rondas. La primera usó unos 267 millones de tokens de texto web limpio de Sangraha (inglés, hindi, bengalí y romanizado hindi y bengalí), con 9.000 pasos y learning rate de 6e-4 a 6e-5. La segunda usó unos 309 millones de tokens: inglés, hinglish y banglish de nuevo, romanizado tamil y marathi de Sangraha, y comentarios tanglish de DravidianCodeMix (solo los etiquetados como no ofensivos), con 9.000 pasos y learning rate de 3e-4 a 3e-5. El pipeline de limpieza eliminó enlaces, correos, teléfonos, menús de webs, líneas repetidas y duplicados, y corrigió las grafías más comunes de transliteración automática. Se usó AdamW con scheduler coseno, precisión fp16 y una sola T4 de Kaggle durante 19,5 horas. La pérdida final fue 2,66 en entrenamiento y 2,82 en validación. No se menciona RLHF, DPO ni ninguna etapa de alineación.

## Capacidades

- Continuación de texto en inglés, hindi, bengalí, tamil y marathi, con especial énfasis en variantes romanizadas (hinglish, banglish, tanglish, marathi-inglés).
- Modelado de lenguaje base: predice el siguiente token, no responde preguntas ni sigue instrucciones de forma fiable.
- Tokenizador con tokens de chat (`<|user|>`, `<|bot|>`, `<|end|>`) y plantilla de chat incluida, lista para fine-tuning conversacional.
- Base para clasificación y etiquetado de texto code-mixed.
- No dispone de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada a los idiomas indicados; el inglés es el idioma con mejor perplejidad relativa frente a SmolLM2, pero el modelo está claramente sesgado hacia texto romanizado.

## Casos de uso

- Fine-tuning conversacional en hinglish o tanglish: partiendo de esta base y usando la plantilla de chat incluida, se puede entrenar un asistente de dominio concreto (por ejemplo, atención al cliente de una tienda) sobre una T4 gratuita, algo inviable con modelos de miles de millones de parámetros.
- Clasificación de comentarios code-mixed: el modelo sirve como extractor de representaciones para detectar toxicidad, intención o sentimiento en comentarios de YouTube en tanglish, aprovechando que ya ha visto ese registro (DravidianCodeMix filtrado).
- Autocompletado de texto romanizado: integrado en un editor o teclado predictivo para usuarios que escriben hindi, bengalí o tamil en caracteres latinos, donde los modelos generalistas fallan por falta de vocabulario romanizado.
- Generación de datos sintéticos de bajo coste: al ser pequeño y rápido, puede producir grandes volúmenes de texto romanizado para aumentar datasets de entrenamiento de modelos mayores.
- Normalización y transliteración asistida: fine-tuning ligero para convertir texto romanizado a escritura nativa o corregir grafías, dado el vocabulario BPE ya adaptado a esas variantes.
- Prototipado e investigación educativa: reproducir un pipeline completo de entrenamiento desde cero (tokenizador, limpieza, dos rondas) en hardware de consumo, útil para docencia o experimentos de ablación.
- Base para modelos especializados de nicho: un helper de un solo tema (por ejemplo, recetas en marathi-inglés) afinado con LoRA mediante PEFT, TRL o Unsloth, con requisitos de VRAM mínimos.

## Benchmarks y rendimiento

Evaluación en inglés zero-shot, puntuada por log-verosimilitud sobre el conjunto de test completo, con `acc_norm` y puntuación plana entre paréntesis:

| Test | Preguntas | SARVI-166M-Base | Azar |
|---|---|---|---|
| ARC-Easy | 2.376 | 31,0% (30,5%) | 25,0% |
| HellaSwag | 10.042 | 27,2% (26,8%) | 25,0% |

Comparación en texto code-mixed frente a SmolLM2-135M, en bits por byte (menor es mejor), sobre 150 documentos por idioma:

| Idioma | SARVI-166M-Base | SmolLM2-135M |
|---|---|---|
| Hinglish | 1,046 | 2,567 |
| Banglish | 1,152 | 2,975 |
| Tanglish | 1,031 | 2,867 |
| Marathi-inglés | 1,170 | 2,918 |
| Inglés | 1,135 | 1,023 |

El propio autor advierte de que el test code-mixed procede de su split de validación (misma distribución que el entrenamiento), que la primera ronda usó un split distinto y pudo filtrar documentos, y que gran parte del texto romanizado es Wikipedia transliterada automáticamente, no escritura real de usuarios.

## Requisitos de hardware

- VRAM para inferencia en fp16: aproximadamente 0,35 GB de pesos más overhead de activaciones; cabe holgadamente en cualquier GPU con 2 GB o más.
- En cuantización de 8 bits o 4 bits (si se aplica con herramientas estándar) el peso baja de 0,2 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) o incluso CPU para inferencia por lotes pequeños; el entrenamiento original se hizo en una sola T4.
- Fine-tuning completo viable en una T4 gratuita de Colab o Kaggle; LoRA con PEFT, TRL, Unsloth o LLaMA-Factory en GPUs de 8 GB o menos.
- Despliegue: transformers (referencia), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`); compatible con llama.cpp/Ollama si se convierte a GGUF, aunque el autor no publica esos ficheros.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño (166 M) se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SARVI-166M-Base | 166 M | 512 | Hinglish, banglish, tanglish, marathi-inglés, inglés | Apache 2.0 | Hugging Face, transformers |
| SmolLM2-135M | 135 M | 8.192 (según model card pública; no verificado en esta ficha) | Principalmente inglés | Apache 2.0 | Hugging Face, amplio ecosistema |
| Modelos indic multilingües pequeños (p. ej. variantes de IndicBERT/TamilBERT) | 100-200 M | Variable | Idiomas indic en escritura nativa | Variable | Hugging Face |

La comparación directa publicada por el autor se limita a SmolLM2-135M en perplejidad code-mixed, donde SARVI gana con claridad en las cuatro variantes romanizadas y pierde en inglés. No hay comparación con modelos indic multilingües ni con modelos de tamaño similar especializados en code-mixed, por lo que la comparativa completa no está disponible.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones ni mantiene conversaciones de forma fiable; requiere fine-tuning para uso conversacional.
- Contexto muy corto (512 tokens), insuficiente para documentos largos o diálogos extensos.
- Conocimiento general y sentido común débiles: ARC-Easy 31,0% y HellaSwag 27,2%, apenas por encima del azar.
- El romanizado tamil y marathi proviene en su mayoría de Wikipedia transliterada automáticamente, con ortografía libresca y no la de usuarios reales.
- El hindi y el bengalí en escritura nativa solo se vieron en la primera ronda, por lo que su calidad es inferior.
- Riesgo de alucinación y de reproducir sesgos y errores del texto web de entrenamiento.
- La evaluación code-mixed se hizo sobre el split de validación del propio autor y con posible filtración de documentos entre rondas; los resultados favorecen a SARVI y no deben tomarse como comparación neutral.
- Licencia Apache 2.0 para los pesos, pero los datasets de entrenamiento (Sangraha y DravidianCodeMix) son CC BY 4.0, lo que exige atribución si se redistribuyen derivados que incorporen sus datos.
- Sin datos publicados sobre cuantizaciones, latencia, throughput ni despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnuvaNexus2026/SARVI-166M-Base
- Kit de fine-tuning en el repo: https://huggingface.co/AnuvaNexus2026/SARVI-166M-Base/tree/main/finetune
- Dataset Sangraha (AI4Bharat): https://huggingface.co/datasets/ai4bharat/sangraha
- Paper DravidianCodeMix (Chakravarthi et al.): https://arxiv.org/abs/2106.09460
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Modelo de comparación SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
