# marinarosa/pasqualina-1.1

## Resumen

Pasqualina 1.1 es un modelo especializado en corrección gramatical y estilística del inglés (grammar error correction, GEC) con edición mínima, desarrollado por la autora de Hugging Face `marinarosa`. Se trata de un ajuste fino (fine-tune) del modelo base `openbmb/MiniCPM5-1B-Base` con 1.080.632.832 parámetros, orientado a corregir errores reales de gramática, preposiciones, tiempos verbales y fraseología en oraciones y párrafos de 2 a 5 frases, con especial atención a los calcos y falsos amigos típicos de hablantes nativos de portugués de Brasil que escriben en inglés.

Su propuesta diferencial es la contención: en lugar de reescribir el texto con un tono robótico, aplica el menor número de cambios posible y deja intactas tanto las frases ya naturales como las frases hermanas limpias dentro de un mismo párrafo. Esto lo hace útil como capa de post-edición en flujos de escritura técnica, documentación o atención al cliente, donde preservar la voz del autor importa tanto como corregir el error.

El modelo se distribuye bajo licencia Apache-2.0 y cuenta con versiones cuantizadas GGUF (Q8_0, Q5_K_M y Q4_K_M) para ejecución local en CPU o Mac, lo que permite desplegarlo en portátiles sin GPU dedicada. En el momento de redactar esta ficha existe una versión posterior, Pasqualina 1.2, publicada por la misma autora.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama/MiniCPM (modelo base: `openbmb/MiniCPM5-1B-Base`) |
| Parámetros totales | 1.080.632.832 (~1,08 B) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada (los ejemplos de uso emplean `n_ctx=1024` en llama.cpp) |
| Tipos de cuantización | GGUF: Q8_0, Q5_K_M, Q4_K_M (repositorio `marinarosa/pasqualina-1.1-GGUF`) |
| Idiomas soportados | Inglés (`en`) y portugués (`pt`, con foco en portugués de Brasil) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio principal) y GGUF (repositorio cuantizado) |

## Arquitectura y entrenamiento

Pasqualina 1.1 parte del checkpoint base `openbmb/MiniCPM5-1B-Base`, un transformer de aproximadamente 1,08 mil millones de parámetros. El ajuste se ha realizado para una tarea concreta: edición mínima de texto en inglés, con formato de prompt de dos líneas (`system:` + `user:`) y decodificación voraz recomendada (`temperature=0.0`, `repetition_penalty=1.0`).

La model card indica que el entrenamiento se apoyó en profesores y críticos sintéticos, además de datos de entrenamiento estrictamente permisivos desde el punto de vista comercial, sin corpus GEC restringidos a investigación. Como resultado, el modelo se orienta a corregir calcos del portugués al inglés (por ejemplo, el uso de *until* donde corresponde *by*, o *pretend* por *intend*) y a mantener intactas las frases ya correctas. En el párrafo de ejemplo de la model card se reporta una tasa de falsos positivos del 0,00 % en párrafos con negativos difíciles.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Corrección gramatical en inglés con edición mínima (minimal-edit GEC).
- Edición a nivel de oración y de párrafo (párrafos de 2 a 5 frases), conservando verbatim las frases ya correctas.
- Corrección de calcos y falsos amigos del portugués de Brasil al inglés (por ejemplo, *até sexta* → *by Friday*, *pretender* → *intend*).
- Corrección de preposiciones, tiempos verbales, concordancia y fraseología.
- Corrección de puntuación y apóstrofos (por ejemplo, *wouldnt* → *wouldn't*).
- Preservación de jerga técnica y tono coloquial cuando no hay error que corregir.
- Capacidad de devolver el texto de entrada sin cambios cuando no detecta errores.
- Según las etiquetas del repositorio, el pipeline es `text-generation` con orientación conversacional.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modos de razonamiento (etiquetas think).

## Casos de uso

- **Post-edición de documentación técnica en inglés:** el modelo puede recibir textos escritos originalmente en portugués de Brasil y traducidos o redactados en inglés por un ingeniero, y corregir calcos preposicionales y fraseológicos sin reescribir el resto del documento, preservando la terminología específica y la voz del autor.
- **Revisión de párrafos completos en herramientas de escritura:** gracias a la capacidad de editar párrafos de 2 a 5 frases conservando las frases ya limpias, es adecuado como función de "corregir párrafo" en un editor de texto o en un plugin de escritorio.
- **Atención al cliente en inglés para equipos con base en Brasil:** permite revisar respuestas de agentes o de plantillas multi-turno antes de enviarlas, corrigiendo errores gramaticales y de registro sin alterar el contenido informativo.
- **Preprocesado de corpus para entrenamiento o publicación:** útil para limpiar errores recurrentes de inglés escrito por hispanohablantes o lusohablantes en datasets de documentación, issues, pull requests y notas de versión.
- **Funciones de escritura asistida en portátil sin GPU:** las versiones GGUF Q4_K_M (688 MB), Q5_K_M (787 MB) y Q8_0 (1,15 GB) permiten ejecutar la corrección en local en CPU o en Mac mediante `llama-cpp-python`, lo que abre casos de uso con requisitos de privacidad y sin conexión.
- **Validación de correcciones en pruebas automatizadas:** su comportamiento determinista con decodificación voraz (`temperature=0.0`, `repetition_penalty=1.0`) lo hace conveniente para fijar regresiones en pipelines de CI sobre un conjunto de frases de referencia.
- **Asistencia a redacción académica en inglés:** adecuado para corregir la gramática de abstracts y borradores de investigadores con lengua materna portuguesa, manteniendo el estilo técnico y evitando reescrituras que distorsionen el contenido.

## Benchmarks y rendimiento

La model card reporta resultados parciales de la Eval Suite v2 (1.805 ítems) en forma de F0.5 para casos concretos de corrección:

| Caso | Métrica | Antes (v1.0) | Después (v1.1) |
|---|---|---|---|
| Calco de plazo (*até sexta* → *by Friday*) | F0.5 | 24,7 | 93,3 |
| Falso amigo *pretender* → *intend* | F0.5 | 34,5 | 80,8 |
| Paridad exacta Q8_0 frente al modelo original en Eval Suite v2 | Porcentaje de coincidencia | — | 97,01 % |
| Tasa de falsos positivos en párrafos con negativos difíciles | Porcentaje | — | 0,00 % |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- **VRAM estimada para inferencia:** aproximadamente 2,2 GB en bfloat16 o float32 para el repositorio principal con pesos safetensors; entre 688 MB (Q4_K_M) y 1,15 GB (Q8_0) con cuantizaciones GGUF.
- **GPU recomendadas:** cualquier GPU con al menos 4 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) para el modelo en bfloat16; no requiere GPUs de clase centro de datos como A100 o H100.
- **Compatibilidad con GPU de consumo:** sí, cabe en prácticamente cualquier GPU de consumo y también en CPU, ya que el modelo completo ocupa del orden de 2,2 GB en el repositorio principal y menos de 1,2 GB en GGUF.
- **Opciones de despliegue:** `transformers` en Python (GPU o CPU), `llama-cpp-python` con ficheros GGUF, y, por extensión del formato GGUF, herramientas compatibles como llama.cpp u Ollama; no se documentan despliegues con vLLM o TGI en la información disponible.
- **Latencia y throughput estimados:** no disponibles en la información proporcionada; la model card recomienda `repetition_penalty=1.0` y `temperature=0.0` para evitar reescrituras innecesarias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina 1.1 | 1,08 B | No disponible | Edición mínima en inglés, con foco en calcos de portugués de Brasil | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Pasqualina 1.0 (`marinarosa/pasqualina-1`) | No disponible en esta ficha | No disponible | Predecesor directo | Apache-2.0 | Hugging Face |
| Pasqualina 1.2 (`marinarosa/pasqualina-1.2`) | No disponible en esta ficha | No disponible | Sucesor con Pedagogical RL, Surprisal-Gated SFT y Off-Policy Weight Grafting | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| `openbmb/MiniCPM5-1B-Base` | Aproximadamente 1 B | No disponible | Modelo base generalista | No disponible en esta ficha | Hugging Face |

