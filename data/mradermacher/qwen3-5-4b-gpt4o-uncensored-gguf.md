# mradermacher/Qwen3.5-4B-gpt4o-Uncensored-GGUF

## Resumen
El modelo `mradermacher/Qwen3.5-4B-gpt4o-Uncensored-GGUF` es una versión cuantizada en formato GGUF del modelo `wesjos/Qwen3.5-4B-gpt4o-Uncensored`, publicado por el usuario mradermacher el 30 de diciembre de 2026. Se trata de un reempaquetado estático de cuantizaciones de un modelo base de 4B parámetros derivado de la familia Qwen3.5, orientado a generar respuestas sin las restricciones de rechazo típicas de los modelos alineados (categoría "uncensored"), presumiblemente mediante ajuste fino sobre datos generados por GPT-4o según indica el nombre.

La relevancia de esta ficha es limitada por la escasez de información publicada: la model card contiene únicamente los metadatos del proceso de cuantización (tipo de conversión `hf`, versión 2 de cuantización, lista de quant types disponibles) y un enlace al modelo original. No se publican datos de arquitectura, contexto, licencia, idiomas, benchmarks ni pipeline.

El interés práctico reside en que ofrece una amplia gama de cuantizaciones (desde Q2_K hasta F16, incluyendo Q4_K_M, Q5_K_M, Q6_K, Q8_0 e IQ4_XS) en un solo repositorio, lo que facilita el despliegue local con llama.cpp, Ollama o LM Studio en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (presumiblemente transformer decoder-only, familia Qwen; no confirmado en la model card) |
| Parametros totales | 4B (inferido del nombre del modelo; no verificado) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (generado con convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura del modelo base. Por el nombre (`Qwen3.5-4B`) se presume que hereda la arquitectura de la familia Qwen3.5 de 4B parámetros, pero no hay confirmación en la fuente. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El único proceso documentado es la cuantización: conversión desde pesos en formato Hugging Face (`convert_type: hf`) con `quantize_version: 2` y salida tensorial cuantizada (`output_tensor_quantised: 1`), generando las 12 variantes de GGUF listadas. El sufijo `gpt4o-Uncensored` sugiere un ajuste fino para eliminar bloqueos de seguridad usando datos derivados de GPT-4o, pero es una inferencia no verificada.

## Capacidades
- Generación de texto autoregresiva: no documentada en detalle, pero implícita en un modelo de lenguaje de 4B.
- Razonamiento y código: presumiblemente soportados por herencia de Qwen3.5, aunque no confirmado.
- Tool calling / function calling: no disponible.
- Modo agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo "uncensored": el nombre indica menor probabilidad de rechazar peticiones sensibles, pero no hay evaluación publicada.
- Capacidades de visión, audio o thinking mode: no disponible.

## Casos de uso
- **Generación de texto local en consumer GPU**: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar un modelo de 4B en GPUs de 8 GB o menos con llama.cpp, útil para prototipos sin conexión.
- **Chat sin filtrado de contenido para investigación**: el ajuste "uncensored" puede interesar en estudios sobre seguridad, sesgos o comportamiento de modelos con restricciones reducidas, siempre que se evalúe previamente.
- **Generación de datos sintéticos en dominios sensibles**: escenarios donde los modelos alineados rechazan sistemáticamente ciertos temas (escritura creativa con contenido adulto, ficción violenta) y se necesita un generador que no filtre.
- **Aplicaciones embebidas o edge**: el formato GGUF y el tamaño 4B permiten desplegar en Raspberry Pi 5 con cuantizaciones Q2_K/Q3_K, aunque con pérdida de calidad.
- **Integración en pipelines offline con Ollama o LM Studio**: carga directa del GGUF mediante las herramientas estándar del ecosistema.
- **Evaluación comparativa de cuantizaciones**: el repositorio incluye 12 quant types del mismo modelo, lo que permite estudiar la degradación de calidad frente a tamaño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (orientativa, según tamaño 4B y cuantización):
  - Q8_0: ~4,5-5 GB
  - Q6_K: ~3,5 GB
  - Q5_K_M: ~3 GB
  - Q4_K_M: ~2,5-2,8 GB
  - Q3_K_M: ~2 GB
  - Q2_K: ~1,5 GB
  - F16: ~8 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para quants altos; A100/H100 no son necesarias para un modelo de este tamaño.
- Cabe en consumer GPU: sí, en cualquier GPU con 4 GB o más para Q4_K_M; incluso en CPU con 8-16 GB de RAM mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa (requieren pesos originales en safetensors).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen3.5-4B-gpt4o-Uncensored-GGUF | 4B (inferido) | No disponible | No disponible | GGUF | Este modelo; quants públicos, 0 descargas, 0 likes |
| wesjos/Qwen3.5-4B-gpt4o-Uncensored | 4B (inferido) | No disponible | No disponible | safetensors (presumible) | Modelo base del que se derivan los GGUF |
| Familia Qwen3.5-4B oficial | 4B | No disponible | No disponible | Safetensors / GGUF | Alternativa alineada de referencia, presumiblemente más restrictiva |

Nota: no se dispone de datos verificados de modelos comparables en la información proporcionada; los datos de la familia Qwen3.5 oficial no están confirmados en esta búsqueda.

## Limitaciones y advertencias
- **Licencia desconocida**: el repositorio no declara licencia, lo que impide confirmar si se permite uso comercial. Sin licencia explícita, el uso en producción conlleva riesgo legal.
- **Modelo "uncensored"**: la reducción de filtros de seguridad implica mayor probabilidad de generar contenido dañino, ofensivo o ilegal si no se aplican moderadores externos. No es apto para aplicaciones de cara al público sin capas de filtrado.
- **Alucinación**: no hay evaluación publicada; los modelos de 4B tienden a alucinar más que modelos mayores, y el ajuste fino sobre datos sintéticos de GPT-4o puede amplificar errores factuales.
- **Contexto y multi-idioma**: no documentados; no asumir ventanas largas ni buen rendimiento fuera del inglés sin pruebas.
- **Trazabilidad**: no se describe el proceso de entrenamiento ni el dataset de ajuste, lo que dificulta auditar sesgos o contaminación.
- **Madurez del repositorio**: 0 descargas y 0 likes; sin pipeline declarado ni documentación técnica. Verificar la integridad de los quants antes de usarlos en producción.
- **Cuantizaciones extremas**: Q2_K y Q3_K_S pueden degradar notablemente la coherencia lingüística en modelos de 4B; preferir Q4_K_M o superiores salvo restricciones fuertes de memoria.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/mradermacher/Qwen3.5-4B-gpt4o-Uncensored-GGUF
- Modelo base: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-Uncensored
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
