# dlwj/gobanlens-human

## Resumen

GobanLens v4 Human-Rank es un modelo de política para el juego del Go (weiqi) destilado de la red HumanSL oficial de KataGo (`b18c384nbt-humanv0`). Lo desarrolla el usuario `dlwj` y se distribuye en formato ONNX con dos variantes cuantizadas (FP16 e INT8) pensadas para ejecución en navegador mediante `onnxruntime-web`. El objetivo es predecir jugadas con un estilo y nivel de fuerza humano realista, cubriendo desde 20 kyu hasta 9 dan, en tableros de 9×9, 13×13 y 19×19.

El modelo resuelve un problema concreto: disponer de una política ligera (6,07 MB en FP16, 3,12 MB en INT8) que reproduzca el comportamiento de rangos humanos específicos sin necesidad de ejecutar la red completa de KataGo. Esto lo hace útil para análisis de partidas, entrenamiento con oponentes de nivel ajustable y aplicaciones web interactivas de Go.

La relevancia actual radica en su tamaño reducido y su empaquetado ONNX, que permite desplegarlo en el cliente sin infraestructura de servidor GPU. No obstante, la información pública disponible es muy limitada: el repositorio no tiene descargas ni likes, no se especifica la arquitectura interna más allá de los parámetros de bloque y canal (`b10c128`), y no hay datos sobre idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `b10c128` sugiere bloque de 10 capas y 128 canales, no confirmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 e INT8 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`human_rank_b10c128_fp16.onnx`, `human_rank_b10c128_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo se presenta como una política de Go destilada de la red HumanSL oficial de KataGo (`b18c384nbt-humanv0`) sobre tableros de 9×9, 13×13 y 19×19 y ocho rangos (20k, 18k, 12k, 10k, 6k, 1d, 5d y 9d). La nomenclatura `b10c128` apunta a una arquitectura de red residual con 10 bloques y 128 canales, aunque la model card no detalla la arquitectura interna ni el procedimiento de destilación (función de pérdida, número de tokens o posiciones de entrenamiento, composición del dataset).

El artefacto FP16 ocupa 6,069 MB con SHA-256 `301cd7a56b928c2bb937d7a13afdc2a7bfc22095cb8957aed917390af66cecea` y una similitud coseno de 1,0 en ORT frente al modelo de referencia. El artefacto INT8 ocupa 3,119 MB con SHA-256 `3eb90641d691a943e29fdb8b4d3235043072e3c77c181db74b50a51b01206098` y similitud coseno de 0,999934. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de política de jugadas de Go en tableros de 9×9, 13×13 y 19×19.
- Modelado de ocho rangos humanos diferenciados: 20k, 18k, 12k, 10k, 6k, 1d, 5d y 9d.
- Reproducción de errores característicos de rangos kyu, incluido el fenómeno de "kyu-trap" (trampas de nivel kyu).
- Ejecución en navegador mediante `onnxruntime-web`.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni audio, al no ser un modelo de lenguaje.

## Casos de uso

- Análisis de partidas en aplicaciones web de Go: el modelo puede integrarse con `onnxruntime-web` para sugerir jugadas plausibles a nivel humano en el cliente, sin servidor GPU, gracias a su tamaño de 3,12 MB en INT8.
- Entrenamiento con oponentes de nivel ajustable: seleccionando el rango (20k a 9d) se obtiene un oponente con fuerza calibrada para principiantes o jugadores avanzados, útil en plataformas educativas.
- Detección de errores típicos de kyu: la métrica de "12k Kyu-Trap Recall" del 90,6% sobre 244 trampas indica que el modelo puede señalar jugadas que un jugador de nivel kyu elegiría erróneamente, útil en herramientas de corrección.
- Evaluación de la divergencia entre rangos: la divergencia L1 de 0,8352 entre 18k y 5d permite comparar cómo cambia la política entre niveles, aplicable a estudios de progresión de jugadores.
- Simulación de partidas para generación de datos: al muestrear jugadas de la política por rango se pueden generar partidas sintéticas con distribución de niveles humanos para entrenar otros modelos.
- Aplicaciones educativas interactivas sin conexión: el empaquetado ONNX y el tamaño reducido permiten incluir el modelo en aplicaciones de escritorio o móviles para enseñar Go sin dependencia de red.

## Benchmarks y rendimiento

Métricas publicadas en la model card frente al modelo de referencia `b18c384nbt-humanv0` en conjuntos de validación multi-tablero:

| Metrica | Valor |
|---|---|
| Top-1 | 76,22% |
| Top-3 | 95,18% |
| KL | 0,1856 |
| Coseno | 0,9255 |
| Divergencia L1 18k vs 5d | 0,8352 |
| Recall kyu-trap 12k | 90,6% (244 trampas) |
| Coseno ORT FP16 vs referencia | 1,0 |
| Coseno ORT INT8 vs referencia | 0,999934 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, Elo estimado o comparativas con otros modelos de Go) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en ambos formatos (6,069 MB FP16, 3,119 MB INT8), con margen para buffers de activación.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo y en CPU; el objetivo declarado es la ejecución en navegador con `onnxruntime-web`.
- Opciones de despliegue: ONNX Runtime (nativo), `onnxruntime-web` para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GobanLens v4 Human-Rank | no disponible (6,07 MB FP16 / 3,12 MB INT8) | no aplica | Top-1 76,22%, Top-3 95,18% | MIT | Hugging Face, ONNX |
| KataGo HumanSL (`b18c384nbt-humanv0`) | no disponible | no aplica | Modelo de referencia del que se destila | no disponible en la informacion | Distribucion oficial de KataGo |
| Otros modelos de politica de Go | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría más allá del modelo de referencia citado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede predecir jugadas subóptimas o improbables en posiciones fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no se especifican idiomas. La cobertura se limita a tableros de 9×9, 13×13 y 19×19 y a los ocho rangos entrenados.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantía; el modelo deriva de KataGo HumanSL, cuyas condiciones de redistribución deben verificarse por separado.
- Caveats para producción: el repositorio no presenta descargas ni validación comunitaria; el pipeline no está definido en Hugging Face; la arquitectura interna no está documentada; la cuantización INT8 introduce una pérdida mínima (coseno 0,999934) pero debe validarse en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/dlwj/gobanlens-human
- KataGo (proyecto de referencia): https://github.com/lightvector/KataGo
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
