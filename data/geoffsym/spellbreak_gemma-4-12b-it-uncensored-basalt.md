# geoffsym/spellbreak_gemma-4-12B-it-uncensored-basalt

## Resumen

`geoffsym/spellbreak_gemma-4-12B-it-uncensored-basalt` es un pack de pesos cuantizados para el motor de inferencia Basalt, derivado de `spellbreak/gemma-4-12B-it-uncensored`, un fine-tune sin censura de `google/gemma-4-12B-it`. El pack aplica cuantizacion NVFP4 en las capas MLP (W4A4 sobre tensor cores FP4) y FP8 en atencion y cabeza de salida, e incluye un drafter (`google/gemma-4-12B-it-assistant`) para decodificacion especulativa.

La relevancia de este artefacto no reside en el modelo base, sino en el formato: es un empaquetado optimizado para hardware NVIDIA Blackwell (`sm_120`) que permite servir un modelo de 12B con contexto de hasta 262.144 tokens en una GPU consumer de 16 GB, con una tasa de decodificacion de 80,7 t/s segun las mediciones del autor. Es un pack text-only: no incluye el embedder unificado de vision y audio del modelo original de Google.

El repo ocupa 10,7 GB y contiene un unico fichero `.basalt` de 9,94 GiB. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, detalles de capas no disponibles) |
| Parametros totales | 12B (segun el identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun configuracion de ejemplo del autor) |
| Tipos de cuantizacion | NVFP4 en capas MLP (W4A4, tensor cores FP4); FP8 en atencion y cabeza; KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 12B parametros de la familia Gemma 4 de Google, en su variante instruct (`-it`), sobre el que `spellbreak` aplico un fine-tune sin censura. La model card del pack no documenta el proceso de entrenamiento del fine-tune: no se indica numero de tokens, composicion del dataset, ni si se empleo RLHF, DPO u otra tecnica de alineamiento. Tampoco se detalla la arquitectura interna del transformer (numero de capas, dimensiones, tipo de atencion).

La innovacion tecnica del pack es la cuantizacion mixta: las capas MLP se convierten a NVFP4 (4 bits de peso y 4 bits de activacion sobre tensor cores FP4), mientras que la atencion y la cabeza de salida permanecen en FP8. Ademas, el pack incorpora un drafter (`google/gemma-4-12B-it-assistant`) que habilita decodificacion especulativa, con una tasa de aceptacion de borradores del 47,2% segun las mediciones del autor. El motor Basalt requiere la version 0.6.0 o superior y hardware NVIDIA Blackwell (`sm_120`).

## Capacidades

