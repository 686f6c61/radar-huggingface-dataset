# mradermacher/Solar-Awakening-26B-A4B-i1-GGUF

## Resumen

Solar-Awakening-26B-A4B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Sorihon/Solar-Awakening-26B-A4B, un merge creado con mergekit. El modelo base es un transformer de aproximadamente 26.000 millones de parametros totales (25.971.339.550 exactos, segun los safetensors del repositorio), y el sufijo "A4B" del nombre sugiere una arquitectura de mezcla de expertos con alrededor de 4000 millones de parametros activos por token, aunque esta informacion no se confirma en la documentacion disponible.

El repositorio es relevante porque ofrece el modelo en formato GGUF con cuantizaciones ponderadas mediante fichero imatrix, lo que permite ejecutar un modelo de este tamano en hardware de consumo con perdidas de calidad controladas. Las cuantizaciones van desde IQ1_S (8,6 GB) hasta Q6_K (23,3 GB), cubriendo un rango amplio de presupuestos de memoria.

La model card indica que se trata de un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico del mismo autor. La licencia no esta declarada en la informacion disponible, lo que constituye una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mezcla de expertos (MoE), segun el sufijo A4B del nombre; no confirmado en la model card |
| Parametros totales | 25.971.339.550 (segun safetensors) |
| Parametros activos | Aproximadamente 4000 millones, inferido del sufijo A4B; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (ponderadas con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (con fichero imatrix adicional de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo base Sorihon/Solar-Awakening-26B-A4B es un merge generado con mergekit, segun las etiquetas del repositorio. No se dispone de informacion sobre los modelos de origen del merge, la receta de fusion, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El sufijo A4B del nombre apunta a una arquitectura de mezcla de expertos con aproximadamente 4000 millones de parametros activos, pero la model card no lo confirma explicitamente.

La model card de esta cuantizacion indica que se trata de un modelo de vision, y que los ficheros mmproj (proyector multimodal) se encuentran en el repositorio estatico del mismo autor (mradermacher/Solar-Awakening-26B-A4B-GGUF). Las cuantizaciones i1 se han generado con fichero imatrix, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. El autor advierte que las cuantizaciones de menor tamano (IQ1, Q2_K_S) tienen calidad muy reducida y solo deberian usarse en escenarios con restricciones severas de memoria.

## Capacidades

- Generacion de texto en ingles.
- Procesamiento de vision, con soporte de imagenes mediante ficheros mmproj (disponibles en el repositorio estatico).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de este tamano, aunque no documentadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking u otras capacidades especiales: no disponible en la documentacion.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (17,3 GB) y Q4_K_S (16,0 GB) caben en GPUs con 24 GB de VRAM, como la RTX 4090, permitiendo ejecutar un modelo de 26B parametros de forma local.
- Prototipado de aplicaciones de vision-lenguaje: con los ficheros mmproj del repositorio estatico, el modelo puede procesar imagenes junto a texto para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos visuales.
- Evaluacion de merges comunitarios: util para investigadores que quieran probar el resultado de un merge de mergekit sin necesidad de descargar los pesos completos en precision original.
- Entornos con memoria muy limitada: las cuantizaciones IQ2 e IQ3 (entre 9,6 y 14,2 GB) permiten ejecutar el modelo en GPUs de 12 a 16 GB, como la RTX 3060 de 12 GB o la RTX 4060 Ti de 16 GB, aceptando una perdida de calidad notable.
- Servicio de inferencia en CPU o configuraciones hibridas: el formato GGUF es compatible con llama.cpp y Ollama, lo que permite desplegar el modelo en servidores sin GPU para cargas de baja concurrencia.
- Generacion de texto en ingles para tareas generales: el modelo esta etiquetado unicamente para ingles, por lo que es adecuado para asistentes de redaccion, resumen o clasificacion en ese idioma.
- Creacion de cuantizaciones propias: el fichero imatrix incluido (0,2 GB) permite generar cuantizaciones personalizadas con llama.cpp para ajustar el equilibrio entre tamano y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - IQ1_S: 8,6 GB
  - IQ2_M: 10,8 GB
  - IQ3_S: 12,6 GB
  - IQ4_XS: 14,4 GB
  - Q4_K_S: 16,0 GB
  - Q4_K_M: 17,3 GB
  - Q5_K_M: 19,7 GB
  - Q6_K: 23,3 GB
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q6_K; RTX 4060 Ti de 16 GB para Q4_K_S; RTX 3060 de 12 GB para IQ3_S o IQ3_M; A100 o H100 para despliegues de mayor concurrencia con cuantizaciones altas.
- Cabe en GPU de consumo: si, con cuantizaciones desde IQ1_S hasta Q6_K segun la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. El repositorio esta etiquetado como endpoints_compatible y usa la libreria transformers para la definicion del modelo base.
- Latencia y throughput estimados: no disponible. Al ser un modelo MoE con aproximadamente 4000 millones de parametros activos (segun el nombre), el throughput deberia ser considerablemente mayor que el de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base Sorihon/Solar-Awakening-26B-A4B antes de cualquier despliegue en produccion.
- Modelo unicamente en ingles: no se debe esperar un rendimiento fiable en castellano u otros idiomas.
- Modelo resultante de un merge con mergekit: la calidad puede ser irregular y no ha pasado por un proceso de alineacion documentado (RLHF/DPO no confirmados).
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Cuantizaciones de baja calidad: el propio autor advierte que IQ1_S, IQ1_M y Q2_K_S son de calidad muy reducida y solo para escenarios desesperados. IQ3_XXS y Q3_K_S tambien se marcan como de calidad inferior.
- Ficheros mmproj no incluidos en este repositorio: para usar la capacidad de vision hay que descargarlos del repositorio estatico del mismo autor.
- Longitud de contexto desconocida: no se puede planificar el uso en conversaciones largas o documentos extensos sin verificar este dato en el modelo base.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/Solar-Awakening-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Solar-Awakening-26B-A4B
- Cuantizaciones estaticas (incluye ficheros mmproj): https://huggingface.co/mradermacher/Solar-Awakening-26B-A4B-GGUF
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#Solar-Awakening-26B-A4B-i1-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
