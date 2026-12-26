# kontitu/rhetorical-moves-modernbert-large

## Resumen

`kontitu/rhetorical-moves-modernbert-large` es un clasificador de texto basado en `answerdotai/ModernBERT-large` que asigna a cada frase un rol retórico principal (9 clases mutuamente excluyentes, con `other` en el índice 8) y ocho marcas discursivas binarias independientes (`hedged`, `cites_source`, `quantified`, `evaluative`, `comparative_or_contrastive`, `causal_or_explanatory`, `signposting_or_metadiscourse` y `states_own_conclusion`). Lo desarrolla el usuario de Hugging Face `kontitu` y está orientado al análisis del discurso en escritura científica.

El modelo emplea una cabeza de 9 salidas con contexto de sección y un módulo `HybridSpanPool` que concatena `[mean_pool; attn_pool; sep_pool]`. Además de la etiqueta principal, devuelve una bandera `accepted` calibrada para predicción selectiva, lo que permite descartar frases de baja confianza en lugar de forzar una clase.

Su relevancia es metodológica: demuestra un flujo de etiquetado totalmente abierto y reproducible, pero con una advertencia explícita relevante, ya que las etiquetas de entrenamiento y evaluación proceden del consenso de dos LLM locales (`gemma-26b` y `qwen3.8-27b-hq`) y no de anotación humana experta (`expert_count = 0`). Los pesos suman 401.097.746 parámetros y el repositorio ocupa 3,2 GB, con artefactos en `safetensors` y `onnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large con cabeza de clasificación multi-salida y `HybridSpanPool` (`[mean_pool; attn_pool; sep_pool]`) |
| Parametros totales | 401.097.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens, con troceado automático por párrafos en secciones más largas |
| Tipos de cuantizacion | no disponible (se distribuyen pesos `safetensors` y artefactos `onnx`; no se documentan variantes cuantizadas concretas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `gemma-terms-and-apache-2.0` (código y backbone Apache-2.0; sujeta además a los Gemma Terms of Use) |
| Formato de pesos | `safetensors`, `onnx` |

## Arquitectura y entrenamiento

El modelo parte del backbone `answerdotai/ModernBERT-large` y añade una cabeza con 9 salidas: una clasificación primaria de rol retórico sobre 9 clases mutuamente excluyentes (con `other` en el índice 8) y 8 salidas binarias independientes para las marcas discursivas. El pooling se realiza mediante `HybridSpanPool`, que concatena pooling por media, pooling atencional y pooling sobre el token separador. El modelo recibe además un `heading` de sección como contexto, de modo que la clasificación de cada frase depende del encabezado de la sección donde aparece.

El entrenamiento utiliza 80 documentos públicos de licencia abierta, con evaluación en 40 documentos completamente disjuntos (3360 frases) procedentes de arXiv (CC BY 4.0 / CC BY-SA 4.0) y de Project Gutenberg (dominio público). No se emplearon documentos privados ni identificadores personales. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. La innovación principal es la doble salida (rol + marcas) con calibración por temperatura (`T_role = 0.8872`) y umbrales por marca, lo que habilita predicción selectiva con puntos de operación predefinidos (`strict_5pct` con `tau = 0.8871` y `balanced_10pct` con `tau = 0.6903`).

## Capacidades

- Clasificación por frase de rol retórico principal en 9 clases mutuamente excluyentes.
- Detección de 8 marcas discursivas binarias: `hedged`, `cites_source`, `quantified`, `evaluative`, `comparative_or_contrastive`, `causal_or_explanatory`, `signposting_or_metadiscourse` y `states_own_conclusion`.
- Condicionamiento al encabezado de sección (`heading`) para el análisis contextual del discurso.
- Predicción selectiva con bandera `accepted` calibrada y puntos de operación `strict_5pct` y `balanced_10pct`.
- Entrada flexible: `str` con segmentación automática en párrafos y frases, `list[str]` (párrafo de frases) o `list[list[str]]` (párrafos de frases).
- Troceado automático de secciones mayores de 4096 tokens respetando fronteras de párrafo.
- Inferencia en CPU sin PyTorch mediante `tokenizers`, `numpy` y `onnxruntime` con el script `onnx_inference.py` incluido en el repositorio.
- Modelo estrictamente descriptivo y no directivo: no emite juicios de calidad, calificaciones de documentos ni instrucciones de edición.

## Casos de uso

- Análisis de literatura científica masiva: clasificar frase a frase un corpus de artículos de arXiv para cuantificar qué proporción de cada sección es evidencial (`cites_source`, `quantified`) frente a interpretativa (`evaluative`, `states_own_conclusion`), con predicción selectiva para descartar frases ambiguas y medir el error esperado.
- Revisión editorial asistida de manuscritos propios: detectar secciones en las que faltan `cites_source` o `quantified` y marcar visualmente el resultado en el margen de un PDF, como en la demo interactiva del autor; el modelo describe la estructura del discurso, no dicta correcciones.
- Investigación en lingüística de corpus y análisis del discurso: obtener etiquetas reproducibles y calibradas (ECE de 0,0183) para estudios comparativos entre secciones (`Methods` frente a `Discussion`) sin coste de anotación humana.
- Construcción de datasets de discurso a escala: usar los 9 roles y las 8 marcas como preetiquetado para una fase posterior de anotación humana, filtrando por umbral (`strict_5pct`, cobertura del 56,90 %, error del 4,08 %) para reducir el volumen de revisión.
- Extracción de afirmaciones con evidencia: combinar `cites_source`, `quantified`, `hedged` y `states_own_conclusion` para segmentar frases candidatas a claims, con la ventaja de que la salida es calibrada y permite decidir honestamente entre cobertura y error.
- Integración en herramientas de escritura y previsualización: el modelo se ejecuta en CPU con `onnxruntime` y sin PyTorch, lo que permite embarcar el análisis discursivo en clientes de escritorio, editores web o pipelines de CI sin GPU.
- Estudio de documentación histórica y libros de dominio público: el split de evaluación incluye Project Gutenberg, de modo que sirve para comparar la estructura discursiva de prosa científica moderna frente a textos de dominio público, aunque con rendimiento menor (kappa de 0,7027) que en arXiv (0,8151).

## Benchmarks y rendimiento

Evaluación en split disjunto de 40 documentos públicos fuera de dominio, con intervalos de confianza al 95 % calculados por bootstrap agrupado por documento (2000 remuestreos).

| Metrica | Valor [IC 95 %] |
|---|---|
| Role Cohen's kappa | 0,7946 [0,7680, 0,8205] |
| Role Macro-F1 | 0,8087 [0,7826, 0,8340] |
| Expected Calibration Error (ECE) | 0,0183 [0,0136, 0,0377] |
| Negative Log-Likelihood (NLL) | 0,5152 |
| Brier | 0,2563 |
| Role Temperature (`T_role`) | 0,8872 |
| `strict_5pct` (`tau = 0,8871`) error selectivo | 0,0408 [0,0273, 0,0560] |
| `strict_5pct` (`tau = 0,8871`) cobertura | 0,5690 [0,5344, 0,6004] |
| `balanced_10pct` (`tau = 0,6903`) error selectivo | 0,0893 [0,0716, 0,1078] |
| `balanced_10pct` (`tau = 0,6903`) cobertura | 0,7753 [0,7486, 0,8025] |

Desglose por dominio:

| Dominio | Docs | Role kappa [IC 95 %] | Role Macro-F1 | Error `strict_5pct` | Cobertura `strict_5pct` |
|---|---|---|---|---|---|
| arXiv (CC BY 4.0 / CC BY-SA 4.0) | 30 | 0,8151 [0,7904, 0,8402] | 0,8034 | 0,0360 | 0,6092 |
| Project Gutenberg (dominio público) | 10 | 0,7027 [0,6408, 0,7614] | 0,7336 | 0,0645 | 0,4280 |

Marcas discursivas binarias (8 marcas entrenadas en v1):

| Marca | Kappa [IC 95 %] | F1 [IC 95 %] | Temperatura | Umbral |
|---|---|---|---|---|
| `hedged` | 0,7954 [0,7538, 0,8336] | 0,8067 | 0,7827 | 0,4500 |
| `cites_source` | 0,9078 [0,8438, 0,9561] | 0,9193 | 0,7089 | 0,4250 |
| `quantified` | 0,8050 [0,7358, 0,8507] | 0,8214 | 0,8596 | 0,4000 |
| `evaluative` | 0,6996 [0,6442, 0,7464] | 0,7370 | 0,9074 | 0,5500 |
| `comparative_or_contrastive` | 0,7585 [0,7179, 0,7943] | 0,7789 | 0,7417 | 0,4250 |
| `causal_or_explanatory` | 0,7270 [0,6979, 0,7509] | 0,7777 | 0,9644 | 0,5000 |
| `signposting_or_metadiscourse` | 0,8362 [0,8071, 0,8670] | 0,8597 | 0,8133 | 0,4250 |
| `states_own_conclusion` | 0,8310 [0,7997, 0,8572] | 0,8818 | 0,9547 | 0,4750 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos, ya que el modelo es un clasificador y no un modelo de generación.

## Requisitos de hardware

- VRAM estimada para inferencia en `safetensors` (401 millones de parámetros): alrededor de 1,6 GB en fp32 y unos 800 MB en fp16/bf16, más el overhead de activaciones por el contexto de 4096 tokens.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; ejemplos válidos son RTX 3060, RTX 4070, RTX 4090, A10, L4, A100 y H100. El modelo no requiere GPU de gama alta ni espacio en disco comparable al de un LLM generativo.
- Cabe en GPU de consumo: sí, en ninguna requiere particionado; también en CPU, dado que se distribuye un camino de inferencia `onnxruntime` sin PyTorch.
- Opciones de despliegue: PyTorch con `transformers` usando `trust_remote_code=True` y `AutoModel.from_pretrained(...)`; ruta ONNX en CPU con `tokenizers` + `numpy` + `onnxruntime` mediante el script `onnx_inference.py` del repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que son infraestructuras para modelos generativos.
- Latencia y throughput estimados: no disponibles. No se publican mediciones; el tamaño de 401 millones de parámetros y el contexto máximo de 4096 tokens sitúan la inferencia por lotes en CPU y GPU en el rango de milisegundos a decenas de milisegundos por lote, pero se trata de una estimación no verificada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kontitu/rhetorical-moves-modernbert-large` | 401.097.746 | 4096 tokens | Clasificación de rol retórico (9 clases) + 8 marcas discursivas | `gemma-terms-and-apache-2.0` | Hugging Face, 0 descargas, 1 like |
| `answerdotai/ModernBERT-large` (base) | no disponible en la informacion proporcionada | 8192 tokens según documentación pública de ModernBERT; no verificado en la informacion proporcionada | Encoder de propósito general | Apache-2.0 | Hugging Face |
| Clasificadores de discurso científico alternativos | no disponible | no disponible | Etiquetado de movimientos retóricos | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría con métricas publicadas; la comparativa relevante se limita al backbone base `answerdotai/ModernBERT-large`, del que este modelo hereda la arquitectura y al que añade la cabeza de clasificación multi-salida.

