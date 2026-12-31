# B4BUK4/vizwiz-alttext-lora-trackA

## Resumen

vizwiz-alttext-lora-trackA es un adaptador LoRA (PEFT) sobre el modelo base Salesforce/blip2-opt-2.7b, desarrollado por el usuario B4BUK4 y publicado en Hugging Face. Su propósito es la generación de texto alternativo (alt-text) accesible para imágenes, es decir, convertir una imagen en una descripción textual breve y útil para personas con discapacidad visual y para sistemas de accesibilidad web.

El adaptador se ha entrenado con el conjunto VizWiz-Captions complementado con OCR mediante RapidOCR, lo que aporta información textual extraída de la propia imagen. El resultado reportado por el autor es de 97,66 CIDEr en validación (n=7.750), 20,60 puntos por encima del modelo sin ajustar, junto con un CLIPScore de 0,7616 y una tasa de falsos "unclear" del 0,00 % según la model card.

Es relevante ahora porque aborda una tarea de accesibilidad concreta (alt-text automático) sobre un modelo multimodal ya conocido (BLIP-2 con OPT-2.7B), y porque el formato LoRA reduce drásticamente los requisitos de almacenamiento y entrenamiento frente a un ajuste completo, aunque el repositorio ocupa 2,1 GB. La información disponible sobre el proceso de entrenamiento, hiperparámetros y evaluación independiente es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre BLIP-2 con modelo de lenguaje OPT-2.7B (Q-Former + OPT) |
| Parametros totales | No disponible de forma explícita; el modelo base es Salesforce/blip2-opt-2.7b (aproximadamente 2.700 millones en el LM según el nombre del checkpoint) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Salesforce/blip2-opt-2.7b. BLIP-2 combina un codificador visual congelado, un módulo Q-Former que extrae un conjunto reducido de embeddings visuales (la model card menciona 32 embeddings de Q-Former) y un modelo de lenguaje OPT-2.7B que genera la descripción condicionada por esos embeddings. El adaptador LoRA se aplica sobre los módulos de proyección q y v, según el título de la model card ("q,v LoRA").

El entrenamiento utiliza VizWiz-Captions junto con RapidOCR, lo que indica que la descripción generada puede apoyarse en texto detectado en la imagen además de en la información visual. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, el régimen de ajuste (epochs, learning rate, etc.) ni si hubo etapas adicionales de RLHF o DPO. Sí menciona una nota de inferencia específica: pasar siempre `eos_token_id=2` (el `eos_token_id` del tokenizer) e inyectar directamente los 32 embeddings del Q-Former mediante `language_model.generate(inputs_embeds=...)`.

## Capacidades

- Generación de texto alternativo (alt-text) para imágenes, orientada a accesibilidad.
- Image-to-text: descripción de contenido visual breve y estructurada.
- Integración de texto detectado en imagen mediante OCR (RapidOCR) durante el entrenamiento.
- Inferencia condicionada por embeddings visuales de Q-Former (32 embeddings).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes ni modo de razonamiento adicional.
- Capacidades multilingües no disponibles en la información proporcionada.
- No se documentan capacidades de audio, visión general más allá de captioning, ni modos de "thinking".

## Casos de uso

- Accesibilidad web: generación automática de texto alternativo para imágenes subidas por usuarios en una plataforma, de modo que los lectores de pantalla puedan describirlas; el modelo está específicamente ajustado al dominio de alt-text de VizWiz.
- Aplicaciones móviles de asistencia visual: uso del adaptador para producir descripciones breves de fotografías tomadas por el usuario, con OCR incorporado vía RapidOCR para capturar texto visible.
- Moderación y catalogación de contenido: descripción automática de imágenes para enriquecer metadatos y facilitar búsqueda interna, aprovechando el formato image-to-text.
- Investigación en accesibilidad: benchmark y comparación de modelos de captioning orientados a alt-text sobre VizWiz-Captions, usando las métricas reportadas por el autor (CIDEr, CLIPScore, tasa de unclear).
- Pipeline de datos para modelos de visión: generación de descripciones sintéticas para preetiquetar imágenes de un catálogo y reducir el trabajo manual.
- Documentación técnica accesible: descripción de capturas de pantalla o diagramas textuales con incorporación de texto OCR, siempre que el contenido no sea crítico y se revise por una persona.

## Benchmarks y rendimiento

Resultados reportados en la model card (validación, n=7.750, modelo ajustado frente a zero-shot del base):

| Metrica | Valor | Referencia |
|---|---|---|
| CIDEr | 97,66 | +20,60 sobre zero-shot |
| CLIPScore | 0,7616 | no disponible |
| False unclear | 0,00 % | la model card advierte de un ~3-4 % en condiciones límite |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni comparaciones externas con otros modelos.

## Requisitos de hardware

- El repositorio ocupa 2,1 GB, consistente con un adaptador LoRA más el modelo base referenciado; el modelo base BLIP-2 OPT-2.7B debe cargarse por separado.
- VRAM estimada: no disponible de forma explícita en la información proporcionada. Como referencia general, un modelo de alrededor de 2.700 millones de parámetros en precisión completa requiere del orden de 10-12 GB de VRAM, y cifras menores con cuantización; sin embargo, no se especifican cuantizaciones soportadas ni consumos medidos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (sí se indica la librería PEFT y el uso directo de `language_model.generate(inputs_embeds=...)`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vizwiz-alttext-lora-trackA | LoRA sobre BLIP-2 OPT-2.7B | no disponible | CIDEr 97,66 en VizWiz-Captions (val, n=7.750) | MIT | Hugging Face |
| Salesforce/blip2-opt-2.7b | aproximadamente 2.700 M (LM) | no disponible | referencia zero-shot citada (+20,60 CIDEr por debajo) | no disponible | Hugging Face |
| Otros modelos de alt-text o captioning | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado con captions crowdsourced de VizWiz, lo que puede heredar sesgos de idioma, anotadores y calidad de las descripciones originales.
- Alucinación: no se documenta un análisis específico, pero al ser un modelo generativo puede producir descripciones no fieles a la imagen.
- Texto pequeño o curvado: la model card advierte de que puede fallar en texto pequeño o curvado.
- Tasa de "unclear": la model card reporta 0,00 % en validación, pero indica que puede rechazar ocasionalmente fotos límite con una tasa de ~3-4 % en condiciones reales.
- Contexto e idioma: no disponibles; no se especifican idiomas ni longitud de contexto.
- Uso crítico: la propia model card indica que no debe usarse para decisiones médicas, de seguridad o de navegación sin verificación humana.
- Licencia MIT permite uso comercial, pero el modelo base (Salesforce/blip2-opt-2.7b) tiene su propia licencia que no se detalla aquí; conviene revisarla antes de producción.
- Repositorio con 8 descargas y 0 likes, lo que sugiere falta de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/B4BUK4/vizwiz-alttext-lora-trackA
- Modelo base: https://huggingface.co/Salesforce/blip2-opt-2.7b
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la información disponible.
