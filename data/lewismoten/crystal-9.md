# lewismoten/crystal-9

## Resumen

Crystal-9 es un experimento de política de movimiento para el juego del tres en raya (3×3) desarrollado por Lewis Moten, diseñado como una prueba de concepto de un modelo de lenguaje de mezcla de expertos (MoE) disperso ejecutable en hardware extremadamente limitado. El modelo implementa embeddings compartidos de token y posición, atención causal multi-cabeza, LayerNorm, un router y nueve expertos de dos capas con enrutamiento top-2, todo ello orientado a su despliegue en un Commodore 64 mediante un runtime 6502 de punto fijo paginado desde disco.

El paquete no es un checkpoint de Transformers, GGUF, llama.cpp ni Ollama: requiere un runtime Python personalizado incluido en el repositorio. Se distribuyen cuatro artefactos aceptados (referencia F32 de 116.365 bytes, dos despliegues INT4 empaquetados de 46.547 y 46.299 bytes, y un despliegue INT3 mixto de 55.489 bytes), todos validados sin errores de política en 294.778 historiales legales no terminales. Es relevante ahora como caso extremo de cuantización de baja precisión (INT4/INT3/INT2) y de inferencia local en hardware retro, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (atención causal multi-cabeza, LayerNorm, router, 9 expertos de 2 capas, top-2 routing) |
| Parametros totales | no disponible (tamaño del artefacto F32: 116.365 bytes) |
| Parametros activos | no disponible (top-2 de 9 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, INT4 empaquetado con escalas FP32, INT4 empaquetado con escalas FP16, INT3 empaquetado con escalas FP32 mixtas, INT2 empaquetado con escalas float8_e4m3fn |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .pt propio (runtime Python personalizado); no compatible con Transformers, GGUF, llama.cpp ni Ollama |

## Arquitectura y entrenamiento

Crystal-9 es un modelo de política de movimiento para tres en raya 3×3 construido desde cero ("clean-room"). Su arquitectura combina embeddings compartidos de token y posición, atención causal multi-cabeza, capas LayerNorm, un router y nueve expertos de dos capas cada uno con enrutamiento top-2, lo que constituye una mezcla de expertos dispersa. El objetivo declarado es conservar todos esos componentes (embeddings, atención, proyecciones, LayerNorm, router y ejecución MoE top-2) en lugar de sustituirlos por una tabla de movimientos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La validación se realizó mediante una puerta exhaustiva: cada uno de los 294.778 historiales legales no terminales debe coincidir con el movimiento minimax bajo el orden de desempate fijo del validador, con 0 fallos de política. El despliegue en Commodore 64 utiliza un runtime 6502 de punto fijo con paginación desde disco y el modelo INT4 original con escalas FP16.

## Capacidades

- Clasificación de texto orientada a la selección de movimiento en tres en raya 3×3 (pipeline declarado: text-classification).
- Ejecución de política de movimiento mediante mezcla de expertos top-2 con atención causal.
- Inferencia local en hardware retro (Commodore 64, emulador VICE) mediante runtime 6502 de punto fijo.
- Modos de juego humano contra IA y IA contra IA en el despliegue C64.
- Representación exacta de la política con cuantización INT2 (investigación, no despliegue compacto).
- No se documentan capacidades de generación de texto general, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en cuantización extrema: el modelo sirve como banco de pruebas reproducible para comparar INT4, INT3 e INT2 con distintas estrategias de escalas (FP32, FP16, float8_e4m3fn) y medir el impacto en la exactitud de la política.
- Validación de runtimes personalizados: los artefactos permiten verificar la corrección de implementaciones de inferencia MoE de baja precisión frente a la referencia F32 inmutable.
- Desarrollo de software retro: el despliegue C64 (Crystal Palace 64) demuestra la viabilidad de ejecutar un modelo neuronal con atención y MoE en un 6502 con paginación desde disco.
- Educación y divulgación: caso práctico para explicar mezcla de expertos, enrutamiento top-2 y cuantización de pesos en un dominio acotado y verificable.
- Pruebas de regresión de política: los 294.778 historiales legales no terminales constituyen un conjunto de validación exhaustivo para detectar regresiones en cambios de runtime o de cuantización.
- Estudio de compromisos tamaño-exactitud: el artefacto INT2 (64.525 bytes) frente al INT4 con escalas FP16 (46.299 bytes) ilustra cómo el almacenamiento de escalas puede dominar el tamaño total.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Fallos de política en 294.778 historiales legales no terminales | 0 (todos los artefactos aceptados) |
| Entradas inválidas/terminales | devuelve `!` |
| Tiempo de partida IA contra IA en navegador (partida 017) | aproximadamente 19:22 (medición manual) |
| Tiempo de partida 018 en navegador | no medido |
| Compatibilidad con hardware físico C64/1541 | no verificada (solo probado en emulador) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto más pequeño ocupa 46.299 bytes, por lo que la huella de memoria es mínima.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU y para Commodore 64 (runtime 6502).
- Cabe en cualquier GPU consumer y en hardware muy limitado; el despliegue de referencia es un Commodore 64 emulado en VICE.
- Opciones de despliegue: runtime Python personalizado incluido en el repositorio; imagen de disco C64 (`.d64`) para VICE. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: partida IA contra IA de aproximadamente 19 minutos y 22 segundos en navegador (medición manual de la partida 017); no hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal-9 | no disponible (116.365 bytes en F32) | no disponible | 0 fallos en 294.778 historiales | Apache-2.0 | Hugging Face, runtime propio |
| Palace-9 (predecesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face, con artefactos GGUF para llama.cpp/Ollama |

No se dispone de otros modelos comparables en la misma categoría (política de tres en raya con MoE y cuantización extrema) en la información proporcionada.

## Limitaciones y advertencias

- Dominio extremadamente acotado: solo tres en raya 3×3; no es un modelo de lenguaje de propósito general.
- No es compatible con Transformers, GGUF, llama.cpp ni Ollama; requiere el runtime Python personalizado incluido.
- El despliegue C64 solo se ha probado en emulador (VICE); la compatibilidad y el rendimiento en Commodore 64 físico o unidad 1541 no están verificados.
- El artefacto INT2, aunque exacto en política, es más grande (64.525 bytes) que el INT4 aceptado (46.299 bytes) por conservar una escala por escalar; no se recomienda como despliegue compacto.
- El artefacto INT3 retiene escalas FP32 mixtas (incluidos tensores de grupo escalar) y no es óptimo en almacenamiento de escalas.
- No existe un modelo completo en FP16; el artefacto con escalas FP16 mantiene los códigos en INT4.
- Idiomas soportados no disponibles; no se documentan sesgos ni riesgo de alucinación en el sentido habitual de modelos generativos.
- Restricciones de licencia: Apache-2.0 para el material del autor; los términos de terceros permanecen intactos (véanse LICENSE y NOTICE).

## Enlaces

- Hugging Face: https://huggingface.co/lewismoten/crystal-9
- Predecesor con GGUF: https://huggingface.co/lewismoten/palace-9
- Guía de despliegue C64: c64/README.md (en el repositorio)
- Imagen de disco C64: c64/crystal-palace-c64-crystal-9-int4-fp16-scales.d64
- Código fuente C64: c64/source/
- Manifiesto de release: release-manifest.json
- Verificación de integridad: SHA256SUMS
