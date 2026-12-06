# Kindadodgy/qwen38-256k-on-16gb

## Resumen

Qwen3.8-27B mixed-quantization GGUF es una cuantizacion comunitaria del modelo Qwen3.8-27B, derivada de la distribucion GGUF de Unsloth. No se trata de un modelo entrenado desde cero ni de un fine-tune, sino de un artefacto de cuantizacion mixta que comprime los pesos originales hasta aproximadamente 2,72 bits efectivos por parametro, con un total de 27.320.697.856 parametros y un repositorio de 9,3 GB. El autor, Kindadodgy, lo publico como experimento de inferencia en una unica GPU AMD RX 9070 XT con 16 GB de VRAM bajo Windows y el backend Vulkan de llama.cpp.

El interes tecnico del artefacto reside en su mapa de tensores mixto, que combina Q2_K, IQ2_XXS, IQ3_XXS, IQ4_XS, Q3_K, Q4_K, Q8_0 y F32 en lugar de aplicar una cuantizacion uniforme de 2 bits. La configuracion registrada asigna 262.144 tokens (256 Ki) de contexto, si bien la propia model card advierte que la capacidad asignada no equivale a un rendimiento fiable en toda la ventana.

Desde el 22 de octubre de 2026 el autor lo marca explicitamente como legado y no recomendado para despliegues nuevos. Se conserva como registro historico de un experimento de cuantizacion y como material de replicacion, no como recomendacion de rendimiento actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen3.8-27B; no detallada en la model card) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256 Ki) asignados en la configuracion registrada |
| Tipos de cuantizacion | Mixta: Q2_K, IQ2_XXS, IQ3_XXS, IQ4_XS, Q3_K, Q4_K, Q8_0 y F32; ~2,72 bits efectivos por parametro |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (866 tensores, ninguno en BF16 segun inspeccion de cabecera) |

## Arquitectura y entrenamiento

El artefacto no implica entrenamiento: es una cuantizacion post-entrenamiento del modelo base Qwen3.8-27B en su distribucion GGUF de Unsloth. La arquitectura subyacente es la del modelo original, no descrita en detalle en la model card; el repositorio se limita a documentar el proceso de compresion y las mediciones de inferencia.

La innovacion tecnica es el mapa de tensores mixto, que asigna precisiones distintas por tensor (desde IQ2_XXS hasta F32) para equilibrar tamano y calidad bajo una restriccion de 16 GB de VRAM. El autor menciona el uso de imatrix en el etiquetado. El nombre de fichero `pareto-bf16.gguf` es enganoso: corresponde al artefacto cuantizado, no a una release BF16 completa, y la etiqueta BF16/16-bit que muestra el Hub es incorrecta segun la propia model card. No se documentan datos de entrenamiento, numero de tokens ni fases de RLHF o DPO, ya que no hubo entrenamiento en este repositorio.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base.
- Razonamiento y resolucion de problemas: la unica validacion cualitativa reportada es un chequeo con 30 problemas tipo GSM8K, con 29/30 aciertos en una prueba pequena ejecutada por el autor.
- Contexto largo: configuracion de 262.144 tokens asignados, con mediciones realizadas hasta aproximadamente 200k tokens residentes.
- Recuperacion de informacion en contexto: smoke check de recuperacion con tres repeticiones exitosas sobre una pregunta fija (no son tres tareas independientes).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: la model card indica que el repositorio no establece inferencia funcional de imagen o video; las capacidades mas amplias del modelo upstream no validan esta configuracion GGUF.
- Multilingue: no disponible.

## Casos de uso

- Estudio de recetas de cuantizacion mixta: inspeccionar el mapa de tensores publicado (`configs/pareto-map.txt`) para entender como se distribuyen precisiones Q2_K a F32 en un modelo de 27B bajo 16 GB de VRAM.
- Replicacion de experimentos en GPU de consumo: reproducir las mediciones historicas en una RX 9070 XT o hardware equivalente con llama.cpp y Vulkan, contrastando los resultados reportados con los checks posteriores que no reprodujeron las cifras principales.
- Investigacion sobre degradacion de calidad por cuantizacion agresiva: usar el artefacto como punto de referencia de ~2,72 bits efectivos por parametro y comparar su salida con cuantizaciones de mayor precision del mismo modelo base.
- Pruebas de inferencia de contexto largo en memoria limitada: evaluar el comportamiento real a profundidades de 40k, 100k y 200k tokens residentes para medir la diferencia entre capacidad asignada y rendimiento sostenido.
- Docencia y divulgacion sobre formatos GGUF: ilustrar el flujo completo desde pesos originales hasta un GGUF mixto, incluyendo las trampas de etiquetado del Hub y la diferencia entre nombre de fichero y contenido real.
- Validacion de pipelines de evaluacion: emplear los ficheros JSON de resultados del repositorio de evidencia como caso de prueba para herramientas de analisis de benchmarks y deteccion de discrepancias entre mediciones.

## Benchmarks y rendimiento

Los datos son mediciones historicas reportadas por el autor, no replicaciones independientes ni comparaciones con leaderboards actuales.

