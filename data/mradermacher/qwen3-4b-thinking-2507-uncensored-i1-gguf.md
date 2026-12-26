# mradermacher/Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF es una colección de cuantizaciones en formato GGUF, generadas con calibración imatrix, del modelo hletrd/Qwen3-4B-Thinking-2507-Uncensored. Este modelo base deriva de la familia Qwen3-4B-Thinking de Alibaba, en su revisión de julio de 2025 (2507) y ha sido modificado mediante técnicas de "abliteration" para eliminar los mecanismos de rechazo aprendidos durante el ajuste con preferencias humanas. El resultado es un modelo conversacional y de razonamiento que, a diferencia del original, tiende a responder ante prompts que el modelo alineado rechazaría.

La cuantización la firma mradermacher, un autor habitual en el ecosistema GGUF, y ofrece un rango muy amplio de niveles, desde IQ1_S (1,2 GB) hasta Q6_K (3,0 GB), lo que permite desplegar el modelo en hardware muy heterogéneo, desde portátiles modestos hasta GPUs de gama media. El número de parámetros de pesos completos es de 4.022.468.096 (aproximadamente 4,02 mil millones), lo que lo sitúa en la categoría de modelos pequeños, aptos para ejecución local.

Es relevante ahora por tres motivos: en primer lugar, el interés creciente en modelos abliterated para casos de prueba en investigación sobre alineamiento y seguridad; en segundo lugar, la optimización del checkpoint 2507 de Qwen3 que mejora el rendimiento en tareas de razonamiento respecto a las versiones anteriores; y, en tercer lugar, la disponibilidad de cuantizaciones imatrix listas para usar con llama.cpp, Ollama y vLLM, lo que facilita su evaluación experimental sin necesidad de infraestructura de gran escala.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), derivada de Qwen3-4B-Thinking-2507 |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Inglés (según la model card: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix adjunto) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura de la familia Qwen3, un transformer denso de 4,02 mil millones de parámetros perteneciente a la variante "Thinking" de Qwen3, diseñada para emitir razonamiento internalizado utilizando etiquetas think antes de la respuesta final. El checkpoint corresponde a la revisión "2507", una actualización de julio de 2025 de la línea Qwen3-4B-Thinking que, según la información pública de la familia Qwen3, incorpora mejoras en razonamiento, matemáticas y generación de código respecto a los checkpoints originales. Sin embargo, la información proporcionada no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases específicas de RLHF o DPO.

La característica diferencial de esta variante es la abliteración, una técnica de edición de pesos que identifica la dirección en el espacio de activaciones asociada al rechazo de peticiones y elimina o atenúa esa dirección. Este proceso se aplica sobre el modelo ajustado y produce un modelo que conserva las capacidades base (lenguaje, razonamiento, código) pero con un sesgo de seguridad reducido. Posteriormente, mradermacher genera las cuantizaciones GGUF con calibración imatrix (fichero de matriz de importancia de 0,1 GB), lo que mejora la calidad de las cuantizaciones de baja precisión respecto a las cuantizaciones estándar.

## Capacidades

- Generación de texto y razonamiento multi-paso mediante el modo Thinking con etiquetas think, que permite al modelo elaborar cadenas de razonamiento antes de responder.
- Razonamiento matemático y lógico, heredado de la línea Qwen3-4B-Thinking-2507.
- Generación de código y soporte conversacional multi-turno.
- Conversación general y seguimiento de instrucciones.
- Puede operar en modo no-thinking si se le indica, aunque la variante está orientada al modo Thinking.
- Compatibilidad con vLLM y endpoints compatibles (tag `endpoints_compatible`), además de llama.cpp y Ollama al estar en formato GGUF.
- Capacidad de imatrix incluida para crear cuantizaciones propias desde el fichero `.imatrix.gguf`.
- No se documentan capacidades de visión, audio ni tool calling específicas en la información proporcionada.

## Casos de uso

