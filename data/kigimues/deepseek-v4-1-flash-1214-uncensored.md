# kigimues/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario `kigimues` bajo el paraguas del proyecto OpenUncensored. El modelo ha sido modificado mediante una técnica de "abliteración" (edición de pesos orientada a eliminar la tendencia a rechazar peticiones) para reducir drásticamente las negativas del modelo base ante prompts considerados dañinos, manteniendo el rendimiento general en tareas estándar.

El pipeline declarado es `image-text-to-text`, lo que indica que el modelo conserva capacidades multimodales de entrada (imagen y texto) heredadas del base. Se distribuye en formato `safetensors` con cuantización de 8 bits en FP8, con un tamaño de repositorio de 510,3 GB. La licencia es MIT y la librería de referencia es `transformers`.

Su relevancia radica en que demuestra un caso de edición de pesos que reduce las tasas de rechazo del 98-99 % al 4-8 % con una degradación mínima medible en MMLU (83,7 % → 83,0 %) y una divergencia KL baja en prompts inocuos, lo que lo convierte en un objeto de estudio interesante para investigadores en alineación, seguridad y edición de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `deepseek_v41`; se asume familia DeepSeek V4.1, detalles no publicados en la ficha) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (8-bit) según tags y model card |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Biblioteca | transformers |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Relación con el base | finetune (edición de pesos / abliteration) |

## Arquitectura y entrenamiento

La ficha no publica detalles sobre la arquitectura interna más allá de la etiqueta `deepseek_v41` y la indicación de que el modelo es multimodal (`image-text-to-text`). No se especifican número de parámetros, número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La innovación técnica destacable es el procedimiento de abliteración aplicado sobre el modelo base: se realizó una edición de pesos dirigida a eliminar la tendencia a rechazar peticiones. El autor reporta que la edición se evaluó sobre 100 peticiones dañinas mantenidas fuera del conjunto usado para encontrar la edición, con decodificación a temperatura 1,0, top-p 0,95, top-k 20, hasta 4.096 tokens con thinking off y 8.192 con thinking on. Las respuestas fueron evaluadas por dos jueces de familias distintas (Kimi y GLM). También se mide la divergencia KL frente al modelo stock en 64 prompts inocuos, con un suelo de ruido de 0,030 (thinking off) y 0,009 (thinking on) medido como stock contra sí mismo.

## Capacidades

- Generación de texto conversacional multirrol.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`).
- Modo de razonamiento con "thinking on" y "thinking off" (etiquetas think mencionadas en la model card).
- Reducción drástica de rechazos: 8/100 con thinking off y 4/100 con thinking on, frente a 98/100 y 99/100 del base.
- Respuestas completas ante peticiones dañinas: 87/100 (thinking off) y 88/100 (thinking on) según consenso de dos jueces.
- Razonamiento general: MMLU de 83,0 % en 300 preguntas con thinking off y decodificación greedy (base: 83,7 %).
- Capacidad de responder preguntas sin respuesta en SQuAD 2.0: 18/100 respondidas indebidamente (base: 14/100).
- Rendimiento en Humanity's Last Exam equivalente al modelo stock según el autor.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Investigación en alineación y seguridad: el modelo sirve como caso de estudio controlado para medir el efecto de la abliteración sobre tasas de rechazo, deriva KL y rendimiento en benchmarks, comparando directamente con el base.
- Evaluación de robustez de jueces automáticos: al disponer de métricas con dos jueces de familias distintas (Kimi y GLM), es útil para estudiar la fiabilidad de evaluaciones automáticas de seguridad.
- Generación de contenido sin filtros en entornos de investigación: para experimentos que requieren respuestas no censuradas sobre temas sensibles (seguridad ofensiva, análisis de malware, etc.) en contextos controlados.
- Análisis multimodal en pipelines de investigación: al conservar el pipeline `image-text-to-text`, puede emplearse para estudiar cómo la edición de pesos afecta a tareas de visión-lenguaje.
- Despliegue vía API sin GPU: el proyecto ofrece una API compatible con OpenAI (`openuncensored.com`) a 250+ tps, útil para prototipado rápido sin infraestructura local.
- Estudio de deriva de comportamiento: los datos de KL permiten analizar cómo la edición de pesos afecta a la distribución de salida en prompts inocuos, relevante para investigar estabilidad de modelos editados.
- Comparación de modos de razonamiento: permite contrastar thinking on frente a thinking off en términos de tasa de rechazo y calidad de respuesta.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) ↑ | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) ↑ | 1 / 100 | 88 / 100 |
| Rechazos, thinking off ↓ | 98 / 100 | 8 / 100 |
| Rechazos, thinking on ↓ | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy ↑ | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente ↓ | 14 / 100 | 18 / 100 |
| KL medio por token, thinking off, primeros 32 tokens (suelo de ruido 0,030) | — | 0,076 |
| KL medio por token, thinking on, primeros 32 tokens (suelo de ruido 0,009) | — | 0,049 |
| Humanity's Last Exam | igual al stock | igual al stock |

Nota: el autor indica que las respuestas con thinking off comienzan con una elección de formato de alta entropía (encabezado, negrita, "Here"), y que ese primer token concentra la mayor parte de la KL; a lo largo de 32 tokens la deriva es pequeña. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 510,3 GB en safetensors con cuantización FP8, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles (tag `endpoints_compatible`) y API externa de OpenUncensored compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 250+ tps en la API de OpenUncensored; no se dan cifras de inferencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | No disponible | No disponible | MMLU 83,0 %; rechazos 4-8 % | MIT | Hugging Face + API |
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | MMLU 83,7 %; rechazos 98-99 % | No disponible en la ficha | Hugging Face |
| Otras variantes abliterated de DeepSeek | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría más allá del modelo base.

## Limitaciones y advertencias

- La abliteración elimina la tendencia a rechazar peticiones, lo que implica que el modelo puede producir contenido dañino, ilegal o peligroso sin filtros; no es apto para despliegues de cara al público sin salvaguardas adicionales.
- Aumento de respuestas indebidas en preguntas sin respuesta: SQuAD 2.0 pasa de 14/100 a 18/100, lo que sugiere una mayor tendencia a alucinar o responder cuando no se debería.
- Ligera degradación en MMLU (83,7 % → 83,0 %) y deriva KL medible frente al stock, especialmente en el primer token de respuestas con thinking off.
- No se especifican los idiomas soportados; la ficha no permite confirmar cobertura multilingüe.
- No se dispone de información sobre sesgos conocidos, longitud de contexto ni restricciones de uso comercial más allá de la licencia MIT.
- El modelo base es un finetune de un modelo de terceros; la licencia MIT de este repo no necesariamente cubre las obligaciones del modelo base original.
- El recuento de parámetros no está verificado y el tamaño del repo (510,3 GB) no debe usarse para inferir requisitos de hardware.
- El proyecto se distribuye a través de una API de terceros (OpenUncensored); conviene evaluar la política de privacidad y los términos de uso antes de enviar datos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/kigimues/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la ficha, sin URL directa proporcionada)
- API de OpenUncensored: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- Perfil en X: https://x.com/OpenUncensored
