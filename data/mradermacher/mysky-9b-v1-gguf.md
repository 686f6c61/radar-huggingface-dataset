# mradermacher/MySky-9B-v1-GGUF

## Resumen

MySky-9B-v1 es un modelo de lenguaje y visión de tipo merged (fusión de pesos) orientado a tareas de uso de ordenador, agentes GUI y operación de escritorio, con soporte declarado de interacción full-duplex. El modelo original fue publicado por el usuario syding9 en Hugging Face, mientras que la versión aquí documentada es una cuantización estática en formato GGUF realizada por mradermacher a partir de dicho modelo base.

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 8,95 mil millones), lo que sitúa su escala en la categoría de 9B. Su relevancia actual radica en que combina etiquetas de visión-lenguaje y de agente de escritorio en un formato GGUF cuantizado, lo que facilita su despliegue local con herramientas como llama.cpp u Ollama sin necesidad de GPUs de datacenter.

La información pública disponible es limitada: la model card del repositorio GGUF solo documenta el proceso de cuantización, los tipos de cuantización generados y el modelo base, sin detallar arquitectura interna, datos de entrenamiento, contexto máximo ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como vision-language-model y merged; arquitectura concreta no especificada) |
| Parametros totales | 8.953.803.264 (aprox. 8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Las etiquetas del repositorio lo clasifican como `vision-language-model`, `merged`, `full-duplex`, `computer-use`, `gui-agent` y `desktop-agent`, lo que indica que se trata de un modelo multimodal de vision y lenguaje obtenido mediante fusión de pesos (merge), orientado a la interaccion con interfaces graficas.

Respecto al entrenamiento, no se han publicado datos sobre volumen de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. La unica informacion disponible proviene de la model card de la cuantizacion, que indica que los archivos GGUF derivan de `syding9/MySky-9B-v1` mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han generado cuantizaciones con imatrix o ponderadas por el autor de la cuantizacion en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Comprension de imagen y texto al tratarse de un modelo de vision-lenguaje, con proyector multimodal separado (mmproj) en los archivos GGUF.
- Uso de ordenador y agentes GUI: etiquetas `computer-use`, `gui-agent` y `desktop-agent`.
- Interaccion full-duplex segun las etiquetas del modelo.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de razonamiento multi-paso o modo thinking: no disponible.
- Soporte multilingue mas alla del ingles: no disponible.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede actuar como agente GUI para interpretar capturas de pantalla y decidir acciones sobre ventanas y controles, gracias a sus etiquetas de gui-agent y desktop-agent y al soporte multimodal con proyector mmproj.
- Asistentes de operacion de interfaz en entornos controlados: uso en pruebas de regresion de UI donde un agente debe leer el estado visual de la pantalla y responder en ingles de forma conversacional.
- Despliegue local en estaciones de trabajo: al estar disponible en GGUF con cuantizaciones desde 4,0 GB (Q2_K) hasta 9,6 GB (Q8_0), puede ejecutarse en equipos con GPU de consumo o incluso solo CPU mediante llama.cpp u Ollama.
- Prototipado de agentes de vision-lenguaje: el par de archivos mmproj-Q8_0 (0,7 GB) y mmproj-f16 (1,0 GB) permite integrar la parte multimodal en pipelines de llama.cpp para experimentar con entrada de imagenes.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la precision (de Q2_K a f16) en tareas de agente visual sobre el mismo modelo base.
- Integracion en entornos con requisitos de memoria ajustados: las variantes Q4_K_S (5,5 GB) y Q4_K_M (5,8 GB), marcadas como "fast, recommended", son aptas para inferencia en GPUs de 8 GB de VRAM.
- Servicio de chat conversacional en ingles con entrada de imagen: la etiqueta conversational y el formato GGUF permiten montar un endpoint sencillo con llama.cpp server o herramientas compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar overhead de contexto): aproximadamente 4,0 GB con Q2_K; 5,5-5,8 GB con Q4_K_S/Q4_K_M; 7,5 GB con Q6_K; 9,6 GB con Q8_0; 18,0 GB con f16. En modelos multimodales hay que sumar el proyector: 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16).
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Por tamano, las cuantizaciones Q4_K_S y Q4_K_M encajan en GPUs de consumo de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070) con margen limitado para contexto; Q6_K y Q8_0 requieren 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090); f16 requiere 24 GB o mas (RTX 4090, A5000) o GPUs de datacenter como A100/H100.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4 y Q5; Q8_0 cabe en GPUs de 12-16 GB y f16 en 24 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con soporte de mmproj para la parte multimodal), Ollama y otros runners compatibles con GGUF. Los repositorios declaran `library_name: transformers` y la etiqueta `endpoints_compatible`, aunque la version GGUF esta pensada para motores GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de informacion suficiente sobre alternativas equivalentes en la misma categoria (modelos 9B multimodales orientados a agentes GUI) en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MySky-9B-v1 (GGUF, mradermacher) | 8,95B | no disponible | no disponible | GGUF | Cuantizacion estatica de syding9/MySky-9B-v1 |
| syding9/MySky-9B-v1 (base) | 8,95B | no disponible | no disponible | no disponible | Modelo original del que deriva esta cuantizacion |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card de la cuantizacion no documenta sesgos conocidos, por lo que no hay informacion al respecto.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 9B orientado a agentes visuales, conviene validar sus acciones antes de ejecutarlas en entornos reales.
- Limitacion de idioma: el modelo esta etiquetado unicamente para ingles (`en`), sin soporte multilingue declarado.
- Longitud de contexto: no disponible, lo que impide planificar tareas que requieran ventanas largas.
- Licencia: no disponible en el repositorio GGUF ni en los metadatos proporcionados; no puede confirmarse el uso comercial sin consultar el modelo base `syding9/MySky-9B-v1`.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) pueden degradar significativamente la calidad; la propia model card marca Q3_K_M como "lower quality" y f16 como "overkill". Se recomienda Q4_K_S o Q4_K_M para uso general.
- No hay cuantizaciones imatrix/ponderadas disponibles por parte de mradermacher en el momento de la publicacion.
- El proceso de merge (`merged`) puede introducir degradaciones no documentadas respecto a los modelos originales fusionados.
- El tamano del repositorio (83,5 GB) incluye todas las variantes; descargar solo los archivos necesarios.
- Para la parte multimodal es imprescindible descargar tambien el archivo mmproj correspondiente; sin el, el modelo solo funcionara como modelo de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MySky-9B-v1-GGUF
- Modelo base: https://huggingface.co/syding9/MySky-9B-v1
- Pagina de descargas y vista general de cuantizaciones: https://hf.tst.eu/model#MySky-9B-v1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
