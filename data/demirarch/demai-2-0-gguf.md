# Demirarch/DemAI-2.0-GGUF

## Resumen

DemAi 2.0 es un modelo de lenguaje de 14.768 millones de parametros desarrollado por Demirarch, un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-14B. Se presenta como un modelo bilingue turco-ingles, orientado a razonamiento, generacion de codigo Python y llamada a herramientas (tool calling), con una licencia Apache 2.0 que permite uso comercial. La ficha corresponde a la variante cuantizada en formato GGUF publicada en el repositorio Demirarch/DemAI-2.0-GGUF.

El modelo se entrena en dos fases: un ajuste supervisado profundo (SFT) de aproximadamente 45.000 ejemplos y una alineacion posterior mediante ORPO con unas 3.000 parejas de preferencia, todo supuestamente sobre datos con licencia CC0-1.0 (dominio publico). Emplea rsLoRA con rango 64 y alpha 128 sobre el modelo base, y declara una longitud de contexto de 8192 tokens.

Su relevancia practica radica en ofrecer una alternativa abierta y comercializable para despliegue local en GPU de consumo, con cuantizaciones GGUF que van desde Q3_K_M (~6,7 GB) hasta Q8_0 (~15,5 GB), y con soporte de modo de razonamiento con etiquetas think y protocolo de tool calling compatible con el esquema de Qwen3/OpenAI. Es un modelo recien publicado (diciembre de 2026) sin descargas ni valoraciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-14B; detalles internos no disponibles) |
| Parametros totales | 14.768.307.200 (~14,8 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (declarada por el autor) |
| Tipos de cuantizacion | GGUF: Q3_K_M, Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); pesos originales en safetensors no disponibles en este repo |

## Arquitectura y entrenamiento

DemAi 2.0 parte de Qwen3-14B, un transformer decoder-only de 14.768 millones de parametros. El autor aplica un ajuste fino con rsLoRA de rango 64 y alpha 128, lo que indica una adaptacion de bajo rango sobre los pesos base sin reentrenar el modelo completo. No se detalla la configuracion interna de atencion, cabezas ni capas del modelo base en la informacion disponible.

El entrenamiento se estructura en dos etapas: una primera fase de SFT profundo con aproximadamente 45.000 ejemplos durante 3 epocas, seguida de una fase de alineacion por preferencias mediante ORPO con unas 3.000 parejas. El autor afirma que todos los datos de entrenamiento son CC0-1.0 (dominio publico) y que la alineacion ORPO se orienta a eliminar formulas roboticas y disculpas genericas. Se menciona el uso de Unsloth en el proceso de entrenamiento. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles.
- Modo de razonamiento hibrido con etiquetas think: el modelo activa un bloque de cadena de pensamiento en tareas complejas de matematicas, logica y arquitectura de software, y responde de forma directa en prompts casuales. El usuario puede forzar o desactivar el modo con los comandos `/think` y `/no_think`.
- Generacion de codigo Python: el autor declara que produce codigo completo y ejecutable sin marcadores `# TODO` y con diagnostico de causas raiz en depuracion.
- Tool calling / function calling: soporte del protocolo nativo de llamada a herramientas en JSON compatible con el esquema estandar de Qwen3/OpenAI.
- Razonamiento multi-paso y sintesis de resultados de busqueda web y RAG con salida JSON estricta.
- Capacidades de agente: el modelo puede encadenar llamadas a herramientas y razonamiento intermedio.
- Capacidades multilingues limitadas a turco e ingles segun los metadatos del modelo.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente en turco e ingles: el modelo puede gestionar conversaciones multi-turno con una ventana de 8192 tokens, suficiente para historiales de soporte de longitud media, y responder en el idioma del usuario sin mezclar idiomas gracias al ajuste bilingue.
- Generacion de codigo Python en produccion: su soporte de tool calling y su orientacion a codigo completo sin marcadores TODO lo hacen adecuado para integrarse en pipelines de CI/CD o asistentes de IDE que generan y validan funciones.
- Agentes con llamada a herramientas: el protocolo nativo de tool calling en JSON permite conectarlo a APIs externas, busqueda web o bases de datos en flujos de agente multi-paso.
- RAG con salida estructurada: la capacidad declarada de sintetizar contexto recuperado y devolver JSON estricto facilita su uso como componente de generacion en sistemas de recuperacion aumentada.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (~8,7 GB) y Q5_K_M (~10,3 GB) caben en GPUs de 12 a 16 GB de VRAM, lo que permite uso offline en portatiles y equipos de desarrollo.
- Asistencia a la depuracion de codigo: el modo de razonamiento con etiquetas think permite analizar trazas de error y proponer correcciones paso a paso antes de emitir la respuesta final.
- Traduccion y redaccion tecnica turco-ingles: el ajuste bilingue y la alineacion ORPO orientada a un estilo natural lo hacen util para documentacion tecnica y comunicacion profesional entre ambos idiomas.
- Prototipado de asistentes con modo de razonamiento controlable: los comandos `/think` y `/no_think` permiten alternar entre respuestas rapidas y analisis detallado segun el caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamanos indicados por el autor):
  - Q3_K_M: ~6,7 GB, recomendado para 8-12 GB de RAM en portatiles ligeros.
  - Q4_K_M: ~8,7 GB, recomendado para 12-16 GB de RAM o GPUs de 8-12 GB de VRAM (mejor equilibrio).
  - Q5_K_M: ~10,3 GB, recomendado para 16+ GB de RAM o GPUs de 12+ GB de VRAM (casi sin perdida).
  - Q8_0: ~15,5 GB, recomendado para 24+ GB de RAM o GPUs de 16-24 GB de VRAM (maxima precision).