No se dispone en la información proporcionada de datos sobre modelos GEC comparables de otros autores (por ejemplo, correctores gramaticales especializados o sistemas de edición de texto de igual tamaño) ni de sus métricas.

## Limitaciones y advertencias

- **Alcance restringido de la tarea:** el modelo está ajustado para edición mínima de inglés, con sesgo hacia errores típicos de hablantes de portugués de Brasil; no debe usarse como asistente generalista ni para generación libre.
- **Sesgos conocidos:** la especialización en calcos del portugués puede inducir a "corregir" usos legítimos del inglés en contextos donde la construcción es válida; la model card reporta baja tasa de falsos positivos en negativos difíciles, pero no se documentan evaluaciones exhaustivas de sesgo.
- **Riesgo de alucinación:** como todo modelo generativo de 1,08 B parámetros, puede producir reescrituras no solicitadas o introducir cambios no presentes en la entrada, aunque la configuración recomendada (voraz, sin penalización de repetición) minimiza este riesgo.
- **Contexto y longitud:** la ventana de contexto no está documentada; los ejemplos de uso emplean `n_ctx=1024`, por lo que textos muy largos deberán fragmentarse en oraciones o párrafos.
- **Idiomas:** cobertura oficial de inglés y portugués; no se garantiza el comportamiento en otros idiomas y el objetivo funcional es corregir inglés, no portugués.
- **Licencia:** Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `openbmb/MiniCPM5-1B-Base` antes de integrarlo en producción.
- **Configuración de inferencia:** los motores que aplican por defecto `repetition_penalty=1.1` pueden inducir reescrituras innecesarias; es imprescindible fijar `repetition_penalty=1.0` y `temperature=0.0`.
- **Versión obsoleta:** existe ya la versión Pasqualina 1.2, por lo que conviene evaluar su adopción antes de iniciar nuevos desarrollos sobre la 1.1.
- **Advertencia de seguridad de prompt:** el uso de `trust_remote_code=True` en los ejemplos de la model card implica ejecutar código remoto del repositorio; debe revisarse antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marinarosa/pasqualina-1.1
- Versión cuantizada GGUF: https://huggingface.co/marinarosa/pasqualina-1.1-GGUF
- Versión posterior Pasqualina 1.2: https://huggingface.co/marinarosa/pasqualina-1.2
- GGUF de Pasqualina 1.2: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Predecesor Pasqualina 1.0: https://huggingface.co/marinarosa/pasqualina-1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Código fuente, cuadernos y informes: https://github.com/amphetamarina/pasqualina-1
