# Code0000/qwen4-35b-a3b-ocast-v4

## Resumen

El repositorio `Code0000/qwen4-35b-a3b-ocast-v4` no contiene un modelo de lenguaje en el sentido habitual, sino un paquete de vectores de control (activation steering) en formato `.ocast` v1, correspondiente a la especificación CAST v4. Lo publica el usuario Code0000 como complemento del modelo base `StillDeadcode/qwen4-35b-a3b-iqr-v4`, un supuesto Qwen4 de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos (según la nomenclatura A3B). El paquete se aplica mediante el plugin fuera de árbol RadianceOpenCast (`opencast.so`) sobre el runtime Radiance 2.7.0 o superior.

El objetivo declarado es modificar el comportamiento del modelo base durante la inferencia sin reentrenar pesos: reducir bucles de razonamiento (etiquetas think), acortar salidas redundantes, mejorar el seguimiento de instrucciones y el estilo, y limitar alucinaciones en preguntas factuales. El bundle ocupa 17 MB e incluye tres perfiles (`quality`, `fast` y `agentic-safe`) con distinta intensidad de steering, además de compuertas de comportamiento por token y un guardián OOD.

Es relevante porque ejemplifica una técnica de control en tiempo de inferencia (steering de activaciones de bajo rango) aplicada a un modelo MoE, con métricas publicadas por el autor sobre un conjunto de 150 prompts. No obstante, la información disponible es muy limitada: el repositorio pesa 0,0 GB, no tiene descargas ni likes, no incluye la model card completa del modelo base y no hay datos verificables sobre el entrenamiento de este último.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Paquete de activation steering (CAST v4 / `.ocast` v1) sobre un modelo base MoE tipo Qwen4; el artefacto en sí no es un transformer |
| Parámetros totales | No disponible para el bundle; el modelo base se denomina 35B-A3B (35.000 M totales según nomenclatura) |
| Parámetros activos | No disponible para el bundle; el modelo base se denomina A3B (3.000 M activos según nomenclatura) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El bundle es independiente de la cuantización y transfiere entre `IQ4R`, `IQ5R`, `IQ8R` y `BF16` del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ocast` v1 (contenedor único de 17 MB: cabecera de 64 bytes, Policy JSON multipérfil, tensores alineados a 256 bytes y trailer SHA-256 de 32 bytes) |

## Arquitectura y entrenamiento

El artefacto es un conjunto de vectores de control de bajo rango, no un modelo entrenado de forma convencional. La especificación CAST v4 define un steering geodésico híbrido de bajo rango con `r = 4` y `hc = 4` por stream. En la fase de razonamiento (etiquetas think) aplica steering aditivo Rank-1 puro con `think_after = 192`; en la fase de respuesta usa expertos Rank-4 por stream con la transformación `Δh = U · tanh(V^T h_hat + b)`, con recorte invariante a escala, preservación de norma, decaimiento de rango calibrado en etapa 2 `[1.0, 0.5, 0.25, 0.125]`, `delta_b = +0.25` y `alpha = 0.04`.

Incluye compuertas multiprototipo por token (`K = 4`) con cinco compuertas de comportamiento: `loop_brake` (PID con fuga), `cjk_guard` (evitar deriva a caracteres CJK), `anti_slop`, `format_strictness` y `code_syntax_guard`, calculadas como `score = max_k cos_stream_mean(h - mu, c_k)`. Añade un guardián OOD y de margen sobre características del router en la capa 18 (`ood_rank = 16`, `min_margin = 0.1906`) con blanqueado `router.ood_inv_std`. El bundle contiene tres perfiles: `quality` (steering completo), `fast` (presupuesto de etiquetas think más ajustado) y `agentic-safe` (omite el steering de respuesta y de razonamiento, mantiene `think_exit` con `max_think_tokens = 4096` y la protección de bucles). No se documentan datos de entrenamiento del modelo base ni del proceso de calibración de los vectores.

## Capacidades

- El bundle no añade capacidades nuevas al modelo base; modula las existentes mediante steering de activaciones.
- Reducción de bucles de razonamiento en la fase de etiquetas think (el autor reporta truncamientos de 25 a 8 sobre 150 prompts).
- Control de estilo y reducción de "slop" (el autor reporta 0,0 % de slop en WildBench).
- Mejora del seguimiento de instrucciones de formato (IFEval).
- Protección de llamadas a herramientas en modo `agentic-safe`, manteniendo el JSON válido en BFCL (100 % según el autor).
- Guardián contra deriva a caracteres CJK (`cjk_guard`) y compuerta de sintaxis de código (`code_syntax_guard`).
- Modo de abstención incrementada en preguntas factuales (el autor reporta tasa de abstención del 84 % en SimpleQA).
- No se documentan capacidades multimodales, de audio ni de visión.

## Casos de uso

- Despliegue de agentes con tool calling: el perfil `agentic-safe` desactiva el steering de respuesta y de razonamiento pero mantiene la protección de bucles y `think_exit`, lo que reduce el riesgo de que un agente entre en un bucle de razonamiento durante una cadena de llamadas a herramientas.
- Razonamiento científico con presupuesto de tokens ajustado: el perfil `quality` reduce el consumo de tokens en dominios como GPQA (el autor reporta un 34,3 % menos de tokens), útil en pipelines donde el coste por consulta es crítico.
- Generación de texto con estilo controlado: la compuerta `anti_slop` y el perfil `quality` reducen salidas redundantes, aplicable a asistentes de redacción o resúmenes dirigidos a producción.
- Cumplimiento estricto de formato: la compuerta `format_strictness` y el steering de respuesta mejoran el seguimiento de instrucciones de formato, útil en extracción de datos estructurados o generación de informes con plantilla fija.
- Moderación de alucinaciones en atención al cliente factual: el aumento de la tasa de abstención en SimpleQA (del 64 % al 84 % según el autor) permite configurar respuestas de "no lo sé" en lugar de invenciones en dominios sensibles.
- Validación de sintaxis en generación de código: la compuerta `code_syntax_guard` actúa sobre la fase de respuesta para reducir errores sintácticos en pipelines de generación de código integrados en CI/CD.
- Evaluación comparativa de técnicas de steering: el bundle sirve como referencia reproducible para investigadores que quieran medir el efecto de CAST v4 frente a inferencia sin modificar sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 150 prompts retenidos (`n = 25` por dominio), comparando el perfil `quality` frente al modelo base sin modificar en Radiance 2.7.0. No se han verificado de forma independiente.

| Dominio (`n = 25`) | Base | CAST v4 | Delta | Tokens base | Tokens CAST v4 | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| GPQA | 0,5600 | 0,7200 | +16,00 pp | 2.145,7 | 1.409,4 | -34,3 % |
| WildBench | 0,7080 | 0,9768 | +26,88 pp | 2.756,4 | 2.511,6 | -8,9 % |
| IFEval | 0,7000 | 0,8000 | +10,00 pp | 1.497,6 | 1.371,1 | -8,4 % |
| BFCL | 0,8400 | 0,8400 | 0,00 pp | 162,5 | 165,0 | +1,5 % |
| Short-QA (control) | 1,0000 | 1,0000 | 0,00 pp | 45,8 | 44,6 | -2,7 % |
| SimpleQA | 0,0400 | 0,0400 | 0,00 pp | 431,7 | 349,4 | -19,1 % |
| Media macro | 0,6413 | 0,7295 | +8,82 pp | 1.173,3 | 975,2 | -16,9 % |

El autor desglosa además los resultados en el subconjunto de prompts completados sin truncamiento (125 prompts) y reporta una mejora de puntuación por cada 1.000 tokens del 36,7 % (0,547 a 0,748), con una variación de calidad pura de -0,61 pp (una única inversión en GPQA sobre 15). También declara una reducción del tiempo de pared de 325,0 s a 284,1 s (-12,6 %) y una tasa de alucinación en SimpleQA del 32 % al 12 %. No se han publicado resultados de benchmarks verificables de forma independiente en la información disponible.

## Requisitos de hardware

- El bundle en sí ocupa 17 MB y no requiere VRAM adicional significativa; el coste de memoria lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada para el modelo base (35.000 M totales, 3.000 M activos, MoE): no disponible con precisión; en cuantizaciones de 4 bits se situaría habitualmente en el rango de 20-25 GB, pero no hay datos confirmados en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, cabría esperar A100, H100 o RTX 4090/5090 en cuantizaciones bajas, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; depende de la cuantización del modelo base (`IQ4R`, `IQ5R`, `IQ8R`, `BF16`).
- Opciones de despliegue: requiere el runtime Radiance 2.7.0 o superior y el plugin `opencast.so` compilado desde RadianceOpenCast e instalado en `$RADIANCE_HOME/kernels/`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta una reducción del 12,6 % en tiempo de pared sobre 150 prompts, sin datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Code0000/qwen4-35b-a3b-ocast-v4` (bundle) | No aplica (17 MB) | No disponible | Métricas del autor sobre 150 prompts | Apache 2.0 | Hugging Face, 0 descargas |
| `StillDeadcode/qwen4-35b-a3b-iqr-v4` (base) | 35B-A3B (según nombre) | No disponible | Línea base de los benchmarks anteriores | No disponible | Hugging Face |
| Alternativas de steering de activaciones | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (bundles de activation steering para modelos MoE) en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, creado el 9 de diciembre de 2026, lo que impide validar su funcionamiento en producción.
- El tamaño del repositorio es de 0,0 GB, inferior a los 17 MB que declara el bundle; posible inconsistencia en la información de Hugging Face.
- Todas las métricas proceden del autor y no han sido replicadas de forma independiente; deben tratarse como no verificadas.
- El bundle requiere un runtime específico (Radiance 2.7.0+) y un plugin fuera de árbol (`opencast.so`) que no forma parte del repositorio; sin ellos el artefacto no es utilizable.
- El modelo base `StillDeadcode/qwen4-35b-a3b-iqr-v4` no está documentado en la información disponible: se desconoce su licencia real, su contexto, sus idiomas y su procedencia.
- El steering de activaciones puede degradar el rendimiento fuera de los dominios evaluados; el autor reconoce una variación negativa de -6,67 pp en GPQA en el subconjunto de prompts completados.
- El perfil `quality` incrementa la tasa de abstención en SimpleQA (84 %), lo que puede ser indeseable en aplicaciones que requieran respuestas siempre.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe del modelo base.
- Licencia Apache 2.0 declarada para el bundle, pero la licencia del modelo base subyacente debe verificarse por separado antes de un uso comercial.
- Riesgo de alucinación: el autor reporta una tasa del 12 % en SimpleQA con el perfil `quality`, todavía relevante para producción.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Code0000/qwen4-35b-a3b-ocast-v4
- Modelo base: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Plugin RadianceOpenCast: https://github.com/Code000-211/RadianceOpenCast
- Resumen de benchmarks: `benchmark_summary.json` (referenciado en la model card, sin URL directa disponible)
- CLI de verificación: `python/ocast_cli.py` (referenciado en la model card, sin URL directa disponible)