| Medicion | Resultado reportado | Condiciones |
|---|---|---|
| Velocidad de puerta (gate speed) | 56,6 tokens/s, cuarta de cinco medias por lanzamiento | 256 Ki asignados, ~40k residentes; build de la linea b10502 |
| Suelo de mediana movil a 20 minutos en profundidad de trabajo | 58,5 tokens/s | Campo `rollingMedianFloor`; el minimo individual fue 56,12 tokens/s |
| Selector, ruta de servidor con MTP activado | 46,16 tokens/s (media de tres ejecuciones); ~44,6 en arranque limpio | ~200k residentes |
| Proxy de velocidad por problema | 42,21 tokens/s de media en 30 problemas | Carga de trabajo tipo GSM8K |
| Control de servidor sin selector | ~33 tokens/s | ~200k residentes |
| Chequeo Depth-GSM8K | 29/30 (96,7%) | Prueba pequena del autor con seleccion activa |
| Smoke check de recuperacion | Tres repeticiones exitosas | Pregunta fija, no tres tareas independientes |
| Decodificacion bruta sin MTP | 45,3 tokens/s a 4k; 28,3 a 200k | Regimen de medicion distinto al de servidor/MTP |
| Verificacion posterior (no reproduce) | 23,0-29,3 tokens/s en seis sondas; media de celda limpia 27,2 tokens/s (rango 25,2-30,5) | Checks post-publicacion sin clasificar |

La discrepancia entre las cifras principales y la verificacion posterior queda sin resolver en el registro, que deja abierto si responde a diferencias de hardware, driver o estado de cache.

## Requisitos de hardware

- VRAM estimada: el artefacto esta disenado para caber en 16 GB de VRAM con 256 Ki de contexto asignados; el peso de los tensores es de aproximadamente 9,3 GB, dejando el resto para cache KV y overhead.
- GPU de referencia del experimento: AMD RX 9070 XT de 16 GB bajo Windows con backend Vulkan de llama.cpp.
- GPU recomendadas: no hay recomendaciones oficiales; por capacidad de memoria, tarjetas de 16 GB o mas (RX 9070 XT, RTX 4080/4090, A100, H100) permitirian margen adicional, aunque no se han publicado mediciones en ellas.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB segun el diseno del experimento; el rendimiento en otros modelos de GPU no esta verificado.
- Opciones de despliegue: llama.cpp (backend Vulkan documentado); otros runtimes compatibles con GGUF como Ollama o vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: cifras historicas de 33 a 58,5 tokens/s segun configuracion y profundidad de contexto, con verificaciones posteriores de 23 a 29,3 tokens/s; no deben tomarse como garantia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Kindadodgy/qwen38-256k-on-16gb | 27,3B | 262.144 asignados | Mixta ~2,72 bits/param | Apache 2.0 | Legado, no recomendado para despliegues nuevos |
| unsloth/Qwen3.8-27B-GGUF | 27,3B (mismo base) | no disponible | Cuantizaciones GGUF estandar de Unsloth | Apache 2.0 (heredada) | Distribucion mantenida, recomendada por el autor como punto de partida |
| Qwen3.8-27B (organizacion Qwen) | 27,3B | no disponible | Pesos originales | Apache 2.0 | Release oficial del modelo base |

No se dispone de datos de benchmarks comparables entre estas opciones en la informacion proporcionada; la model card no designa ningun sucesor directo ni establece comparaciones verificadas con modelos mas recientes.

## Limitaciones y advertencias

- Estado legado: el autor lo declara explicitamente no recomendado para despliegues nuevos ni como configuracion lista para produccion desde el 22 de octubre de 2026.
- Etiquetado enganoso: el fichero se llama `pareto-bf16.gguf` pero contiene pesos cuantizados mixtos; la etiqueta BF16/16-bit del Hub es incorrecta. La inspeccion de cabecera encontro 866 tensores y ninguno en BF16.
- Contexto asignado frente a contexto fiable: los 262.144 tokens son capacidad reservada; no hay evidencia de rendimiento estable en toda la ventana, y las mediciones se hicieron a ~40k y ~200k residentes.
- Rendimiento no reproducido: los checks posteriores registran 23,0-29,3 tokens/s frente a las cifras principales de 33-58,5 tokens/s, sin causa resuelta.
- Calidad no certificada: el 29/30 en GSM8K es una prueba pequena del autor con seleccion activa, no una puntuacion oficial ni una validacion amplia de calidad.
- Cuantizacion muy agresiva: ~2,72 bits efectivos por parametro implica degradacion esperada en tareas sensibles a precision; no se han publicado evaluaciones de calidad sistematicas.
- Sin validacion multimodal: el repositorio no establece inferencia funcional de imagen o video, pese a las capacidades del modelo upstream.
- Idiomas, sesgos y riesgo de alucinacion: no documentados en la informacion disponible; deben evaluarse de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias de idoneidad y recomienda evaluar el hardware y software destino antes de cualquier uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kindadodgy/qwen38-256k-on-16gb
- Modelo base (Unsloth GGUF): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio de evidencia en GitHub (revision c7abad32e4f2465617da890429831ddf534795db): https://github.com/7269827-rgb/qwen38-256k-on-16gb/tree/c7abad32e4f2465617da890429831ddf534795db
- Mapa de tensores publicado: configs/pareto-map.txt (dentro del repositorio de Hugging Face)
- Organizacion Qwen: https://huggingface.co/Qwen
- Distribuciones Unsloth: https://huggingface.co/unsloth
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
