# alexpospekhov/Nemotron-Page-Elements-v3-Apple-Silicon-ANE

## Resumen

Nemotron-Page-Elements-v3-Apple-Silicon-ANE es una conversión nativa para el Neural Engine de Apple del modelo nvidia/nemotron-page-elements-v3, un detector de layout documental basado en YOLOX con 54,15 millones de parámetros que opera a resolución 1024x1024. El trabajo de portabilidad lo firma el desarrollador independiente alexpospekhov, mientras que los pesos originales y el entrenamiento corresponden a NVIDIA. El modelo resuelve la detección de elementos estructurales en páginas de documentos (texto, títulos, tablas, gráficos) como paso previo a pipelines de extracción y RAG documental.

La relevancia de esta ficha concreta reside en el empaquetado: no es un modelo nuevo, sino una compilación Core AI que ejecuta la inferencia íntegramente en el Neural Engine (ANE) de 16 núcleos de los chips Apple Silicon, sin uso de la GPU Metal. Según el autor, alcanza una latencia mediana de 42,53 ms en un M3 Max, lo que supone 2,21 veces más rápido que la variante GPU FP16 del mismo modelo y 2,39 veces más rápido que una versión Core ML 9 con paletización de 8 bits.

El repositorio ocupa 0,2 GB y solo distribuye paquetes compilados `.h15c.aimodelc`, sin ficheros pickle ni pesos en formato abierto. Está pensado para despliegue on-device en macOS 27.3 o superior y no para servidores con GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX (detector de objetos de una etapa, backbone con FPN; salidas p3, p4, p5) |
| Parametros totales | 54,15 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 1024x1024 RGB) |
| Tipos de cuantizacion | FP16 (variante ANE y GPU); LUT8 de 8 bits solo probado en Core ML 9, no distribuido |
| Idiomas soportados | en (etiquetas y documentación en inglés) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | `.h15c.aimodelc` (Core AI compilado); sin safetensors ni GGUF |
| Resolucion de entrada | 1024x1024 RGB |
| Anchors decodificados | 21.504 |
| Salidas | 236.544 valores (3 mapas FPN 4D NCHW) |
| Libreria / runtime | coreai (coreai-core 1.0.0), coreai-build 3610.5.4 |
| SO requerido | macOS 27.3 o superior |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo base es un YOLOX de 54,15 M de parámetros adaptado a detección de layout documental. La red produce tres mapas de características FPN en formato 4D NCHW (p3, p4 y p5) que, tras el decodificado de una rejilla de 21.504 anchors, generan 236.544 valores de salida. Las clases detectadas en la página de referencia del paper arXiv 2406.08085 incluyen chart, table, title y text, aunque la model card no detalla el conjunto completo de etiquetas.

El proceso de portabilidad introdujo una decisión técnica clave: el grafo compilado se detiene en los tres mapas FPN crudos y el decodificado de anchors se ejecuta en el host en 0,2 ms. El motivo es que exportar la cabeza aplanada de dimensión 1x21504x11 excede el límite de 16.384 ejes del Neural Engine. La compilación se realizó ahead-of-time para ANE y GPU Metal, y se verificó paridad exacta caja por caja en las 23 detecciones de la página de referencia, además de validar los 236.544 elementos decodificados contra un oráculo FP64 en doble precisión IEEE-754.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni si hubo ajuste fino con RLHF o DPO, ya que la model card del port no los detalla y la del modelo base no se ha proporcionado.

## Capacidades

- Detección de objetos de layout documental en imágenes de página completa a 1024x1024.
- Localización de cajas delimitadoras con clase y puntuación de confianza para elementos como texto, títulos, tablas y gráficos.
- Inferencia 100% on-device en el Neural Engine de Apple Silicon, sin acceso a red ni a GPU Metal.
- Ejecución en una única región ANE fusionada, lo que reduce la sobrecarga de despacho entre operadores.
- Paridad numérica verificada frente a PyTorch FP32 (similitud coseno de 0,999921; SNR de 37,98 dB).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un detector visual.
- Capacidad multilingüe no aplica; el modelo procesa imágenes, no texto, y su documentación está en inglés.

## Casos de uso

- Digitalización de archivos documentales en local: el detector identifica regiones de texto, tablas y gráficos en cada página escaneada antes de pasarlas a un OCR, todo sin salir del Mac del usuario y sin coste de API.
- Pipelines de RAG documental: se usa como primer estadio para segmentar páginas PDF renderizadas a imagen y enrutar cada región (tabla, gráfico, texto) a un extractor especializado, aprovechando la latencia de ~42 ms por página.
- Procesamiento por lotes en estaciones de trabajo Apple: con 42,53 ms de mediana por página en M3 Max, un lote de 1.000 páginas se completa en torno a 42 segundos de cómputo ANE, liberando la GPU para otras tareas.
- Aplicaciones de escritorio macOS con privacidad por diseño: al ejecutarse en ANE y no requerir red, encaja en herramientas de gestión documental para sectores regulados donde los documentos no pueden salir del dispositivo.
- Preprocesado en herramientas de anotación: acelera el etiquetado humano de layouts al proponer cajas automáticas que el anotador corrige, con la ventaja de funcionar offline en portátiles Apple.
- Extracción de tablas y gráficos en informes financieros o científicos: la detección previa de regiones tipo table y chart permite recortar y enviar solo esas zonas a modelos especializados, reduciendo coste y ruido.
- Monitorización de calidad de digitalización: comparar las cajas detectadas con el layout esperado para detectar páginas mal escaneadas o rotadas antes de indexarlas.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC) a 1024x1024 RGB, síncronos y sobre 236.544 valores de salida:

