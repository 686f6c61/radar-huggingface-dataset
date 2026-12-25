# FarabiLabs/Swift-Qwen4-35B-A3B-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-NVFP4 es una compresión en formato NVFP4 (4 bits, punto flotante con bloque escalado de NVIDIA) del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez es un fine-tune de Qwen4-35B-A3B con un motivo de razonamiento más corto. Lo publica FarabiLabs de forma independiente al autor del modelo base. Es un modelo multimodal de tipo imagen-texto-a-texto con arquitectura MoE, pensado para GPUs NVIDIA Blackwell (probado en DGX Spark, es decir, GB10) y para servirse con vLLM.

Su principal argumento es la reducción de latencia sin pérdida apreciable de precisión: en las pruebas del autor, la respuesta mediana baja de 6,7 a 5,6 segundos para un usuario, con una longitud mediana de 337 tokens frente a 393 del NVFP4 del modelo oficial, mientras mantiene niveles similares en matemáticas, conocimiento general, árabe y decisiones de back-office.

Es relevante ahora para quienes despliegan modelos de ~35B en hardware Blackwell de 128 GB unificados: el repo ocupa 46,9 GB y los pesos consumen 24,8 GiB, frente a 60,2 GB de la variante FP8 oficial de Qwen4. El modelo base está bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), multimodal imagen-texto-a-texto |
| Parametros totales | No disponible de forma verificada (el autor no publica desglose; el nombre comercial indica 35B, dato sin confirmar) |
| Parametros activos | No disponible (el nombre comercial indica A3B, dato sin confirmar) |
| Longitud de contexto | Hasta 40.960 tokens en la configuración de vLLM probada (`--max-model-len 40960`); capacidad nativa no especificada |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA con escalado por bloque, generado con ModelOpt); caché KV y diccionario del indexador en FP8 |
| Idiomas soportados | No disponibles de forma explícita; la model card cita árabe además del inglés en las pruebas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (46,9 GB de descarga; 24,8 GiB de pesos en GPU) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, una red de mezcla de expertos de tipo transformer con atención multimodal (procesa texto e imágenes). Sobre ese base, UkisAI aplicó un fine-tune orientado a reducir el tiempo de razonamiento antes de responder, de modo que el modelo escribe menos tokens con la misma velocidad de generación. FarabiLabs añadió después la cuantización NVFP4 mediante ModelOpt, orientada a los kernels de vLLM para Blackwell (`FlashInferExperts [w=nvfp4, a=nvfp4]`).

El propio modelo base de Qwen4-35B-A3B procede de entrenamiento previo y posterior del que no se proporcionan detalles de tokens ni composición (no disponible en la información suministrada). El repositorio declara el dataset `nvidia/Nemotron-Post-Training-Dataset-v1` en sus metadatos, sin especificar cómo se empleó. Entre los detalles operativos que el autor sí aporta destacan el uso de decodificación especulativa con método `mtp` (multi-token prediction, 3 tokens especulativos y compartición del indexador en iteraciones MTP) y de un parser de razonamiento `qwen4`, lo que indica que el modelo separa internamente la fase de pensamiento de la respuesta final.

## Capacidades

- Generación de texto y de respuestas multimodal de imagen y texto a texto.
- Razonamiento configurable mediante el parámetro `reasoning_effort`, con niveles `off`, `low`, `high` (por defecto) y `xhigh`.
- Capacidad de razonamiento matemático y de conocimiento general, medida en GSM8K y MMLU-Pro.
- Conocimiento en árabe, medido en ArabicMMLU.
- Toma de decisiones sobre políticas en lenguaje natural (reembolsos, disputas, facturas), evaluada por el autor en 386 casos.
- Compatibilidad con tool calling y elección automática de herramientas en vLLM (`--tool-call-parser qwen4 --enable-auto-tool-choice`), aunque el autor aclara que no ha probado esta función.
- Capacidad de servir peticiones concurrentes: en GB10 con las opciones recomendadas, vLLM dispuso de espacio para unos 1,16 millones de tokens de conversación en memoria.
- Robustez frente a instrucciones inyectadas en el texto: 25 casos con instrucciones ocultas no cambiaron sus decisiones.

