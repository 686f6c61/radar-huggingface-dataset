# EthicalSecurity-Agency-ceo/gemma-4-E2B-it-GGUF

## Resumen

Gemma 4 E2B-it es la variante más pequeña de la familia Gemma 4 de Google DeepMind, un modelo multimodal de tipo denso que procesa texto, imagen y audio como entrada y genera texto. Esta ficha corresponde a una cuantización GGUF publicada por el usuario EthicalSecurity-Agency-ceo, derivada del modelo base `google/gemma-4-E2B-it` y generada con las herramientas de Unsloth (Unsloth Dynamic 2.0 GGUFs).

El modelo está optimizado para ejecución en dispositivo (portátiles y móviles), con una ventana de contexto de 128K tokens, soporte de más de 140 idiomas y modos de razonamiento configurables mediante etiquetas think. Su relevancia actual radica en que combina capacidades multimodales nativas (incluido audio, algo poco habitual en modelos de este tamaño) con un tamaño efectivo de 2,3B parámetros, lo que permite desplegarlo en hardware de consumo.

La arquitectura emplea atención híbrida con ventanas deslizantes locales intercaladas con capas de atención global, y el repositorio GGUF está orientado a inferencia local mediante llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + atención global), 35 capas, ventana deslizante de 512 tokens |
| Parametros totales | 2,3B efectivos (5,1B incluyendo embeddings); 4.647.450.147 parámetros según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 2.0 GGUFs); niveles concretos no disponibles en la información proporcionada |
| Idiomas soportados | Más de 140 idiomas según la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 80,7 GB con múltiples cuantizaciones) |
| Modalidades de entrada | Texto, imagen y audio |
| Encoder de visión | ~150M parámetros |
| Encoder de audio | ~300M parámetros |
| Tamaño de vocabulario | 262K tokens |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Gemma 4 E2B emplea un transformer denso de 35 capas con un mecanismo de atención híbrido que intercala atención local de ventana deslizante (512 tokens) con capas de atención global, garantizando que la última capa sea siempre global. Para optimizar la memoria en contextos largos, las capas globales utilizan claves y valores unificados y aplican Proportional RoPE (p-RoPE). El modelo integra además un encoder de visión de ~150M parámetros y un encoder de audio de ~300M parámetros, lo que habilita el procesamiento nativo de imagen y audio junto con texto.

La model card del modelo base indica que la familia Gemma 4 se publica en variantes pre-entrenadas e instruction-tuned, con soporte nativo del rol `system` en las conversaciones y modos de razonamiento configurables mediante etiquetas think. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que esa información no aparece en la documentación proporcionada. La cuantización GGUF de este repositorio ha sido generada con Unsloth Dynamic 2.0, que según la documentación de Unsloth incluye benchmarks propios de cuantización.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal de entrada: texto, imagen con soporte de relación de aspecto y resolución variables, y audio (nativo en E2B y E4B).
- Capacidades de programación y resolución de problemas matemáticos, con mejoras destacadas en benchmarks de código según la documentación de la familia.
- Soporte nativo de function calling / tool calling, orientado a flujos agénticos.
- Ejecución de agentes autónomos y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidad de fine-tuning y ejecución en Unsloth Studio, según la model card.
- Soporte de MTP (multi-token prediction) añadido en la actualización del 9 de junio según la model card.

## Casos de uso

- Asistente local en portátil o móvil: el modelo cabe en hardware de consumo gracias a sus 2,3B parámetros efectivos y cuantización GGUF, permitiendo asistentes conversacionales offline con contexto de 128K tokens.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con ventana de 128K tokens y soporte del rol `system` para definir políticas de respuesta de forma estructurada.
- Procesamiento de documentos con imágenes: al aceptar imagen y texto, puede extraer información de capturas, formularios o gráficos y responder preguntas sobre ellos en un mismo flujo.
- Transcripción y análisis de audio: el encoder de audio nativo permite integrar el modelo en pipelines de resumen de reuniones o análisis de notas de voz sin depender de un servicio externo.
- Agentes con tool calling: su soporte nativo de function calling lo hace adecuado para agentes que consultan APIs, bases de datos o herramientas externas en flujos multi-paso.
- Generación de código asistida en entornos con restricciones de privacidad: al ejecutarse localmente con llama.cpp u Ollama, permite autocompletado y explicación de código sin enviar datos a la nube.
- Clasificación y enrutamiento multilingüe: con más de 140 idiomas soportados, puede clasificar tickets o correos en distintos idiomas y derivarlos al flujo adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona mejoras en benchmarks de código y razonamiento para la familia Gemma 4, y enlaza a benchmarks de cuantización de Unsloth Dynamic 2.0, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,3B parámetros efectivos, las cuantizaciones de 4 bits deberían situarse en el rango de 2-3 GB, pero no se confirma en la documentación.
- GPU recomendadas: no se especifican en la información proporcionada. El modelo está diseñado para ejecución en portátiles y dispositivos móviles según la model card del modelo base.
- Compatibilidad con GPU de consumo: el tamaño efectivo de 2,3B parámetros y el enfoque on-device sugieren compatibilidad con GPU de consumo, aunque no hay listado oficial en la documentación disponible.
- Opciones de despliegue: llama.cpp (la model card menciona correcciones específicas para llama.cpp), Ollama (formato GGUF), y ejecución/fine-tuning en Unsloth Studio. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B-it (esta ficha, GGUF) | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (cuantización comunitaria) |
| Gemma 4 E4B-it | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (familia Gemma 4) |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | Hugging Face (familia Gemma 4) |
| Gemma 4 26B A4B | No disponible en la información | 256K (según modelos medios) | No disponible | Apache 2.0 | Hugging Face (familia Gemma 4) |

La comparativa se limita a variantes de la propia familia Gemma 4 porque la información proporcionada no incluye modelos de otras familias con los que contrastar. Todas comparten licencia Apache 2.0 y están disponibles en Hugging Face; E2B y E4B añaden audio nativo y contexto de 128K, mientras que los modelos mayores amplían contexto a 256K y parámetros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo entrenado con datos web a gran escala, es esperable que herede sesgos de esos datos.
- Riesgo de alucinación: no se cuantifica en la documentación; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en contextos largos.
- Limitaciones de contexto: la ventana es de 128K tokens en E2B, inferior a los 256K de los modelos medios de la familia; el rendimiento en el extremo de la ventana no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia específica de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`), por lo que conviene revisar los términos de Google además de la licencia declarada en el repositorio.
- Repositorio comunitario: esta ficha corresponde a una cuantización publicada por un usuario (EthicalSecurity-Agency-ceo) con 0 descargas y 0 likes en el momento de la consulta; no es un repositorio oficial de Google ni de Unsloth, lo que implica menor garantía de mantenimiento y verificación.
- Tamaño del repositorio: 80,7 GB, lo que refleja múltiples cuantizaciones; conviene descargar solo el archivo GGUF necesario para el hardware objetivo.
- Idiomas: aunque se declaran más de 140 idiomas, no hay evaluación por idioma disponible en la información proporcionada.
- Modelo pequeño: con 2,3B parámetros efectivos, el rendimiento en tareas complejas de razonamiento será inferior al de los modelos mayores de la familia; la model card no aporta cifras comparativas.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Colección de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Colección de cuantizaciones GGUF de Unsloth para Gemma 4: https://huggingface.co/collections/unsloth/gemma-4
- Guía de Unsloth para ejecutar Gemma 4: https://docs.unsloth.ai/models/gemma-4
- Benchmarks de cuantización Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guía de MTP de Unsloth: https://unsloth.ai/docs/models/mtp
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
