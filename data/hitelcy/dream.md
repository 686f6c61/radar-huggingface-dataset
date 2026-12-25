# Hitelcy/DREAM

## Resumen

DREAM es un diseño de arquitectura de lenguaje personalizada desarrollada por Lumen, publicada en abierto el 25 de diciembre de 2026 bajo el identificador Hitelcy/DREAM. Se trata de un modelo base de 500 millones de parámetros que no sigue el esquema transformer convencional: combina 20 bloques de mezcladores de estado con compuertas (gated state-space mixers) y 4 bloques de atención completa con ventana deslizante, lo que reduce el crecimiento de memoria RAM con la longitud de contexto.

La propuesta incluye dos innovaciones destacables: un mecanismo de "niveles de pensamiento" (0 a 4) que el propio modelo elige en cada paso sin interruptor del usuario, y un "adjuster" entrenado conjuntamente que puede redimensionar parámetros y ventana de contexto durante la inferencia mediante propuestas de edición verificadas sobre tokens retenidos. El objetivo declarado de contexto es de 2 millones de tokens.

Es relevante como ejercicio de investigación en abierto sobre arquitecturas híbridas SSM-atención y sobre adaptación dinámica en tiempo de inferencia. Sin embargo, la propia model card indica explícitamente que **nada está entrenado todavía**: no existen checkpoints, tokenizador, trainer, diagrama de arquitectura, evaluación ni el crate Rust del formato propietario. La ficha describe, por tanto, un diseño objetivo, no un modelo utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 20 bloques gated state-space mixers + 4 bloques de atención completa con ventana deslizante (1 cada 6 capas); FFN SwiGLU; 24 bloques; d_model 1.280 |
| Parametros totales | 500 M (objetivo de diseño) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.000.000 de tokens (objetivo; estado fijo + ventana deslizante) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario append-only con registros nombrados, revisiones y checksums (no es .pt; no disponible como safetensors o GGUF) |

## Arquitectura y entrenamiento

DREAM se plantea como una arquitectura híbrida en la que la mayor parte de las capas (20 de 24) son mezcladores de estado con compuertas que mantienen un estado de tamaño fijo para el contexto largo, mientras que 4 capas de atención completa con ventana deslizante, distribuidas una cada 6 capas, aportan recuperación precisa. El embedding es BPE de 50.000 entradas con pesos atados (tied embedding) y el feed-forward usa SwiGLU. Según la model card, la RAM crece lentamente con el contexto en lugar de escalar con toda la ventana.

El entrenamiento previsto parte de FineWeb-Edu, primeros 10.000 millones de tokens de texto web educativo sin pares de instrucción, con predicción del siguiente token. Con 500 M de parámetros y 20 tokens por parámetro se estiman unos 3×10¹⁹ FLOPs, aproximadamente 300 horas de GPU en una configuración Kaggle 2×T4 (unas 10 semanas con la cuota semanal); se menciona una pasada inicial más rápida de 5.000 millones de tokens. El post-entrenamiento se haría sobre un formato de razonamiento y trazas de llamada a herramientas, sin dataset de asistente.

Las piezas diferenciales son los niveles de pensamiento 0-4 (sin interruptor de usuario; niveles 0-2 iteran cómputo, niveles 3-4 pueden además redimensionar parámetros y contexto) y el adjuster entrenado conjuntamente, que propone ediciones sobre pesos nombrados y estructura, un predictor estima el cambio de pérdida, un verificador lo comprueba sobre tokens retenidos y solo se confirman las ediciones que mejoran. El optimizador está escrito en Rust y va indexado por nombres de parámetro. Ninguno de estos componentes tiene código ni checkpoint publicado.

## Capacidades

- Generación de texto por predicción del siguiente token (capacidad objetivo; no verificada por no haber entrenamiento).
- Razonamiento mediante niveles de pensamiento 0 a 4 seleccionados por el modelo en cada paso.
- Uso de herramientas (tool calling) según las trazas previstas para el post-entrenamiento.
- Contexto largo objetivo de 2 millones de tokens con estado fijo y ventana deslizante.
- Auto-adaptación en inferencia: el adjuster puede añadir o ensanchar bloques y redimensionar el estado.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.
- No se documenta soporte de agentes más allá del tool calling previsto.

