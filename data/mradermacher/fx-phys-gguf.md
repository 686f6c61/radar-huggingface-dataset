# mradermacher/Fx-Phys-GGUF

## Resumen

Fx-Phys-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Fx-Phys, publicada por mradermacher a partir del modelo base endless-frontic/Fx-Phys. Fx-Phys es un modelo multimodal de arquitectura mixture-of-experts orientado a razonamiento cientifico, fisica, finanzas y uso de herramientas, segun las etiquetas declaradas en la model card. El repositorio tiene 35.505.251.456 parametros totales registrados en los metadatos del Hub y un tamano total de 244,4 GB, lo que refleja la suma de todas las variantes de cuantizacion disponibles.

La relevancia de esta publicacion es practica: mradermacher genera versiones estaticas de cuantizacion en GGUF (desde Q2_K hasta Q8_0, mas IQ4_XS y los ficheros mmproj para la parte multimodal) que permiten ejecutar el modelo con llama.cpp y sus derivados en hardware local o en servidores sin GPU de gama alta. La licencia Apache 2.0 y la compatibilidad con endpoints facilitan su integracion en entornos de produccion.

No se dispone de informacion sobre la longitud de contexto, los parametros activos del modelo MoE ni los datos de entrenamiento, ya que la model card del repositorio cuantizado solo documenta el proceso de cuantizacion y los ficheros generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts multimodal (segun etiquetas del repositorio; detalles de la arquitectura base no disponibles) |
| Parametros totales | 35.505.251.456 (35,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato Hugging Face transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que Fx-Phys emplea una arquitectura mixture-of-experts de tipo transformer, con componentes multimodales (los ficheros mmproj confirman que existe una parte de vision o multimodal que acompana al modelo de lenguaje). El modelo tiene 35,5 mil millones de parametros totales, pero no se especifica el numero de parametros activos por token, dato clave para estimar el coste de inferencia real de un MoE.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otro) ni innovaciones tecnicas como decodificacion especulativa o variantes de atencion. Las etiquetas del repositorio apuntan a un entrenamiento orientado a fisica, razonamiento cientifico, finanzas y uso de herramientas, pero la model card del cuantizador no aporta detalles del entrenamiento original; esa informacion estaria, en su caso, en el repositorio del modelo base endless-frontic/Fx-Phys.

El trabajo del repositorio se centra en la conversion a GGUF y en la produccion de cuantizaciones estaticas mediante la libreria llama.cpp, incluyendo la cuantizacion del proyectior multimodal en dos precisiones (f16 y Q8_0).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational y el pipeline declarado.
- Razonamiento cientifico y fisica: el nombre y las etiquetas del modelo apuntan a tareas de resolucion de problemas fisicos y cientificos.
- Capacidades multimodales: la presencia de ficheros mmproj confirma soporte de entrada multimodal (imagen, aunque no se detalla).
- Uso de herramientas (tool calling / function calling), segun la etiqueta tool-use.
- Aplicacion en dominio financiero, segun la etiqueta finance.
- Razonamiento de tipo mixture-of-experts con 35,5 mil millones de parametros totales.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible del Hub).
- Soporte multilingue: no disponible; solo se declara ingles.

## Casos de uso

