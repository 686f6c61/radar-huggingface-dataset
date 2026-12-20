# DevQuasar/mistralai.NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

Repositorio de cuantizaciones GGUF de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Mistral AI y distribuido en formato cuantizado por el usuario DevQuasar. El modelo base tiene 95.192.439.439 parámetros totales según los metadatos del Hub y la nomenclatura "95B-A7B" indica una arquitectura Mixture of Experts (MoE) con aproximadamente 7.000 millones de parámetros activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso de tamaño equivalente.

La relevancia de esta ficha radica en que el repositorio ofrece pesos GGUF listos para ejecutarse en entornos locales (llama.cpp, Ollama y derivados), algo crítico para un modelo MoE de ~95B que no cabría en GPUs de consumo en precisión completa. No obstante, el propio autor advierte de que el soporte de NemoChonk (Mistral 5 Nano) aún no está en la rama principal de llama.cpp y requiere compilar desde la rama `xsn/nemochonk` del PR #35028, lo que limita su uso inmediato en producción.

El repositorio acumula 8.653 descargas y 1 like, con un tamaño total de 331,2 GB repartido entre múltiples ficheros de cuantización. La licencia del modelo base y del repositorio no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), multimodal imagen-texto-a-texto (según nomenclatura 95B-A7B y pipeline_tag) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (inferido de la nomenclatura "A7B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (múltiples niveles; lista exacta no disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base presumiblemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture of Experts con 95.192.439.439 parámetros totales y, según la nomenclatura del identificador, aproximadamente 7B parámetros activos por token. El pipeline declarado (`image-text-to-text`) indica capacidades multimodales de entrada de imagen y texto con salida de texto, lo que sugiere la presencia de un codificador visual acoplado a la torre de lenguaje, aunque la información disponible no detalla el tipo de codificador ni la estrategia de fusión.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO u otras técnicas de alineación, ni innovaciones específicas como decodificación especulativa o atención lineal. La model card del repositorio de cuantización no incluye información técnica del entrenamiento; solo remite al modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Procesamiento multimodal imagen-texto-a-texto: entrada de imagen y texto, salida de texto.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de razonamiento, código y matemáticas: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede gestionar diálogos en los que el usuario adjunta imágenes (capturas, diagramas, fotos) y solicita descripciones o respuestas textuales, aprovechando el pipeline `image-text-to-text` y la naturaleza MoE para mantener latencia contenida con ~7B parámetros activos.
- Descripción y etiquetado de imágenes a escala: integrado en pipelines de procesamiento por lotes para generar descripciones o metadatos de catálogos de productos, con la ventaja de ejecutarse en infraestructura propia mediante GGUF.
- Extracción de información de documentos escaneados: el modelo puede recibir una imagen de factura, formulario o recibo y devolver texto estructurado, útil en flujos de digitalización donde no se puede enviar datos a APIs externas.
- Asistencia en accesibilidad: generación de descripciones textuales de imágenes para lectores de pantalla o sistemas de accesibilidad web, ejecutándose localmente en servidores de la organización.
- Soporte técnico con evidencia visual: atención al cliente donde el usuario envía una captura de error o pantalla de un producto y el modelo responde con pasos de resolución, aprovechando la combinación de entrada visual y generación conversacional.
- Prototipado e investigación de modelos MoE multimodales: investigadores pueden evaluar el comportamiento de un MoE de ~95B con ~7B activos en cuantización GGUF para estudiar calidad frente a coste computacional antes de desplegar el modelo base en precisión completa.
- Despliegue en entornos con GPU limitada: al ser MoE con ~7B activos, las cuantizaciones GGUF permiten ejecutar el modelo en una o varias GPUs de consumo o de gama profesional sin necesidad de un clúster de 95B densos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa, un MoE de 95B en GGUF Q4 requiere del orden de 50-60 GB de VRAM para cargar todos los expertos, aunque solo ~7B se activen por token; las cuantizaciones de menor bits reducen este requisito proporcionalmente.
- GPU recomendadas: no especificadas en la información. Por tamaño del modelo, serían necesarias GPUs con 48-80 GB (A100 80GB, H100 80GB, RTX A6000 48GB) o configuraciones multi-GPU para cuantizaciones altas.
- GPU de consumo: la viabilidad depende del nivel de cuantización y del offloading a RAM/CPU; no se confirma que quepa en una RTX 4090 (24 GB) sin descarga parcial de expertos.
- Opciones de despliegue: llama.cpp (requiere compilar desde la rama `xsn/nemochonk` del PR #35028 hasta que se integre en master), y herramientas derivadas como Ollama o LM Studio que empaqueten llama.cpp actualizado. vLLM y TGI no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (este) | 95,19B totales / ~7B activos | no disponible | no disponible | GGUF en DevQuasar; base en Mistral AI |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (MoE multimodal de ~95B con ~7B activos) en la documentación proporcionada, por lo que no se ofrece comparativa cuantitativa.

## Limitaciones y advertencias

- Soporte incompleto en llama.cpp: el autor advierte explícitamente de que NemoChonk (Mistral 5 Nano) no está en la rama master de llama.cpp; los GGUF requieren compilar desde la rama `xsn/nemochonk` del PR #35028, con el PR #35025 como seguimiento. Esto impide un uso directo con versiones estables de llama.cpp, Ollama o LM Studio.
- Licencia no declarada: no se especifica la licencia ni del modelo base ni del repositorio de cuantización, por lo que no se puede confirmar el uso comercial sin consultar la licencia del modelo base en Mistral AI.
- Idiomas no declarados: se desconoce el soporte multilingüe real.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo generativo multimodal, debe asumirse riesgo estándar en tareas de extracción de información de imágenes.
- Sesgos: no documentados en la información proporcionada.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con ventanas largas.
- Tamaño del repositorio (331,2 GB): requiere espacio en disco considerable y descarga selectiva del fichero de cuantización deseado.
- Estado "Preview": el modelo base se etiqueta como preview, lo que sugiere que puede cambiar o no ser la versión final.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevQuasar/mistralai.NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de llama.cpp #35028 (soporte NemoChonk): https://github.com/ggml-org/llama.cpp/pull/35028
- PR de llama.cpp #35025 (fixes adicionales): https://github.com/ggml-org/llama.cpp/pull/35025
- Sitio del cuantizador: https://devquasar.com