## Casos de uso

- Investigación en arquitecturas híbridas SSM-atención: el diseño permite experimentar con la proporción 20:4 entre mezcladores de estado y atención para medir el efecto en memoria y calidad de recuperación frente a transformers puros.
- Estudio de adaptación dinámica en inferencia: el adjuster y los niveles de pensamiento son un banco de pruebas para investigar edición de pesos y redimensionado de contexto verificados sobre tokens retenidos.
- Reproducción educativa de un pipeline completo: FineWeb-Edu con 5.000-10.000 millones de tokens y un presupuesto de decenas de horas en T4 encaja en entornos formativos con GPUs modestas.
- Experimentos de contexto largo con bajo consumo de RAM: el estado fijo de los mezcladores permitiría, cuando exista el modelo, procesar ventanas muy largas en hardware con VRAM limitada.
- Investigación sobre trayectorias de razonamiento variables: los niveles 0-4 sin control del usuario permiten estudiar cuándo un modelo decide iterar más cómputo.
- Base para prototipos de agentes con tool calling: las trazas de llamada a herramientas previstas en el post-entrenamiento son el punto de partida para integrar el modelo en flujos de varios pasos.
- No es apto hoy para producción: al no existir pesos entrenados, ningún caso de uso real puede ejecutarse con él.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las evaluaciones no están hechas y que ni siquiera existe un checkpoint entrenado.

## Requisitos de hardware

- VRAM estimada: no disponible. Con 500 M de parámetros y pesos de 16 bits, un cálculo orientativo sería de aproximadamente 1 GB para pesos más el estado de los mezcladores (no cuantificado en la documentación); se trata de una estimación propia, no de un dato publicado.
- GPUs recomendadas: la model card solo menciona la configuración objetivo de entrenamiento, Kaggle 2×T4; no se dan recomendaciones de inferencia.
- Encaje en GPU de consumo: previsiblemente sí para un modelo de 500 M en cuanto existan pesos, pero no está confirmado porque no hay checkpoints ni cuantizaciones.
- Opciones de despliegue: no disponibles. El formato propietario no es compatible de entrada con vLLM, llama.cpp, Ollama ni TGI; requeriría herramientas propias no publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card no nombra modelos de referencia y no hay resultados medidos, así que la comparativa se ofrece solo a nivel de diseño frente a arquitecturas híbridas SSM-atención conocidas en la literatura.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| DREAM (Hitelcy) | 500 M (objetivo) | 2 M (objetivo) | Apache 2.0 | No entrenado, sin checkpoints |
| Mamba (diseño SSM puro) | Variable según variante | No especificado en la info disponible | Apache 2.0 en variantes publicadas | Descargable |
| Jamba (híbrido Mamba-atención, MoE) | No disponible en la info | No disponible en la info | Apache 2.0 según su publicación | Descargable |
| RWKV (híbrido RNNeq-atención) | Variable según variante | No especificado en la info | Apache 2.0 en variantes publicadas | Descargable |

Los datos de los modelos de referencia provienen de conocimiento general y no de la documentación consultada; no se incluyen cifras de rendimiento porque no hay benchmarks de DREAM con los que comparar.

## Limitaciones y advertencias

- No existe modelo entrenado: no hay checkpoint, tokenizador, trainer ni diagrama de arquitectura; la ficha describe una intención de diseño.
- Todo lo relativo a capacidades, contexto efectivo y rendimiento es una hipótesis sin validar.
- No se publican datos de sesgos, alucinación, idiomas ni seguridad.
- No se ha definido un mecanismo de cuantización y no se documenta compatibilidad con formatos estándar (safetensors, GGUF).
- El formato de pesos propietario y el optimizador en Rust requieren código que no está disponible, lo que bloquea cualquier despliegue.
- Aunque la licencia es Apache 2.0 y permite uso comercial, sin pesos descargables la licencia no tiene efecto práctico hoy.
- Los niveles de pensamiento y el adjuster pueden introducir latencia impredecible al modificar parámetros y ventana durante la inferencia; no se ha medido su coste.
- El presupuesto estimado de entrenamiento (300 horas de T4, unas 10 semanas con cuota semanal) sugiere un desarrollo lento y sujeto a limitaciones de disponibilidad de cómputo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hitelcy/DREAM
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
