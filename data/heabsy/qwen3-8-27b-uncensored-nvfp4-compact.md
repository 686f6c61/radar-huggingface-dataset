# heabsy/Qwen3.8-27B-Uncensored-NVFP4-Compact

## Resumen

Qwen3.8-27B-Uncensored-NVFP4-Compact es una cuantización en formato NVFP4 (FP4 de NVIDIA, 4 bits) del modelo heabsy/Qwen3.8-27B-Uncensored, un modelo multimodal de tipo image-text-to-text de 27.781.427.952 parámetros (aproximadamente 27,8 mil millones). Lo publica el usuario heabsy en Hugging Face y se distribuye bajo la licencia propietaria heabsy-model-license, con acceso condicionado a la aceptación de dicha licencia (gated model). La arquitectura declarada en los tags es `qwen3_5`, lo que sugiere una variante de la familia Qwen3.5 adaptada y descensurada por el autor.

El modelo parte de una base con la mayoría de los rechazos integrados eliminados (según la model card, "most built-in refusals removed") y conserva capacidades declaradas de razonamiento, tool calling y contexto largo. Al estar cuantizado en NVFP4, el objetivo es reducir el peso en memoria y acelerar la inferencia en hardware NVIDIA que soporte FP4 nativo, manteniendo un tamaño de repositorio de 18,8 GB frente a los aproximadamente 55 GB que ocuparían los pesos en BF16.

Es relevante ahora porque combina tres tendencias: modelos abiertos de ~27B con capacidades multimodales, cuantizaciones de muy baja precisión (4 bits) orientadas a despliegue eficiente, y variantes "uncensored" para casos de uso donde los filtros por defecto resultan restrictivos. No obstante, la información pública disponible es escasa: no hay benchmarks publicados, el número de descargas es de 2 y la model card está dominada por estilos CSS de presentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag `qwen3_5`), pipeline image-text-to-text |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el tag indica `long-context`, sin cifra) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA vía modelopt); tag `8-bit` en metadatos |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (propietaria, acceso condicionado) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá del tag `qwen3_5` y la etiqueta de pipeline `image-text-to-text`, que implica un codificador visual acoplado a un decoder de lenguaje. El tamaño de 27,8B parámetros encaja con un transformer denso de escala media-grande, aunque no se confirma si emplea atención lineal, decodificación especulativa u otras innovaciones. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Lo que sí se documenta es el proceso de cuantización: el modelo se ha convertido a NVFP4 mediante NVIDIA ModelOpt (tag `modelopt`), un formato de coma flotante de 4 bits con escalas por bloque pensado para GPUs Blackwell y posteriores. El autor declara que la base es heabsy/Qwen3.8-27B-Uncensored, a su vez derivada de un modelo Qwen3.8, y que se han eliminado la mayoría de los rechazos integrados. No se aportan detalles sobre el método de "descensura" (fine-tuning, ablación de direcciones de rechazo u otras técnicas).

## Capacidades

- Generación de texto conversacional multi-turno, con soporte declarado de contexto largo.
- Razonamiento (tag `reasoning`); la model card menciona etiquetas think, aunque no se detalla el modo de activación.
- Tool calling / function calling (tag `tool-calling`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), es decir, entrada multimodal.
- Capacidades multilingües, con inglés como idioma principal declarado.
- Comportamiento descensurado: la mayoría de los rechazos por defecto han sido eliminados según el autor.
- No se documentan capacidades de audio, agentes autónomos multi-paso ni modos de pensamiento configurables más allá de lo citado.

## Casos de uso