| Variante | Tamano (MB) | p10 (ms) | Mediana (ms) | SNR (dB) |
|---|---:|---:|---:|---:|
| Core AI ANE FP16 | 111,3 | 35,24 | 42,53 | 37,98 |
| Core AI GPU FP16 | 108,4 | 68,78 | 94,03 | 63,88 |
| Core ML 9 LUT8 (no distribuido) | 55,0 | 99,31 | 101,45 | 16,50 |

En la página 3 real de arXiv 2406.08085, la variante ANE iguala a PyTorch FP32 en las 6 de 6 detecciones con confianza >= 0,40 (clases chart, table, title, text), con IoU entre 0,973 y 0,998 y delta de puntuación inferior a 0,007. En la página de referencia completa, la paridad es de 23 de 23 cajas. La similitud coseno frente a FP32 es de 0,999921. La latencia en vivo de una sola página fue de 49,2 ms, frente a la mediana en caliente de 42,5 ms sobre 20 iteraciones. No se han publicado resultados de benchmarks estándar de detección (mAP en DocLayNet, PubLayNet u otros) en la información disponible.

## Requisitos de hardware

- Hardware: exclusivamente Apple Silicon con Neural Engine de 16 núcleos (el autor cita M3 Max; no se confirma compatibilidad con M1, M2, M4 ni variantes Pro/Max/Ultra).
- VRAM: no aplica; usa memoria unificada. El paquete ANE FP16 ocupa 111,3 MB en disco.
- GPU dedicada: no requiere ni utiliza GPU Metal (0% de uso reportado).
- Cabe en cualquier Mac Apple Silicon con macOS 27.3 o superior y coreai-core 1.0.0; requiere la variable de entorno `USE_OS_COREAI=1` en M3 Max (identificador h15c).
- Despliegue: solo mediante el runtime Core AI (`coreai.runtime.AIModel`); no hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: mediana de 42,53 ms y p10 de 35,24 ms por página en M3 Max; en vivo 49,2 ms.
- Throughput estimado: en torno a 23,5 páginas por segundo en M3 Max con la mediana en caliente (cálculo derivado de 1/0,04253 s).
- Almacenamiento: 0,2 GB de repositorio; verificación de integridad mediante SHA256SUMS.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Nemotron-Page-Elements-v3-Apple-Silicon-ANE (este) | 54,15 M | 1024x1024 | no aplica | NVIDIA Open Model License | HF, solo paquetes Core AI | Optimizado para ANE; 42,53 ms mediana en M3 Max |
| nvidia/nemotron-page-elements-v3 (base) | 54,15 M | 1024x1024 | no aplica | NVIDIA Open Model License | HF | Pesos originales; sin optimización ANE |
| Core AI GPU FP16 (misma conversión) | 54,15 M | 1024x1024 | no aplica | NVIDIA Open Model License | Incluido en el repo | 94,03 ms mediana; SNR 63,88 dB |
| Core ML 9 LUT8 (no distribuido) | 54,15 M | 1024x1024 | no aplica | NVIDIA Open Model License | No publicado | 101,45 ms; SNR 16,50 dB; deriva 11 ops a GPU y 2 a CPU |

No se dispone de comparación con otros detectores de layout (LayoutLMv3, DiT, Detectron2-based) en la información proporcionada.

## Limitaciones y advertencias

- Solo se distribuyen paquetes compilados `.h15c.aimodelc`; no hay pesos en safetensors, GGUF ni ONNX, lo que impide reutilizar el modelo fuera del runtime Core AI.
- Requiere macOS 27.3 o superior y coreai-core 1.0.0; no funciona en Linux, Windows ni versiones anteriores de macOS.
- La cuantización INT8 y la paletización LUT8 de 8 bits fallan en la compilación offline para ANE (`aneCompileStatus=1`) en convoluciones 3x3 con coreai-build 3610.5.4, por lo que no existe una variante ANE de menor tamaño.
- La variante Core ML 9 LUT8 reduce el tamaño a 55 MB pero degrada la latencia a 101,45 ms y la SNR a 16,50 dB; el autor recomienda no usarla para detección de layout.
- El decodificado de anchors se ejecuta en el host (0,2 ms), no en ANE, por el límite de 16.384 ejes; esto introduce una dependencia del código de postproceso en Python.
- El modelo solo detecta las clases para las que fue entrenado; la model card no enumera el conjunto completo de etiquetas ni su comportamiento fuera de documentos científicos o técnicos.
- No se han publicado métricas de precisión estándar (mAP) ni evaluación en datasets de layout de referencia, por lo que la calidad real en dominios distintos al de la página de validación es desconocida.
- Riesgo de sesgo hacia layouts de artículos arXiv y documentos con estructura similar; páginas con maquetación atípica, idiomas no latinos o escaneos de baja calidad pueden degradar la detección.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; es necesario revisar el acuerdo antes de integrar el modelo en productos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un desarrollador independiente, no NVIDIA; no hay garantía de mantenimiento.
- El modelo es exclusivamente de visión: no genera texto, no soporta tool calling ni agentes, y no debe presentarse como un LLM.

## Enlaces

- Hugging Face del port: https://huggingface.co/alexpospekhov/Nemotron-Page-Elements-v3-Apple-Silicon-ANE
- Modelo base en Hugging Face: https://huggingface.co/nvidia/nemotron-page-elements-v3
- Repositorio de código y scripts: https://github.com/alexpospekhov/nemo-retriever-apple-silicon
- Colección de ports en HF: https://huggingface.co/collections/alexpospekhov/nvidia-nemotron-retriever-on-apple-neural-engine-6b1e413f1c25be2686605b4d
- Paper YOLOX (arXiv:2107.08430): https://huggingface.co/papers/2107.08430
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
