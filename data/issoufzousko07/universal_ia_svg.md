# issoufzousko07/Universal_IA_svg

## Resumen

Universal IA SVG es un modelo vision-lenguaje especializado en vectorizacion de imagenes raster a codigo SVG, desarrollado por el usuario issoufzousko07 como proyecto de investigacion open source nacido en Costa de Marfil. Se construye como una destilacion de Baidu Unlimited-SVG sobre la arquitectura InternVL3.5-4B, un modelo de 4.732 millones de parametros con pipeline image-text-to-text.

El objetivo del modelo es convertir fotos, ilustraciones, logos, iconos y esquemas en codigo SVG estructurado, limpio y editable con `viewBox="0 0 1024 1024"`. La propuesta busca democratizar la generacion vectorial de alta precision acercandola a GPU de consumo mediante un modelo compacto de 4B, frente a modelos de referencia mas pesados como Baidu Unlimited-SVG.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la libreria transformers. Su relevancia actual radica en ofrecer una alternativa ligera y abierta para tareas de image-to-SVG, un nicho habitualmente cubierto por modelos propietarios o de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en InternVL3.5-4B (transformers, vision encoder + LLM) |
| Parametros totales | 4.732.489.216 (4,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `OpenGVLab/InternVL3_5-4B-HF`, un modelo vision-lenguaje de 4B parametros que combina un codificador visual con un modelo de lenguaje. Sobre esta base se ha realizado un full fine-tuning (SFT directo) como destilacion del modelo docente `baidu/Unlimited-SVG`, entrenando al modelo para generar directamente salidas SVG estructuradas a partir de imagenes raster.

El dataset de entrenamiento es `issoufzousko07/dataset-images-15k`, que segun la model card contiene 1.640 pares validos imagen a SVG. El entrenamiento se realizo en una AMD Instinct MI300X (192 GB HBM3) en `bfloat16` con atencion SDPA. Un detalle tecnico relevante es que el modelo requiere un preprocesamiento especifico: padding cuadrado sobre fondo gris neutro `(127, 127, 127)` a 512x512 para alinear las coordenadas de salida `0..1024`. La salida esperada es un bloque `...` autonomo y valido en XML.

## Capacidades

- Vectorizacion de imagenes raster (fotos, ilustraciones, logos, iconos, esquemas) a codigo SVG estructurado y editable.
- Generacion de SVG con `viewBox` fijo de `0 0 1024 1024` y salida XML valida y autocontenida.
- Comprension imagen-texto propia del modelo base InternVL3.5-4B (descripcion de imagenes, dialogo multimodal).
- Conversacion multimodal en frances e ingles.
- Generacion de codigo XML/SVG con control de parametros de decodificacion (temperatura, repetition penalty, max_new_tokens).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Conversion de logos e iconos a SVG: el modelo puede recibir un logo raster y devolver un SVG vectorial editable, util para equipos de diseno que necesitan redibujar marcas a escala sin perdida de calidad. La recomendacion de temperatura baja (0,1-0,3) favorece geometrias limpias.
- Digitalizacion de esquemas y diagramas tecnicos: a partir de capturas o escaneos de diagramas, el modelo genera representaciones vectoriales que pueden editarse y reutilizarse en documentacion tecnica.
- Generacion de activos vectoriales para web: vectorizar ilustraciones para reducir peso y mejorar la escalabilidad en interfaces, integrerandose en pipelines de produccion que piden SVG directamente.
- Automatizacion de conversion de assets graficos: procesar lotes de imagenes (con el preprocesamiento de padding gris 512x512) para producir SVG normalizados con viewBox 1024, integrables en flujos de CI/CD de diseno.
- Prototipado de interfaces y wireframes: convertir bocetos o mockups en SVG editables que luego se refinan manualmente en herramientas de diseno vectorial.
- Investigacion en destilacion multimodal: como ejemplo reproducible de destilacion de un modelo docente de vectorizacion (Baidu Unlimited-SVG) sobre una base compacta de 4B, sirve de referencia para experimentos academicos en vision-lenguaje.
- Aplicaciones educativas y de accesibilidad: convertir figuras e ilustraciones a SVG para su uso en materiales didacticos escalables o en lectores que aprovechan formatos vectoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 9,5 GB solo de pesos (4,73B parametros), mas overhead de activaciones y KV cache; en la practica se recomienda al menos 16 GB para comodidad.
- En cuantizacion de 8 bits el peso ronda los 4,7 GB; en 4 bits, unos 2,4 GB, aunque la model card no documenta cuantizaciones probadas.
- GPU recomendadas: AMD Instinct MI300X (usada en entrenamiento), NVIDIA A100/H100 para despliegue de servidor; en consumo, tarjetas con 16-24 GB como RTX 4090 o RTX 3090 pueden ejecutar el modelo en bfloat16 o con cuantizacion.
- Cabe en GPU de consumo de gama alta (RTX 4090, 3090) y, con cuantizacion, en tarjetas de 8-12 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama si se dispone de versiones GGUF (no confirmadas en la informacion disponible).
- Latencia y throughput: no disponibles. Para imagenes complejas la model card sugiere `max_new_tokens=6144` o mas para completar la etiqueta de cierre SVG, lo que implica generaciones largas y coste computacional elevado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Universal IA SVG | 4,73B | no disponible | image-to-SVG / image-text-to-text | Apache 2.0 | Hugging Face (transformers, safetensors) |
| Baidu Unlimited-SVG (docente) | no disponible | no disponible | image-to-SVG | no disponible | referenciado como modelo docente |
| InternVL3.5-4B (base) | ~4B | no disponible | vision-lenguaje general | no disponible | Hugging Face (OpenGVLab) |

El modelo se posiciona como una version especializada y destilada de InternVL3.5-4B orientada a vectorizacion, frente al modelo docente Baidu Unlimited-SVG del que hereda la capacidad de generacion SVG. No se dispone de datos comparativos de rendimiento entre ellos.

## Limitaciones y advertencias

- Riesgo de alucinacion en la reconstruccion vectorial: el modelo puede generar trayectorias o formas que no corresponden exactamente a la imagen de entrada.
- El dataset de entrenamiento es pequeno (1.640 pares validos imagen-SVG), lo que puede limitar la generalizacion a dominios no representados.
- Requiere un preprocesamiento especifico (padding cuadrado gris 127,127,127 a 512x512); no aplicarlo degrada la calidad de las coordenadas de salida.
- Idiomas limitados a frances e ingles; no se documenta soporte de castellano ni de otros idiomas.
- Generaciones largas: imagenes complejas pueden necesitar 6.144 tokens o mas, con coste de latencia y riesgo de truncar el SVG antes de la etiqueta de cierre.
- Sin benchmarks publicados ni validacion externa; el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de adopcion verificable.
- Aunque la licencia es Apache 2.0, la procedencia del modelo docente (Baidu Unlimited-SVG) y sus terminos no se detallan en la informacion disponible; conviene revisar las condiciones del modelo base y del docente antes de uso comercial.
- No se documentan capacidades de tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/issoufzousko07/Universal_IA_svg
- Dataset de entrenamiento: https://huggingface.co/datasets/issoufzousko07/dataset-images-15k
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-4B-HF
- Video de presentacion (HD): https://huggingface.co/issoufzousko07/Universal_IA_svg/resolve/main/assets/universal-ai-brand.mp4
- Video de presentacion (formato corto): https://huggingface.co/issoufzousko07/Universal_IA_svg/resolve/main/assets/universal-ai-brand-short.mp4
