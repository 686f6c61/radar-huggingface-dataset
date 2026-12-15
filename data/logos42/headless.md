# logos42/headless

## Resumen

headless (anteriormente conocido como LMT-twister) es un sistema de aprendizaje continuo de investigación desarrollado por el usuario logos42, construido sobre una arquitectura de modelo de espacio de estados (SSM) combinada con metaaprendizaje basado en optimización (OML) y exploración autónoma de datos. El repositorio incluye tres variantes: LM1 (1,05M parámetros, sistema de aprendizaje continuo autónomo en producción), LM2 (0,71M parámetros, modelo de lenguaje a nivel de carácter sobre wikitext-2) y LM3 (2,26M parámetros, con tokenizador BPE para experimentos entre dominios en inglés, chino y código).

El objetivo principal del proyecto no es competir en rendimiento con modelos de lenguaje a gran escala, sino validar empíricamente mecanismos de aprendizaje continuo: qué técnicas evitan el olvido catastrófico, cómo se logra la adaptación rápida a nuevos dominios y cómo generar tareas de forma autónoma sin etiquetado humano. El autor señala explícitamente que las conclusiones sobre mecanismos son el artefacto principal, no las puntuaciones obtenidas.

Es relevante ahora porque aborda un problema abierto en IA: cómo entrenar modelos que aprendan de forma continua sin degradar el conocimiento previo. El proyecto demuestra, en modelos pequeños y entornos controlados, que el replay (anclaje a nivel de datos) es el único mecanismo eficaz contra el olvido, mientras que OML mejora la eficiencia de adaptación pero no previene el olvido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM (State Space Model) con backbone V31_RLN, cabeza SwiftTD y bucle dual OML |
| Parametros totales | 1,05M (LM1); 0,71M (LM2); 2,26M (LM3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (LM2 usa vocabulario de 607 caracteres; LM3 cubre inglés, chino y código con BPE de 4627 tokens) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

LM1, la variante principal, integra un backbone SSM configurable (d_model, d_state y número de capas ajustables), una cabeza SwiftTD que optimiza el tamaño de paso por característica mediante IDBD en línea sin BPTT, un bucle dual OML con adaptación PLN en el bucle interno y metaactualización en el bucle externo, y un proponente de valor S4 que genera tareas autónomamente a partir de novedad estructural.

El entrenamiento de LM1 se realizó durante 17 rondas y 680 iteraciones con convergencia automática. LM2 se entrenó en streaming sobre tres dominios de wikitext-2 (500 pasos por dominio, 2M caracteres de entrenamiento, 1,1M de validación y 1,3M de prueba). LM3 emplea un tokenizador BPE y experimentos secuenciales inglés → chino → código. El proyecto compara mecanismos como replay, OML, OML2 y división de tasas de aprendizaje, y documenta que el entrenamiento secuencial ingenuo provoca olvido catastrófico (-10,4pp en inglés), mientras que el replay lo mitiga (+5,0pp de media).

## Capacidades

- Generación de texto a nivel de carácter (LM2) y a nivel de subpalabra con BPE (LM3).
- Aprendizaje continuo en streaming sobre texto del mismo dominio con olvido cero demostrado en wikitext-2.
- Adaptación rápida a nuevos dominios mediante OML correcto (clonación del bucle interno).
- Generación autónoma de tareas mediante el proponente de valor S4, sin etiquetado humano.
- Optimización en línea de tasas de aprendizaje por característica mediante SwiftTD (IDBD).
- Experimentos de transferencia entre dominios (inglés, chino y código).
- No dispone de soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación en aprendizaje continuo: el sistema permite reproducir experimentos controlados sobre olvido catastrófico y transferencia entre dominios, usando LM2 y LM3 con wikitext-2 y datos multilingües para validar mecanismos como replay y OML.
- Validación de mecanismos anti-olvido: los scripts `run_lm2_text.py` y `run_lm3_bpe.py --method replay` permiten comparar empíricamente replay frente a entrenamiento secuencial ingenuo en un entorno reproducible.
- Exploración autónoma de tareas: el proponente de valor S4 puede usarse en entornos sintéticos para generar tareas de entrenamiento sin supervisión humana, útil en investigación de metaaprendizaje.
- Prototipado de arquitecturas SSM: el backbone V31_RLN configurable sirve como banco de pruebas para investigar modelos de espacio de estados con distintos tamaños de estado y profundidad.
- Experimentos de tokenización BPE: LM3 permite evaluar el efecto de la tokenización subpalabra en transferencia entre idiomas y código dentro de un mismo marco de aprendizaje continuo.
- Docencia y formación: los modelos de 1 a 2 millones de parámetros y los scripts de reproducción permiten ilustrar conceptos de aprendizaje continuo, metaaprendizaje y olvido catastrófico en entornos con recursos mínimos.
- Referencia metodológica: las conclusiones documentadas sobre replay, OML y tasas de aprendizaje duales pueden citarse como evidencia empírica en el diseño de sistemas de aprendizaje continuo a mayor escala.

## Benchmarks y rendimiento

Resultados de LM1 (sistema de aprendizaje continuo autónomo en producción):

| Metrica | Valor | Pico de la familia | Mejora |
|---|---|---|---|
| Precisión en tareas no vistas | 0,1276 | 0,099 | +29% |
| Precisión estructural c4 | 0,1510 | 0,099 | +53% |
| Olvido | -0,006 | — | negativo (mejora) |
| Transferencia S5 (R16) | 0,1172 | — | migración positiva |

Resultados de LM2 (wikitext-2, streaming de 500 pasos por dominio):

| Dominio | Antes | Despues | Cambio |
|---|---|---|---|
| A (entrenamiento, 2M caracteres) | 0,429 | 0,472 | +4,3pp |
| B (validación, 1,1M caracteres) | 0,478 | 0,488 | +1,0pp |
| C (prueba, 1,3M caracteres) | 0,493 | — | transferencia positiva |

Resultados de LM3 (aprendizaje continuo entre dominios: inglés → chino → código):

| Metodo | Ingles | Chino | Codigo | Media |
|---|---|---|---|---|
| Base (secuencial) | 0,260 | 0,076 | 0,340 | 0,170 |
| Replay | 0,252 | 0,057 | 0,352 | 0,220 |
| OML (doble tasa) | — | — | — | 0,131 |
| OML2 (correcto) | — | — | — | 0,168 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con modelos de 0,71M a 2,26M parámetros en precisión completa, el uso de memoria es inferior a 100 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada para estos tamaños. También es viable la ejecución en CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: el proyecto usa scripts propios de PyTorch (`tests/lm1_inference_demo.py`, `tests/run_lm1_production.py`, `smoke_lm1.py`). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El repositorio ocupa 0,1 GB.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El propio autor indica que estos son resultados de investigación sobre modelos pequeños (1-2M parámetros) y entornos de tareas controlados, y advierte de que las puntuaciones no deben interpretarse como rendimiento de modelos de lenguaje a escala de producción.

## Limitaciones y advertencias

- Los resultados proceden de modelos de 1 a 2 millones de parámetros y mundos de tareas controlados; no son comparables con modelos de lenguaje de producción.
- El entrenamiento secuencial ingenuo entre idiomas provoca olvido catastrófico (-10,4pp en inglés).
- OML no actúa como mecanismo anti-olvido; solo mejora la eficiencia de adaptación.
- La división simple de tasas de aprendizaje (cabeza y cuerpo) no sustituye a OML y falla como mecanismo de adaptación.
- El replay es el único mecanismo anti-olvido validado en este trabajo (+5,0pp de media).
- No hay información sobre sesgos, riesgos de alucinación, cobertura de idiomas ni longitud de contexto.
- Licencia MIT: permite uso comercial, pero el autor recomienda citar las conclusiones sobre mecanismos y los resultados de LM1 si se reutiliza el trabajo.
- El repositorio tiene 0 descargas y 0 likes, y no se documenta pipeline de Hugging Face ni formatos de pesos alternativos a los checkpoints PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logos42/headless
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
