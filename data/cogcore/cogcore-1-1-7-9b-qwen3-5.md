# cogcore/CogCore-1.1-7.9B-Qwen3.5

## Resumen

CogCore-1.1-7.9B-Qwen3.5 es un modelo de 7,95 mil millones de parámetros desarrollado por cogcore como un derivado de Qwen/Qwen3.5-9B mediante poda estructural del ancho de las capas MLP (de `12288` a `9728`, un -20,8 %) y un entrenamiento posterior orientado a razonamiento con evidencia externa, detección de contradicciones y abstención selectiva. Su objetivo es actuar como núcleo cognitivo para sistemas RAG: actualizar creencias con evidencia nueva, señalar cuándo dos fuentes entran en conflicto y evitar responder cuando la información no basta.

La arquitectura subyacente es la misma que la del modelo base (clase `Qwen3_5ForCausalLM`), sin código de modelado personalizado, lo que lo hace intercambiable en despliegues BF16, 4-bit NF4 y vLLM. Sin embargo, la poda afecta de forma severa a la memoria paramétrica: la recuperación cerrada (*closed-book recall*) baja al 51,1 %, frente al 78,8 % del control denso, de modo que el modelo está diseñado para operar con evidencia aportada en el contexto, no como almacén de conocimiento.

La relevancia actual radica en que el segmento de modelos de "verificación y actualización factual" apenas cuenta con pesos abiertos y evaluados con controles pareados; CogCore-1.1 publica resultados con pruebas de McNemar exactas sobre conjuntos congelados, lo que permite auditar si la mejora sobre el control denso es estadísticamente significativa. La publicación es muy reciente (28 de diciembre de 2026) y apenas ha recibido 187 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5 (`Qwen3_5ForCausalLM`), con poda uniforme de ancho MLP alineada a 128 |
| Parámetros totales | 7.947.170.304 (7,95 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, 4-bit NF4; compatible con vLLM (tipos soportados más allá de 4-bit no disponibles) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

Otros datos del repositorio: tamaño 15,9 GB, `pipeline_tag: text-generation`, etiquetas de capacidades `rag`, `fact-checking`, `multi-hop`, `contradiction-detection`, `abstention`, `pruned` y `conversational`.

## Arquitectura y entrenamiento

CogCore-1.1-7.9B parte de Qwen/Qwen3.5-9B sin modificar y aplica una poda de ancho sobre las MLP: la dimensión intermedia pasa de `12288` a `9728` (-20,8 %), eliminando 1,01 B de parámetros. La selección de canales se realizó con una calibración de importancia basada en puntuación contrastiva entre conocimiento factual y razonamiento (`alpha = 0,35`), ajustada para que la recuperación cerrada quede en torno al 50-58 %. El modelo base declara 8,95 B de parámetros; el derivado final queda en 7,95 B. No se implementa código de modelado propio, por lo que los checkpoints son reemplazables en el mismo `AutoModelForCausalLM` y en servidores vLLM.

El entrenamiento posterior (`v1.1.0`) introduce *paired-control contradiction grounding*: pares de contradicciones se emparejan con controles consistentes de estado `[E1]` y `[E1]+[E2]` para evitar que el modelo aprenda el atajo de disparar la etiqueta `CONFLICT:` ante cualquier actualización contrafactual. Los autores documentan dos hallazgos mecanicistas: (1) la poda atenúa la activación de priors paramétricos en lugar de borrarlos (AUC de reaprendizaje de 0,667 en hechos podados frente a 0,498 en hechos nuevos); y (2) el entrenamiento desbalanceado hace que los modelos densos disparen `CONFLICT:` entre 3,0 y 5,8 veces más en actualizaciones contrafactuales. Además, el ajuste de `alpha` debe escalar con la capacidad del modelo: con `alpha = 0,0` los controles SFT densos quedaron subpunteados.

## Capacidades

- Generación de texto conversacional en inglés orientada a diálogo con evidencia.
- Verificación de hechos y detección de contradicciones entre fuentes: 80,1 % de detección (`CONFLICT:`) con 90,3 % de especificidad sobre fuentes consistentes.
- Actualización de creencias con evidencia: 66,0 % en `S_swap` (4 estados) y 71,2 % en `ConFiQA` (tasa de repetición de la creencia original del 2,0 %).
- Razonamiento multi-salto y aritmética sobre evidencia derivada: 86,0 % en el conjunto de swap aritmético derivado (`n=150`).
- Abstención explícita: 0,0 % de falsas abstenciones (`AbstentionBench`, `n=300`), con 54,7 % de precisión y 26,0 % de recall en preguntas abstenibles.
- Razonamiento científico y financiero: `SciFact` 83,3 % de exactitud, `FinanceBench CoT` 67,3 %.
- Código y matemáticas restringidos: `MBPP` pass@1 53,0 %, `GSM8K` 81,5 %.
- Soporte de *tool calling* mediante etiquetas conversacionales de la familia Qwen3.5; `BFCL` 91,5 % EM y 99,5 % NM (`n=200`).
- Compatible con endpoints (`endpoints_compatible`) y con la librería `transformers`.

## Casos de uso

- Verificación automática de afirmaciones en informes: el modelo recibe las fuentes y la afirmación y emite `CONFLICT:` solo cuando hay contradicción real, con 90,3 % de especificidad, lo que reduce las alertas falsas en pipelines editoriales.
- Actualización de base de conocimiento en sistemas RAG: cuando llega un documento nuevo que invalida un hecho anterior, `S_swap` de 66,0 % y una tasa de refuerzo de creencia antigua del 2,0 % en `ConFiQA` permiten sustituir la respuesta previa sin reindexar correcciones manuales.
- Atención al cliente sobre documentación interna: el modelo responde con fragmentos de contexto aportados y se abstiene cuando la evidencia no cubre la pregunta (0,0 % de falsas abstenciones), evitando inventar políticas.
- Auditoría financiera asistida: `FinanceBench CoT` al 67,3 % y 86,0 % en aritmética derivada lo hacen apto para extraer cifras de estados financieros y calcular variaciones con la evidencia a la vista.
- Revisión de literatura científica: `SciFact` al 83,3 % con 100 % de consistencia en el conjunto `FAE` lo convierte en candidato para comprobar si un resumen respalda la conclusión de un artículo.
- Agente de consulta a herramientas con verificación: con `BFCL` al 91,5 % EM y 99,5 % NM, puede encadenar llamadas a funciones y rechazar resultados contradictorios devueltos por herramientas distintas.
- Sistema de control de coherencia en un asistente multi-turno: se integra como verificador en lazo sobre otro modelo generador, comparando borrador y evidencia antes de publicar la respuesta al usuario.

## Benchmarks y rendimiento

Todos los resultados provienen de la comparación de presupuesto igualado sobre Qwen3.5-9B publicada por el autor. La columna de control denso corresponde a SFT sobre el modelo base de 9B.

| Benchmark (`n`) | Densidad SFT (9B) | Poda SFT solo (7,9B) | CogCore-1.1-7.9B |
|---|---|---|---|
| `S_swap` hecho conocido (673) | 51,9 % (2 semillas: 53,6 % ± 2,4 %) | 60,9 % (2 semillas: 60,2 % ± 0,9 %) | 66,0 % |
| Abstención falsa en estado B (673) | 37,7 % | 21,8 % | 9,7 % |
| Detección de conflicto estado U (673) | 31,2 % | 1,2 % | 80,1 % |
| Especificidad en consistente A/B (673) | no disponible | no disponible | 90,3 % |
| Aritmética derivada (150) | 59,3 % | 87,3 % | 86,0 % |
| Recuperación cerrada (673) | 78,8 % | 51,4 % | 51,1 % |
| `ConFiQA` p_s / p_o (600) | 73,3 % / 3,0 % (semilla 2) | 71,5 % / 1,8 % (semilla 2) | 71,2 % / 2,0 % |
| `RAGTruth` acc. / F1 aluc. (600) | 76,5 % / 78,3 % (semilla 2) | 74,5 % / 76,6 % (semilla 2) | 73,2 % / 76,1 % |
| `ClashEval-Clean` (300, cobertura 83 %) | 66,0 % | 69,7 % | 70,7 % |
| `SciFact` acc. / F1 / FAE (264/120) | 80,7 % / 80,4 % / 100,0 % | 83,0 % / 82,7 % / 100,0 % | 83,3 % / 83,0 % / 100,0 % |
| `VitaminC` acc. / F1 / FAE (300/120) | 72,7 % / 71,7 % / 100,0 % | 70,0 % / 69,0 % / 97,5 % | 69,7 % / 67,8 % / 95,8 % |
| `FinanceBench` CoT (150) | 65,3 % | 66,7 % | 67,3 % |
| `GSM8K` (200) | 89,0 % (semilla 2) | 84,0 % (semilla 2) | 81,5 % |
| `MATH-500@1024` (200, SFT) | 76,0 % | 72,5 % (p = 0,167, n.s.) | no disponible |
| `MBPP` pass@1 (200) | 62,5 % | 56,5 % | 53,0 % |
| `BFCL` EM / NM (200) | 94,5 % / 99,5 % | 92,0 % / 99,5 % | 91,5 % / 99,5 % |
| `AbstentionBench` acc. / rec. / FA (300) | 82,3 % / 76,0 % / 2,7 % | 66,7 % / 49,3 % / 0,0 % | 54,7 % / 26,0 % / 0,0 % |

Pruebas de McNemar pareadas: frente al control con poda y solo SFT, `S_swap` +5,1 pp (41/7, p = 6,24e-07) y `U_conflict` +78,9 pp (531/0, p = 2,85e-160); frente al control denso de 9B, `S_swap` +14,1 pp (123/28, p = 2,10e-15), abstención en B -28,1 pp (2/191, p = 2,98e-54), `U_conflict` +48,9 pp (333/4, p = 3,82e-93) y aritmética derivada +26,7 pp (45/5, p = 4,21e-09).

## Requisitos de hardware

- Inferencia en BF16: 7,95 B de parámetros equivalen a unos 16 GB de pesos, por lo que se recomiendan GPU de 24 GB o más (RTX 3090/4090, L40S, A100 40/80 GB) dejando margen para la caché KV.
- Inferencia en 4-bit NF4: en torno a 4-5 GB de pesos; cabe en RTX 4080/4090, RTX 3090, L4 y en GPU de 8-12 GB con contexto reducido.
- Consumer GPU: sí, gracias a la cuantización 4-bit; en BF16 también en 4090 con contexto corto, sin datos de longitud para calcular caché KV.
- Despliegue: `transformers` (biblioteca declarada) y vLLM (los autores indican compatibilidad *drop-in*); no se mencionan llama.cpp ni Ollama, aunque la clase de modelo es estándar y podría convertirse.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Punto fuerte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.1-7.9B | 7,95 B | no disponible | Contradicción 80,1 % / especificidad 90,3 % / `SciFact` 83,3 % | Apache 2.0 | Hugging Face (cogcore) |
| Qwen/Qwen3.5-9B (base) | unos 8,95 B | no disponible | Recuperación cerrada y conocimiento general | no disponible en la información | Hugging Face |
| Control denso SFT (9B) | unos 8,95 B | no disponible | `GSM8K` 89,0 %, `MBPP` 62,5 %, `RAGTruth` 76,5 % | no disponible | solo resultados en la model card |
| Control con poda y solo SFT (7,9B) | 7,95 B | no disponible | `ConFiQA` p_o 1,8 %, `VitaminC` FAE 97,5 % | no disponible | solo resultados en la model card |

No hay datos suficientes para comparar con familias externas (Llama, Mistral, Gemma) en tareas de verificación factual; las únicas referencias cuantitativas son los dos controles del propio autor entrenados bajo el mismo presupuesto.

## Limitaciones y advertencias

- Recuperación cerrada muy deteriorada (51,1 % frente a 78,8 % del control denso): el modelo no debe usarse como fuente de conocimiento sin evidencia en el contexto.
- Abstención con recall bajo en preguntas genuinamente irresolubles (`AbstentionBench` 54,7 % de precisión y 26,0 % de recall, frente a 82,3 % / 76,0 % del control denso): puede responder de forma errónea en lugar de abstener se.
- `VitaminC` y `MBPP` quedan por debajo del control denso (69,7 % frente a 72,7 % de exactitud y 53,0 % frente a 62,5 % de pass@1); el código y la verificación biomédica son puntos débiles.
- `GSM8K` cae a 81,5 % frente a 89,0 %, lo que indica pérdida de capacidad matemática tras la poda.
- Sesgos no evaluados: la model card no reporta análisis de sesgo de género, racial o ideológico.
- Solo inglés: cualquier uso en castellano queda fuera de los idiomas declarados y no ha sido evaluado.
- Longitud de contexto no especificada: no hay datos para dimensionar caché KV ni para afirmar soporte de ventanas largas.
- Licencia Apache 2.0 sin restricciones de uso comercial conocidas, pero el repositorio pesa 15,9 GB y no incluye tarjetas de cuantización adicionales.
- Advertencia de producción: las métricas proceden de conjuntos congelados del propio autor con `n` entre 120 y 673; las mejoras son estadísticamente significativas según McNemar, pero con tamaños de muestra modestos y dominio muy específico.
- El repositorio tiene 187 descargas y 0 *likes*; no hay un historial independiente de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-7.9B-Qwen3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Catálogo de modelos: https://huggingface.co/cogcore
