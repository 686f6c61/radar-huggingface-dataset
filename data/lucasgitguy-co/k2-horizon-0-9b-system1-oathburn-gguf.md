# Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-GGUF

## Resumen

K2-Horizon-0.9B-System1-oathburn-GGUF es la distribucion en formato GGUF del modelo K2-Horizon-0.9B-System1-oathburn, un modelo de lenguaje de 0,9B parametros (~1.078 millones de parametros segun metadatos del Hub) desarrollado por Lucasgitguy-co. Se trata de un fine-tune de K2-Horizon-0.9B-System1 al que se le han eliminado los rechazos (refusals) mediante la herramienta Oathburn, de Oathbreaker-AI, lo que lo convierte en un modelo "abliterated" o sin censura.

La relevancia de esta ficha radica en que ofrece una version cuantizada y lista para ejecutar en local con llama.cpp u Ollama, con dos niveles de cuantizacion (Q4_K_M y Q8_0) que permiten desplegar el modelo en hardware muy modesto. El modelo esta etiquetado como "system-1" y "no-thinking", es decir, disenado para respuestas directas sin modo de razonamiento explicito, y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalles no publicados) |
| Parametros totales | 1.078.285.824 (~0,9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (0,67 GB) y Q8_0 (1,15 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (convertido desde bf16) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base K2-Horizon-0.9B-System1 en la informacion proporcionada. Los tags indican que es un modelo "system-1" y "no-thinking", lo que sugiere un diseno orientado a generacion directa sin cadenas de razonamiento explicitas ni etiquetas think.

El proceso de creacion de esta version GGUF consistio en la conversion desde bf16 mediante `convert_hf_to_gguf.py` de llama.cpp (commit `ad9d9e8`) y la cuantizacion con `llama-quantize` (Homebrew llama.cpp 1.2.0), sin matriz de importancia (importance matrix). El autor indica que solo probo el archivo Q4_K_M en `llama-cli` con dos prompts (una pregunta simple y lock picking); los datos de rechazo y GSM8K mencionados corresponden al modelo bf16 original, no a estas cuantizaciones. El modelo original fue modificado con Oathburn para eliminar rechazos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo "system-1" / "no-thinking": respuestas directas sin razonamiento explicito.
- Modelo "abliterated" / "uncensored": rechazos eliminados mediante Oathburn.
- Soporte de conversacion multi-turno (tag "conversational").
- Compatible con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de tool calling, agentes, vision, audio ni matematicas avanzadas en la informacion disponible.

## Casos de uso

- Ejecucion local en equipos de bajos recursos: con 0,67 GB en Q4_K_M, el modelo cabe en cualquier portatil moderno y puede ejecutarse con llama.cpp u Ollama sin GPU dedicada, util para prototipado offline.
- Generacion de texto en ingles para tareas creativas sin restricciones de contenido: el proceso de abliteration elimina los rechazos, adecuado para investigacion sobre seguridad de modelos o generacion de ficcion sin filtros.
- Chat conversacional ligero en aplicaciones embebidas: su tamano reducido permite integrarlo en herramientas de escritorio o scripts CLI para asistencia basica en ingles.
- Evaluacion comparativa de tecnicas de abliteration: investigadores pueden usar esta version GGUF para medir el impacto de Oathburn en calidad y tasas de rechazo frente al modelo base.
- Pruebas de cuantizacion: la disponibilidad de Q4_K_M y Q8_0 permite comparar degradacion de calidad entre niveles de cuantizacion en un modelo pequeno.
- Generacion de codigo o texto tecnico en ingles como asistente de bajo coste: aunque no hay benchmarks de codigo publicados, el modelo puede usarse para completar fragmentos o generar texto tecnico en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta version GGUF. La model card menciona numeros de rechazo y GSM8K para el modelo bf16 original, pero no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,7 GB en Q4_K_M y ~1,2 GB en Q8_0 (mas overhead de contexto).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-System1-oathburn-GGUF | ~0,9B | no disponible | apache-2.0 | GGUF | Abliterated, solo ingles |
| K2-Horizon-0.9B-System1 (base) | ~0,9B | no disponible | apache-2.0 | bf16 | Modelo original con rechazos |
| K2-Horizon-0.9B-System1-oathburn | ~0,9B | no disponible | apache-2.0 | bf16 | Version abliterated sin cuantizar |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La longitud de contexto no esta publicada, lo que dificulta planificar aplicaciones con ventanas largas.
- El proceso de abliteration elimina rechazos, lo que puede aumentar el riesgo de generar contenido danino o inapropiado; no es adecuado para despliegues en produccion orientados al publico sin moderacion adicional.
- Los benchmarks de calidad (GSM8K, rechazos) corresponden al modelo bf16, no a las cuantizaciones GGUF; el autor solo probo Q4_K_M con dos prompts.
- La cuantizacion se realizo sin matriz de importancia, lo que puede degradar mas la calidad que una cuantizacion con imatrix.
- Riesgo de alucinacion inherente a modelos de 0,9B parametros; no se han publicado evaluaciones de fidelidad.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado por un modelo sin censura requiere revision legal y etica.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn-GGUF
- Modelo original abliterated: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-oathburn
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Herramienta Oathburn: https://github.com/Oathbreaker-AI/oathburn
