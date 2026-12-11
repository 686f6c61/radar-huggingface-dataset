# darylap/Qwen3-8B-coreai-ios

## Resumen

Qwen3-8B-coreai-ios es una exportación del modelo Qwen3-8B del equipo Qwen (Alibaba) al formato Core AI de Apple, publicada por el usuario darylap. No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión de representación y cuantización del Qwen3-8B original, pensada para ejecutarse en el runtime Core AI de iOS 27 o posterior. El artefacto resultante (`.aimodel`) no es compatible con Transformers ni con MLX, y conserva el tokenizer y la plantilla de chat del modelo original.

El modelo base Qwen3-8B es un transformer denso de 8.000 millones de parámetros de la familia Qwen3, distribuido bajo licencia Apache 2.0. Esta exportación emplea el preset `qwen3_8b_mixed_4bit_8bit` con una ventana de contexto de 8.192 tokens, lo que reduce el peso del repositorio a unos 5 GB. La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue orientado a una aplicación concreta (Sovalo, un asistente privado para Mac, iPhone e iPad), con 2 descargas y sin métricas de rendimiento publicadas.

La información disponible sobre el modelo base en esta ficha es la que aporta la model card de la exportación; los datos de arquitectura, entrenamiento y benchmarks del Qwen3-8B original no se detallan en la información proporcionada y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B); artefacto exportado en formato Core AI (`.aimodel`) |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (contexto configurado en la exportación) |
| Tipos de cuantizacion | Mixta 4 bits / 8 bits (preset `qwen3_8b_mixed_4bit_8bit`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI); no es safetensors, GGUF ni MLX |
| Tamano del repositorio | 5,0 GB |
| Runtime requerido | Core AI en iOS 27 o posterior |
| Revision upstream | `b968826d9c46dd6066d109eabc6255188de91218` |
| Herramienta de exportacion | Apple coreai-models, commit `e7b24da85ea64a77d26324d7ce9607de9b955f57` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B del equipo Qwen, un transformer denso de 8.000 millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron etapas de RLHF o DPO; estos datos deben consultarse en la model card upstream del Qwen3-8B.

La aportación de este repositorio es exclusivamente de despliegue: la exportación con Apple coreai-models transforma los pesos a una representación ejecutable por el runtime Core AI, aplicando cuantización mixta de 4 y 8 bits y fijando el contexto en 8.192 tokens. Se conservan el tokenizer y la plantilla de chat originales, de modo que el comportamiento conversacional debería ser equivalente al del modelo base, sujeto a la pérdida de precisión inherente a la cuantización. El repositorio incluye el artefacto `.aimodel`, metadatos de exportación, los ficheros del tokenizer y un `EXPORT.md` con el comando de reproducción.

## Capacidades

- Generación de texto conversacional y de un solo turno, heredada del Qwen3-8B.
- Razonamiento y matemáticas: capacidades del modelo base, no verificadas en esta exportación.
- Generación de código: capacidad del modelo base, no verificada en esta exportación.
- Tool calling y function calling: no confirmado en la información disponible para esta exportación.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío).
- Ejecución local en dispositivo Apple (iPhone, iPad, Mac) mediante Core AI, sin depender de servidores externos.
- Integración en la aplicación Sovalo como asistente privado.

## Casos de uso

- Asistente personal privado en iPhone e iPad: el modelo se ejecuta en el dispositivo mediante Core AI, de modo que las conversaciones no salen del terminal; encaja en escenarios donde la privacidad del contenido es un requisito.
- Procesamiento de texto sin conectividad: al no requerir backend, puede usarse en modo avión o en entornos con red restringida para resumir, reescribir o clasificar texto.
- Prototipado de funciones de IA generativa en apps iOS: un desarrollador puede integrar el artefacto `.aimodel` en una app para iOS 27+ y validar la experiencia de usuario antes de decidir si necesita un modelo mayor o un servicio en la nube.
- Redacción asistida en aplicaciones de notas o correo: con 8.192 tokens de contexto, admite documentos de extensión moderada para tareas de resumen y reescritura.
- Automatización de tareas de texto en Mac: al ejecutarse sobre Core AI, puede integrarse en flujos locales de escritorio para transformar o extraer información de documentos.
- Evaluación comparativa de runtimes en dispositivo: sirve como referencia para medir latencia y consumo de memoria de Core AI frente a otras alternativas de despliegue local en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el rendimiento en tiempo de ejecución y los niveles de dispositivo soportados quedan sujetos a verificación en dispositivo, y que el tamaño de los ficheros exportados no determina el requisito de memoria en ejecución.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible; la model card advierte que el tamaño del fichero (5,0 GB) no equivale al requisito de memoria en tiempo de ejecución.
- GPU recomendadas: no aplica en el sentido habitual; el artefacto está pensado para el hardware Apple (iPhone, iPad, Mac) con Core AI.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no soportada por este artefacto, que no es un formato Transformers, GGUF ni MLX.
- Opciones de despliegue: exclusivamente Core AI en iOS 27 o posterior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del modelo de dispositivo y deben medirse en hardware real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-coreai-ios (esta ficha) | 8.000 M | 8.192 tokens | `.aimodel` (Core AI) | Apache 2.0 | Hugging Face, 2 descargas |
| Qwen/Qwen3-8B (upstream) | 8.000 M | No disponible en esta información | Safetensors (formato original) | Apache 2.0 | Hugging Face, oficial |
| Alternativas de 8B en formato Core AI | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con el Qwen3-8B original: misma arquitectura y licencia, pero distinto formato de pesos, cuantización mixta 4/8 bits y contexto recortado a 8.192 tokens en la exportación. No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta conversión con el modelo sin cuantizar.

## Limitaciones y advertencias

- Artefacto de despliegue, no un modelo nuevo: cualquier limitación del Qwen3-8B original se hereda, y la cuantización mixta 4/8 bits puede introducir degradación adicional no medida.
- Compatibilidad restringida: requiere Core AI en iOS 27 o posterior; no funciona con Transformers, MLX, llama.cpp, Ollama, vLLM ni TGI.
- Contexto limitado a 8.192 tokens en esta exportación, inferior al que pueda ofrecer el modelo base.
- Idiomas soportados no declarados en el repositorio; no se puede confirmar el comportamiento multilingüe de esta conversión.
- Riesgo de alucinación y sesgos: propios del modelo base, no evaluados en esta exportación.
- Requisito de memoria en ejecución no verificado: el tamaño del fichero no es un indicador fiable; es necesario probar en el dispositivo objetivo.
- Madurez y soporte: repositorio con 2 descargas y 0 likes, mantenido por un tercero (darylap) y no por el equipo Qwen; sin garantías de mantenimiento ni de soporte.
- Uso comercial: la licencia Apache 2.0 del modelo base lo permite, pero conviene verificar las condiciones del runtime Core AI de Apple y de la herramienta de exportación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/darylap/Qwen3-8B-coreai-ios
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Herramienta de exportación Apple coreai-models: https://github.com/apple/coreai-models/tree/e7b24da85ea64a77d26324d7ce9607de9b955f57
- Documentación de reproducción: fichero `EXPORT.md` incluido en el repositorio
