# jdmsadfS/Mistral-5-Nano-95B-A7B-Preview-MXFP4-Basalt

## Resumen

Mistral 5 Nano 95B-A7B Preview MXFP4 Basalt es un repack comunitario del checkpoint Mistral NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario jdmsadfS. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.000 millones de parametros totales y 7.000 millones activos por token, empaquetado en formato MXFP4 para el motor de inferencia Basalt. El objetivo del repack es reducir el peso en disco y permitir la ejecucion en hardware de consumo, manteniendo los pesos enrutados originales sin recuantizar.

El modelo base es un checkpoint experimental de Mistral AI con una ventana de contexto configurable de hasta 1.048.576 tokens (1M) y 524.288 tokens (524K) en la configuracion recomendada. El repack incluye un pack de texto autonomo de 57,96 GB, pesos opcionales de vision (3,34 GB) y una cabeza especulativa MTP (1,88 GB), aunque estas dos ultimas no estan activas en la revision del fork de Basalt enlazada. La relevancia actual radica en que demuestra una via practica para servir un MoE de 95B en dos GPU consumer de 16 GB (RTX 5070 Ti) mediante paginacion de expertos en memoria host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con atencion dispersa |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | 524.288 tokens recomendado; hasta 1.048.576 tokens configurable |
| Tipos de cuantizacion | MXFP4 (pesos enrutados), BF16 (matrices densas), FP32 (vectores de coeficientes) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | .basalt v2 (pack de texto); safetensors (vision y MTP opcionales) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 95B de parametros totales y 7B activos por token. En cada capa enrutada se seleccionan diez expertos, y el adaptador de Basalt agrupa rutas de prompt coincidentes, solapa lecturas de host con computo y hace pipeline de chunks entre dispositivos. La atencion usa cache BF16 con indice disperso FP32 y un umbral de atencion dispersa de 2.048 posiciones.

El repack no recuantiza: los pesos enrutados originales ya estaban en MXFP4 y el proceso solo reorganiza nibbles y bytes de escala. Las matrices de proyeccion densas permanecen en BF16 y los vectores de coeficientes pequenos se expanden sin perdida a FP32. Se verificaron las 28.672 matrices enrutadas y 1.056 tensores densos o de coeficientes contra el checkpoint original, junto con los hashes de seccion del pack. La paridad numerica con una implementacion separada del modelo completo y los benchmarks de calidad amplios quedan sin verificar. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en un unico turno y en conversaciones multi-turno.
- Razonamiento y respuesta a prompts largos gracias a una ventana de hasta 1M tokens.
- Capacidad de recuperacion de informacion en contextos extensos (prueba de passkey superando el umbral de 2.048 posiciones).
- Soporte de tool calling automatico (solo parsing automatico; la calidad de uso de herramientas no esta establecida).
- Pesos de vision opcionales incluidos en el repositorio (276 tensores de encoder, adaptador, patch-merger y normalizacion), aunque inactivos en la revision enlazada.
- Cabeza especulativa MTP opcional (2.081 tensores, una capa, profundidad tres), inactiva en la revision enlazada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Procesamiento de documentos largos: el modelo puede analizar contratos, informes o libros completos de hasta 524K tokens en una sola pasada, recuperando informacion concreta mediante atencion dispersa.
- Asistentes de codigo en repositorios grandes: con 524K de contexto puede cargar varios archivos y mantener coherencia entre ellos, aunque la calidad de generacion de codigo no esta verificada con benchmarks.
- Analisis de registros y trazas: la ventana extendida permite ingerir logs extensos y extraer patrones o anomalias en una unica llamada.
- Investigacion academica sobre MoE y cuantizacion: el repack sirve como referencia reproducible para estudiar el rendimiento de MXFP4 en arquitecturas MoE con paginacion de expertos.
- Desarrollo de motores de inferencia: el pack .basalt v2 y el fork de Basalt asociado permiten experimentar con caching de expertos en memoria host y pipeline entre GPU.
- Prototipado de agentes con contexto largo: el soporte de tool calling automatico permite integrar el modelo en flujos de agente, aunque la calidad de uso de herramientas no esta establecida.
- Evaluacion de vision (cuando se active): los pesos opcionales de vision permiten, con integracion de runtime adecuada, tareas de comprension de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que la paridad numerica con una implementacion separada y los benchmarks amplios de calidad quedan sin verificar.

