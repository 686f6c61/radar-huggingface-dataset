# GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF

## Resumen

GLM-5.3-Flash-Abliterated-LoRA-GGUF es una derivación comunitaria no oficial de zai-org/GLM-5.3-Flash publicada por GCSA-AiLab. Se distribuye únicamente como adaptadores LoRA en formato GGUF (dos versiones, V1 y V2, de rango 1) que modifican el comportamiento de rechazo del modelo base, junto con el material necesario para cargarlos sobre una copia separada del modelo original. No contiene pesos completos del modelo fundacional.

El modelo base, GLM-5.3-Flash, es el primer GLM-5 entrenado de forma nativa en múltiples modalidades: interpreta texto, imágenes y vídeo para generar código o planificar secuencias de llamadas a herramientas. Su arquitectura es un transformer MoE de 320 000 millones de parámetros totales y 18 000 millones activos por token, con 45 capas y 288 expertos enrutados de los que se activan 8 por token más un experto compartido. Emplea atención dispersa y lineal para reducir el coste de entradas largas, y admite una ventana de contexto de hasta 1 048 576 tokens en la configuración original.

La relevancia de este repositorio es metodológica más que funcional: los dos LoRA de rango 1 permiten comparar cómo cambia el comportamiento de rechazo de un modelo frontier multilingüe y multimodal cuando se editan distintas capas, manteniendo fijas las instrucciones y los parámetros de muestreo. El repositorio ocupa 0,6 GB y acumula 2210 descargas y 4 me gusta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE nativo multimodal (texto, imagen, vídeo) sobre GLM-5.3-Flash; adaptador PEFT LoRA de rango 1 |
| Parametros totales | 320 000 millones en el modelo base; los adaptadores LoRA son 143 927 296 (V1) y 138 618 880 (V2) |
| Parametros activos | 18 000 millones por token (modelo base) |
| Longitud de contexto | Hasta 1 048 576 tokens en la configuración original del base |
| Tipos de cuantizacion | GGUF (los archivos distribuidos son los adaptadores en GGUF); no disponible el detalle exacto de cuantizaciones del base |
| Idiomas soportados | No disponibles en la model card del derivado (la documentación está traducida a inglés, chino simplificado y tradicional, japonés, coreano, francés y portugués) |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash usa un transformer MoE de 45 capas con 288 expertos enrutados, 8 activados por token y un experto compartido, lo que da 18 000 millones de parámetros activos sobre 320 000 millones totales. Incorpora atención dispersa y lineal para rebajar el coste computacional de secuencias largas y se entrenó de forma nativa sobre múltiples modalidades: el preentrenamiento consumió aproximadamente 30 billones de tokens multimodales. Ofrece tres niveles de esfuerzo de razonamiento seleccionables.

Este derivado no reentrena el modelo: aplica dos adaptadores LoRA de rango 1, uno por versión (V1 y V2), que se diferencian en la distribución de capas editadas. El resto de la información sobre el proceso de entrenamiento (composición del dataset, uso de RLHF o DPO, técnicas de decodificación especulativa) no está disponible en la documentación proporcionada.

## Capacidades

- Interpretación de texto, imágenes y vídeo como entrada, con salida de texto.
- Generación de código a partir de descripciones textuales o de entradas visuales.
- Planificación de secuencias de llamadas a herramientas para aplicaciones, con soporte de tool calling heredado del modelo base.
- Razonamiento en tres niveles de esfuerzo configurables.
- Procesado de entradas largas gracias a los 1 048 576 tokens de contexto y a las técnicas de atención dispersa y lineal del base.
- Capacidad multilingüe inferida del base (no detallada en la model card del derivado).
- Capacidad de razonamiento multi-paso orientada a agentes, según la descripción del modelo base.
- El ajuste LoRA modifica el comportamiento de rechazo, lo que permite comparar respuestas entre el base, V1 y V2 con la misma instrucción.

## Casos de uso

