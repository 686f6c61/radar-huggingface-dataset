# debdut/koyal-kn-120m-gguf-q8

## Resumen

`koyal-kn-120m-gguf-q8` es una version cuantizada en formato GGUF (Q8) del modelo de reconocimiento automatico del habla `adalat-ai/koyal-kn-120m-1.0`, publicado por el usuario `debdut`. Se trata de un modelo de transcripcion de voz especializado en kannada (escritura kannada), con arquitectura hibrida Conformer y decodificacion combinada TDT-CTC, disenado para audio offline en mono a 16 kHz.

El modelo cuenta con aproximadamente 119,8 millones de parametros y un peso en disco de 148,5 MB en su version Q8, lo que lo hace muy ligero para despliegue en entornos con recursos limitados. Su relevancia radica en que ofrece una alternativa empaquetada en GGUF compatible con runtimes como `transcribe-cpp`, pensada para ejecucion local sin dependencias de frameworks pesados.

La ficha se elabora a partir de la model card del autor y de los metadatos del Hub; no se dispone de informacion adicional sobre datos de entrenamiento, benchmarks ni licencia, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 119.807.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | Q8 (GGUF) |
| Idiomas soportados | Kannada (escritura kannada) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura `parakeet` en el GGUF) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer hibrida con doble cabeza de decodificacion TDT (Token-and-Duration Transducer) y CTC. El Conformer combina bloques de atencion y convolucion para capturar dependencias locales y globales en la senal de audio. La configuracion indicada en la model card incluye 17 capas, dimension de modelo de 512, 80 filtros mel, un factor de stride de x4 y un rango de duraciones de 0 a 4 en la cabeza TDT.

El modelo trabaja con audio offline en mono a 16 kHz y utiliza decodificacion greedy TDT. La model card menciona que se preservan caracteristicas como la ortografia rica (puntuacion y numerales) y la escritura kannada. No se dispone de informacion sobre el numero de tokens o horas de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Esta version GGUF se ha obtenido convirtiendo y cuantizando el modelo original `adalat-ai/koyal-kn-120m-1.0`.

## Capacidades

- Reconocimiento automatico del habla (ASR) en kannada con escritura kannada.
- Transcripcion de audio offline en mono a 16 kHz.
- Decodificacion TDT greedy con cabeza CTC auxiliar.
- Preservacion de ortografia rica, incluyendo puntuacion y numerales.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado soporte multilingue mas alla del kannada.
- No se ha documentado soporte de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y entrevistas en kannada: el modelo procesa audio mono a 16 kHz y genera texto con puntuacion y numerales, adecuado para actas o subtitulos en entornos locales sin conexion.
- Subtitulado de videos en kannada: al ser un modelo ligero de 148,5 MB en Q8, puede integrarse en pipelines de postproduccion para generar subtitulos automaticos sin depender de servicios en la nube.
- Atencion al cliente en centros de llamadas en kannada: permite transcribir grabaciones de llamadas para analisis de calidad, busqueda de texto o cumplimiento normativo, ejecutandose en servidores modestos.
- Archivado y busqueda de contenido audiovisual: la transcripcion de audio historico en kannada facilita la indexacion y recuperacion de informacion mediante busqueda textual.
- Asistentes de accesibilidad: integracion en aplicaciones que convierten voz en texto para personas con discapacidad auditiva en comunidades kannada-parlantes, con ejecucion local que preserva la privacidad.
- Procesamiento en dispositivos con recursos limitados: gracias a su tamano reducido y al formato GGUF, puede desplegarse en CPU o GPUs consumer para tareas de transcripcion en tiempo casi real.
- Pipelines de datos para entrenamiento de modelos mayores: sirve como generador de transcripciones a gran escala en kannada para construir corpus etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 119,8 millones de parametros en Q8 (aproximadamente 148,5 MB de pesos), la huella de memoria es muy reducida y cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) es mas que suficiente, y el modelo puede ejecutarse integramente en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: `transcribe-cpp` u otros runtimes GGUF que soporten la arquitectura `parakeet`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas concretas de la misma categoria (ASR en kannada o modelos Conformer TDT-CTC de tamano similar), ya que no se han proporcionado benchmarks ni especificaciones de modelos comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; en ASR, el riesgo se manifiesta como transcripciones incorrectas o inserciones en audio ruidoso, pero no se aportan datos especificos.
- Limitaciones de contexto o idioma: el modelo solo soporta kannada (escritura kannada); no se documenta soporte para otros idiomas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar el modelo original `adalat-ai/koyal-kn-120m-1.0`.
- Caveat para produccion: la model card solo verifica la estructura y los metadatos de tensores mediante `gguf.GGUFReader` con arquitectura `parakeet`; no se aportan evaluaciones de calidad ni pruebas de rendimiento en produccion.
- El modelo esta pensado para audio offline mono a 16 kHz; audio en otros formatos o frecuencias requerira preprocesado.
- La decodificacion es greedy TDT, sin opciones documentadas de beam search ni ajuste de parametros de decodificacion.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-kn-120m-gguf-q8
- Modelo original: https://huggingface.co/adalat-ai/koyal-kn-120m-1.0
