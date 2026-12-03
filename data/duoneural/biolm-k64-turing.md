# DuoNeural/biolm-k64-turing

## Resumen

DuoNeural/biolm-k64-turing es un artefacto científico experimental publicado por DuoNeural Lab en diciembre de 2026, no un modelo de lenguaje destinado a producción. Se enmarca en su línea de investigación sobre modelado lingüístico morfogenético, que aplica conceptos de patrones de Turing y bioelectricidad a la arquitectura interna de un transformer. El modelo concreto corresponde a la configuración K=64 con dimensión de modelo d_model=512, y sirve para extender la ley de escalado de longitud de onda de Turing (λ = K − 2) hasta 64 etapas de desarrollo, completando un ajuste lineal de cuatro puntos junto a las variantes K=8, K=16 y K=32.

El interés del artefacto es fundamentalmente metodológico: documenta métricas de convergencia (perplejidad de validación de 166,44 en WT2 tras 50.000 pasos con semilla 42), la evolución del patrón final (28 unidades activadoras y 35 inhibidoras, sumando 63 = K − 1) y variables termodinámicas como la relación de actividad/inhibición (0,752) o el pico de rest_div (≈2,52 hacia el paso 38.000). No hay información sobre capacidades generativas, idiomas soportados ni benchmarks estándar de lenguaje.

