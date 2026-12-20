# jamesarslan/sabi-noema-1.5-Pi-Agent-LoRA

## Resumen

Sabi-Noema 1.5 Pi-Agent v3 LoRA es un adaptador LoRA en formato GGUF de 222,7 MiB desarrollado por James Arslan en diciembre de 2026, pensado para mejorar el despacho de herramientas (tool dispatch) del modelo base sabicap/sabi-noema-1.5. El adaptador se generó combinando tres ejecuciones de entrenamiento en BF16 (101, 202 y 303) mediante QR-SVD en una actualización de rango 16 y alpha 32 que afecta a 496 módulos de texto, y se distribuye como archivo `sabi-noema-1.5-pi-agent-v3-3seed-consensus-r16.gguf`.

Su relevancia radica en que está diseñado específicamente para inferencia local con llama.cpp sobre una GPU RTX 5090, integrado con el agente de codificación Pi. El adaptador debe aplicarse sobre la base Sabi Q4_K_M disponible en el repositorio sabicap/sabi-noema-1.5-GGUF; este repositorio contiene únicamente el adaptador v3, no los pesos completos. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32) sobre el modelo base sabicap/sabi-noema-1.5; 496 módulos de texto modificados |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (adaptador en GGUF; la base recomendada es Q4_K_M) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador de 222,7 MiB); modelo base en GGUF |

## Arquitectura y entrenamiento

El adaptador es una actualización LoRA de rango 16 y alpha 32 aplicada sobre 496 módulos de texto del modelo base sabicap/sabi-noema-1.5. Se construyó combinando tres ejecuciones de entrenamiento en BF16 (identificadas como 101, 202 y 303) mediante QR-SVD, un método de fusión de adaptadores que produce una única actualización de bajo rango a partir de múltiples semillas. El tamaño del repositorio es de 0,2 GB y el archivo resultante es `sabi-noema-1.5-pi-agent-v3-3seed-consensus-r16.gguf`.

El objetivo declarado del entrenamiento es el despacho de herramientas (tool dispatch) para el agente Pi. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card advierte que las evaluaciones son subconjuntos locales y de desarrollo, que los modos reutilizan tareas y que el estudio incluye un fallo de arnés que afecta a seis casos de HumanEval+ y a la selección repetida de modelo.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Despacho de herramientas (tool calling) optimizado mediante el adaptador LoRA.
- Integración con el agente de codificación Pi (Pi coding agent).
- Inferencia local con llama.cpp y llama-server.
- Ejecución de evaluaciones de agente en tres modos de esfuerzo (off, low, high).
- No se declaran capacidades de visión, audio, matemáticas avanzadas ni razonamiento multi-paso más allá de lo que aporte el modelo base.

## Casos de uso

- Agente de codificación local con Pi: el adaptador se aplica sobre la base Sabi Q4_K_M y se sirve con llama-server en loopback, permitiendo que Pi despache herramientas de edición y ejecución de código en la máquina del desarrollador con una RTX 5090.
- Despacho de herramientas en pipelines de CI/CD: al mejorar la precisión de tool calling (352/428 en modo off y 346/428 en modo low frente a 347/428 y 340/428 del stock), el adaptador es adecuado para entornos donde el agente debe invocar herramientas de forma fiable sin salir del equipo.
- Automatización de tareas de desarrollo en estación de trabajo: el recetario `serve.py` con presets (por ejemplo `daily`) permite levantar el servidor y ejecutar una prueba de humo (`smoke`) para validar el flujo antes de usarlo en tareas reales.
- Evaluación comparativa de adaptadores LoRA: el repositorio incluye archivos de auditoría (`items.csv`) y métodos estadísticos, lo que permite reproducir y auditar las diferencias entre stock, v2 y v3 en un conjunto de 428 ítems repetidos.
- Experimentación con fusión de adaptadores: el enfoque QR-SVD sobre tres semillas en BF16 sirve como referencia para investigadores que quieran combinar ejecuciones de entrenamiento en un único adaptador de bajo rango.
- Prototipado de agentes con presupuesto de VRAM reducido: al ser un adaptador de 222,7 MiB sobre una base cuantizada Q4_K_M, permite añadir capacidades de tool dispatch sin duplicar el peso del modelo base.