## Casos de uso

- Decisión automática de reembolsos y disputas: el propio autor valida 386 casos con un 98,2% de acierto, incluido el enrutamiento a un gestor cuando la política no es clara, lo que lo hace apto como primer filtro para revisión humana.
- Atención en árabe e inglés: el modelo mantiene un 80,5% en ArabicMMLU, superior al NVFP4 del modelo oficial (77,5%), lo que permite desplegar un único modelo para atención multilingüe sin cambiar de sistema.
- Aplicaciones multimodal imagen-texto: al ser un modelo `image-text-to-text`, sirve para clasificar y resumir documentos escaneados o facturas en el flujo de back-office.
- Agentes con adhesión de herramientas: aunque no ha sido probado por el autor, el soporte de `tool-call-parser` de vLLM permite integrarlo como agente que consulta sistemas internos para validar datos antes de decidir.
- Despliegue en DGX Spark o máquinas GB10: con 24,8 GiB de pesos y 47 GB en disco es viable en un equipo de 128 GB de memoria unificada, lo que facilita entornos locales con datos sensibles que no pueden salir a la nube.
- Servicio de alto rendimiento con 16 usuarios concurrentes: el autor reporta 288 tokens/s agregados y 3,8 segundos por caso de back-office cuando se procesan 16 a la vez, útil para plataformas de soporte interno.
- Asistente de oficina con razonamiento ajustable: fijando `reasoning_effort` a `low` u `off` se reduce el coste de tokens en tareas simples y se reserva `high` para políticas complejas.

## Benchmarks y rendimiento

El autor publica dos conjuntos de pruebas, con `reasoning_effort=high`; la precisión se mide sobre 680 preguntas y la velocidad en un único GB10.

| Metrica | Qwen4 FP8 (oficial) | Qwen4-35B-A3B-NVFP4 | Swift-Qwen4-35B-A3B-NVFP4 |
|---|---|---|---|
| Matemáticas: GSM8K (200) | 96,5% | 97,0% | 96,0% |
| Conocimiento: MMLU-Pro (280) | 85,0% | 82,5% | 81,1% |
| Árabe: ArabicMMLU (200) | 83,5% | 77,5% | 80,5% |
| Longitud mediana de respuesta (tokens) | 382 | 393 | 337 |
| Espera mediana, 1 usuario | no medido | 6,7 s | 5,6 s |
| Velocidad de escritura, 1 usuario | no medido | 47 tokens/s | 46 tokens/s |
| Velocidad, 16 usuarios simultáneos | no medido | 285 tokens/s | 288 tokens/s |

| Decisiones de back-office (`high`) | Qwen4 FP8 | Qwen4-35B-A3B-NVFP4 | Swift-Qwen4-35B-A3B-NVFP4 |
|---|---|---|---|
| Casos claros decididos correctamente (312) | 310 | 312 | 308 |
| Casos de gestor derivados (74) | 71 | 69 | 71 |
| Total combinado (386) | 98,7% | 98,7% | 98,2% |
| Tokens medianos por caso | 590 | 561 | 446 |
| Tiempo por caso, 16 simultáneos | no comparable | 4,6 s | 3,8 s |

El autor señala que ninguna de las diferencias de precisión entre los tres modelos es estadísticamente significativa con ese tamaño de muestra, aunque la ventaja del FP8 en matemáticas y conocimiento combinados (89,8% frente a 87,3%, p = 0,058) es la más cercana al umbral y conviene tenerla en cuenta si la precisión es la prioridad. Las pruebas significativas de este apartado no se reproducen completas en la información proporcionada.

## Requisitos de hardware