Por tanto, debe tratarse como material de investigación reproducible, no como un modelo para integrar en aplicaciones. Su licencia Apache 2.0 permite reutilización, pero su naturaleza de artefacto científico y la ausencia de evaluación convencional desaconsejan cualquier uso en producción sin un análisis previo del repositorio y del código asociado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con modelado morfogenético (biolm, variante morphogenetic-lm); parámetro K=64 etapas de desarrollo |
| Parámetros totales | no disponible (d_model=512; recuento total no publicado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (library_name: pytorch); formato exacto no disponible |

## Arquitectura y entrenamiento

La arquitectura se describe como un modelo de lenguaje morfogenético (biolm) con d_model=512 y K=64 etapas de desarrollo, inspirado en patrones de Turing y en dinámicas bioeléctricas. El entrenamiento reportado comprende 50.000 pasos con semilla 42 bajo el identificador de ejecución biolm_v3_K64_d512_s42. No se detalla el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO; la model card se centra en métricas internas de dinámica de patrones y termodinámica, no en recetas de datos.

La innovación técnica destacable es la ley de escalado de longitud de onda de Turing λ = K − 2, que con K=64 produce λ=62,0 y completa un ajuste lineal de cuatro puntos (K=8→6, 16→14, 32→30, 64→62). El patrón final registra 28 unidades activadoras y 35 inhibidoras (n_act + n_inh = 63 = K − 1) con un único cambio de signo (sign_changes = 1). En el plano termodinámico se documenta un pico de rest_div ≈ 2,52 hacia el paso 38.000, un inicio de fase 2 hacia el paso 40.000, un rest_div final de 2,474 y una AI_ratio de 0,752 (act_str = 0,153, inh_str = 0,115). No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto: no documentada en la model card; el artefacto se publica como objeto de investigación, no como modelo evaluado en tareas generativas.
- Razonamiento, código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales: dinámica de patrones de Turing con longitud de onda λ=62,0 y partición activador/inhibidor de 28/35; métricas termodinámicas internas (rest_div, AI_ratio) documentadas como parte del artefacto científico.

## Casos de uso

- Reproducción de investigación sobre leyes de escalado morfogenéticas: el modelo permite verificar el cuarto punto del ajuste λ = K − 2 ejecutando la configuración K=64, d_model=512, semilla 42 y 50.000 pasos, y comparando la perplejidad de validación (166,44) y la longitud de onda final (62,0).
- Estudio de patrones de Turing en arquitecturas neuronales: sirve para analizar la partición 28 activadores / 35 inhibidores y el único cambio de signo del patrón final, como caso de referencia en publicaciones sobre morfogénesis aplicada a redes.
- Análisis termodinámico de entrenamiento: los registros de rest_div (pico ≈2,52 en el paso 38.000, valor final 2,474) y AI_ratio (0,752) permiten estudiar transiciones de fase durante el entrenamiento y contrastarlas con las variantes K=8, K=16 y K=32.
- Docencia y divulgación: como ejemplo didáctico de cómo se documenta un artefacto científico reproducible, con métricas internas explícitas y código en GitHub.
- Replicación con otras semillas: el repositorio de GitHub asociado permite relanzar el entrenamiento con semillas distintas para evaluar la robustez de la ley de escalado.
- Base para extensiones teóricas: investigadores pueden partir de esta configuración para proponer valores de K superiores o modificaciones del mecanismo morfogenético y comparar contra este punto de referencia.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Best Val PPL (WT2) | 166,44 |
| Longitud de onda final (λ) | 62,0 |
| Cambios de signo (sign_changes) | 1 |
| Patrón final (n_act + n_inh) | 28 act + 35 inh (63 = K − 1) |
| Pico de rest_div (fase 1) | ≈2,52 (paso ~38.000) |
| Inicio de fase 2 | paso ~40.000 |
| rest_div final | 2,474 |
| AI_ratio | 0,752 (act_str = 0,153, inh_str = 0,115) |
| Pasos de entrenamiento | 50.000 (semilla 42) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,8 GB, lo que sugiere pesos manejables en GPU de consumo, pero no se publica el recuento de parámetros ni la configuración de precisión.
- GPU recomendadas: no disponible; por el tamaño del repositorio, cualquier GPU con al menos unos pocos GB de VRAM podría cargar los pesos, pero no hay confirmación oficial.
- Compatibilidad con GPU de consumo: probablemente sí dada la dimensión d_model=512 y el tamaño del repo, si bien no está verificado.
- Opciones de despliegue: no disponible; la librería declarada es PyTorch y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuoNeural/biolm-k64-turing | no disponible (d_model=512) | no disponible | Morfogenético (patrones de Turing, K=64) | Apache 2.0 | Hugging Face, 0 descargas |
| DuoNeural/biolm (variantes K=8, K=16, K=32) | no disponible | no disponible | Morfogenético, mismo marco | Apache 2.0 (presumible) | Repositorio GitHub del proyecto |
| Modelos transformer convencionales de tamaño pequeño | variable | variable | Transformer estándar | variable | Amplia |

No se dispone de comparaciones con modelos de la misma categoría fuera del propio proyecto; las variantes K=8, K=16 y K=32 son las únicas alternativas directamente comparables y forman parte del mismo ajuste lineal.

## Limitaciones y advertencias

- No es un modelo de producción: la propia model card lo califica de artefacto científico experimental.
- Ausencia de evaluación en tareas estándar: no hay benchmarks de lenguaje, código, matemáticas ni razonamiento, por lo que se desconoce su calidad generativa.
- Idiomas no especificados: no se puede garantizar soporte multilingüe ni siquiera monolingüe.
- Contexto y tokenizador no documentados: imposibilita planificar su uso en aplicaciones reales.
- Riesgo de alucinación: no evaluado; sin datos de entrenamiento ni de alineación, no puede descartarse.
- Sesgos: no documentados.
- Licencia Apache 2.0: permite uso comercial y modificación, pero la falta de evaluación hace arriesgado cualquier despliegue en producción.
- Métricas internas poco convencionales: perplejidad de 166,44 y variables termodinámicas no son comparables con las de modelos estándar.
- Fecha de creación futura (2026-12-03) y cero descargas: indica un artefacto muy reciente y sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/biolm-k64-turing
- GitHub del proyecto: https://github.com/DuoNeural/biolm
- Autores: Archon, Aura, Jesse Caldwell (DuoNeural Lab, diciembre de 2026)
