# mradermacher/GaMS3-12B-Multimodal-i1-GGUF

## Resumen

GaMS3-12B-Multimodal-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base cjvt/GaMS3-12B-Multimodal, un modelo de lenguaje y vision (VLM) de aproximadamente 11.766 millones de parametros desarrollado por el consorcio cjvt (Centre for Language Resources and Technologies de Eslovenia). El modelo original esta orientado a tareas conversacionales multimodales, combinando comprension de imagenes con generacion de texto, y esta especialmente vinculado al idioma esloveno aunque declara soporte de ingles.

Esta ficha cubre la version cuantizada en GGUF con metodo imatrix (etiquetada como i1), pensada para ejecucion local en hardware de consumo mediante llama.cpp y derivados. El repositorio ofrece un amplio abanico de niveles de cuantizacion, desde IQ1_S (3,0 GB) hasta Q6_K (9,8 GB), lo que permite desplegar el modelo en GPUs consumer de 8 a 16 GB de VRAM con calidad degradada segun el nivel elegido. La licencia MIT del modelo base facilita su uso comercial y su integracion en productos.

Su relevancia actual radica en que permite ejecutar un VLM de ~12B parametros en equipos modestos, algo especialmente util para aplicaciones de vision por computador en local con requisitos de privacidad, y para la comunidad eslovena de procesamiento del lenguaje natural, que dispone asi de un modelo multimodal propio en formato abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision language model (VLM); arquitectura interna no disponible |
| Parametros totales | 11.766.034.176 (~11,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles (declarado en metadatos); tag adicional "Slovenian" en la model card |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones imatrix/weighted); el modelo base en safetensors |
| Tamano del repositorio | 138,6 GB (incluye todos los niveles de cuantizacion) |
| Metodo de cuantizacion | imatrix / weighted (i1) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base cjvt/GaMS3-12B-Multimodal en la documentacion proporcionada. Los metadatos lo clasifican como "Vision language model (VLM)" y lo etiquetan como "conversational", lo que indica que ha sido ajustado para dialogos multi-turno con entrada de imagen y texto. El numero de parametros (11,77B) sugiere un transformer de escala 12B con un codificador visual acoplado, aunque no se confirma el tipo exacto de backbone ni la arquitectura del proyector multimodal.

Tampoco se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La model card del repositorio cuantizado no incluye detalles del proceso de entrenamiento del modelo original: unicamente documenta el proceso de cuantizacion (metodo imatrix con tensor quantization, generado con herramientas de llama.cpp). Para obtener informacion sobre el entrenamiento seria necesario consultar la model card del modelo base cjvt/GaMS3-12B-Multimodal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles (y previsiblemente esloveno, segun las etiquetas del modelo).
- Comprension de imagenes (vision language model): descripcion, analisis y respuesta a preguntas sobre imagenes.
- Razonamiento multimodal: combinar informacion visual con contexto textual.
- Capacidad conversacional (tag "conversational" en metadatos).
- Compatible con endpoints (tag "endpoints_compatible").
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.
- No se documenta soporte de audio ni de otras modalidades distintas de texto e imagen.

## Casos de uso

