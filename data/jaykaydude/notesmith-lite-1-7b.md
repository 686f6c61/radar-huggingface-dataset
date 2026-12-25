# JayKayDude/Notesmith-Lite-1.7B

## Resumen
Notesmith-Lite-1.7B es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario JayKayDude, especializado en la generacion de notas estructuradas a partir de transcripciones de audio, reuniones y memorandos de voz. El modelo hereda la arquitectura LFM3, un diseno hibrido de 24 capas que combina convolucion, atencion completa y atencion de ventana deslizante (ventana 256), con una ventana de contexto de entrenamiento de hasta 32K tokens y una ventana arquitectonica de hasta 262K.

Se trata de un modelo de 1.728 millones de parametros orientado a inferencia eficiente en dispositivo (on-device) y a despliegues con poca memoria o alto throughput, donde el modelo hermeneutico Notesmith-4B resultaria demasiado lento o pesado. El modelo se entrenaria con los mismos datos y receta que la versione 4B, produciendo notas con un resumen corto, secciones por tema, decisiones y elementos de accion con el formato `Owner: task (deadline)`.

La relevancia actual del modelo reside en su enfoque especifico para transcripciones de audio: frente al modelo base sin ajustar, reduce drastica la tasa de errores, mejora la cobertura de hechos clave y minimiza las afirmaciones inventadas, todo ello manteniendo un tamano que permeti su ejecucion en equipos con Apple silicon o GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3: 24 capas, 13 de convolucion, 6 de atencion completa y 5 de atencion de ventana deslizante (ventana 256) |
| Parametros totales | 1.728.801.536 (aprox. 1,7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Entrenamiento con ejemplos de hasta 32K tokens; la arquitectura admite hasta 262K |
| Tipos de cuantizacion | bf16 safetensors (repo principal), MLX 4-bit DWQ (1,0 GB), GGUF Q4_K_M (1,1 GB) |
| Idiomas soportados | Ingles (principal), espanol (entrenamiento ligero) |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | safetensors (bf16), MLX 4-bit DWQ, GGUF |

## Arquitectura y entrenamiento
El modelo utiliza la arquitectura LFM3 de LiquidAI, una familia de transformers hibridos que reparte capacidades de modelado entre capas de convolucion (13 de 24) y dos tipos de atencion: atencion completa (6 capas) y atencion de ventana deslizante con ventana de 256 tokens (5 capas). Esta combinacion reduce el coste computacional y la memoria frente a un transformer de attencion completa, lo que explica su idoneidad para despliegue en dispositivo y para contextos largos.

El entrenamiento se realizaria en dos fases sobre los mismos datos y receta que Notesmith-4B: una fase de Supervised Fine-Tuning (SFT) seguida de una fase de preferenze tuning (segun la model card). La fase SFT por si sola iguala la cobertura del modelo base sin ajustar (75,4% frente a 75,0%) y reduces las afirmaciones inventadas; la fase de preferencias aprende las ganancias adicionales mostradas en la tabla de rendimiento. El modelo tiene el modo de razonamiento (thinking) desactivado por defecto (`enable_thinking=False`); la plantilla de chat de LFM3 activa el razonamiento por defecto, por lo que es obligatorio desactivarlo en la configuracion de generacion.

## Capacidades
- Generacion de notas estructuradas: resumen corto, secciones tematicas, decisiones y elementos de accion con formato `Owner: task (deadline)`
- Resumen y extraccion de informacion de transcripciones de audio, reuniones, llamadas y memorandos de voz
- Procesamiento de documentos adjuntos (siguiendo una linea `---` y cabeceras `Document "name" contents:`)
- Formats de entrada con un turno de conversacion por linea (`Speaker 1: ...`)
- Multilingue: ingles principal y espanol con entrenamiento ligero
- Inferencia on-device gracias a su tamano reducido y formatos cuantizados
- No incluye capacidades de vision ni audio nativas; el modelo procesa texto
- No soporta tool calling, function calling ni agentes declarados en la model card
- Soporta contextos largos (32K en entrenamiento) para reuniones largas y documentos

## Casos de uso
- **Transcripcion de memorandos de voz**: el modelo genera una nota limpia y casi tan completa como la del 4B (96,6% de hechos clave frente al 97,3% del 4B sin ajustar), ideal para aplicaciones de notas rapidas en movil o escritorio.
- **Resumen de reuniones cortas y llamadas**: extrae decisiones y elementos de accion en formato `Owner: task (deadline)` a partir de transcripciones con speakers diferenciados.
- **Procesamiento local y privado de reuniones**: al ser un modelo de 1,7B que cabe en 4-bit en 1 GB, puede ejecutarse en equipos portatiles sin enviar datos a la nube, lo que encaja en contextos con requisitos de privacidad.
- **Despliegue de alto rendimiento en servidores**: con soporte para llama.cpp y GGUF, permite servir notas con alta concurrencia en hardware modesto, siendo aproximadamente el doble de rapido que el modelo 4B.
- **Flujos de trabajo de documentacion empresarial**: se puede integrar en pipelines que reciben transcripciones de plataformas de videollamada y generan actas estandarizadas automaticamente.
- **Aplicaciones de dictado y productividad personal**: al integrarse en apps de Apple silicon mediante MLX, ofrece generacion de notas en dispositivos M5 y similares con baja latencia.
- **Preprocesamiento de actas para registros de ingenieria**: el formato fijo de salida permite indexar decisiones y acciones en sistemas de gestion.

## Benchmarks y rendimiento

Evaluacion: 60 grabaciones held-out en siete tipos de nota, juzgadas a ciegas por un juez LLM que no sabia que modelo escribio cada nota. Las metricas provienen del GGUF Q4_K_M.

| Metrica | Notesmith-Lite-1.7B | Solo SFT | NeoHorse-1-4B (4B sin ajustar) |
|---|---|---|---|
| Cobertura de hechos clave | 79,7% | 75,3% | 90,0% |
| Errores por nota | 5,42 | 7,02 | 4,20 |
| Errores mayores por nota | 1,72 | 2,20 | 0,88 |
| Afirmaciones inventadas (60 notas) | 28 | 62 | 84 |
| Utilidad (1-5) | 3,40 | 3,08 | 4,15 |
| Posicion media (de 3 modelos) | 2,05 | 2,48 | 1,37 |

En un panel anterior, la fase SFT por si sola igualo la cobertura del modelo LFM3-1.7B sin ajustar (75,4% frente a 75,0%) mientras reducia a la mitad las afirmaciones inventadas. La fase de preferencias aprendio las ganancias adicionales mostradas. La version MLX DWQ mantiene proximidad al modelo completo: divergencia KL respecto a bf16 de 0,53 (frente a 0,70 para 4-bit estandar) y acuerdo top-1 del 70% (frente al 66%).

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16; ~1,0-1,1 GB en 4-bit (MLX DWQ o GGUF Q4_K_M)
- GPU recomendadas: GPUs de consumo con 4-8 GB de VRAM son suficientes en cuantizacion; Apple silicon (M1/M2/M3/M4/M5) mediante MLX
- Cabe en GPU de consumo: si, en RTX 3060/4060 (8 GB) y superiores, y en chips Apple M-series
- Opciones de despliegue: llama.cpp (llama-server con soporte LFM3 desde finales de octubre de 2026), MLX (mlx-lm con soporte LFM3 desde main de 16 de diciembre de 2026, o mlx-swift-lm 3.33.0+), Transformers con `trust_remote_code=True`
- Latencia y throughput: el autor indica que es aproximadamente el doble de rapido que el modelo 4B; no se proporcionan valores absolutos de latencia o tokens por segundo
- Configuracion recomendada de generacion: temperatura 0,1, top-k 50, repetition penalty 1,1, maximo 4096 tokens nuevos, thinking desactivado

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Notesmith-Lite-1.7B | 1,7B | 32K entrenamiento / 262K arquitectura | Cobertura 79,7%, 28 afirmaciones inventadas | LFM Open License v1.0 | HF (bf16, MLX 4-bit, GGUF) |
| Notesmith-4B | no disponible | no disponible | Mejor cobertura en grabaciones largas | no disponible | HF |
| NeoHorse-1-4B (LFM3-4B sin ajustar) | aprox. 4B | no disponible | Cobertura 90,0%, 84 afirmaciones inventadas | no disponible | HF |
| LFM3-1.7B (base) | 1,7B | 32K / 262K | Cobertura 75,0% (antes de SFT) | LFM Open License v1.0 | HF |

## Limitaciones y advertencias
- En grabaciones largas, conversaciones y clases, captura notablemente menos hechos que el modelo 4B; el autor recomienda usar el 4B en esos casos.
- El espanol tiene entrenamiento ligero, por lo que su rendimiento en notas en castellano puede ser inferior al de ingles.
- Riesgo de alucinacion: aunque la tasa de afirmaciones inventadas es menor que la del modelo base (28 frente a 84), sigue existiendo; en produccion conviene revisar las notas generadas.
- La licencia LFM Open License v1.0 impone restricciones de uso comercial; es necesario revisar los terminos completos del archivo LICENSE antes de un despliegue comercial.
- El modo thinking debe desactivarse explicitamente (`enable_thinking=False`), ya que la plantilla de chat de LFM3 lo activa por defecto.
- El repo principal requiere `trust_remote_code=True` e incluye codigo del modelo LFM3.
- La calidad de las notas depende de la calidad de la transcripcion de entrada y del formato de speakers.
- No dispone de tool calling ni capacidades de agentes declaradas; no es adecuado para tareas que requieran esas funciones.
- El modelo no procesa audio directamente; solo texto.

## Enlaces
- Repositorio principal: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B
- Version MLX 4-bit: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-MLX-DWQ-4bit
- Version GGUF: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-GGUF
- Modelo hermano 4B: https://huggingface.co/JayKayDude/Notesmith-4B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Metodologia de metricas: https://huggingface.co/JayKayDude/Notesmith-4B#performance
- Formato de prompt: https://huggingface.co/JayKayDude/Notesmith-4B#prompt-format