- Resolucion de problemas de fisica en entornos educativos: el modelo esta etiquetado para fisica y razonamiento cientifico, por lo que puede servir como tutor o asistente en ejercicios de mecanica, termodinamica o electromagnetismo, aunque sin datos de benchmarks que garanticen su precision.
- Analisis de documentos cientificos multimodales: con la parte mmproj puede procesar figuras, graficos o diagramas acompanados de texto en articulos de investigacion.
- Asistentes financieros con acceso a herramientas: la etiqueta finance y tool-use permiten integrarlo en flujos donde el modelo invoque APIs o calculadoras para analisis cuantitativo.
- Agentes de automatizacion con function calling: adecuado para pipelines que requieran llamar a funciones externas o sistemas de terceros en ciclos multi-paso.
- Prototipado con llama.cpp en estaciones de trabajo: las cuantizaciones Q4_K_M (21,8 GB) y Q5_K_M (25,4 GB) permiten ejecutar el modelo en equipos con 32-48 GB de RAM o VRAM, algo viable en estaciones de trabajo locales.
- Despliegue en servidores con GPUs de gama media: la variante Q8_0 (37,9 GB) o Q6_K (29,3 GB) puede ejecutarse en una unica GPU de 48 GB o en dos GPUs de 24 GB mediante offloading.
- Generacion y revision de codigo cientifico: combinando el enfoque a sciencias y la capacidad de generacion de texto, puede apoyar la escritura de scripts de simulacion o analisis numerico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: segun la cuantizacion, entre 13,3 GB (Q2_K) y 37,9 GB (Q8_0); sumar aproximadamente 0,7-1,0 GB si se usa la parte multimodal (mmproj).
- Cuantizaciones recomendadas por el autor del repositorio: Q4_K_S (20,5 GB) y Q4_K_M (21,8 GB) como opciones rapidas; Q6_K (29,3 GB) por calidad; Q8_0 (37,9 GB) por maxima calidad.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, Q4_K_M encaja en GPUs de 24 GB con offloading parcial o en GPUs de 32-48 GB (por ejemplo A6000, L40S, A100 40/80 GB) con carga completa; Q8_0 requiere al menos 48 GB de VRAM o multiples GPUs.
- Cabe en GPU de consumo: las cuantizaciones Q2_K (13,3 GB) y Q3_K_S (15,6 GB) pueden caber en GPUs de 16 GB (RTX 4060 Ti, RTX 4080) o de 24 GB (RTX 4090, RTX 3090); las de mayor calidad requieren 48 GB, fuera del alcance de GPUs de consumo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui; tambien servidores compatibles con endpoints GGUF como llama-server. No hay informacion sobre vLLM o TGI para este formato (vLLM y TGI trabajan con safetensors del modelo base).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar nombres, contextos y rendimiento con modelos de referencia. La informacion disponible solo permite comparar variantes dentro del mismo repositorio:

| Modelo / variante | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fx-Phys Q4_K_M | 35,5 mil millones (total) | no disponible | no disponible | Apache 2.0 | GGUF en este repositorio (21,8 GB) |
| Fx-Phys Q8_0 | 35,5 mil millones (total) | no disponible | no disponible | Apache 2.0 | GGUF en este repositorio (37,9 GB) |
| Fx-Phys-i1-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | Quants ponderados / imatrix, repositorio separado |

Modelos comparables de terceros: no disponible.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- No hay benchmarks publicados que respalden el rendimiento en fisica, razonamiento cientifico o finanzas, por lo que las etiquetas del repositorio no pueden verificarse con numeros.
- Riesgo de alucinacion no cuantificado; al tratarse de un modelo de 35,5 mil millones de parametros destinado a dominios tecnicos, los errores en calculos y datos pueden ser significativos si no se valida la salida.
- La model card del cuantizador no describe el modelo original: no indica longitud de contexto, parametros activos ni composicion del entrenamiento, lo que limita la evaluacion de si es adecuado para produccion.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable frente a Q4_K_M o superiores; el propio autor advierte de "lower quality" en Q3_K_M.
- Licencia Apache 2.0: uso comercial permitido, pero requiere revision del fichero LICENSE del modelo base (endless-frontic/Fx-Phys) para condiciones adicionales.
- La parte multimodal depende de cargar el mmproj adecuado; algunos clientes GGUF no soportan mmproj y solo ejecutaran la parte textual.
- El tamano total del repositorio (244,4 GB) y la cantidad de ficheros pueden suponer un coste de almacenamiento considerable si se descargan todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Fx-Phys-GGUF
- Modelo base: https://huggingface.co/endless-frontic/Fx-Phys
- Quants ponderados / imatrix: https://huggingface.co/mradermacher/Fx-Phys-i1-GGUF
- Pagina del modelo en el sitio del autor: https://hf.tst.eu/model#Fx-Phys-GGUF
- Grafica comparativa de tipos de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