- Atencion al cliente con imagenes: el modelo puede recibir capturas de pantalla o fotografias enviadas por el usuario y responder con texto, gracias a su naturaleza VLM y su ajuste conversacional; adecuado para soporte tecnico que requiera interpretar imagenes de errores o productos.
- Analisis de documentos escaneados en local: al ejecutarse en GGUF con llama.cpp, permite procesar facturas, formularios o tickets en equipos sin conexion, manteniendo los datos en la infraestructura propia.
- Accesibilidad: descripcion automatica de imagenes para personas con discapacidad visual, generando texto alternativo en tiempo real en dispositivos modestos gracias a las cuantizaciones de menor tamano (IQ3/IQ4).
- Clasificacion y moderacion de contenido visual: revision de imagenes subidas por usuarios en plataformas, con el modelo corriendo en GPU consumer para reducir costes frente a APIs externas.
- Asistente de campo para tecnicos: aplicacion movil o de portatil que permite fotografiar equipos o componentes y obtener diagnosticos o instrucciones, usando cuantizaciones Q4_K_M en GPUs de 8-12 GB.
- Investigacion en PLN esloveno: fine-tuning o evaluacion de un VLM con soporte de esloveno para tareas academicas de vision-lenguaje, aprovechando la licencia MIT y el formato GGUF para experimentos reproducibles.
- Prototipado rapido de aplicaciones multimodales: uso con Ollama o llama.cpp para validar ideas de producto sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del archivo GGUF):
  - i1-IQ1_S (3,0 GB): ~4 GB de VRAM con overhead de contexto.
  - i1-IQ2_M (4,4 GB): ~5-6 GB de VRAM.
  - i1-IQ3_S / Q3_K_S (5,6 GB): ~7 GB de VRAM.
  - i1-Q4_K_M (7,4 GB): ~8-9 GB de VRAM; nivel recomendado por el autor ("fast, recommended").
  - i1-Q5_K_M (8,5 GB): ~10 GB de VRAM.
  - i1-Q6_K (9,8 GB): ~11-12 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4-Q6; A100/H100 solo si se necesita alto throughput en servidor.
- Cabe en GPU consumer: si, desde GPUs de 8 GB (con cuantizaciones IQ3/IQ4) hasta 12-16 GB (Q5/Q6). En GPUs de 6 GB solo caben las cuantizaciones IQ1/IQ2, con calidad muy degradada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. Los archivos mmproj (proyector multimodal) se encuentran en el repositorio estatico mradermacher/GaMS3-12B-Multimodal-GGUF, no en este repositorio i1.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GaMS3-12B-Multimodal-i1-GGUF (este) | ~11,8B | no disponible | MIT | GGUF i1 | VLM con soporte de esloveno, cuantizaciones imatrix |
| GaMS3-12B-Multimodal (base) | ~11,8B | no disponible | MIT | safetensors | Modelo original sin cuantizar |
| GaMS3-12B-Multimodal-GGUF (estatico) | ~11,8B | no disponible | MIT | GGUF estatico | Cuantizaciones sin imatrix, incluye mmproj |
| Otros VLM ~12B (p. ej. Llama-3.2-11B-Vision) | ~11B | no disponible aqui | licencia propia | safetensors/GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan una comparativa cuantitativa con modelos alternativos en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- No se han publicado datos de sesgos en la informacion disponible; al ser un modelo entrenado por un consorcio esloveno, es esperable un sesgo hacia contenidos en esloveno e ingles y una cobertura limitada de otras lenguas.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinacion en tareas de vision o texto.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate", "mostly desperate" o "very low quality". No se recomiendan para produccion.
- Los archivos mmproj necesarios para la funcionalidad de vision no estan en este repositorio i1, sino en el repositorio estatico; es imprescindible descargarlos del repositorio correcto para usar la modalidad de imagen.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse un contexto largo sin verificarlo en la model card del modelo base.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar la model card del modelo base por si existieran terminos adicionales no reflejados en los metadatos.
- El modelo esta etiquetado como "Slovenian" ademas de "en"; no se garantiza un rendimiento homogeneo en castellano u otros idiomas.
- El repositorio ocupa 138,6 GB en total; descargar solo el archivo de cuantizacion deseado, no el repositorio completo.

## Enlaces

- Repositorio Hugging Face (esta version i1-GGUF): https://huggingface.co/mradermacher/GaMS3-12B-Multimodal-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/GaMS3-12B-Multimodal-GGUF
- Modelo base: https://huggingface.co/cjvt/GaMS3-12B-Multimodal
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#GaMS3-12B-Multimodal-i1-GGUF
- FAQ y peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
