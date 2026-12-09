# mradermacher/Qwen4-35B-A3B-RP-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-GGUF es la versión cuantizada en formato GGUF del modelo Qwen4-35B-A3B-RP-Uncensored, publicado por el usuario master-is-six. Se trata de un ajuste fino orientado a roleplay y escritura creativa sobre una base Qwen4 de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token (denominación A3B). El modelo ha sido sometido a un proceso de "abliteration" (eliminación de rechazos) y etiquetado como "uncensored" y "zero-lobotomy", lo que indica que se ha reducido o eliminado el alineamiento de seguridad del modelo original. El cuantizador es mradermacher, especialista habitual en la publicación de versiones GGUF de modelos populares.

La relevancia de esta ficha radica en que ofrece un punto de entrada práctico para ejecutar un modelo MoE de gran tamaño en hardware de consumo mediante cuantización agresiva (desde Q2_K de 25,3 GB hasta Q8_0 de 59,5 GB), además de incluir un módulo multimodal (mmproj) que sugiere capacidades de visión. El modelo está pensado para despliegues locales en herramientas como llama.cpp, Ollama o SillyTavern, y su licencia Apache 2.0 facilita su uso, aunque el contenido sin censura plantea consideraciones éticas y de cumplimiento.

La información disponible es limitada: no se detallan la longitud de contexto, los datos de entrenamiento ni los resultados de benchmarks, por lo que muchos apartados de esta ficha deben marcarse como "no disponible". El repositorio ocupa 406,9 GB e incluye 13 archivos GGUF más dos suplementos multimodales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), según tags del modelo |
| Parámetros totales | 55.518.065.792 (dato real de safetensors); denominación comercial 35B-A3B |
| Parámetros activos | 3B (según denominación A3B, no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE, tal como indican los tags `moe`, `qwen4_moe` y la denominación `35b-a3b`. La nomenclatura A3B sugiere 3.000 millones de parámetros activos por token sobre un total de aproximadamente 35.000 millones, aunque el recuento real de safetensors asciende a 55.518.065.792 parámetros, discrepancia que no se explica en la información disponible. El modelo ha sido post-entrenado mediante SFT (supervised fine-tuning) y ajustado específicamente para roleplay y escritura creativa. Incluye un módulo multimodal (mmproj) que apunta a capacidades de visión, aunque no se detalla la arquitectura del encoder visual.

El proceso de "abliteration" y la etiqueta "zero-lobotomy" indican que se han eliminado o atenuado las capas de rechazo del modelo original, probablemente mediante técnicas de modificación de direcciones de activación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y narrativo, con especial énfasis en roleplay y escritura creativa.
- Modo sin censura: el modelo no aplica los filtros de rechazo habituales del modelo base.
- Capacidades multimodales: la presencia de archivos mmproj sugiere soporte de entrada de imágenes, aunque no se detalla su alcance.
- Soporte multilingüe limitado a inglés (en) y chino (zh) según la model card.
- Integración con SillyTavern y herramientas de roleplay (según tags).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue como servicio.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Roleplay conversacional local: el modelo está ajustado específicamente para mantener personajes coherentes en conversaciones multi-turno, y su formato GGUF permite ejecutarlo en local con SillyTavern o llama.cpp sin depender de servicios en la nube.
- Escritura creativa asistida: adecuado para generar narrativa, diálogos y ficción sin las restricciones de contenido del modelo base, lo que lo hace útil para autores que trabajan con temáticas sensibles.
- Prototipado de chatbots de personaje: su licencia Apache 2.0 y su compatibilidad con endpoints permiten desplegar agentes conversacionales con personalidad definida en entornos de investigación.
- Experimentación con modelos MoE cuantizados: sirve como banco de pruebas para evaluar el rendimiento de un MoE de ~35B en hardware de consumo mediante cuantizaciones Q4_K_M (36,1 GB) o IQ4_XS (31,3 GB).
- Análisis de imágenes en flujos creativos: el módulo mmproj permite incorporar descripciones visuales en la generación de narrativa o en la construcción de escenarios de roleplay.
- Investigación sobre alineamiento y censura: útil para estudiar el comportamiento de modelos ablacionados frente a modelos alineados, comparando respuestas en dominios sensibles.
- Generación de contenido en inglés y chino: para proyectos bilingües de ficción o conversación que requieran estos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~25,3 GB; Q3_K_M ~29,1 GB; IQ4_XS ~31,3 GB; Q4_K_M ~36,1 GB; Q5_K_M ~40,9 GB; Q6_K ~51,1 GB; Q8_0 ~59,5 GB. Añadir ~0,7-1,0 GB si se usa el módulo multimodal.
- GPU recomendadas: para Q4_K_M se necesita una GPU con al menos 40 GB (A100 40GB, A6000 48GB) o dos GPUs de 24 GB. Para Q8_0 se requiere A100 80GB o H100. Las cuantizaciones Q2_K y Q3_K_S podrían caber en una RTX 4090 de 24 GB con offloading parcial a CPU.
- En GPU de consumo: una RTX 4090 (24 GB) no puede alojar completamente ni la cuantización más pequeña (25,3 GB), por lo que requiere offloading a RAM del sistema. Una RTX 3090/4090 con 64 GB de RAM DDR5 podría ejecutar Q4_K_M con velocidad reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. También existe la variante i1-GGUF (quants ponderados/imatrix) en el repositorio de mradermacher.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-GGUF (este) | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Roleplay sin censura, multimodal |
| Modelo base master-is-six/Qwen4-35B-A3B-RP-Uncensored | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Sin cuantizar |
| Variante i1-GGUF de mradermacher | mismos | no disponible | Apache 2.0 | GGUF (imatrix) | Quants ponderados de mayor calidad |
| Alternativas de roleplay sin censura | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

No se dispone de información suficiente para comparar con modelos alternativos de la misma categoría (roleplay sin censura, MoE de ~35B) en términos de rendimiento o benchmarks.

## Limitaciones y advertencias

- Modelo sin censura: la abliteración elimina los rechazos de seguridad, por lo que puede generar contenido ofensivo, ilegal o dañino. No es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo elevado de alucinación: al tratarse de un ajuste fino para roleplay y creatividad, no está optimizado para precisión factual.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada, lo que impide planificar su uso en tareas que requieran ventanas largas.
- La discrepancia entre la denominación 35B y los 55,5B reales de safetensors debe tenerse en cuenta al estimar requisitos de memoria.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir normativas locales o políticas de plataforma; el usuario asume la responsabilidad legal.
- El proceso de cuantización puede degradar la calidad, especialmente en Q2_K y Q3_K_S; se recomienda Q4_K_M o superior para producción.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado principalmente en inglés y chino, es probable que presente sesgos culturales y lingüísticos de esos corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Variante i1-GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF
- Página de overview del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-RP-Uncensored-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