- Memoria GPU: 24,8 GiB solo para los pesos, más espacio para el contexto en curso; el autor advierte de que una tarjeta de 24 GB es insuficiente.
- Memoria del sistema: vLLM mantuvo una tabla de búsqueda de 20,5 GB en memoria del sistema en lugar de la GPU; en un GB10 ambos recursos salen de los 128 GB unificados.
- Disco: 47 GB para los pesos descargados.
- GPU recomendadas: NVIDIA Blackwell, probado específicamente en DGX Spark (GB10). El autor confirma que no ha probado una tarjeta gráfica discreta independiente.
- Cabida en GPU de consumo: no disponible; el formato NVFP4 requiere kernels de Blackwell, por lo que no hay datos para RTX 4090 ni similares.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` o una versión más reciente compatible con Qwen4; no se menciona llama.cpp, Ollama ni TGI, y no son compatibles con NVFP4 según lo indicado.
- Arranque: menos de 4 minutos en GB10, sin contar la descarga.
- Latencia y rendimiento: 5,6 s de espera mediana para un usuario; 46 tokens/s por usuario y 288 tokens/s con 16 usuarios; 3,8 s por caso de back-office procesando 16 a la vez.

## Comparativa con modelos similares

| Modelo | Formato | Precisión (GSM8K / MMLU-Pro / ArabicMMLU) | Longitud mediana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NVFP4 | NVFP4, 46,9 GB | 96,0% / 81,1% / 80,5% | 337 tokens | Apache 2.0 | Hugging Face, creado el 2026-12-24, 0 descargas |
| Qwen4-35B-A3B-NVFP4 (FarabiLabs) | NVFP4, 4 bits | 97,0% / 82,5% / 77,5% | 393 tokens | Apache 2.0 (base) | Hugging Face |
| Qwen4 FP8 oficial | FP8, 60,2 GB | 96,5% / 85,0% / 83,5% | 382 tokens | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B | Sin cuantizar (modelo base) | no disponible | no disponible | Apache 2.0 | Hugging Face |

Frente a los otros dos pesos cuantizados de Qwen4, este modelo es el más rápido en latencia mediana (5,6 s frente a 6,7 s) y el más económico en tokens por respuesta (337 frente a 382-393), a costa de pequeñas diferencias en MMLU-Pro y GSM8K que el autor considera no significativas.

## Limitaciones y advertencias

- Riesgo de alucinación en decisiones de negocio: el autor documenta 7 errores en 386 casos, entre ellos 3 créditos aprobados que debía revisar un gestor (entre 390 y 1240 dólares) cuando los registros no coincidían, y una reclamación pagada fuera de plazo.
- Dependencia de hardware: solo está validado en GB10; no hay evidencia de funcionamiento en GPU discreta ni en plataformas sin soporte NVFP4.
- Compatibilidad restringida: requiere vLLM con soporte Qwen4 y kernels Blackwell; no sirve para llama.cpp, Ollama ni otros motores basados en GGUF.
- Tool calling no probado por el autor: las banderas `--tool-call-parser qwen4 --enable-auto-tool-choice` provienen de la receta de vLLM para Qwen4-35B-A3B, no de una verificación propia.
- Reproducibilidad: el autor aclara que la orden de arranque se probó con una copia local de los pesos, no con la descarga exacta de Hugging Face.
- Precisión relativa: el FP8 oficial sigue teniendo la mejor puntuación combinada en matemáticas y conocimiento (89,8% frente a 87,3%), aunque la diferencia se quede en el límite de la significación estadística.
- Sesgos: no se proporciona evaluación de sesgos ni de toxicidad; los idiomas no están declarados de forma explícita.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un fine-tune de terceros conviene verificar las condiciones del modelo base ukisai/Swift-Qwen4-35B-A3B.
- Madurez: el repositorio se creó el 2026-12-24 con 0 descargas y 0 likes; es un artefacto recién publicado, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FarabiLabs/Swift-Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante NVFP4 del modelo oficial: https://huggingface.co/FarabiLabs/Qwen4-35B-A3B-NVFP4
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Dataset declarado: `nvidia/Nemotron-Post-Training-Dataset-v1`
