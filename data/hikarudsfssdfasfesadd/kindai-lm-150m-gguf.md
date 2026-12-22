# Hikarudsfssdfasfesadd/Kindai-LM-150M-GGUF

## Resumen

Kindai-LM-150M-GGUF es la versión en formato GGUF del modelo Kindai-LM-150M, un modelo de lenguaje de 150 millones de parámetros entrenado desde cero exclusivamente con textos en japonés anteriores a 1945 (época Meiji hasta el periodo de preguerra). Lo desarrolla el usuario Hikarudsfssdfasfesadd y se distribuye bajo licencia Apache 2.0. Su propósito declarado es funcionar como una "cápsula del tiempo" lingüística: generar continuaciones de texto coherentes con el japonés histórico, incluyendo kanji antiguos y kana arcaicos (旧字・旧仮名).

El modelo no está diseñado para conversación, sino para completar texto a partir de un inicio proporcionado. Con 150.436.608 parámetros y un único archivo F16 de 302 MB, puede ejecutarse en un portátil sin necesidad de cuantización adicional. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp y se verificó que los pesos coinciden con el modelo original, aunque el autor indica que la generación en llama.cpp no se ha probado en su entorno.

La relevancia actual es limitada pero específica: cubre un nicho de investigación lingüística histórica y generación de texto arcaico en japonés, con un modelo pequeño, ligero y de licencia permisiva que no requiere GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 150.436.608 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (único archivo publicado: kindai-lm-150m-f16.gguf) |
| Idiomas soportados | japonés (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del archivo F16 | 302 MB |
| Tamano del repositorio | 0.3 GB |
| Modelo base | Hikarudsfssdfasfesadd/Kindai-LM-150M |
| Pipeline | no disponible |
| Descargas | 120 |
| Likes | 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, número de capas, dimensiones de atención, etc.). Lo que sí se indica es que fue entrenado desde cero ("trained from scratch") únicamente con textos en japonés anteriores a 1945, lo que constituye su rasgo distintivo frente a modelos multilingües generalistas.

No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El autor remite a la model card del modelo base para los detalles de datos, entrenamiento y limitaciones, incluida la advertencia de que el corpus contiene los sesgos propios de la época.

Detalle técnico relevante de la conversión: el tokenizador de este modelo no añade espacio al inicio de las palabras, por lo que el archivo GGUF incluye `tokenizer.ggml.add_space_prefix = false`. La conversión se hizo con `convert_hf_to_gguf.py` y se comprobó la coincidencia de pesos con el modelo original.

## Capacidades

- Generación de texto por continuación: dado un inicio (prompt), el modelo escribe la continuación. No es un modelo de chat ni de instrucciones.
- Generación en japonés histórico: si se le proporciona texto en kanji antiguo y kana arcaico, tiende a continuar en ese mismo registro.
- Compatibilidad con ecosistema GGUF: ejecutable con llama.cpp, LM Studio, Ollama y otras herramientas compatibles con GGUF.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking), visión, audio ni capacidades multimodales.
- Capacidades multilingües: solo japonés (ja).
- Parámetros de muestreo sugeridos por el autor: `--temp 0.8 --top-p 0.95 --repeat-penalty 1.15`.

## Casos de uso

- Generación de texto en japonés arcaico para proyectos de ficción histórica: el modelo continúa pasajes escritos en kanji antiguo y kana arcaico, útil para autores que necesitan texto ambientado en la era Meiji o preguerra con un registro lingüístico consistente.
- Investigación lingüística y filológica: permite estudiar la distribución estadística del japonés pre-1945 generando muestras y comparándolas con corpus históricos reales.
- Educación y divulgación: ilustrar en aulas o museos cómo sonaba o se escribía el japonés de la época, con un modelo ligero que corre en cualquier portátil.
- Prototipado de aplicaciones de "cápsula del tiempo" o experiencias interactivas de patrimonio cultural, donde el texto generado debe evocar una época concreta.
- Experimentación en modelos pequeños desde cero: sirve como referencia para investigadores que quieran reproducir un entrenamiento monolingüe de 150M parámetros con un corpus restringido.
- Integración en pipelines de generación offline en dispositivos con recursos limitados: al ocupar 302 MB en F16, puede desplegarse en entornos sin GPU y sin conexión a internet mediante llama.cpp u Ollama.
- Benchmark de tokenizadores históricos: el ajuste `add_space_prefix = false` lo convierte en un caso de prueba interesante para evaluar cómo distintos tokenizadores tratan el japonés sin separación de palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en F16 (302 MB de pesos más overhead de contexto y KV cache). No se han publicado versiones cuantizadas más allá de F16.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de VRAM puede ejecutarlo, incluidas integradas.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o GPU integrada moderna; también en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), LM Studio, Ollama y cualquier runtime compatible con GGUF. El autor no ha probado la generación en llama.cpp en su propio entorno.
- Latencia y throughput estimados: no disponible. Por el tamaño (150M parámetros), se espera generación en tiempo real en CPU moderna, pero no hay cifras publicadas.
- Almacenamiento: 302 MB para el archivo F16; repositorio completo de 0.3 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, se puede comparar con otros modelos pequeños en GGUF, aunque sin cifras de rendimiento verificables:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kindai-LM-150M-GGUF | 150M | no disponible | Apache 2.0 | GGUF (F16) | Japonés pre-1945, solo continuación |
| Modelo base Kindai-LM-150M | 150M | no disponible | Apache 2.0 | safetensors (presumible) | Versión original en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo conversacional: no sigue instrucciones ni mantiene diálogos; solo continúa texto.
- Sesgos históricos: el corpus de entrenamiento (textos japoneses anteriores a 1945) contiene los prejuicios y visiones del mundo de la época, tal como advierte el autor.
- Riesgo de alucinación: como todo modelo generativo pequeño, puede producir texto plausible pero factualmente incorrecto, especialmente en nombres, fechas y referencias históricas.
- Vocabulario y registro restringidos: solo japonés histórico; no es adecuado para japonés contemporáneo ni para otros idiomas.
- Longitud de contexto no documentada: se desconoce la ventana máxima, lo que limita el diseño de aplicaciones que requieran contexto largo.
- Generación en llama.cpp no verificada por el autor: aunque la conversión de pesos se comprobó, el funcionamiento de la inferencia en llama.cpp no se ha probado en el entorno del autor; pueden aparecer incidencias.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar la model card del modelo base para condiciones adicionales sobre el corpus.
- Modelo con muy poca tracción (0 likes, 120 descargas) y sin benchmarks publicados: no hay evidencia externa de calidad.
- El ajuste del tokenizador (`add_space_prefix = false`) es específico y puede requerir atención si se integra con herramientas que asuman el comportamiento por defecto.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/Hikarudsfssdfasfesadd/Kindai-LM-150M-GGUF
- Modelo base: https://huggingface.co/Hikarudsfssdfasfesadd/Kindai-LM-150M
- Repositorio de llama.cpp (herramienta de conversión y ejecución): https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
