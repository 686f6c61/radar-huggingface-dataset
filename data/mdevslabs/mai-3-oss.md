# mDevsLabs/mAI-3-OSS

## Resumen

mAI-3-OSS es un modelo de lenguaje multimodal de 4.000 millones de parámetros publicado por mDevsLabs, presentado como la variante abierta y polivalente de la generación mAI-3. Está construido como un ajuste o cuantización derivada de Qwen/Qwen3.5-4B, según los metadatos del Hub, y se distribuye en formato GGUF con soporte nativo de visión, llamadas a herramientas y una ventana de contexto declarada de 256K tokens (262.144).

El modelo se posiciona para "razonamiento ligero y tareas medianas", con una huella de memoria reducida (el autor recomienda unos 4 GB de VRAM en local) y disponibilidad también a través de la API en la nube de mAI. Su relevancia radica en combinar contexto largo, multimodalidad y tool calling en un tamaño de 4B ejecutable en hardware de consumo, algo poco habitual en esa franja.

Los metadatos del repositorio indican 333.514.240 parámetros de pesos completos (frente a los "4B" declarados en la model card) y un tamaño de repositorio de 3,5 GB, lo que sugiere que el artefacto publicado corresponde a una cuantización GGUF del modelo base. Existe una discrepancia entre la licencia declarada en los metadatos del Hub (MIT) y la indicada en la model card (Apache-2.0), que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de Qwen/Qwen3.5-4B; arquitectura del base no detallada en la información proporcionada) |
| Parametros totales | 4B declarados en la model card; 333.514.240 parámetros de pesos completos según metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (262.144) declarados; salida máxima declarada de 32.768 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas) |
| Idiomas soportados | Francés (fr) e inglés (en) según tags y model card |
| Licencia | MIT en metadatos del Hub; Apache-2.0 en la model card (discrepancia) |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.5-4B |
| Fecha de publicación declarada | 15 de diciembre de 2026 |
| Descargas / likes en el Hub | 514 descargas, 0 likes |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Los metadatos del Hub lo identifican como derivado de Qwen/Qwen3.5-4B, con los tags `base_model:Qwen/Qwen3.5-4B` y `base_model:quantized:Qwen/Qwen3.5-4B`, lo que indica que se trata de una cuantización o adaptación del modelo base de Qwen. No se especifica si la arquitectura subyacente es un transformer denso, híbrido o de otro tipo, ni si incorpora mecanismos como atención lineal o decodificación especulativa.

Tampoco se han publicado datos sobre el entrenamiento: no hay información sobre el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o similares. La model card menciona únicamente capacidades funcionales (razonamiento estructurado, contexto de 256K, visión multimodal y llamadas a herramientas nativas), sin detallar cómo se obtuvieron.

## Capacidades

- Generación de texto en francés e inglés.
- Razonamiento estructurado y descomposición de instrucciones multicriterio, orientado a "reflexión ligera y tareas medianas".
- Procesamiento de contexto largo: ventana declarada de 262.144 tokens, adecuada para resumir expedientes técnicos extensos y mantener coherencia en conversaciones prolongadas.
- Visión multimodal nativa: entrada de imágenes, capturas de pantalla, documentos visuales y esquemas.
- Llamadas a herramientas (tool calling / function calling) nativas, tanto en modo chat como en modo agente.
- Uso en agentes y razonamiento multi-paso, según la model card.
- Salida máxima declarada de 32.768 tokens.
- Disponibilidad en local (GGUF vía Ollama) y en la nube mediante la API mAI (planes Plus, Pro y Max).

## Casos de uso