- Evaluación de robustez y seguridad: el modelo sirve como banco de pruebas para estudiar qué ocurre cuando se eliminan los mecanismos de rechazo, comparando las respuestas del modelo abliterated con el Qwen3-4B-Thinking-2507 original en conjuntos de prompts sensibles.
- Investigación en interpretabilidad: al eliminar una dirección de activación conocida (la de rechazo), el modelo permite estudiar cómo afecta esa dirección a otras capacidades, como el razonamiento o la coherencia.
- Inferencia local en portátiles: con las cuantizaciones Q4_K_M (2,6 GB) o IQ4_XS (2,4 GB) el modelo corre en equipos con 8 GB de RAM o VRAM, útil para desarrollo de prototipos sin conexión.
- Generación de datos sintéticos para fine-tuning: el modelo puede producir conversaciones y textos sobre temas que los modelos alineados rechazan, útil para construir datasets de entrenamiento en dominios sensibles.
- Chat local sin filtros: aplicaciones de asistente personal doméstico donde el usuario quiere un modelo que no aplique rechazos por contenido, ejecutado con llama.cpp u Ollama.
- Razonamiento interno en pipelines de automatización: su modo Thinking permite usarlo como motor de decisión en tareas que requieren descomposición paso a paso, con la ventaja de que el modelo puede desplegarse en GPUs de gama baja.
- Cuantización personalizada: investigadores que quieran generar variantes propias de cuantización pueden usar el fichero imatrix incluido en el repositorio (0,1 GB) junto con herramientas de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso del modelo + margen para KV cache): con IQ1_S (~1,2 GB) cabe en GPUs con 2-4 GB; con Q4_K_M (~2,6 GB) se requiere aproximadamente 3,5-4,5 GB; con Q6_K (~3,0 GB) se requiere aproximadamente 4-5 GB, dependiendo de la longitud de contexto.
- GPU recomendadas: el tamaño de 4 B permite ejecución cómoda en RTX 3060 12 GB, RTX 4090 24 GB, y en GPUs de datacenter como A100 o H100, aunque en estas últimas el modelo está muy sobredimensionado en VRAM y se aprovecharían mejor variantes mayores de Qwen3.
- Cabe en GPUs de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM usando cuantizaciones Q4 o inferiores; también en CPU con llama.cpp usando 8 GB de RAM para Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, vLLM (el tag `vllm` en los metadatos sugiere compatibilidad con la variante GGUF de vLLM), y cualquier framework compatible con GGUF. No se documenta soporte en TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en hardware habitual (p. ej. RTX 3060), un modelo de 4 B con Q4_K_M suele superar las decenas de tokens por segundo, pero no hay cifras oficiales para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mradermacher/Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF (este) | 4,02 B | no disponible | Apache 2.0 | Cuantizaciones imatrix GGUF de un Qwen3-4B abliterated |
| mradermacher/Qwen3-4B-Thinking-2507-Uncensored-GGUF | 4,02 B | no disponible | Apache 2.0 | Cuantizaciones estáticas sin imatrix del mismo modelo base |
| hletrd/Qwen3-4B-Thinking-2507-Uncensored | 4,02 B | no disponible | Apache 2.0 | Modelo base sin cuantizar (safetensors), abliterated |
| Qwen3-4B-Thinking-2507 (original de Alibaba) | ~4 B | no disponible | Apache 2.0 | Modelo alineado oficial de Alibaba; no se compara en benchmarks aquí porque no hay datos en la información proporcionada |

La principal diferencia entre este modelo y las versiones cuantizadas estáticas es el uso de imatrix, que mejora la calidad de cuantizaciones especialmente por debajo de Q4. Frente al modelo base sin cuantizar, la ventaja es el tamaño (menos de 3 GB frente a ~8 GB en bf16) y la facilidad de despliegue en llama.cpp y Ollama.

## Limitaciones y advertencias

- El modelo está deliberadamente "abliterated" y sin censura: ha eliminado o atenuado los mecanismos de rechazo, por lo que puede generar contenido ofensivo, ilegal o peligroso. No es apto para aplicaciones de cara al público sin filtros adicionales.
- La abliteración deteriora potencialmente capacidades del modelo original (coherencia, seguimiento de instrucciones, seguridad), aunque la información no cuantifica ese deterioro.
- Idiomas: la model card solo declara inglés (`language: en`), por lo que el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Licencia Apache 2.0: en principio permite uso comercial, pero el modelo base abliterated y el contenido que genera pueden incumplir políticas de proveedores de servicios o requisitos regulatorios; conviene revisar el contexto de uso.
- Riesgo de alucinación: como todo modelo de 4 B, tiende a alucinar hechos, citas y código; en modo Thinking aumenta la longitud de las respuestas y, con ello, la superficie de posibles errores.
- Longitud de contexto: no disponible en la información proporcionada; si se ejecuta con cuantizaciones de baja precisión (IQ1/IQ2), la calidad del contexto largo puede degradarse.
- Repo de 48,0 GB: contiene 24+ cuantizaciones, por lo que descargar el repositorio completo puede no ser necesario; se recomienda bajar solo el archivo deseado.
- Las cuantizaciones IQ1 e IQ2 se etiquetan en la propia model card como "for the desperate" o "very low quality"; no son recomendables para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF
- Guía de uso de GGUF referenciada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF/resolve/main/Qwen3-4B-Thinking-2507-Uncensored.imatrix.gguf
- Cuantización recomendada Q4_K_M: https://huggingface.co/mradermacher/Qwen3-4B-Thinking-2507-Uncensored-i1-GGUF/resolve/main/Qwen3-4B-Thinking-2507-Uncensored.i1-Q4_K_M.gguf