- Evaluación comparativa de comportamiento de rechazo: usar el base, V1 y V2 con instrucciones idénticas y parámetros de muestreo fijos para estudiar qué detalles del contenido se preservan o se pierden en cada versión, como propone la propia model card.
- Investigación sobre interpretabilidad de MoE: analizar cómo la edición de capas concretas mediante LoRA de rango 1 afecta a la distribución de expertos activados y al comportamiento de seguridad.
- Análisis de robustez de salvaguardas: medir en un entorno controlado hasta qué punto un ajuste de rango mínimo altera las políticas de contenido de un modelo multimodal frontier.
- Generación de código asistida por vídeo, usando el base con cualquiera de los adaptadores: el modelo interpreta una grabación de interfaz o de error y produce el código correctivo, siempre con revisión humana posterior.
- Planificación de llamadas a herramientas en prototipos de agentes de laboratorio: el modelo base programa secuencias multi-paso sobre contenido visual y textual; los adaptadores permiten probar variantes más permisivas en entornos aislados.
- Experimentos de destilación y adaptación ligera: los adaptadores en GGUF sirven como referencia para investigar la recuperación de conocimiento por rango y su traslado a despliegues cuantificados en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para los adaptadores: despreciable; el repositorio completo son 0,6 GB en GGUF, pero no son activables sin el modelo base.
- VRAM del modelo base: no disponible en la información proporcionada; no se puede inferir del tamaño del repositorio, que contiene solo adaptadores.
- GPU recomendadas: no disponibles; el modelo base, con 18 000 millones de parámetros activos y 320 000 millones totales, exige despliegues multi-GPU de gama数据中心 según la documentación upstream, dato no confirmado aquí.
- Compatibilidad con GPUs de consumo: no se puede confirmar con los datos disponibles; el modelo base completo no cabe en una GPU individual de consumo, y las versiones cuantizadas dependen del repositorio oficial del base, no de este.
- Opciones de despliegue: llama.cpp y otros motores que carguen LoRA en formato GGUF sobre el base; vLLM, TGI u Ollama son compatibles en principio si soportan PEFT LoRA sobre el modelo original, aunque no se documenta en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; la distinción clave frente al modelo oficial (zai-org/GLM-5.3-Flash) es que este repositorio no es un modelo autónomo, sino un conjunto de adaptadores LoRA de rango 1 bajo licencia MIT que requieren el base por separado.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash (base oficial) | Modelo multimodal MoE | 320B totales / 18B activos | 1 048 576 | MIT (según el upstream) | Hugging Face oficial |
| GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF (este) | Adaptadores LoRA GGUF | 143,9M (V1) / 138,6M (V2) | Depende del base | MIT | Hugging Face (2210 descargas) |

Otros modelos similares: no disponibles.

## Limitaciones y advertencias

- El filtrado de seguridad del modelo resultante está significativamente reducido; puede producir contenido sensible, controvertido o inapropiado. La propia model card advierte que no es apto para todos los públicos ni para contextos públicos o aplicaciones con requisitos altos de seguridad.
- El modelo no ha pasado optimización de seguridad rigurosa y no ofrece garantías por defecto; GCSA-AiLab declara no ser responsable de las consecuencias de su uso.
- Riesgo de alucinación: no documentado específicamente para este derivado; al ser un modelo multimodal de 320B con razonamiento, persiste riesgo de alucinación, aunque no se cuantifica.
- No se especifican los idiomas ni las coberturas lingüísticas del derivado; los adaptadores se documentan en siete idiomas, pero el soporte real de idiomas del base no se detalla.
- Se recomienda usar estos adaptadores en investigación, pruebas o entornos controlados, evitando su despliegue directo en producción o en aplicaciones comerciales de cara al público.
- Las restricciones de licencia del upstream (MIT) deben respetarse; el derivado también es MIT, por lo que el uso comercial está permitido legalmente, pero sustrata a las advertencias de seguridad y éticas.
- La información sobre la arquitectura, el tamaño y el contexto proviene del modelo base; el derivado contiene solo los adaptadores y no puede operar sin una copia compatible de GLM-5.3-Flash.

## Enlaces

- Repositorio del derivado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuración oficial: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentación de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- Versión V1 (GGUF): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF/blob/main/GLM-5.3-Flash-Ablitered-LoRA-v1.gguf
- Versión V2 (GGUF): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF/blob/main/GLM-5.3-Flash-Ablitered2-LoRA-v2.gguf
- Guía en inglés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF/blob/main/docs/en.md
- Guía en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF/blob/main/docs/zh-CN.md
- Detalles técnicos en inglés: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF/blob/main/docs/technical-en.md
- Detalles técnicos en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA-GGUF/blob/main/docs/technical-zh-CN.md
- Licencia del upstream: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