## Benchmarks y rendimiento

Resultados locales declarados en la model card (subconjuntos de desarrollo, 428 ítems repetidos; los modos reutilizan tareas):

| Prueba local | Stock | v2 | v3 |
|---|---:|---:|---:|
| off | 347/428 | 350/428 | 352/428 |
| low | 340/428 | 344/428 | 346/428 |
| high | — | 388/488 | 387/488 |

- En off y low combinados, v3 gana 32 y pierde 21 frente a stock: neto +11 sobre 856 intentos.
- Pi pasó 20/20 en cada uno de los tres modos.
- En modo high, BFCL subió de 73 a 76 de 90 frente a v2, mientras GPQA bajó de 42 a 39 de 60.
- La propia model card indica que la ganancia en off/low debe tratarse como descriptiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el adaptador ocupa 222,7 MiB y debe sumarse a la base Sabi Q4_K_M.
- GPU recomendada por el autor: RTX 5090 (inferencia local con llama.cpp).
- Compatibilidad con GPU de consumo: el estudio está orientado a RTX 5090; no se declaran otros modelos de GPU.
- Despliegue: llama.cpp / llama-server (bind a loopback) mediante el recetario `recipe/sabi-noema-1.5/serve.py`, con Python 3.11+ y la CLI de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| sabi-noema-1.5-Pi-Agent-LoRA (v3) | Adaptador LoRA GGUF sobre Sabi-Noema 1.5 | No disponible (adaptador 222,7 MiB) | No disponible | 352/428 off, 346/428 low, 387/488 high | Apache 2.0 |
| sabi-noema-1.5-Pi-Agent v2 | Adaptador LoRA previo | No disponible | No disponible | 350/428 off, 344/428 low, 388/488 high | No disponible |
| sabicap/sabi-noema-1.5 (stock) | Modelo base | No disponible | No disponible | 347/428 off, 340/428 low | No disponible |
| Muse-Glimmer-1.5-30B-Pi-Agent-LoRA | Adaptador LoRA de otro modelo base (30B) | 30B (base) | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Este repositorio contiene solo el adaptador v3; es imprescindible descargar la base Sabi Q4_K_M desde sabicap/sabi-noema-1.5-GGUF.
- Las evaluaciones son subconjuntos locales y de desarrollo; los modos reutilizan tareas, por lo que los números no equivalen a benchmarks públicos completos.
- El estudio incluye un fallo de arnés que afecta a seis casos de HumanEval+ y a la selección repetida de modelo.
- La ganancia en off/low (+11 neto sobre 856 intentos) se describe como descriptiva, no concluyente.
- En modo high, GPQA empeora frente a v2 (39/60 frente a 42/60).
- Idioma declarado únicamente inglés; no se declara soporte multilingüe.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- Se recomienda ejecutar el código generado y las herramientas del agente en un espacio de trabajo aislado con permisos limitados.
- El servidor se enlaza a loopback por defecto; no se documenta exposición en red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesarslan/sabi-noema-1.5-Pi-Agent-LoRA
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Base GGUF recomendada (Q4_K_M): https://huggingface.co/sabicap/sabi-noema-1.5-GGUF
- Artículo de investigación: https://jamesarslan.com/rtx-5090-local-agents
- Receta de configuración: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/recipe/sabi-noema-1.5
- Archivos de auditoría: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/results/rtx5090-2026-study/audit
- Resultados por ítem: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/results/rtx5090-2026-study/audit/items.csv
- Métodos estadísticos: https://github.com/jamesarslan/local-ai-coding-setup/tree/master/results/rtx5090-2026-study
- Todas las recetas: https://github.com/jamesarslan/local-ai-coding-setup
- Adaptador relacionado (Muse LoRA): https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA
- GGUF relacionado (Muse): https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-GGUF
