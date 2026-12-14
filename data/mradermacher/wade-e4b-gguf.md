# mradermacher/Wade-E4B-GGUF

## Resumen

Wade-E4B es un modelo de lenguaje especializado en tareas de oficina y gestión de correo electrónico, desarrollado originalmente por automation-bodensee y publicado en Hugging Face como un fine-tune LoRA sobre una base Gemma 4 (según la etiqueta `gemma4` del repositorio). El modelo está orientado a la clasificación y el procesamiento de correos (`mailsort`), así como a la asistencia en entornos de oficina, y declara soporte para siete idiomas europeos: alemán, inglés, francés, español, italiano, polaco y neerlandés.

La versión aquí descrita es la cuantización GGUF estática realizada por mradermacher, que ofrece un abanico de cuantizaciones desde Q2_K hasta f16, además de dos suplementos multimodales (`mmproj`) en Q8_0 y f16. Esta variedad permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores de gama alta, manteniendo la licencia Apache 2.0 del modelo base.

El modelo es relevante para desarrolladores que necesitan un asistente local especializado en correo y ofimática, con soporte multilingüe europeo y la posibilidad de ejecutarse con llama.cpp u Ollama. No obstante, la información pública disponible es limitada: no se detallan el número exacto de parámetros, la longitud de contexto ni los resultados de benchmarks, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4, fine-tune LoRA); detalles no disponibles |
| Parámetros totales | no disponible (el recuento no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 |
| Idiomas soportados | de, en, fr, es, it, pl, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); también disponible la versión i1 (imatrix) en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es Wade-E4B, publicado por automation-bodensee, y la etiqueta `gemma4` del repositorio indica que deriva de la familia Gemma 4 de Google. Sobre esa base se aplicó un fine-tune mediante LoRA (Low-Rank Adaptation), una técnica de ajuste eficiente en parámetros que permite especializar el modelo sin reentrenar todos los pesos. El dominio de especialización declarado es el correo electrónico y la asistencia de oficina, con la etiqueta `mailsort` como indicador de la tarea principal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del uso de LoRA y de la inclusión de suplementos multimodales (`mmproj`), que sugieren capacidades de visión heredadas de la base Gemma 4. La cuantización realizada por mradermacher es estática (quantize_version 2, output_tensor_quantised 1, convert_type hf), lo que indica una conversión directa desde pesos Hugging Face a GGUF.

## Capacidades

- Generación de texto conversacional multilingüe en alemán, inglés, francés, español, italiano, polaco y neerlandés.
- Clasificación y ordenación de correo electrónico (`mailsort`), orientada a flujos de trabajo de bandeja de entrada.
- Asistencia de oficina: redacción, resumen y organización de comunicaciones.
- Capacidades multimodales potenciales gracias a los suplementos `mmproj` (Q8_0 y f16), aunque no se detallan las tareas de visión soportadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Clasificación automática de correo entrante: el modelo puede etiquetar y enrutar mensajes según su contenido, aprovechando su especialización `mailsort` para separar correos comerciales, personales o internos en un servidor de correo corporativo.
- Asistente de bandeja de entrada para oficinas: resumen de hilos largos y generación de respuestas borrador en varios idiomas europeos, adecuado para equipos distribuidos en Alemania, Francia, España, Italia, Polonia y Países Bajos.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_S y Q4_K_M (en torno a 5,3-5,4 GB), puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada de gama alta.
- Procesamiento por lotes de correos en pipelines internos: la versión Q8_0 (8,1 GB) permite un equilibrio entre calidad y velocidad para tareas de clasificación masiva en servidores con GPU de consumo.
- Asistencia multilingüe en atención al cliente por correo: el soporte de siete idiomas permite redactar y responder comunicaciones en el idioma del cliente sin cambiar de modelo.
- Prototipado de asistentes de oficina con visión: los suplementos `mmproj` permiten experimentar con entradas que combinen texto e imagen, por ejemplo capturas de correos o documentos escaneados, en entornos de investigación.
- Integración en herramientas de escritorio: al ser GGUF, puede incrustarse en aplicaciones de escritorio o extensiones de cliente de correo que usen llama.cpp como backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~4,5 GB; Q3_K_S ~4,7 GB; Q3_K_M ~4,9 GB; Q3_K_L ~5,1 GB; IQ4_XS ~5,2 GB; Q4_K_S ~5,3 GB; Q4_K_M ~5,4 GB; Q5_K_S ~5,7 GB; Q5_K_M ~5,8 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,0 GB. Los suplementos `mmproj` añaden ~0,7 GB (Q8_0) o ~1,1 GB (f16).
- GPU recomendadas: no disponibles de forma explícita. Por tamaño, las cuantizaciones Q4 caben en GPUs de consumo con 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070); Q8_0 requiere 12 GB o más (RTX 3060 12 GB, RTX 4070); f16 requiere 16 GB o más (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones Q4 y Q5 con 8 GB de VRAM; Q2-Q3 con 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la versión original en transformers puede usarse con la librería transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de la misma categoría (asistentes de correo especializados) para establecer una comparativa rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- No se han documentado sesgos conocidos del modelo ni de su base Gemma 4 en la información proporcionada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se ha evaluado específicamente en este fine-tune.
- La longitud de contexto no está documentada, lo que impide garantizar el manejo de hilos de correo muy largos.
- El soporte multilingüe se limita a los siete idiomas declarados (de, en, fr, es, it, pl, nl); otros idiomas pueden degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la base Gemma 4 subyacente, ya que la licencia del modelo derivado puede estar sujeta a los términos de la base.
- El tamaño del repositorio (76,4 GB) incluye todas las cuantizaciones; descargar solo el archivo necesario para evitar consumo excesivo de disco.
- La información sobre parámetros totales no está verificada; no debe inferirse el tamaño del modelo a partir del tamaño de los pesos.
- No hay datos publicados sobre tool calling, agentes o modo de razonamiento, por lo que no se recomienda asumir estas capacidades en producción sin validación previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wade-E4B-GGUF
- Modelo base: https://huggingface.co/automation-bodensee/Wade-E4B
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Wade-E4B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Wade-E4B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
