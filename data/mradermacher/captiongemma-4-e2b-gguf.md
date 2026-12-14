# mradermacher/CaptionGemma-4-E2B-GGUF

## Resumen

CaptionGemma-4-E2B-GGUF es la version cuantizada en formato GGUF del modelo CaptionGemma-4-E2B, desarrollado originalmente por kingsidharth y cuantizado por mradermacher. Se trata de un modelo de vision-lenguaje (VLM) orientado a la generacion de descripciones de imagenes (image captioning), construido sobre la arquitectura Gemma 4 con la variante E2B y refinado mediante tecnicas de SFT (supervised fine-tuning) y DPO (direct preference optimization). El modelo base fue fusionado (merged) y convertido a bf16 antes de su cuantizacion.

Con aproximadamente 4.647 millones de parametros totales, el modelo esta pensado para tareas de generacion de texto multimodal en ingles, incluyendo captioning de imagenes y conversaciones que involucran contenido visual. Su relevancia practica radica en que las cuantizaciones GGUF permiten ejecutar un VLM de este tamano en hardware consumer, con opciones que van desde 3,1 GB (Q2_K) hasta 9,4 GB (f16), facilitando el despliegue local de capacidades de vision-lenguaje sin necesidad de GPU de datacenter.

La ficha se centra en la version GGUF publicada por mradermacher, que incluye tanto los pesos cuantizados del modelo de lenguaje como los ficheros mmproj (multi-modal projection) necesarios para el procesamiento de imagenes en entornos como llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, variante E2B) con proyector multimodal (mmproj) |
| Parametros totales | 4.647.450.147 (~4,65 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (terminos de uso de la licencia Gemma) |
| Formato de pesos | GGUF (cuantizaciones estaticas) y bf16 en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 en su variante E2B, un transformer multimodal que combina un modelo de lenguaje con un proyector multimodal (mmproj) para procesar entradas de imagen junto con texto. El modelo original fue fusionado (merged) y almacenado en bf16, y posteriormente refinado mediante SFT y DPO, segun los tags de la model card. Esta combinacion de supervised fine-tuning y direct preference optimization sugiere un ajuste orientado a mejorar la calidad y la alineacion de las descripciones generadas.

La version publicada en este repositorio es una cuantizacion estatica en formato GGUF generada por mradermacher a partir del modelo base kingsidharth/CaptionGemma-4-E2B. Incluye ficheros mmproj separados (en Q8_0 y f16) que actuan como suplemento multimodal, necesarios para que el modelo procese imagenes en entornos compatibles con llama.cpp. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles a partir de entradas multimodales (imagen y texto).
- Generacion de descripciones de imagenes (image captioning), tarea principal para la que fue ajustado el modelo.
- Conversacion multi-turno con soporte de contenido visual, segun el tag "conversational".
- Procesamiento de imagenes mediante el proyector multimodal (mmproj) incluido en el repositorio.
- Capacidades de vision-lenguaje (VLM) orientadas a la comprension y descripcion de escenas.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Generacion automatica de texto alternativo (alt text) para imagenes en sitios web y aplicaciones de accesibilidad: el modelo puede producir descripciones en ingles de forma local gracias a las cuantizaciones GGUF de bajo peso (Q4_K_M ~3,5 GB), integrándose en pipelines de publicacion de contenido.
- Etiquetado y catalogacion de imagenes en bases de datos o repositorios multimedia: se usaria para generar descripciones textuales indexables que alimenten motores de busqueda o sistemas de recomendacion, aprovechando que el modelo cabe en GPU consumer.
- Moderacion y revision de contenido visual en plataformas: el modelo puede describir el contenido de imagenes subidas por usuarios para su posterior clasificacion por reglas o modelos secundarios, ejecutandose en infraestructura local sin enviar datos a terceros.
- Prototipado de asistentes visuales en investigacion: investigadores que necesiten un VLM pequeno y desplegable en local para experimentos de captioning o dialogo sobre imagenes pueden usar las cuantizaciones Q4_K_S o Q5_K_M con llama.cpp.
- Automatizacion de documentacion de archivos fotograficos: generacion de descripciones en lote para bibliotecas de imagenes en entornos con recursos limitados, usando Q3_K_M o IQ4_XS para maximizar el throughput.
- Educacion y demos de vision-lenguaje: el modelo sirve para demostraciones interactivas de captioning en portatiles con GPU consumer, dado que las cuantizaciones de 3-4 GB permiten inferencia local sin infraestructura cloud.
- Analisis preliminar de imagenes en pipelines de datos: extraccion de descripciones textuales para enriquecer datasets de entrenamiento o para tareas de retrieval multimodal, con la ventaja de la licencia Gemma y el despliegue offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,1 GB (Q2_K) y ~9,4 GB (f16) solo para los pesos del modelo; hay que anadir el fichero mmproj (0,7 GB en Q8_0 o 1,1 GB en f16) y el overhead de contexto y activaciones. En la practica, las cuantizaciones Q4_K_M (~3,5 GB) requieren aproximadamente 5-6 GB de VRAM total con contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4070 o superiores son adecuadas. Para f16 se recomienda una GPU con 12 GB o mas (RTX 3060 12GB, RTX 4070 Ti, etc.). No se requieren A100 ni H100, aunque son compatibles.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas usando cuantizaciones Q4_K_S/Q4_K_M, que el propio autor marca como "fast, recommended".
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF y mmproj para modelos multimodales. El tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia tipo Hugging Face. No se documenta soporte especifico de vLLM o TGI para esta version cuantizada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (VLM de ~4-5 B de parametros, licencia permisiva tipo Gemma) con otros modelos de captioning y vision-lenguaje de tamano similar, pero no se han facilitado metricas que permitan una comparacion cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Datos de benchmark |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B-GGUF | ~4,65 B | no disponible | Gemma | Si | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles, puede presentar sesgos culturales y linguisticos propios de los datos en ese idioma.
- Riesgo de alucinacion: como todo VLM, puede generar descripciones que no se correspondan fielmente con el contenido de la imagen, especialmente en escenas complejas o con cuantizaciones agresivas (Q2_K, Q3_K_S).
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; no se especifica la longitud de contexto, lo que impide planificar conversaciones largas o imagenes de alta resolucion con muchas descripciones.
- Restricciones de licencia: la licencia Gemma impone terminos de uso especificos (politica de uso prohibido, obligaciones de atribucion y condiciones para uso comercial) que deben revisarse antes de desplegar el modelo en produccion.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S/Q4_K_M para un equilibrio velocidad/calidad y Q8_0 o f16 para maxima calidad. La cuantizacion es estatica (no hay quants ponderados/imatrix disponibles en el momento de la publicacion), lo que puede afectar ligeramente la calidad frente a cuantizaciones ponderadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion muy reciente y sin validacion comunitaria extensa.
- El pipeline no esta disponible en los metadatos, lo que puede complicar la integracion automatica en algunos entornos de Hugging Face.

## Enlaces

- Repositorio Hugging Face (version GGUF): https://huggingface.co/mradermacher/CaptionGemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- Pagina de descargas y vision general del modelo cuantizado: https://hf.tst.eu/model#CaptionGemma-4-E2B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
