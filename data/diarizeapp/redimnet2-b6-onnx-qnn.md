# diarizeapp/redimnet2-b6-onnx-qnn

## Resumen

ReDimNet2-B6-Fbank en formato ONNX QNN es una compilación precompilada del modelo de reconocimiento de hablante PalabraAI/redimnet2 (variante b6), empaquetada por diarizeapp para su ejecución íntegra en la NPU Hexagon HTP de los SoC Qualcomm Snapdragon X Elite (HTP v73, modelo de SoC 60). No es un modelo de lenguaje: es un extractor de embeddings de hablante que transforma un espectrograma log-mel de 3 segundos en un vector de 192 dimensiones normalizado en L2, pensado para tareas de diarización y verificación de hablante.

El interés de esta ficha no reside en el modelo base, sino en el artefacto de despliegue: un grafo `EPContext` con el 100 % de los nodos ejecutados en NPU (`other_nodes=0`, cero nodos en CPU), lo que permite diarización en tiempo real en portátiles ARM con Snapdragon X Elite sin depender de la GPU ni de la CPU SIMD. El autor reporta una latencia p50 de 188,6 ms por ventana de 3 s y una paridad coseno de 0,99998 frente a la referencia FP32 sin cuantizar.

El repositorio ocupa 0,1 GB, se distribuye bajo licencia MIT y su modelo base es PalabraAI/redimnet2. La información pública disponible es escasa: no hay datos de entrenamiento, benchmarks estándar de diarización ni idiomas declarados, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (variante b6), red neuronal para embeddings de hablante; exportada a ONNX con contexto QNN para Hexagon HTP |
| Parametros totales | no disponible (el binario de contexto HTP ocupa 70.987.776 bytes, 67,70 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 3,00 s a 100 fps (300 frames) |
| Tipos de cuantizacion | no disponible (build precompilada QNN para HTP v73; paridad coseno 0,99998 frente a FP32) |
| Idiomas soportados | no disponible (modelo independiente del idioma a nivel de hablante, no declarado por el autor) |
| Licencia | MIT |
| Formato de pesos | ONNX (`redimnet2_b6_lm_fbank_qnn_ctx.onnx`) + binario de contexto Hexagon HTP (`redimnet2_b6_lm_fbank_qnn_ctx_qnn.bin`) |
| Entrada | `feats` `[1, 1, 72, 300]` float32 (espectrograma log-mel de 72 canales) |
| Salida | `embedding` `[1, 192]` float32, normalizado L2 |
| Hardware objetivo | Qualcomm Snapdragon X Elite, Hexagon HTP v73, SoC model 60 |
| Offload en NPU | 100 % (`other_nodes=0`, 0 nodos en CPU) |
| Latencia medida | 188,6 ms p50 / 189,9 ms p95 en NPU; 1694,1 ms en CPU SIMD (aceleración 9,0x) |
| Paridad coseno | 0,99998 media / 0,99997 mínima frente a FP32 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es ReDimNet2 en su variante b6, una familia de redes para reconocimiento de hablante que produce embeddings discriminativos a partir de características log-mel. Esta build concreta toma un espectrograma de 72 canales y 300 frames (3 segundos a 100 fps) y devuelve un vector de 192 dimensiones normalizado, adecuado para comparación por similitud coseno en tareas de verificación y agrupamiento de hablantes.

La aportación del repositorio es el proceso de compilación, no el entrenamiento: el grafo se ha convertido a un `EPContext` de ONNX Runtime con el backend QNN, de modo que todos los nodos se ejecutan en la NPU Hexagon HTP. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de decodificación; tampoco se especifica el esquema de cuantización aplicado durante la compilación QNN, más allá de la paridad coseno reportada frente a la referencia FP32.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 3 segundos.
- Diarización de hablantes: segmentación y agrupamiento de intervenciones mediante similitud coseno entre embeddings.
- Verificación de hablante: comparación uno a uno para autenticación o control de acceso por voz.
- Ejecución íntegra en NPU Hexagon HTP, sin fallback a CPU, lo que libera CPU y GPU del dispositivo.
- Inferencia de baja latencia (188,6 ms p50 por ventana) apta para procesamiento en tiempo real o cuasi tiempo real.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: no es un modelo generativo.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento extendido.
- Capacidades multilingües: no declaradas; el modelo opera sobre características acústicas y no sobre texto.

## Casos de uso

- Transcripción con etiquetado de hablante en portátiles Snapdragon X Elite: el modelo genera embeddings por ventana de 3 s que se agrupan para asignar cada segmento de una reunión a un participante, ejecutándose en la NPU mientras la CPU queda libre para el ASR.
- Actas de reuniones y subtitulado en local: al no requerir GPU ni servicios en la nube, permite diarizar reuniones en el propio dispositivo, con implicaciones claras de privacidad para entornos corporativos.
- Verificación biométrica por voz en aplicaciones de escritorio ARM: comparar el embedding de una frase corta con el perfil enrolado del usuario mediante similitud coseno, con latencia inferior a 200 ms.
- Control de acceso y autenticación en kioscos o equipos industriales con Snapdragon: la inferencia 100 % en NPU reduce el consumo energético y evita depender de conectividad.
- Análisis de llamadas y atención al cliente: procesar grabaciones por lotes para separar agentes y clientes, calcular tiempos de habla y métricas de interacción sin enviar audio a terceros.
- Investigación en diarización: servir como extractor de embeddings de referencia rápido y reproducible para comparar algoritmos de clustering (agglomerative, spectral, VBx) sobre un mismo conjunto de vectores.
- Preprocesado en pipelines de audio-to-audio: generar embeddings de hablante como característica intermedia para separación de fuentes, resumen de reuniones o búsqueda por voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar de diarización (DER, EER) en la información disponible. Los únicos datos medidos por el autor son de latencia y paridad numérica:

| Metrica | Valor |
|---|---|
| Latencia p50 en NPU (Snapdragon X Elite) | 188,6 ms |
| Latencia p95 en NPU | 189,9 ms |
| Latencia en CPU SIMD | 1694,1 ms |
| Aceleracion NPU vs CPU SIMD | 9,0x |
| Paridad coseno media vs FP32 | 0,99998 |
| Paridad coseno minima vs FP32 | 0,99997 |
| Nodos ejecutados en CPU | 0 (`other_nodes=0`) |

## Requisitos de hardware

- Hardware obligatorio: SoC Qualcomm Snapdragon X Elite con Hexagon HTP v73 (SoC model 60). El binario de contexto QNN está precompilado para esa revisión concreta y no es portable a otras NPU sin recompilación.
- VRAM: no aplica; el modelo se ejecuta en la NPU y no requiere GPU dedicada.
- Memoria: el binario de contexto ocupa 67,70 MB, por lo que la huella de memoria es reducida y compatible con equipos de 16 GB o menos.
- GPU recomendadas: ninguna; el diseño excluye la GPU. En ausencia de NPU compatible, sería necesario usar el modelo base ONNX en CPU u otro backend.
- Cabe en GPU de consumo: no aplica en esta build; el modelo base (variante b6) es lo bastante pequeño como para ejecutarse en CPU, pero no se documenta su comportamiento en GPU.
- Opciones de despliegue: ONNX Runtime con el Execution Provider QNN; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelo.
- Latencia y throughput: 188,6 ms p50 por ventana de 3 s en NPU, lo que permite procesar audio en tiempo real con margen; el throughput exacto en ventanas por segundo no se detalla.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diarizeapp/redimnet2-b6-onnx-qnn | Embeddings de hablante, build QNN para NPU | no disponible | 3,00 s fijos | MIT | Hugging Face |
| PalabraAI/redimnet2 | Embeddings de hablante, modelo base | no disponible | no disponible | no disponible | Hugging Face |
| pyannote/embedding | Embeddings de hablante | no disponible | ventana variable | MIT (con condiciones de acceso) | Hugging Face |
| WeSpeaker ResNet | Embeddings de hablante | no disponible | ventana variable | Apache 2.0 | Repositorio WeSpeaker |

La comparación cuantitativa de rendimiento (EER, DER) no está disponible en la información proporcionada; la ventaja diferencial de esta build frente a las alternativas es la ejecución íntegra en NPU Hexagon con latencia medida, algo que los modelos citados no ofrecen de forma precompilada.

## Limitaciones y advertencias

- Dependencia estricta de hardware: el binario de contexto QNN está compilado para HTP v73 y SoC model 60; en cualquier otra NPU o plataforma no funcionará sin recompilar.
- No es un modelo generativo ni un LLM: no admite prompts, tool calling ni razonamiento; su uso está limitado a extracción de embeddings.
- Ventana fija de 3 segundos: segmentos más largos requieren troceado y agregación posterior, lo que puede degradar la coherencia en hablantes con intervenciones muy cortas.
- No se documentan sesgos por idioma, acento, edad o género; al no declararse idiomas soportados, el comportamiento en condiciones acústicas diversas es incierto.
- Riesgo de confusión entre hablantes con voces similares o en audio con ruido, reverberación o solapamiento; no se aportan métricas de EER que permitan acotar ese riesgo.
- La cuantización aplicada en la compilación QNN no se detalla; aunque la paridad coseno es muy alta (0,99997 mínimo), no se garantiza un comportamiento idéntico al FP32 en todos los dominios.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base PalabraAI/redimnet2, no declarada en la información disponible.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia de uso en producción ni validación independiente.
- El tamaño del repo (0,1 GB) y la ausencia de documentación sobre el dataset de entrenamiento impiden evaluar la cobertura de dominios de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/redimnet2-b6-onnx-qnn
- Modelo base: https://huggingface.co/PalabraAI/redimnet2
- Perfil del autor: https://huggingface.co/diarizeapp