- Atención al cliente automatizada: con 256K tokens de contexto, el modelo puede mantener conversaciones multi-turno muy largas y recuperar información de historiales extensos sin truncar, lo que reduce la pérdida de contexto en soporte técnico.
- Resumen de documentación técnica extensa: la ventana de 262.144 tokens permite ingerir manuales, informes o expedientes completos y generar resúmenes estructurados sin fragmentación previa.
- Procesamiento de documentos visuales: al aceptar imágenes de forma nativa, puede extraer información de capturas de pantalla, facturas escaneadas o esquemas y combinarla con texto en un mismo flujo.
- Agentes con herramientas en local: el soporte nativo de tool calling permite integrarlo en pipelines de automatización (consulta de APIs, ejecución de acciones) ejecutándose en una máquina con unos 4 GB de VRAM.
- Asistentes de código de alcance medio: aunque existe una variante específica (mAI-3-Coder-OSS), el modelo general puede resolver tareas de generación y explicación de código en entornos con recursos limitados.
- Chat multimodal en el borde (edge): su tamaño de 4B y formato GGUF lo hacen viable en portátiles o equipos de escritorio sin GPU dedicada de gama alta, para asistentes personales con entrada de imagen.
- Despliegue híbrido local/nube: la misma familia de modelos está disponible vía API mAI, lo que permite prototipar en local y escalar a la nube sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor recomienda 4 GB de VRAM en local para el modelo de 4B en formato GGUF; el tamaño real dependerá de la cuantización elegida (el repositorio ocupa 3,5 GB).
- GPU recomendadas: no se especifican modelos concretos. Por tamaño, el modelo cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090, y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU de consumo: sí, con 4 GB de VRAM recomendados según el autor; cuantizaciones más agresivas podrían reducir aún más el requisito.
- Opciones de despliegue: Ollama (`ollama run mDevsLabs/mAI-3-OSS`), descarga de pesos vía `hf download mDevsLabs/mAI-3-OSS`, y API en la nube de mAI (planes Plus, Pro y Max). No se mencionan vLLM, llama.cpp, TGI ni otras alternativas, aunque el formato GGUF es compatible con llama.cpp y derivados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card incluye una comparativa con otros modelos de la propia familia mAI:

| Característica | mAI-3-OSS | mAI-3-Coder-OSS | mAI-3-Omni-OSS | mAI-1.5-Apex |
|---|---|---|---|---|
| Parámetros | 4B | 4B | 2B | 9B |
| Contexto | 256K | 256K | 256K | 256K |
| Visión (imágenes) | Sí | Sí | Sí | Sí |
| Llamadas a herramientas | Sí | Sí | Sí | Sí |
| Ejecución en API mAI | Plus, Pro, Max | Plus, Pro, Max | Gratuito (Free+) | Plus, Pro, Max |

No se dispone de comparativas con modelos de otras familias (por ejemplo, Llama, Mistral o Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de licencia: los metadatos del Hub indican MIT, mientras que la model card declara Apache-2.0. Es imprescindible aclarar cuál aplica antes de un uso comercial.
- Discrepancia en el recuento de parámetros: la model card declara 4B, pero los metadatos del Hub registran 333.514.240 parámetros de pesos completos, coherente con una cuantización GGUF del base. Conviene verificar qué artefacto se está descargando.
- Idiomas limitados: solo francés e inglés según los tags y la model card; no hay soporte declarado de español ni de otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni benchmarks que permitan estimar la tasa de alucinación.
- Contexto efectivo: aunque se declara una ventana de 256K tokens, no hay evidencia publicada de que el modelo mantenga calidad en todo ese rango; el rendimiento en contextos muy largos no está verificado.
- Sin datos de entrenamiento ni de alineación: al desconocerse el dataset y si hubo RLHF/DPO, no se pueden evaluar sesgos conocidos ni comportamientos en dominios sensibles.
- Modelo poco adoptado: 514 descargas y 0 likes en el Hub, sin pipeline declarado ni resultados de benchmarks; el soporte de la comunidad y la documentación son limitados.
- La fecha de publicación declarada (15 de diciembre de 2026) y el ecosistema mAI (API, planes) deben verificarse, ya que no se dispone de información independiente que los confirme.

## Enlaces

- Hugging Face: https://huggingface.co/mDevsLabs/mAI-3-OSS
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Descarga de pesos: `hf download mDevsLabs/mAI-3-OSS`
- Ejecución con Ollama: `ollama run mDevsLabs/mAI-3-OSS`
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