- GPUs recomendadas: el autor no especifica modelos concretos; por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de consumo como RTX 4070/4080/4090 (12-24 GB) y las Q8_0 requieren 16-24 GB de VRAM. No hay datos para A100 ni H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs de 8-12 GB de VRAM con Q4_K_M y en GPUs de 12+ GB con Q5_K_M.
- Opciones de despliegue: el autor documenta Ollama (`ollama create demai-2.0 -f Modelfile` y `ollama run demai-2.0`). Al ser GGUF, es compatible con llama.cpp y otros motores que soporten este formato; no se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| DemAi 2.0 (Demirarch) | ~14,8 B | 8192 | tr, en | Apache 2.0 | GGUF | Ajuste de Qwen3-14B con SFT + ORPO sobre datos CC0 |
| Qwen3-14B (modelo base) | ~14,8 B | no disponible en esta ficha | multilingue (segun modelo base) | Apache 2.0 (segun modelo base) | safetensors | Modelo base del que deriva DemAi 2.0; referencia directa |
| Qwen2.5-14B | ~14,8 B | no disponible en esta ficha | multilingue | Apache 2.0 (segun modelo base) | safetensors, GGUF | Alternativa de la misma familia y tamano; datos no verificados en esta ficha |

La comparativa se limita a la familia Qwen3/Qwen2.5 por ser el modelo base y su predecesor directo; no hay datos de rendimiento de DemAi 2.0 que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3-14B, hereda los sesgos del modelo base y de los datos CC0 utilizados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasa de alucinacion; el modo de razonamiento con etiquetas think no garantiza correccion factual.
- Limitaciones de contexto e idioma: la ventana declarada es de 8192 tokens, inferior a la de muchos modelos contemporaneos; el soporte multilingue se limita a turco e ingles, sin garantias para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-14B y de los datos CC0 declarados por el autor, ya que la informacion disponible no detalla la procedencia exacta de cada dataset.
- Caveats para produccion: el modelo tiene 0 descargas y 0 valoraciones en el Hub en el momento de la ficha, lo que indica ausencia de validacion externa; no hay benchmarks publicados; el repositorio ocupa 42,5 GB y contiene solo cuantizaciones GGUF, sin pesos originales en safetensors; el pipeline no esta declarado en los metadatos del Hub.
- El autor declara que el modelo se entrena sobre datos 100% CC0, pero no se aporta lista de datasets ni verificacion independiente de esa afirmacion.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de actividad posterior no permiten confirmar mantenimiento ni soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Demirarch/DemAI-2.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