- Asistencia conversacional sin filtros por defecto: para prototipos de investigación en los que se necesita estudiar el comportamiento del modelo ante prompts que un modelo alineado rechazaría, con la advertencia de que la licencia prohíbe usos concretos (contenido sexual con menores, contenido íntimo de personas reales sin consentimiento, actividades ilegales).
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales, adecuado para extracción de información en pipelines internos.
- Automatización con tool calling: integración en flujos donde el modelo decide qué función invocar (APIs internas, consultas a bases de datos) gracias al soporte declarado de function calling.
- Razonamiento sobre contexto largo: tareas de resumen o question answering sobre documentos extensos, aunque la longitud exacta de contexto no está publicada y debe validarse empíricamente.
- Despliegue en hardware NVIDIA con FP4: al estar cuantizado en NVFP4, encaja en escenarios donde se busca maximizar el número de instancias por GPU en GPUs Blackwell, reduciendo el coste por token frente a BF16.
- Investigación sobre cuantización de baja precisión: sirve como caso de estudio de la degradación de calidad al pasar un modelo multimodal de ~28B a 4 bits, comparando contra el modelo base sin cuantizar.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción o guiones donde los filtros estándar limitan al modelo, siempre dentro de los límites legales y de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 18,8 GB en NVFP4, por lo que se necesita al menos ~20 GB de VRAM para cargar los pesos, más overhead de activaciones y KV cache (que crece con la longitud de contexto).
- GPU recomendadas: GPUs NVIDIA con soporte nativo de FP4 (arquitectura Blackwell, p. ej. B200/GB200) para aprovechar el formato; en GPUs sin soporte FP4 el rendimiento puede degradarse o requerir de-cuantización.
- ¿Cabe en GPU de consumo? Con ~20 GB de pesos, encaja ajustadamente en una RTX 4090 (24 GB) si el contexto es corto, pero el soporte de NVFP4 en Ada Lovelace no es nativo y el rendimiento no está garantizado.
- Opciones de despliegue: la librería declarada es transformers; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI, y el tag `inference: false` de la model card sugiere que el autor no garantiza la inferencia directa con las herramientas estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Cuantizacion |
|---|---|---|---|---|---|
| heabsy/Qwen3.8-27B-Uncensored-NVFP4-Compact | ~27,8B | no disponible | Sí (image-text-to-text) | heabsy-model-license (propietaria) | NVFP4 |
| heabsy/Qwen3.8-27B-Uncensored (base) | ~27,8B | no disponible | Sí | heabsy-model-license | BF16/FP16 (presumiblemente) |
| Qwen3.5 (familia original) | no disponible | no disponible | no disponible | no disponible | múltiples |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación con la familia Qwen original es tentativa, dado que el tag `qwen3_5` sugiere un linaje Qwen3.5 pero no se confirma la correspondencia exacta.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas de MMLU, HumanEval, GSM8K ni de calidad multimodal, lo que impide evaluar la degradación introducida por la cuantización NVFP4.
- Modelo descensurado: la eliminación de rechazos aumenta el riesgo de generar contenido dañino, sesgado o ilegal; requiere moderación externa en producción.
- Riesgo de alucinación: no cuantificado, pero esperable en un modelo de ~28B sin datos de evaluación publicados.
- Licencia restrictiva: la heabsy-model-license prohíbe explícitamente contenido sexual con menores, contenido íntimo de personas reales sin consentimiento, actividades ilegales y ataques a sistemas sin autorización; además, no permite ofrecerlo como API alojada de pago ni listarlo en un router sin licencia separada de Heabsy.
- Acceso condicionado: el modelo es gated y exige aceptar la licencia, lo que complica su uso en pipelines automatizados.
- Soporte de herramientas incierto: el tag `inference: false` y la falta de confirmación de soporte en vLLM/llama.cpp limitan el despliegue en producción.
- Idiomas: aunque se declara "multilingual", solo el inglés está confirmado; el rendimiento en castellano no está verificado.
- Longitud de contexto no publicada: el tag `long-context` no especifica tokens, por lo que no se puede dimensionar la KV cache ni garantizar el comportamiento en contextos extensos.
- Madurez: 2 descargas y 0 likes en el momento de la ficha; sin comunidad ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored-NVFP4-Compact
- Modelo base: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored
- Licencia: LICENSE.md en el repositorio del modelo
- NVIDIA ModelOpt (herramienta de cuantización citada en los tags): https://github.com/NVIDIA/TensorRT-Model-Optimizer
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
