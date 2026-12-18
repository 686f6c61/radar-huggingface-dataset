# kjarni-ai/Llama-3.2-3B-Instruct

## Resumen

Llama-3.2-3B-Instruct es un modelo de lenguaje de 3.210 millones de parametros desarrollado por Meta y publicado en septiembre de 2024, ajustado para conversacion multilingue. Este repositorio concreto, alojado por kjarni-ai, es una copia sin modificaciones de los pesos originales de Meta, empaquetada para ejecutarse localmente a traves de la libreria nativa Kjarni sin necesidad de cuenta de Hugging Face, runtime de Python, servidor ni servicio en la nube.

El modelo emplea una arquitectura transformer densa con una ventana de contexto de 128.000 tokens, lo que lo hace util para tareas de chat con historiales largos y documentos extensos. Meta soporta oficialmente ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes. Su tamano reducido permite ejecutarlo en CPU o en GPU modestas, lo que lo convierte en una opcion practica para despliegues locales y entornos con recursos limitados.

La relevancia de esta ficha radica en que el repositorio incluye tanto los pesos en safetensors como una cuantizacion GGUF Q4_K_M (bartowski) para inferencia en 4 bits, ademas de integraciones en Python, Rust, C#, C++ y Go mediante la libreria Kjarni. La licencia es la Llama 3.2 Community License de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2) |
| Parametros totales | 3.210 millones (3,21 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Pesos completos en safetensors y GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol, tailandes |
| Licencia | Llama 3.2 Community License (Meta Platforms, Inc.) |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 8,4 GB |
| Tamano del modelo (pesos completos) | Aproximadamente 6,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Llama 3.2, con 3.210 millones de parametros y una ventana de contexto de 128.000 tokens. No emplea mezcla de expertos (MoE) ni arquitecturas hibridas SSM: es un transformer clasico con atencion completa. El ajuste para instrucciones y dialogo fue realizado por Meta sobre el modelo base Llama 3.2 3B, con tecnicas de alineacion orientadas a conversacion (los detalles concretos de datos de entrenamiento, numero de tokens y si se empleo RLHF o DPO no estan disponibles en la informacion proporcionada; la model card remite a la ficha original de Meta).

Este repositorio de kjarni-ai no introduce cambios en los pesos: segun la propia model card, todos los archivos son identicos byte a byte a los de `meta-llama/Llama-3.2-3B-Instruct` en la revision `0cb88a4f764b7a12671c53f0838cd831a0843b95`, salvo el README, un archivo NOTICE anadido y la cuantizacion GGUF Q4_K_M de bartowski (revision `5ab33fa94d1d04e903623ae72c95d1696f09f9e8`). La carpeta `original/` con el checkpoint PyTorch de Meta se omite porque los safetensors contienen el mismo modelo. La unica innovacion practica del empaquetado es la integracion con la libreria Kjarni, que permite ejecutar el modelo en CPU o GPU desde multiples lenguajes sin runtime de Python ni servidor.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat.
- Seguimiento de instrucciones ajustado para su tamano.
- Razonamiento basico y respuesta a preguntas.
- Generacion de codigo y explicaciones tecnicas.
- Capacidades multilingues en ocho idiomas soportados oficialmente (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Procesamiento de contextos largos de hasta 128.000 tokens para documentos extensos e historiales de conversacion.
- Ejecucion local en CPU o GPU mediante la libreria Kjarni, con API en Python, Rust, C#, C++ y Go, y linea de comandos.
- Inferencia con pesos completos (safetensors) o cuantizados en 4 bits (GGUF Q4_K_M).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito, vision ni audio en la informacion proporcionada.

## Casos de uso

- Asistente de chat local sin dependencias de nube: mediante `kjarni chat -m llama3.2-3b-instruct` o la API de Python/Rust/C#/C++/Go, el modelo permite conversaciones en escritorio o servidor sin cuenta de Hugging Face, token ni runtime de Python, lo que simplifica despliegues en entornos aislados.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 128.000 tokens de ventana, manteniendo el historial de la incidencia sin truncar.
- Resumen y analisis de documentos extensos: la ventana de 128.000 tokens permite procesar informes, contratos o articulos largos en una sola pasada para extraer resumenes y respuestas concretas.
- Generacion de codigo asistida en entornos locales: el modelo produce fragmentos de codigo y explicaciones tecnicas, y su ejecucion en CPU con cuantizacion Q4_K_M lo hace viable en estaciones de desarrollo sin GPU dedicada.
- Traduccion y soporte multilingue: con ocho idiomas oficiales (incluido espanol y hindi), sirve para traduccion basica y atencion en varios idiomas dentro de una misma aplicacion.
- Prototipado rapido de aplicaciones de IA en lenguajes compilados: las integraciones nativas de Kjarni en Rust, C#, C++ y Go permiten incrustar un LLM en aplicaciones de escritorio o servicios sin levantar un servidor Python.
- Educacion e investigacion: su tamano de 3,21 B y su licencia permiten usarlo en laboratorios y aulas para experimentar con ajuste fino, evaluacion de prompts y comparativas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite a la ficha original de Meta (`meta-llama/Llama-3.2-3B-Instruct`) para consultar benchmarks, datos de entrenamiento y evaluaciones de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos completos (aproximadamente 6,4 GB de pesos): en torno a 7-8 GB de VRAM en GPU, o suficiente RAM del sistema para ejecucion en CPU.
- Con cuantizacion GGUF Q4_K_M (4 bits): el consumo de memoria se reduce a una fraccion de los pesos completos, lo que permite ejecucion comoda en CPU y en GPU de gama media.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada. Por el tamano del modelo, es adecuado para GPU consumer modestas y para ejecucion en CPU; la model card indica que "runs on a CPU or a modest GPU".
- Cabe en GPU consumer: si, el modelo esta disenado para ejecutarse en CPU o GPU modesta, especialmente con la variante Q4_K_M.
- Opciones de despliegue: libreria nativa Kjarni (linea de comandos y bindings en Python, Rust, C#, C++ y Go) con soporte de `--gpu` y `--gguf`; los formatos safetensors y GGUF tambien son compatibles con el ecosistema habitual (llama.cpp, Ollama, vLLM, TGI), aunque la model card solo documenta Kjarni.
- Latencia y throughput estimados: no disponibles. La model card indica que la cuantizacion de 4 bits "genera mas rapido en CPU", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-3B-Instruct (este repo, kjarni-ai) | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, via Kjarni |
| Llama-3.2-3B-Instruct (original, Meta) | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face (requiere cuenta/token) |
| Llama-3.2-1B-Instruct (Meta) | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Llama-3.2-3B-Instruct-GGUF (bartowski) | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

La diferencia practica frente al repositorio original de Meta es el acceso sin cuenta ni token y la integracion con Kjarni; los pesos son identicos. Frente a la variante de 1B, este modelo ofrece mas capacidad a cambio de mayor consumo de memoria. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al ser un modelo de Meta, se remite a las evaluaciones de seguridad de la ficha original.
- Riesgo de alucinacion: como todo LLM de 3,21 B, puede generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Limitaciones de contexto o idioma: aunque la ventana es de 128.000 tokens, el rendimiento puede degradarse en contextos muy largos; el soporte multilingue oficial se limita a ocho idiomas y la calidad fuera de ellos no esta garantizada.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial y obliga a cumplir la Acceptable Use Policy de Meta; es necesario revisar `LICENSE.txt` y `USE_POLICY.md` antes de un despliegue en produccion.
- Caveats para produccion: el modelo no documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling nativo; el repositorio no esta afiliado ni respaldado por Meta; la cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos completos; y el recuento de parametros del repositorio figura como "sin verificar" en los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.2-3B-Instruct
- Modelo base original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Cuantizacion GGUF de bartowski: https://huggingface.co/bartowski/Llama-3.2-3B-Instruct-GGUF
- Web de Kjarni: https://kjarni.ai
- Guia "Run a local LLM in Python without Ollama": https://kjarni.ai/blog/local-llm-python-without-ollama/
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo local-llm-csharp: https://github.com/kjarni-ai/kjarni-examples/tree/main/local-llm-csharp
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
