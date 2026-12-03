# mradermacher/KuroVision-8B-Brasil-i1-GGUF

## Resumen

KuroVision-8B-Brasil-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo vision-language KuroVision-8B-Brasil, desarrollado originalmente por engenho-ai dentro de su linea "Kuro". El modelo base es un transformer multimodal de 8.190.735.360 parametros (aproximadamente 8,19 mil millones) disenado para tareas de vision e idioma, con enfasis declarado en OCR para portugues de Brasil y en su uso como agente de interfaz grafica (GUI agent). Esta version concreta la publica mradermacher, especialista en cuantizacion, que aplica el esquema i1 (quants ponderados con fichero imatrix) para reducir el peso del modelo sin perder demasiada calidad.

La relevancia de esta ficha reside en que permite ejecutar un modelo multimodal de 8B en hardware de consumo mediante llama.cpp y derivados, algo imposible con los pesos originales en safetensors (96,4 GB de repositorio). La licencia Apache 2.0 facilita el uso comercial, y la orientacion a portugues e ingles cubre un nicho poco atendido por los grandes modelos multimodales, que suelen priorizar ingles y chino.

Las cuantizaciones van desde IQ1_S (2,2 GB) hasta Q6_K (6,8 GB), con un rango intermedio recomendado en Q4_K_M (5,1 GB) o IQ4_XS (4,7 GB). El modelo esta etiquetado como compatible con endpoints y conversacional, y su pipeline no esta declarado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-language; transformer multimodal por los tags, sin detalle del autor) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix/weighted): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien hay quants estaticos en el repo hermano |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix y mmproj para la parte de vision en el repo estatico) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los tags indican que es un modelo vision-language, por lo que combina un codificador visual con un decodificador de lenguaje, y el repositorio incluye ficheros mmproj (proyector multimodal) en el repositorio estatico hermano. El numero de parametros (8,19 B) y la presencia de pesos en safetensors en el modelo base confirman que se trata de un transformer de escala 8B, pero no se especifica si usa atencion completa, atencion lineal, mezcla de expertos ni la composicion exacta de capas.

Tampoco hay datos publicados sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa. La model card del repositorio de cuantizacion se limita a describir el proceso de cuantizacion (quants ponderados i1 con fichero imatrix, generados a partir de engenho-ai/KuroVision-8B-Brasil) y no aporta informacion sobre el entrenamiento del modelo original. Esta version i1 aplica tecnicas de cuantizacion con importancia (imatrix) que mejoran la relacion calidad/tamano respecto a los quants estaticos, especialmente en rangos bajos (IQ2, IQ3).

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Procesamiento de imagenes y texto (vision-language), con capacidad de responder sobre contenido visual.
- OCR orientado a portugues de Brasil, segun el tag "ocr-brasil".
- Uso como agente de interfaz grafica (GUI agent): interpretacion de capturas de pantalla y generacion de acciones sobre la interfaz.
- Soporte multilingue limitado a portugues e ingles.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere integracion en servicios de inferencia estandar.
- No se ha confirmado soporte de tool calling, function calling, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos brasilenos: el modelo puede extraer texto de facturas, formularios y documentos escaneados en portugues de Brasil gracias a su orientacion OCR, ejecutandose localmente con quants Q4_K_M en una GPU de consumo.
- Automatizacion de tareas de escritorio: como GUI agent, puede analizar capturas de pantalla y proponer o ejecutar acciones sobre menus, botones y formularios, util para RPA ligera en entornos Windows o Linux.
- Atencion al cliente en portugues: gestion de conversaciones multi-turno con clientes brasilenos, con la ventaja de que el modelo entiende tanto texto como imagenes adjuntas (capturas, comprobantes).
- Accesibilidad visual: descripcion de imagenes y lectura de texto en pantalla para usuarios con discapacidad visual, desplegado en local por privacidad.
- Procesamiento de imagenes medicas o administrativas con OCR: extraccion de campos de informes escaneados en portugues, con la cautela de validar siempre la salida.
- Prototipado rapido en investigacion: al caber en una RTX 4090 con Q5_K_M (6,0 GB), permite iterar sobre pipelines multimodales sin coste de API.
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache 2.0 y ejecutable offline, encaja en organizaciones que no pueden enviar imagenes a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el contexto y el proyector visual. Orientativo: IQ4_XS ~4,7 GB, Q4_K_M ~5,1 GB, Q5_K_M ~6,0 GB, Q6_K ~6,8 GB, mas overhead de KV cache y mmproj.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K con contexto amplio; RTX 4080/4070 Ti (12-16 GB) para Q5_K_M o Q6_K; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con quants IQ3/IQ4 y contexto moderado; en 6 GB solo con IQ2 o IQ3 bajos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF que soporte mmproj para la parte visual. vLLM y TGI no consumen GGUF directamente; requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KuroVision-8B-Brasil-i1-GGUF | 8,19 B | no disponible | Apache 2.0 | GGUF | Especializado en OCR pt-BR y GUI agent |
| Qwen2.5-VL-7B | 7 B (aprox.) | no disponible en esta ficha | Apache 2.0 (variantes) | safetensors, GGUF | Vision-language generalista, sin foco en pt-BR |
| Llama 3.2 11B Vision | 11 B (aprox.) | no disponible en esta ficha | Llama 3.2 Community License | safetensors, GGUF | Vision-language, licencia con restricciones |
| MiniCPM-V 2.6 | 8 B (aprox.) | no disponible en esta ficha | Apache 2.0 (variantes) | safetensors, GGUF | OCR y vision en dispositivo, sin foco pt-BR |

Los datos de los modelos comparables no proceden de la informacion proporcionada en esta ficha y deben verificarse en sus respectivas model cards antes de usarse en produccion.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base; al estar entrenado con foco en portugues de Brasil, puede presentar sesgos culturales y linguisticos propios de ese corpus.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en OCR de documentos con baja calidad de imagen o tipografias poco comunes; conviene validar la salida en produccion.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de documentos largos sin pruebas previas.
- Soporte limitado a portugues e ingles; otros idiomas pueden degradarse notablemente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base debe verificarse tambien en su repositorio original por si hubiera condiciones adicionales no reflejadas en esta cuantizacion.
- Los quants por debajo de Q4 (IQ2, IQ3) degradan la calidad de forma apreciable, especialmente en tareas de OCR y comprension de imagenes; el autor recomienda Q4_K_M o superiores para uso real.
- La parte visual requiere el fichero mmproj del repositorio estatico hermano; sin el, el modelo solo funciona como modelo de texto.
- No hay informacion sobre tool calling ni agentes multi-paso, por lo que no debe asumirse su soporte sin validacion empirica.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/KuroVision-8B-Brasil-i1-GGUF
- Repositorio de quants estaticos (incluye mmproj): https://huggingface.co/mradermacher/KuroVision-8B-Brasil-GGUF
- Modelo base: https://huggingface.co/engenho-ai/KuroVision-8B-Brasil
- Pagina de descargas del autor: https://hf.tst.eu/model#KuroVision-8B-Brasil-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de quants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
