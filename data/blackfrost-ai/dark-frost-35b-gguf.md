# Blackfrost-AI/Dark-Frost-35B-GGUF

## Resumen

Dark-Frost-35B-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por el equipo Qwen. La version publicada por Blackfrost-AI aplica un ajuste fino orientado a tareas de ciberseguridad, investigacion OSINT e inteligencia de amenazas, y se distribuye principalmente en cuantizacion IQ4_XS generada con imatrix para uso con llama.cpp. El modelo declara una ventana de contexto de hasta 1 millon de tokens, lo que lo situa en la categoria de modelos de contexto largo para analisis de documentos extensos y flujos de razonamiento multi-paso.

El modelo base cuenta con 56.376.690.560 parametros totales segun los pesos en safetensors, aunque la nomenclatura comercial "35B-A3B" indica que se activan aproximadamente 3.000 millones de parametros por token durante la inferencia, lo que reduce el coste computacional frente a un modelo denso de tamano equivalente. La ficha tecnica del autor lo etiqueta como "experimental" y "ple-tuned", e incluye capacidades de procesamiento de imagen y texto (image-text-to-text), razonamiento extendido ("xhigh") y soporte de tool calling.

La relevancia de esta publicacion radica en que combina un modelo MoE de gran tamano con una cuantizacion agresiva (IQ4_XS) que reduce el peso del repositorio a 32,9 GB, haciendolo desplegable en hardware mas modesto que los pesos completos. No obstante, el acceso esta restringido (gated) y el modelo solo declara soporte para ingles, lo que limita su uso directo en entornos en castellano sin adaptacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun etiquetas del autor (qwen4_moe) |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | Aproximadamente 3 B por token (denominacion "35B-A3B"; valor exacto no disponible) |
| Longitud de contexto | Hasta 1.000.000 tokens (etiqueta "1m-context"); valor efectivo no verificado |
| Tipos de cuantizacion | IQ4_XS, UD-IQ4_XS (con imatrix); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: de los 56,4 mil millones de parametros totales, solo se activa un subconjunto de aproximadamente 3 mil millones por token, lo que permite un throughput alto con un coste de memoria dominado por el peso total de los expertos. La variante Dark-Frost aplica un ajuste fino adicional ("ple-tuned", probablemente prompt-learning o parameter-efficient tuning) orientado a dominios de ciberseguridad, OSINT e inteligencia de amenazas, y conserva las capacidades multimodales image-text-to-text del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base o en el ajuste fino. Tampoco se detalla si el ajuste fino introduce decodificacion especulativa, atencion lineal u otras innovaciones. La cuantizacion IQ4_XS con imatrix es la unica innovacion tecnica documentada en esta publicacion: el uso de matrices de importancia (imatrix) permite preservar mejor la calidad en cuantizaciones de 4 bits, un punto relevante para un MoE donde los expertos menos activos pueden degradarse mas facilmente.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento extendido ("xhigh").
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo descripcion y analisis de contenido visual.
- Soporte de tool calling y function calling, segun etiquetas del autor.
- Capacidades de agente y razonamiento multi-paso para tareas encadenadas.
- Especializacion en ciberseguridad, investigacion OSINT e inteligencia de amenazas.
- Ventana de contexto de hasta 1 millon de tokens para analisis de documentos extensos.
- Capacidades multilingues limitadas: solo se declara ingles.
- Compatible con endpoints (etiqueta "endpoints_compatible") y con llama.cpp.

## Casos de uso

- Analisis de inteligencia de amenazas: el modelo puede procesar informes extensos de threat intelligence y extraer indicadores de compromiso (IoC) gracias a su ventana de contexto de hasta 1M tokens, manteniendo coherencia entre documentos.
- Investigacion OSINT automatizada: permite correlacionar grandes volumenes de texto abierto (noticias, foros, registros publicos) y resumir hallazgos, adecuado por su ajuste especifico en OSINT.
- Triaje de alertas de seguridad: con tool calling puede consultar APIs de SIEM o EDR y clasificar alertas en un pipeline automatizado, reduciendo la carga del analista SOC.
- Analisis de documentos tecnicos y normativos: la ventana de contexto larga permite ingerir manuales, RFCs o politicas de seguridad completas y responder preguntas con trazabilidad.
- Asistente de respuesta a incidentes: el modo de razonamiento extendido facilita la generacion de hipotesis y planes de contencion paso a paso en un flujo de agente.
- Procesamiento de capturas y evidencia visual: al soportar image-text-to-text, puede analizar capturas de pantalla de paneles de administracion o interfaces sospechosas junto con texto asociado.
- Despliegue local en entornos air-gapped: la cuantizacion IQ4_XS de 32,9 GB permite ejecutar el modelo con llama.cpp en estaciones de trabajo sin conexion, un requisito habitual en equipos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 33-36 GB con la cuantizacion IQ4_XS (32,9 GB de pesos mas overhead de contexto y cache KV); el contexto de 1M tokens incrementa significativamente la memoria necesaria para la cache KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para contexto largo; RTX 4090 (24 GB) no es suficiente para los pesos completos en IQ4_XS, salvo con offloading parcial a RAM.
- Cabe en consumer GPU: solo en configuraciones con 48 GB o mas de VRAM (por ejemplo, RTX 6000 Ada o dos RTX 4090 con offloading); en tarjetas de 24 GB requerira descarga parcial de capas a memoria del sistema.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; vLLM y TGI no soportan GGUF de forma nativa, requeririan conversion a safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Frost-35B-GGUF | 56,4 B totales / ~3 B activos | Hasta 1M tokens (declarado) | Apache 2.0 | GGUF (IQ4_XS) | Gated en Hugging Face |
| Qwen4-35B-A3B (base) | 56,4 B totales / ~3 B activos | No disponible | Apache 2.0 | Safetensors | Publico |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como "experimental": no hay garantias de estabilidad ni de calidad en produccion.
- Solo soporta ingles; el rendimiento en castellano no esta validado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en tareas de seguridad donde una conclusion erronea puede tener consecuencias operativas.
- La cuantizacion IQ4_XS introduce perdida de precision respecto a los pesos originales; en un MoE puede afectar de forma desigual a expertos poco activados.
- El contexto declarado de 1M tokens no esta verificado y su uso efectivo puede degradar la calidad y disparar el consumo de memoria.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la distribucion y al uso en pipelines automatizados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del acceso gated antes de un uso comercial.
- El ajuste fino en dominios de ciberseguridad y OSINT puede introducir sesgos hacia interpretaciones alarmistas o sobreajuste a terminologia concreta.
- No se han publicado evaluaciones de sesgo, robustez ni seguridad del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp (motor de inferencia GGUF): https://github.com/ggerganov/llama.cpp