- Generacion de texto en modo instruct, heredada de Gemma 4 12B-it.
- Razonamiento y matematicas: capacidades del modelo base, no verificadas en este pack.
- Generacion de codigo: capacidades del modelo base, no verificadas en este pack.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Vision y audio: no soportados en este pack (text-only; el embedder unificado no esta incluido).
- Modo de razonamiento extendido: no documentado.
- Contexto largo: hasta 262.144 tokens con KV cache en FP8.
- Decodificacion especulativa mediante drafter integrado.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a la ventana de 262.144 tokens, lo que permite incluir manuales de producto o historial de tickets completos en el prompt sin truncar.
- Analisis de documentos largos: resumen, extraccion de entidades y preguntas sobre contratos, informes o expedientes de decenas o cientos de miles de tokens en una sola pasada, con KV cache FP8 para contener el consumo de VRAM.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD como asistente de revision o generacion de tests, siempre que se valide el comportamiento del fine-tune sin censura en el dominio concreto.
- Despliegue en estaciones de trabajo con GPU consumer: el pack cabe en una RTX 5060 Ti de 16 GB con 10 GiB de VRAM a contexto completo, lo que habilita prototipos y demos locales sin infraestructura de datacenter.
- Investigacion sobre fine-tunes sin censura: permite evaluar el efecto del fine-tune de `spellbreak` frente al Gemma 4 original en tareas de seguridad, sesgo y refusal, con un coste de inferencia reducido.
- Procesamiento por lotes de texto a gran escala: con 4.929,8 t/s de prefill y 80,7 t/s de decodificacion en una GPU de 16 GB, es viable procesar volumenes moderados de documentos en local.
- Asistentes de escritorio o herramientas de linea de comandos: el formato `.basalt` y el requisito de Blackwell limitan el despliegue a equipos con GPU RTX 50xx o superiores, pero permite asistentes locales con contexto muy largo.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia del pack (no benchmarks de calidad del modelo) en una RTX 5060 Ti de 16 GB con 64 GB de DDR4, usando Basalt `0.10.0.253.ge77f16cd9`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de draft | VRAM (GiB) | RAM (GiB) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 262.144 | `fp8` | 2.048 | 4.929,8 | 80,7 | 47,2% | 10,00 | 3,97 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,00 GiB a contexto completo de 262.144 tokens con KV FP8, segun la medicion del autor; el fichero de pesos ocupa 9,94 GiB.
- RAM del sistema: 3,97 GiB adicionales en la configuracion medida.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`), es decir, RTX 50xx o superiores. El autor valida en RTX 5060 Ti de 16 GB.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB y modelos superiores de la generacion Blackwell. No es compatible con Ampere, Ada ni generaciones anteriores por el requisito de tensor cores FP4.
- Opciones de despliegue: exclusivamente el motor Basalt (version 0.6.0 o superior), mediante `basalt-inference serve`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no se distribuyen pesos en safetensors ni GGUF.
- Latencia y throughput: 4.929,8 t/s de prefill y 80,7 t/s de decodificacion con decodificacion especulativa a contexto completo en RTX 5060 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| `geoffsym/spellbreak_gemma-4-12B-it-uncensored-basalt` | 12B | 262.144 | `.basalt` (NVFP4/FP8) | NVIDIA Blackwell | Apache 2.0 |
| `spellbreak/gemma-4-12B-it-uncensored` | 12B | no disponible | safetensors (modelo base del pack) | GPU general | Apache 2.0 |
| `google/gemma-4-12B-it` | 12B | no disponible | safetensors | GPU general | Apache 2.0 |
| `google/gemma-4-12B-it-assistant` | no disponible | no disponible | no disponible | GPU general | Apache 2.0 |

La comparativa de rendimiento frente a los modelos anteriores no esta disponible: el autor solo publica metricas de inferencia del pack, no de calidad. La ventaja diferencial del pack es el consumo de VRAM (10 GiB a 262.144 tokens) y el throughput, a cambio de quedar atado al motor Basalt y a hardware Blackwell.

## Limitaciones y advertencias

- Fine-tune sin censura: el modelo base del pack ha sido modificado para eliminar mecanismos de refusal, lo que incrementa el riesgo de generar contenido danino o inapropiado. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el fine-tune sin censura puede reducir la tendencia a rechazar peticiones, pero no hay datos sobre su efecto en la precision factual.
- Idiomas no documentados: el campo de idiomas del repo esta vacio; no se puede asumir soporte multilingue sin evaluacion previa.
- Sin vision ni audio: el pack omite el embedder unificado de Gemma 4; cualquier caso de uso multimodal fallara.
- Dependencia de hardware: requiere NVIDIA Blackwell (`sm_120`); no funciona en A100, H100, RTX 4090 ni generaciones anteriores.
- Dependencia de software: solo se puede servir con Basalt 0.6.0 o superior; no hay pesos en safetensors ni GGUF para otros motores.
- Licencia: Apache 2.0 permite uso comercial, pero el fine-tune sin censura traslada al usuario la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo.
- Adopcion muy baja: 102 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- Fecha de creacion futura en los metadatos (2026-12-21): conviene verificar la procedencia y la integridad del fichero (SHA-256 publicado: `bb7cdefc3fe4edae250bac2f3b22fed76b891d7253d8151194461bab35076d03`).

## Enlaces

- Repo del pack: https://huggingface.co/geoffsym/spellbreak_gemma-4-12B-it-uncensored-basalt
- Modelo base del pack: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Drafter: https://huggingface.co/google/gemma-4-12B-it-assistant
- Pack de referencia del autor del motor: https://huggingface.co/jesdga/Gemma-4-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
