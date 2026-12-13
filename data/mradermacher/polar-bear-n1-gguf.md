# mradermacher/Polar-Bear-N1-GGUF

## Resumen

Polar-Bear-N1-GGUF es la distribucion en formato GGUF del modelo multimodal Polar-Bear-N1, desarrollado originalmente por cortex-ai-nova y cuantizado por mradermacher. Se trata de un modelo de vision-lenguaje de aproximadamente 7.500 millones de parametros, construido sobre la arquitectura Gemma 4 (etiqueta `gemma4` en la model card) y afinado mediante la libreria Unsloth. Su proposito declarado es la descripcion y comprension de imagenes de animales y figuritas, con soporte para conversaciones multimodales en ingles y ruso.

El modelo base se ha especializado con los datasets Cipher-AI/Animal-Caption y Rapidata/Other-Animals-10, lo que lo orienta a tareas de captioning y clasificacion descriptiva de fauna. La version GGUF incluye los ficheros `mmproj` necesarios para el procesador multimodal, lo que permite ejecutarlo en llama.cpp y entornos compatibles con GGUF sin necesidad de infraestructura de GPU de datacenter.

La relevancia de esta ficha radica en que ofrece una via de despliegue local de un modelo de vision de 7B con licencia Apache 2.0, algo poco frecuente en el ecosistema de modelos multimodales. No obstante, la informacion publicada es escasa: no hay benchmarks, no se detalla la longitud de contexto y el repositorio tiene cero descargas en el momento de la consulta, lo que sugiere un modelo muy reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 4 (etiqueta `gemma4`), con proyector visual (`mmproj`) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para la parte multimodal) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4, un transformer decoder-only con modulo de vision acoplado mediante un proyector multimodal (`mmproj`), tal como se deduce de los ficheros publicados en el repositorio GGUF. El afinado se realizo con Unsloth, segun la etiqueta `unsloth` de la model card, lo que habitualmente implica un fine-tuning supervisado eficiente en memoria sobre el modelo base. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los datos de especializacion declarados son Cipher-AI/Animal-Caption y Rapidata/Other-Animals-10, ambos orientados a captioning y descripcion de animales. Esto sugiere un ajuste fino de dominio centrado en vocabulario descriptivo de fauna y en la generacion de leyendas de imagen. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Comprension de imagenes y generacion de descripciones (captioning) de animales y figuritas.
- Respuesta a preguntas sobre el contenido visual de una imagen.
- Conversacion multi-turno con historial (etiqueta `conversational`).
- Capacidades multilingues limitadas a en y ru.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Catalogacion automatica de imagenes de fauna: el modelo puede generar descripciones textuales de fotografias de animales para poblar bases de datos de biodiversidad o bancos de imagenes, aprovechando su fine-tuning sobre datasets de captioning animal.
- Moderacion y etiquetado de contenido visual en plataformas de mascotas o naturaleza: clasificacion descriptiva de imagenes subidas por usuarios para generar metadatos y alt-text accesible.
- Generacion de alt-text para accesibilidad web: descripcion automatica de imagenes de animales en sitios de divulgacion o tiendas de figuras coleccionables, ejecutable en local con cuantizaciones Q4_K_M.
- Asistente conversacional bilingue (en/ru) para tiendas de figuritas: atencion al cliente que combina texto e imagen para identificar productos y responder dudas sobre modelos concretos.
- Prototipado de investigación en vision-lenguaje: al ser un modelo de 7B con licencia Apache 2.0 y pesos GGUF, sirve como base para experimentos de fine-tuning o evaluacion de tecnicas de cuantizacion en tareas de dominio especifico.
- Despliegue en entornos con recursos limitados: la disponibilidad de cuantizaciones Q2_K (4,5 GB) y Q4_K_S (5,3 GB) permite ejecutar el modelo en estaciones de trabajo con GPU consumer o incluso en CPU, algo relevante para laboratorios sin acceso a A100/H100.
- Pipeline de anotacion semiautomatica de datasets: generacion de captions preliminares que luego revisa un anotador humano, reduciendo el coste de construir corpus de imagenes de animales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (5,4 GB de pesos mas overhead), 8-9 GB con Q8_0 (8,1 GB) y 16-17 GB con f16 (15,1 GB). Los ficheros mmproj anaden entre 0,7 GB (Q8_0) y 1,1 GB (f16).
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q6; RTX 4090 24 GB para f16; A100/H100 solo si se necesita servir a muchos usuarios concurrentes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 8 GB o mas usando Q4_K_M o inferiores; las cuantizaciones Q2_K y Q3_K_S permiten incluso 6 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, incluyendo soporte de `mmproj` para vision), Ollama (si se importa el GGUF), y servidores compatibles con endpoints. No se garantiza compatibilidad con vLLM o TGI en su forma actual, ya que estos suelen preferir safetensors del modelo base.
- Latencia y throughput: no disponibles. Como referencia orientativa para un 7B en Q4_K_M, cabe esperar decenas de tokens por segundo en una RTX 4090, pero no hay datos oficiales que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Polar-Bear-N1-GGUF | 7,5B | no disponible | Apache 2.0 | GGUF | Especializado en animales y figuritas, en/ru |
| Qwen2.5-VL-7B | 7B aprox. | 128K (segun variante) | Apache 2.0 | safetensors, GGUF | Vision-lenguaje generalista, multilingue amplio |
| LLaVA-1.6 (Mistral-7B) | 7B | 4K-32K segun config | Apache 2.0 / otros | safetensors, GGUF | Vision-lenguaje generalista, comunidad amplia |
| Gemma 3 4B/12B (vision) | 4B-12B | 128K | Gemma license | safetensors, GGUF | Vision nativa, pero licencia no Apache |

La comparacion es aproximada: no hay datos de rendimiento publicados para Polar-Bear-N1 que permitan contrastar calidad frente a Qwen2.5-VL o LLaVA. La ventaja principal de Polar-Bear-N1 es su licencia Apache 2.0 combinada con disponibilidad GGUF y especializacion en dominio animal.

## Limitaciones y advertencias

- Sesgos conocidos: al estar afinado sobre datasets de captioning de animales, puede mostrar sesgos en la descripcion de especies, contextos geograficos o estilos de imagen poco representados en esos datasets.
- Riesgo de alucinacion: como todo modelo de vision-lenguaje de 7B, puede inventar detalles no presentes en la imagen, especialmente en cuantizaciones agresivas (Q2_K, Q3_K_S).
- Limitaciones de contexto e idioma: solo se declaran en y ru; el castellano no esta soportado oficialmente y el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no se documenta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (Gemma 4 puede arrastrar terminos adicionales) antes de desplegar en produccion.
- Caveat de produccion: el repositorio tiene cero descargas y un solo "like", lo que indica un modelo sin validacion comunitaria; no hay benchmarks ni evaluaciones independientes que respalden su calidad.
- Las cuantizaciones ponderadas/imatrix no estan disponibles segun el autor, lo que puede afectar ligeramente a la calidad frente a versiones con imatrix.
- La fecha de creacion del repositorio (2026-12-13) es posterior a la fecha actual en muchos contextos, lo que sugiere que los metadatos pueden no ser fiables o que el modelo es extremadamente reciente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Polar-Bear-N1-GGUF
- Modelo base: https://huggingface.co/cortex-ai-nova/Polar-Bear-N1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Polar-Bear-N1-GGUF
- Dataset de captioning de animales: https://huggingface.co/datasets/Cipher-AI/Animal-Caption
- Dataset de animales adicional: https://huggingface.co/datasets/Rapidata/Other-Animals-10
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