## Limitaciones y advertencias

- Ausencia total de anotación humana experta (`expert_count = 0`): todas las etiquetas de entrenamiento y evaluación provienen del consenso de dos LLM locales (`gemma-26b` y `qwen3.8-27b-hq`). Las métricas miden acuerdo con esa referencia dual-LLM en documentos públicos disjuntos, no con verdad de referencia adjudicada por humanos.
- Riesgo de alucinación: el modelo es clasificador, no generativo, por lo que no produce texto libre; el riesgo se traslada a falsos positivos y negativos en las etiquetas, especialmente en `evaluative` (kappa 0,6996) y en el dominio de libros (`evaluative` y `causal_or_explanatory` son las marcas con kappa más bajo).
- Rendimiento desigual por dominio: en Project Gutenberg el kappa de rol baja a 0,7027 y la cobertura de `strict_5pct` cae al 42,80 %, frente a 0,8151 y 60,92 % en arXiv. No conviene asumir el mismo rendimiento fuera de prosa científica.
- Idiomas: solo inglés (`en`). No hay soporte ni evaluación en castellano ni en otros idiomas.
- Longitud de contexto: 4096 tokens; las secciones más largas se trocean por párrafos, lo que puede perder dependencias entre párrafos alejados.
- Marcas no entrenadas en v1: `epistemic_certainty` y `states_a_limitation` no forman parte de la cabeza de 8 marcas y no deben interpretarse como ausencia de esas propiedades en el texto.
- Restricciones de licencia: la redistribución está sujeta a `gemma-terms-and-apache-2.0`, con cumplimiento obligatorio de los Gemma Terms of Use y de la Prohibited Use Policy (`NOTICE`, `GEMMA_TERMS_OF_USE.md`). El uso comercial requiere revisar esos términos, no basta con asumir Apache-2.0.
- Uso de `trust_remote_code=True`: la ruta de carga requiere ejecutar código personalizado del repositorio, incluido `HybridSpanPool`; auditar el código antes de desplegarlo en producción.
- Adopción mínima y madurez baja: 0 descargas y 1 like en el momento de la consulta, con el repositorio creado y actualizado el 26 de diciembre de 2026, lo que indica ausencia de validación independiente por parte de la comunidad.
- Salida no directiva: el modelo no juzga la calidad de la prosa ni emite recomendaciones de edición; no debe presentarse a usuarios finales como herramienta de evaluación de calidad de escritura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kontitu/rhetorical-moves-modernbert-large
- Demo interactiva: https://demos.tuomovendelin.fi/embed-write/
- Licencia y aviso legal del modelo: https://huggingface.co/kontitu/rhetorical-moves-modernbert-large/blob/main/NOTICE
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
