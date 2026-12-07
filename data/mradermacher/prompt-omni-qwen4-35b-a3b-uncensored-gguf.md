# mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF es la versión cuantizada en formato GGUF del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six y convertida a GGUF por mradermacher. Se trata de un modelo orientado a la generación de prompts para sistemas de text-to-image (NovelAI, NAI5, Krea, Moss Image, entre otros), construido sobre una base Qwen4 con arquitectura MoE (mixture of experts) y sometido a un proceso de abliteration que elimina parte de los rechazos del modelo original. La nomenclatura "35B-A3B" indica 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token.

El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado como multimodal, con soporte declarado para inglés y chino. La relevancia de esta ficha reside en que se trata de un caso atípico: un modelo de prompting para generación de imágenes, no un modelo conversacional generalista, y con un proceso de cuantización que en el momento de la publicación solo ofrece los ficheros multimodales (mmproj) en el repositorio, sin los cuantos principales del modelo de lenguaje.

Cabe advertir que la información disponible es escasa y parcialmente contradictoria: el campo de parámetros totales en safetensors indica 446.571.248 (unos 446 millones), muy lejos de los 35B que sugiere el nombre, lo que apunta a que el repositorio contiene únicamente el proyector multimodal o una parte del modelo. Los datos que siguen reflejan lo que consta en la información proporcionada, marcando como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre base Qwen4, con proyector multimodal (mmproj) |
| Parametros totales | 35B segun denominacion; 446.571.248 segun safetensors del repo (dato contradictorio) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mmproj-Q8_0 y mmproj-f16 (solo ficheros multimodales en el repo); el autor menciona en comentarios Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS y x-f16, pero no constan como ficheros publicados |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con variantes mmproj); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es una variante de Qwen4 con arquitectura MoE, denominada Qwen4-MoE 35B-A3B, lo que implica 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. Sobre esa base se ha aplicado un proceso de abliteration (etiqueta "abliterated") que elimina direcciones de activación asociadas a rechazos, dando lugar a la variante "Uncensored". El modelo incorpora además un proyector multimodal (mmproj) que lo habilita para tareas de visión, y está especializado en la generación de prompts para modelos de text-to-image como NovelAI (NAI5), Krea, Moss Image, Anima y layouts de cómic.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura MoE y el proceso de abliteration. La model card del repositorio cuantizado es en su práctica totalidad una plantilla estándar de mradermacher sobre cuantización GGUF, sin detalles adicionales sobre el entrenamiento del modelo original.

## Capacidades

- Generación de prompts para sistemas de text-to-image: especializado en la redacción de prompts para NovelAI (NAI5), Krea, Moss Image, Anima y layouts de cómic.
- Procesamiento multimodal: el proyector mmproj permite entrada de imágenes, según la etiqueta "multimodal" y el pipeline text-to-image.
- Generación de texto en inglés y chino.
- Modo sin censura: la variante abliterated elimina parte de los rechazos del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación automatizada de prompts para NovelAI: el modelo traduce descripciones en lenguaje natural a prompts estructurados con la sintaxis y los tags que espera NovelAI (NAI5), lo que agiliza la creación de imágenes consistentes.
- Creación de layouts de cómic: dado que el modelo está etiquetado para comic-layout, puede generar descripciones de viñetas y composiciones para pipelines de generación de páginas.
- Asistencia a artistas en Krea y Anima: conversión de ideas creativas en prompts optimizados para estos motores, reduciendo el ciclo de prueba y error.
- Integración en pipelines de generación de imágenes por lotes: al ser un modelo de prompting, puede colocarse delante de un generador text-to-image para producir prompts a partir de catálogos o descripciones de producto.
- Prototipado de interfaces creativas: uso como backend de una herramienta que sugiere prompts a partir de una imagen de referencia, aprovechando el proyector multimodal.
- Investigación sobre abliteration y alineación: el modelo sirve como caso de estudio de cómo el proceso de abliteration afecta al comportamiento en tareas creativas y de prompting.
- Generación de variaciones de estilo: dado su soporte para múltiples motores (NovelAI, Krea, Moss Image), permite adaptar un mismo concepto a las convenciones de prompt de cada sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 1.5 GB y los ficheros publicados son únicamente mmproj-Q8_0 (0.7 GB) y mmproj-f16 (1.0 GB); no constan los cuantos del modelo de lenguaje principal.
- GPU recomendadas: no disponible. Un modelo MoE de 35B-A3B requeriría, en teoría, VRAM proporcional a los parámetros totales en el formato elegido, pero no se puede confirmar sin los ficheros principales.
- ¿Cabe en GPU de consumo? No disponible; depende de los cuantos del modelo de lenguaje, que no están publicados en este repositorio.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; el proyector multimodal se usa junto con el modelo principal en dichos entornos. vLLM y TGI no están confirmados para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables de la misma categoría (prompting para text-to-image con base MoE) en la información proporcionada.

## Limitaciones y advertencias

- Datos contradictorios: el nombre indica 35B-A3B, pero el campo de parámetros en safetensors del repositorio refleja 446.571.248, lo que sugiere que el repo no contiene el modelo completo o que la etiqueta es incorrecta.
- Cuantos incompletos: en el momento de la publicación solo constan los ficheros mmproj (Q8_0 y f16); no se han publicado los cuantos del modelo de lenguaje, por lo que el repositorio no es utilizable por sí solo para inferencia de texto.
- Modelo sin censura: la variante abliterated puede generar contenido no filtrado; requiere revisión y políticas de uso en producción.
- Idiomas limitados: solo inglés y chino; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no documentado, pero inherente a los modelos generativos; sin benchmarks no se puede cuantificar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener restricciones adicionales no documentadas aquí.
- Especialización estrecha: orientado a prompting para text-to-image; su utilidad como modelo conversacional generalista no está validada.
- Sin datos de entrenamiento ni evaluación: no se puede verificar la calidad, los sesgos ni el comportamiento en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Página de descargas del autor: https://hf.tst.eu/model#Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
