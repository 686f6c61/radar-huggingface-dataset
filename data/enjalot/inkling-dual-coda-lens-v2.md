# enjalot/inkling-dual-coda-lens-v2

## Resumen

Inkling Dual-Branch Coda Lens v2 (nombre interno `GlobalLoopAligned-v43`) es un artefacto de interpretabilidad mecanicista, no un modelo generativo de lenguaje. Se trata de una "lente" (lens) dual-rama y guiada (steered) de 4,68 MB en BF16, compuesta por 31 tensores, diseñada para sondear y leer las activaciones internas del modelo `thinkingmachines/Inkling-2-Mini`. Lo publica el usuario `enjalot` en Hugging Face bajo licencia MIT, en el marco del NDIF Looped Lens Challenge.

Su relevancia es acotada pero específica: propone una metodología de extracción de información (una "coda lens") que solo toca una única capa del modelo objetivo (la capa `[43]`), respetando la restricción del reto de tocar como máximo 10 capas y cero capas no visitadas. Combina un ensemble en la misma visita con pesos `0.65 * FullCoda + 0.35 * SinglePos(seq_len=1)` y un mecanismo de gating continuo de formato y esfuerzo basado en activaciones puras.

No debe confundirse con un modelo base: no genera texto, no tiene ventana de contexto propia ni pesos de lenguaje. Es una herramienta de análisis que se aplica sobre las representaciones internas de otro modelo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB (el fichero de pesos declarado ocupa 4,68 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente dual-rama (FullCoda + SinglePos) sobre activaciones de `Inkling-2-Mini`; no es un transformer generativo |
| Parametros totales | no disponible (31 tensores BF16, 4,68 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo, `Inkling-2-Mini`) |
| Tipos de cuantizacion | BF16 (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`inkling_looped_lens_v2_bf16.safetensors`) |

## Arquitectura y entrenamiento

La lente es un artefacto de interpretabilidad construido para el NDIF Looped Lens Challenge. Su diseño combina dos ramas en una misma visita a la capa `[43]` del modelo `thinkingmachines/Inkling-2-Mini`: una rama FullCoda y una rama SinglePos con `seq_len=1`, combinadas linealmente con pesos `0.65` y `0.35` respectivamente. Esta configuración se denomina "same-visit ensemble" y busca mejorar la fidelidad de la lectura sin multiplicar los puntos de acceso al modelo.

El componente de "steering" o guiado se implementa mediante un gating continuo de formato y esfuerzo basado en activaciones puras, es decir, sin introducir tokens o prompts adicionales. La restricción declarada es estricta: solo se toca la capa `[43]`, dentro del límite de 10 capas del reto, y no se realizan visitas a capas no previstas. No se dispone de información sobre el procedimiento de entrenamiento, el dataset utilizado ni el número de pasos.

## Capacidades

- Lectura y sondeo de activaciones internas del modelo `thinkingmachines/Inkling-2-Mini` en la capa `[43]`.
- Ensemble dual-rama en una única visita para mejorar la señal extraída.
- Gating continuo de formato y esfuerzo a partir de activaciones puras, sin intervención textual.
- Restricción de acceso a una sola capa, compatible con las reglas del Looped Lens Challenge.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es una herramienta de análisis, no un modelo de lenguaje.
- Capacidades multilingües: no aplica (no procesa lenguaje de forma autónoma).

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar la lente sobre `Inkling-2-Mini` para inspeccionar cómo se codifica la información en la capa `[43]` y validar hipótesis sobre circuitos internos.
- Participación en el NDIF Looped Lens Challenge: el artefacto cumple la restricción de una sola visita y cero capas no visitadas, por lo que sirve como entrega o referencia metodológica del reto.
- Reproducción de experimentos de lenses guiadas: el ensemble `0.65 * FullCoda + 0.35 * SinglePos` permite comparar la fidelidad de lectura frente a variantes de una sola rama.
- Análisis de gating de formato y esfuerzo: estudiar cómo las activaciones puras codifican el formato de salida y el nivel de esfuerzo sin prompts adicionales.
- Auditoría de modelos: usar la lente como sonda para detectar sesgos o representaciones latentes en la capa analizada del modelo objetivo.
- Docencia y divulgación: ejemplo compacto (4,68 MB) de cómo construir y publicar una lente de interpretabilidad reproducible bajo licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la lente: inferior a 1 GB (4,68 MB en BF16); el coste real lo determina el modelo objetivo `Inkling-2-Mini`.
- GPU recomendadas: cualquier GPU con soporte BF16; para el modelo objetivo se requiere hardware acorde a su tamaño (no disponible).
- Cabe en GPU de consumo: sí, la lente por sí sola cabe en cualquier GPU consumer; el modelo objetivo depende de su tamaño.
- Opciones de despliegue: carga directa de safetensors con `safetensors`/PyTorch; requiere el framework de interpretabilidad del NDIF Looped Lens Challenge para aplicar la lente sobre el modelo objetivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling Dual-Branch Coda Lens v2 | Lente de interpretabilidad | 31 tensores BF16 (4,68 MB) | no aplica | MIT | Hugging Face |
| Lentes de una sola rama (FullCoda o SinglePos) | Lente de interpretabilidad | no disponible | no aplica | variable | no disponible |
| `thinkingmachines/Inkling-2-Mini` | Modelo objetivo | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; su uso fuera del análisis de activaciones no tiene sentido.
- Solo cubre la capa `[43]` del modelo objetivo; conclusiones sobre otras capas no son extrapolables.
- Depende de la versión concreta de `thinkingmachines/Inkling-2-Mini`; cambios en el modelo objetivo pueden invalidar la lente.
- Sin benchmarks publicados: no hay evidencia cuantitativa de fidelidad de lectura frente a alternativas.
- 0 descargas y 0 likes: sin validación comunitaria ni casos de uso documentados.
- Licencia MIT permite uso comercial del artefacto, pero el uso del modelo objetivo se rige por su propia licencia (no disponible).
- Riesgo de sobreinterpretación: una lente es una aproximación, no una lectura exhaustiva de las representaciones internas.

## Enlaces

- Hugging Face: https://huggingface.co/enjalot/inkling-dual-coda-lens-v2
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- NDIF Looped Lens Challenge: no disponible en la informacion proporcionada.
