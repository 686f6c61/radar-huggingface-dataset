# mradermacher/simi-i1-GGUF

## Resumen

simi-i1-GGUF es la version cuantizada en formato GGUF del modelo Stanley03/simi, un modelo de lenguaje de aproximadamente 8.950 millones de parametros (8,95 B) segun los pesos en safetensors. La cuantizacion la firma mradermacher, un conocido publicador de quants para la comunidad, y esta pensada para ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El modelo base deriva, segun la propia model card, de Qwen3.5-9B (la licencia enlazada apunta al repositorio de Qwen), y ha sido sometido a un proceso de "abliteration" o decensurado, como indican las etiquetas heretic, uncensored, decensored y abliterated.

El interes de esta ficha reside en dos factores. Primero, la disponibilidad de un abanico muy amplio de cuantizaciones (desde IQ1_S de 3,0 GB hasta Q6_K de 7,5 GB) generadas con imatrix, lo que permite ajustar el equilibrio entre calidad y VRAM. Segundo, su naturaleza de modelo "uncensored" orientado a casos donde el filtrado excesivo del modelo base resulta un obstaculo. La model card es escasa en detalles tecnicos: no documenta contexto, datos de entrenamiento ni benchmarks.

Conviene subrayar que la informacion disponible procede casi exclusivamente de la model card del cuantizador (mradermacher), que apenas describe el modelo en si. Los datos sobre arquitectura, entrenamiento y rendimiento del modelo base Stanley03/simi no estan publicados en la informacion proporcionada y se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-9B; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (mas archivo imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentacion proporcionada. La model card del cuantizador solo indica que se trata de un modelo derivado de Stanley03/simi, que a su vez referencia Qwen3.5-9B en su licencia, y que ha pasado por un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) que da lugar a las etiquetas heretic, uncensored y decensored.

Las cuantizaciones de mradermacher se han generado con imatrix (importance matrix), un metodo que pondera la cuantizacion segun la importancia de cada peso estimada a partir de datos de calibracion. Esto permite que las cuantizaciones de baja tasa de bits (IQ2, IQ3) conserven mas calidad que las cuantizaciones estaticas equivalentes. El repositorio incluye tanto el archivo imatrix como las cuantizaciones resultantes. Se desconoce el numero de tokens de entrenamiento, la composicion del dataset y si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational en el repositorio).
- Respuestas sin filtrado de rechazo (abliterated/uncensored), orientado a contenido que el modelo base rechazaria.
- Capacidad multimodal: la model card indica explicitamente que es un modelo de vision, con archivos mmproj (si existen) alojados en el repositorio estatico mradermacher/simi-GGUF.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta language.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (5,8 GB) o Q4_K_S (5,5 GB) permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM con llama.cpp u Ollama, manteniendo una calidad razonable.
- Experimentacion con modelos sin censura: util para investigadores que estudian el comportamiento de modelos abliterated frente a sus versiones originales, comparando tasas de rechazo y calidad de respuesta.
- Generacion creativa de ficcion y guiones: al no aplicar filtros de rechazo, resulta adecuado para narrativa adulta o temas sensibles donde el modelo base bloquearia la generacion.
- Prototipado rapido en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (3-5 GB) permiten probar el modelo en portatiles con GPU integrada o CPU, a costa de cierta perdida de calidad.
- Analisis de imagenes en local: si se dispone del archivo mmproj del repositorio estatico, el modelo puede procesar entradas visuales junto con texto en pipelines de vision-lenguaje.
- Fine-tuning ligero sobre los pesos GGUF: aunque el formato GGUF no es ideal para entrenamiento, las cuantizaciones Q5/Q6 sirven como referencia para evaluar la degradacion tras cuantizar antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - IQ1_S: ~3,0 GB de pesos; ~4 GB de VRAM total con contexto moderado.
  - IQ2_M / Q2_K: ~3,8-4,0 GB de pesos; ~5 GB de VRAM total.
  - IQ3_M / Q3_K_M: ~4,6-4,8 GB de pesos; ~6 GB de VRAM total.
  - Q4_K_M: ~5,8 GB de pesos; ~7-8 GB de VRAM total.
  - Q5_K_M: ~6,6 GB de pesos; ~8-9 GB de VRAM total.
  - Q6_K: ~7,5 GB de pesos; ~9-10 GB de VRAM total.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB (Q4-Q6) hasta GPUs de 8 GB con cuantizaciones IQ3 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que requeririan los pesos safetensors del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| simi-i1-GGUF (este) | 8,95 B | no disponible | apache-2.0 | GGUF | Abliterated, vision segun model card |
| Stanley03/simi (base) | 8,95 B | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar |
| Qwen3.5-9B | ~9 B | no disponible | apache-2.0 | safetensors | Referencia de licencia; modelo base de la familia |
| mradermacher/simi-GGUF | 8,95 B | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas del mismo modelo |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar capacidades de razonamiento y coherencia respecto al modelo original; no hay benchmarks que cuantifiquen esta perdida.
- Riesgo elevado de alucinacion y de generar contenido danino o inexacto al haberse eliminado los mecanismos de rechazo.
- Idiomas: solo ingles etiquetado; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto desconocida; no se debe asumir la ventana del modelo base sin verificacion.
- Las cuantizaciones IQ1 e IQ2 (3,0-4,0 GB) degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "very low quality".
- Licencia apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por un modelo sin filtros.
- El repositorio pesa 111,7 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- La model card no documenta el proceso de entrenamiento ni la procedencia exacta de los datos, lo que dificulta auditar sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/simi-i1-GGUF
- Modelo base: https://huggingface.co/Stanley03/simi
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/simi-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#simi-i1-GGUF
- Licencia de referencia (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
