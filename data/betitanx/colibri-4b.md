# betitanx/Colibri-4B

## Resumen

Colibri-4B es un adaptador PEFT (LoRA) publicado por el usuario betitanx sobre el backbone Qwen/Qwen3.5-4B, concebido como modelo de decisión ("decision model") para la competición White Circle. No es un modelo generativo de propósito general: recibe un estado, una instrucción y un conjunto de opciones con nombre, y devuelve una distribución de probabilidad sobre esas opciones. El adaptador y una cabeza de decisión entrenada denominada Clef puntúan conjuntamente las opciones, y ambos ficheros de pesos son necesarios para la inferencia.

El modelo se ha post-entrenado con el framework Halo, que el autor asocia a la etiqueta "halo", partiendo de la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` del backbone Qwen3.5-4B. La variante publicada, R07-C5 B, es una continuación entrenada sobre 3.072 decisiones emparejadas en inglés y portugués de Brasil durante 48 actualizaciones del checkpoint C5. El repositorio ocupa 0,2 GB, lo que confirma que contiene únicamente los pesos del adaptador y la cabeza, no el modelo completo.

Su relevancia es acotada pero específica: propone un formato de salida probabilístico sobre opciones discretas (campos `choice`, `boolean` o `noul`) en lugar de generación de texto libre, lo que encaja en pipelines de enrutamiento, clasificación con abstención y toma de decisiones automatizada. La licencia Apache 2.0 y el soporte bilingüe inglés-portugués de Brasil son sus principales atractivos para experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder Qwen3.5-4B, con cabeza de decisión Clef |
| Parametros totales | No disponible (el backbone Qwen3.5-4B tiene 4B; el adaptador y la cabeza no declaran recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen3.5-4B, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) y portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) más ficheros de la cabeza de decisión; requiere el backbone Qwen3.5-4B por separado |

## Arquitectura y entrenamiento

La arquitectura combina un backbone transformer decoder Qwen3.5-4B congelado con un adaptador LoRA y una cabeza de decisión Clef entrenada de forma conjunta. La inferencia puntúa cada opción nombrada y produce una distribución de probabilidad normalizada sobre ellas; para campos booleanos devuelve la probabilidad de verdadero. El paquete incluye `release.json`, que identifica los ficheros exactos del adaptador, el backbone y la evaluación, además de un `SHA256SUMS` para verificar la integridad de todos los ficheros empaquetados.

El entrenamiento se realizó en dos fases documentadas. C5 partió de R07-C4 y añadió 7.120.530 tokens; la continuación B se entrenó sobre 3.072 decisiones emparejadas en inglés y portugués de Brasil durante 48 actualizaciones, con 1.174.608 tokens nativos en esa etapa y 514.173.719 tokens a lo largo del linaje seleccionado. La selección de checkpoints se hizo con casos de desarrollo. No se documentan técnicas de RLHF o DPO, ni detalles sobre decodificación especulativa o atención lineal; el entorno de referencia es la imagen `public.ecr.aws/whitecircle/halo:blackwell-1.3.0` con Python 3.12.

## Capacidades

- Clasificación y decisión sobre opciones discretas: devuelve la clave seleccionada, la confianza y las probabilidades por opción.
- Decisión booleana: retorna la probabilidad de verdadero para campos de tipo `boolean`.
- Manejo del campo `noul` para casos sin opción válida, según la model card.
- Evaluación de pares de evidencia cambiante: capacidad de responder correctamente a ambas variantes de un mismo escenario cuando la evidencia se modifica.
- Bilingüe inglés y portugués de Brasil, con escenarios subyacentes compartidos entre ambos idiomas.
- Inferencia en GPU CUDA o CPU (prueba de humo), con lectura de entrada desde fichero JSON o desde la entrada estándar.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de peticiones en sistemas de atención al cliente: dado un estado de conversación, una instrucción y opciones como "facturación", "soporte técnico" o "baja", el modelo devuelve la distribución de probabilidad y permite aplicar umbrales de confianza antes de derivar.
- Clasificación con abstención: el campo `noul` y las probabilidades por opción permiten rechazar decisiones de baja confianza en lugar de forzar una etiqueta, útil en triaje documental.
- Verificación de afirmaciones en inglés y portugués de Brasil: el modelo responde a pares de escenarios con evidencia cambiante, lo que encaja en pipelines de control de consistencia de respuestas.
- Moderación binaria de contenido: para campos booleanos devuelve la probabilidad de verdadero, aprovechable como señal calibrable en un filtro previo a revisión humana.
- Evaluación A/B de políticas de decisión: al devolver distribuciones completas sobre opciones, permite comparar el comportamiento del modelo frente a reglas heurísticas en conjuntos de casos de desarrollo.
- Investigación en modelos de decisión: el paquete incluye ejemplo de inferencia (`decide.py`), `release.json` y sumas de verificación, lo que facilita reproducir la evaluación en un entorno controlado.
- Automatización de decisiones en portugués de Brasil: el ejemplo incluido usa ese idioma, por lo que sirve como base para prototipos localizados en ese mercado.

## Benchmarks y rendimiento

| Evaluacion | Colibri-4B (B) | Referencia | Diferencia |
|---|---|---|---|
| Pares de evidencia cambiante, desarrollo (192 pares) | 134 correctos | A: 120; C5: 42 | No disponible |
| Pares de evidencia cambiante, held-out (192 pares) | 140 correctos | Nadia 1.5 Large: 30 | +44,27 a +69,79 pp (IC 95% pareado) |
| Retención histórica, 15 benchmarks (media) | 75,22% | Nadia: 73,94% | +1,27 pp (IC 95% pareado −1,82 a +4,29) |
| Retención histórica, votos individuales | 986/1.237 | Nadia: 993/1.237 | −7 aciertos |
| Decision Index Public 0.3 | No disponible para B | No disponible | No disponible |

En el conjunto held-out, 68 de 96 pares fueron en inglés y 72 de 96 en portugués de Brasil; ambos idiomas comparten escenarios subyacentes. En retención histórica, B ganó siete benchmarks, empató uno y perdió siete. Las evaluaciones se ejecutaron en un Apple M4; las cifras previas en RTX corresponden a R07-C4 y a otros pesos.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; al requerir el backbone Qwen3.5-4B completo más el adaptador y la cabeza, el consumo se aproxima al de un modelo de 4B en la precisión elegida.
- GPU recomendadas: el entorno de referencia es una imagen con soporte Blackwell (`halo:blackwell-1.3.0`), lo que apunta a GPUs de la generación RTX 50 o数据中心 equivalentes; no se especifican modelos concretos.
- GPU de consumo: no confirmado; un backbone de 4B en cuantización de 8 o 4 bits es plausible en GPUs de consumo con suficiente VRAM, pero el paquete solo distribuye pesos safetensors del adaptador y no variantes cuantizadas.
- Despliegue: el flujo documentado es `python decide.py` con `--device cuda` o `--device cpu`, más `--base-dir` para reutilizar una copia local del backbone. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación se realizó en un Apple M4, sin métricas de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Colibri-4B (B) | Adaptador sobre backbone de 4B | No disponible | Decisión probabilística sobre opciones | Apache 2.0 | Hugging Face (adaptador y cabeza) |
| Nadia 1.5 Large | No disponible | No disponible | Modelo de decisión comparable | No disponible | Referenciado en la model card |
| R07-C4 | No disponible | No disponible | Checkpoint previo del mismo linaje | No disponible | No disponible |
| Qwen3.5-4B | 4B | No disponible en esta ficha | Generación de texto de propósito general | No disponible en esta ficha | Hugging Face (backbone) |

La comparación cuantitativa disponible se limita a Nadia 1.5 Large: Colibri-4B supera a Nadia en los pares de evidencia cambiante held-out (140 frente a 30 de 192) y en la media de retención histórica (75,22% frente a 73,94%), pero pierde por siete aciertos en votos individuales (986 frente a 993 de 1.237). No hay datos públicos de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguno de los modelos comparados en la información disponible.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no produce texto libre ni código; su salida es una distribución sobre opciones predefinidas.
- Cobertura lingüística limitada a inglés y portugués de Brasil; no se declaran otros idiomas.
- Las probabilidades son salidas nativas sin calibración declarada; la fiabilidad en un umbral de confianza concreto depende de la tarea y del idioma.
- El benchmark y el comando de inferencia incluido cubren únicamente decisiones de texto.
- Sin puntuación completa en Decision Index Public 0.3 para esta variante.
- El repositorio solo contiene el adaptador y la cabeza (0,2 GB); es imprescindible descargar el backbone Qwen3.5-4B en la revisión exacta indicada.
- Sin datos publicados de sesgos, tasas de alucinación ni comportamiento fuera de distribución.
- El modelo se publicó en el contexto de una competición concreta (White Circle); su generalización a dominios ajenos no está validada.
- La licencia Apache 2.0 permite uso comercial, pero las atribuciones y licencias de los componentes acompañan a los pesos y deben revisarse por separado.
- No se documentan variantes cuantizadas ni soporte para servidores de inferencia de alto rendimiento, lo que limita su despliegue en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/betitanx/Colibri-4B
- Backbone Qwen3.5-4B (revisión usada): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Repositorio de la competición: https://github.com/betitanx/halo/tree/codex/colibri-release/competition