Se han publicado mediciones de rendimiento del adaptador experimental en un sistema con dos RTX 5070 Ti de 16 GB, PCIe 5.0 x8 por tarjeta, limite de 250 W por GPU y 64 GB de memoria host:

| Asignacion | Prefill (prototipo previo) | Prefill (fork enlazado) | Generacion (prototipo previo) | Generacion (fork enlazado) |
|---|---:|---:|---:|---:|
| 524.288 tokens | 39,8 tok/s | 189,3 tok/s | 19,5 tok/s | 50,7 tok/s |
| 1.048.576 tokens | 37,0 tok/s | 185,1 tok/s | 17,8 tok/s | 41,0 tok/s |

Notas de las mediciones: el prefill uso 2.456 filas sin cache de un prompt passkey repetitivo de 2.457 tokens; la generacion uso un prompt de 47 tokens con 192 tokens de salida greedy. Las cifras excluyen la carga del modelo y no miden el motor stock ni un runtime oficial de Mistral. No se han medido latencia, precision ni estabilidad de memoria cerca de la capacidad maxima.

## Requisitos de hardware

- VRAM estimada: el pack de texto ocupa 57,96 GB en disco; el adaptador mantiene un banco de 44,625 GiB de expertos enrutados en memoria host fijada (pinned) y cachea expertos activos en ambas GPU. Con dos GPU de 16 GB (32 GB totales de VRAM) el sistema probado funciona.
- GPU recomendadas: el sistema de prueba uso dos RTX 5070 Ti de 16 GB. No se dispone de datos para A100, H100 u otras GPU.
- Cabe en GPU consumer: si, en configuracion multi-GPU (dos tarjetas de 16 GB) con 64 GB de memoria host.
- Opciones de despliegue: Basalt (fork especifico con revision fdfc0f2c9a1566865a574f493016b31e94b6f262); la release stock de Basalt 0.8.0 no puede cargar esta arquitectura. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 189,3 tok/s de prefill y 50,7 tok/s de generacion con asignacion de 524K en el hardware de prueba; 185,1 y 41,0 tok/s respectivamente con 1M. Mediciones de una sola ejecucion, sin garantia de reproducibilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral 5 Nano 95B-A7B Preview MXFP4 Basalt (este) | 95B totales / 7B activos | 524K recomendado, hasta 1M | mistral-5-ecosystem-open-weight-license | Hugging Face, formato .basalt v2 |
| Mistral NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible en la informacion | no disponible en la informacion | Hugging Face (checkpoint original) |
| Otros MoE de ~95B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva este repack.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental y la release stock de Basalt 0.8.0 no puede cargarlo; requiere un fork y revision concretos.
- Paridad numerica no verificada: no se ha comprobado la equivalencia numerica con una implementacion separada del modelo completo.
- Sin benchmarks de calidad: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares.
- Tool calling limitado: solo el parsing automatico esta implementado y la calidad de uso de herramientas no esta establecida.
- Vision y decodificacion especulativa inactivas: los archivos opcionales no habilitan la funcionalidad por si solos; requieren integracion de runtime.
- Estabilidad cerca de capacidad sin medir: no se han medido latencia, precision ni estabilidad de memoria cerca de los limites de 524K o 1M tokens.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License exige licencia comercial separada en casos especificados, incluidos negocios de Model as a Service y ingresos agregados superiores a 1.000 millones de USD en cualquier periodo consecutivo de 12 meses (incluidas afiliadas). La seccion 3 establece excepciones, incluidas ciertas pruebas internas temporales. Es obligatorio conservar el aviso y la licencia completa en copias redistribuidas.
- Repack comunitario: no es una publicacion oficial de Mistral AI; el soporte y la garantia de calidad dependen del autor del repack.

## Enlaces

- Hugging Face: https://huggingface.co/jdmsadfS/Mistral-5-Nano-95B-A7B-Preview-MXFP4-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Fork de Basalt: https://github.com/jemo19/basalt/tree/fdfc0f2c9a1566865a574f493016b31e94b6f262
- Guia de build y conversion: https://github.com/jemo19/basalt/blob/fdfc0f2c9a1566865a574f493016b31e94b6f262/docs/models/mistral5.md
