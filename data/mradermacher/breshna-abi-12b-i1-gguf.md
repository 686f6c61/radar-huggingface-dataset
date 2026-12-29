# mradermacher/Breshna-ABI-12B-i1-GGUF

## Resumen

Breshna-ABI-12B-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher, del modelo nassimjp/Breshna-ABI-12B. Se trata de un modelo bilingue pastun (ps) e ingles (en) orientado a conversacion, construido a partir de una arquitectura etiquetada como gemma4 y afinado mediante LoRA y SFT (supervised fine-tuning), segun las etiquetas de la model card. El proyecto se asocia a ipashto-lab y a la comunidad afgana, y su nombre remite a Breshna, la empresa estatal de energia de Afganistan.

La relevancia de esta ficha radica en que ofrece una viaPractica para desplegar un modelo de 12.000 millones de parametros en hardware modesto: el repositorio incluye 26 variantes de cuantizacion (desde IQ1_S de 3,1 GB hasta Q6_K de 9,9 GB), ademas de un fichero imatrix para generar cuantizaciones propias. El modelo es multimodal y bilingue pastun-ingles, un nicho con muy pocas alternativas open source bajo licencia Apache 2.0.

El repo acumula 5.983 descargas y 3 likes, con creacion y ultima actualizacion el 26 de diciembre de 2026. No hay datos publicados de benchmarks ni de arquitectura detallada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta "gemma4"; detalles de arquitectura no disponibles) |
| Parametros totales | No disponible (el nombre indica 12B; dato sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (mas fichero imatrix) |
| Idiomas soportados | Pastun (ps), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo base es un modelo de arquitectura gemma4 segun las etiquetas, afinado con LoRA y SFT (supervised fine-tuning) sobre el checkpoint nassimjp/Breshna-ABI-12B. El autor de las cuantizaciones, mradermacher, emplea cuantizacion con imatrix (Tipo i1, quantize_version 2, output_tensor_quantised 1, convert_type hf), que permite ponderar los tensores segun su importancia para reducir la degradacion en bitrates bajos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card tampoco detalla innovaciones tecnicas como decodificacion especulativa o atencion lineal. Es un modelo multimodal (la propia card lo etiqueta como "vision model") y los ficheros mmproj, si existen, estan en el repositorio de cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional en pastun e ingles (etiqueta "conversational").
- Capacidades de vision: la model card indica que es un modelo de vision; los ficheros mmproj se ubican en el repositorio estatico.
- Modelo bilingue pastun-ingles, entrenado con SFT y LoRA.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Atencion al ciudadano en pastun: un asistente conversacional bilingue pastun-ingles desplegado en web o movil para responder consultas de informacion publica en un idioma con cobertura escasa en modelos open source.
- Traduccion asistida pastun-ingles: el modelo puede utilizarse como traductor y reescritor conversacional entre ambos idiomas en plataformas de contenido.
- Educacion y materiales didacticos: generacion de explicaciones y resumenes en pastun para plataformas educativas, aprovechando su formacion bilingue.
- Analisis de documentos con vision: al ser un modelo de vision, puede extraer texto e interpretar imagenes o documentos escaneados en pastun o ingles cuando se despliega con los ficheros mmproj.
- Prototipado rapido en portatil: las cuantizaciones Q4_K_M (7,5 GB) permiten ejecutar un modelo de 12B en un portatil con 16 GB de RAM/VRAM para pruebas de flujo conversacional.
- Integracion en pipelines locales con Ollama o llama.cpp: adecuado para entornos sin GPU de gran capacidad que necesiten inferencia offline bilingue pastun-ingles.
- Servicio de chat con API compatible con endpoints: las etiquetas indican endpoints_compatible, lo que facilita montar un servicio conversacional con la misma interfaz que otras APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero, sin contar sobrecarga de contexto ni KV cache):
  - i1-IQ1_S: 3,1 GB
  - i1-IQ2_M: 4,5 GB
  - i1-IQ3_M: 5,8 GB
  - i1-Q4_K_M: 7,5 GB (recomendada segun la model card: "fast, recommended")
  - i1-Q5_K_M: 8,6 GB
  - i1-Q6_K: 9,9 GB
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) usando cuantizaciones Q4_K_M o inferiores; las cuantizaciones Q4_K_M y Q4_K_S (7,1 GB) tambien pueden ejecutarse en configuraciones de CPU+RAM.
- GPU recomendadas: RTX 4090 o RTX 3090 con cuantizaciones Q5/Q6; A100/H100 no son necesarias para este tamano y solo tendrian sentido para lotes grandes o despliegue central.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repo tambien indica endpoints_compatible. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.
- Para vision, sera necesario descargar los ficheros mmproj del repositorio estatico mradermacher/Breshna-ABI-12B-GGUF.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de modelos comparables de pastun-ingles de referencia en la informacion proporcionada.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breshna-ABI-12B-i1-GGUF | 12B (segun nombre, sin verificar) | No disponible | ps, en | Apache 2.0 | GGUF en Hugging Face |
| nassimjp/Breshna-ABI-12B | No disponible | No disponible | ps, en | Apache 2.0 | Checkpoint base en Hugging Face |
| mradermacher/Breshna-ABI-12B-GGUF | No disponible | No disponible | ps, en | Apache 2.0 | Cuantizaciones estaticas |
| Otros modelos bilingues pastun-ingles | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamano de 12B proviene solo del nombre del modelo. No deben inferirse tamanos de pesos ni VRAM a partir de esa etiqueta.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de calidad; el riesgo de alucinacion en pastun es especialmente dificil de acotar sin benchmarks publicados.
- El idioma de soporte se limita a pastun e ingles; no hay indicacion de otros idiomas.
- Las cuantizaciones por debajo de Q4 degradan la calidad de forma notable: la propia model card advierte que IQ1_S es "for the desperate", IQ1_M "mostly desperate" y Q2_K_S "very low quality", recomendando IQ3_S o IQ4_XS por encima de sus equivalentes no-IQ.
- La verificacion del modelo requiere descargar ficheros mmproj del repositorio estatico si se quiere usar la capacidad de vision; no estan en este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y los terminos de gemma4 (la etiqueta de arquitectura sugiere posible base Gemma, cuyos terminos propios pueden aplicar).
- El repositorio ocupa 140,4 GB en total al alojar todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Breshna-ABI-12B-i1-GGUF
- Modelo base: https://huggingface.co/nassimjp/Breshna-ABI-12B
- Cuantizaciones estaticas (incluye mmproj si existen): https://huggingface.co/mradermacher/Breshna-ABI-12B-GGUF
- Pagina de resumen y lista de descargas: https://hf.tst.eu/model#Breshna-ABI-12B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
