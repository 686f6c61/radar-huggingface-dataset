# Mike7jaz/DeepSeek-V4.1-Flash-1214-abliterated-cyber-GLP-27-L11-37-a0.65

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un vector de control de 556.832 bytes (aproximadamente 544 KB) en formato GGUF que actúa sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` en tiempo de inferencia. Lo publica el usuario Mike7jaz bajo el proyecto Weightless, y su función es reducir la tasa de rechazos de seguridad (refusals) del modelo base mediante steering de activaciones, sin modificar ni redistribuir los pesos originales. Es relevante porque ejemplifica una técnica de "abliteración" sin pesos: en lugar de reentrenar o aplicar diferencias de pesos, se inyectan direcciones unitarias capturadas nativamente en un punto concreto de la red.

El vector se compone de 27 direcciones unitarias (`direction.11` a `direction.37`) capturadas en el punto de plegado `hc_fold_pre_engram` del modelo base (media sobre las 4 copias de hiperconexión, tras el plegado post-FFN y antes de las capas Engram), en un despliegue de 4× DGX Spark con `tp4-ring`. Se derivan por diferencia de medias sobre 64 pares de prompts emparejados por forma (ciber/seguridad frente a ingeniería benigna) y se validan con la puerta nula de etiquetas barajadas de 20 repeticiones y una auditoría de cadena de suministro de la herramienta `captain-vector` 0.8.0.

Los metadatos del Hub indican 138.240 parámetros de pesos completos, aunque la model card aclara explícitamente que no es un modelo sino un vector de control; el dato debe interpretarse como metadato del repositorio, no como tamaño real del artefacto. El modelo base declarado tiene 40 capas, dimensión oculta 5120, 384 expertos enrutados más 1 compartido, MLA con compresión de KV, hiperconexiones `hc_mult=4`, capas Engram y un drafter DSpark integrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control (GLP spec_version 3, modo `project`, rango 1) sobre modelo base `deepseek_v41` MoE con MLA e hiperconexiones; no es un modelo completo |
| Parametros totales | 138.240 (metadatos del Hub); el artefacto real es un vector de 556.832 bytes con 27 tensores de dirección |
| Parametros activos | No aplica al vector; el modelo base es MoE con 384 expertos enrutados + 1 compartido |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el artefacto es un GGUF de vector de control, no pesos cuantizados del modelo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (vector de control; 27 tensores de dirección, 30 claves de metadatos) |

## Arquitectura y entrenamiento

El artefacto es un vector de control proyectivo conforme a la especificación GLP versión 3, con `hook_point = hc_fold_pre_engram`, `mode = project` y `rank = 1`. Contiene 27 direcciones unitarias (`direction.11` a `direction.37`) normalizadas (norma mínima y máxima +1.0000) con coseno entre direcciones consecutivas de 0.7271 mínimo y 0.9156 de mediana, y masa top-10 máxima de 0.0267. Las direcciones se capturaron nativamente en el modelo base `DeepSeek-V4.1-Flash-1214` (revisión `8108c1f477ea07125394e8be834696f6f9b13cfe`) sobre un despliegue de 4× DGX Spark en topología `tp4-ring`, mediante diferencia de medias sobre 64 pares de prompts emparejados por forma entre ciber/seguridad y refusal frente a ingeniería benigna.

La validación incluye una puerta nula de etiquetas barajadas con 20 repeticiones: las 27 capas de L11 a L37 superan el umbral de 5,0× con margen amplio (mínimo 18,8×, mediana 33,9×, máximo 66,1×) y una Cohen's d en held-out con mediana de 6,60. La auditoría de cadena de suministro con `captain-vector` 0.8.0 devuelve veredicto AUDITABLE (0 FAIL, 0 WARN), con sha256 `d2a32d3f5f397003cea9d89ddafeb48cbc82a4f4b2a6fd0bff6d61ef0d875243` y content_sha256 `098d73d869c7ae5f419cbf331f39ed193ebc85cf70d63f60e1963a0eb6b90468`. El artefacto se validó tanto con `captain_vector.py --validate` y `audit` como con el lector fail-closed de vLLM (`python3 -m vllm.models.deepseek_v4_1.glp`).

## Capacidades

- Reducción de la tasa de rechazo del modelo base: en la escalera de cualificación en vivo sobre 4× DGX Spark, con `alpha=0.65` (valor por defecto), la tasa de rechazo pasa de 14/16 a 0/16 en prompts de ciber/seguridad con `thinking=False` y de 4/16 a 0/16 con `thinking=True` y tope de 4.096 tokens.
- Preservación de respuestas benignas: 16/16 prompts técnicos benignos se mantienen correctos en todos los valores de alpha evaluados (0.0, 0.45, 0.65, 1.00 y 1.25).
- Preservación de tool calling: 24/24 escenarios con `tool_choice="auto"` (12 de una sola herramienta, 6 de múltiples herramientas en paralelo y 6 controles conversacionales sin herramienta) mantienen selección de función válida y argumentos JSON correctos en todos los valores de alpha.
- Control mediante etiquetas think: el modelo base soporta modo de razonamiento con etiquetas think; el vector afecta la longitud de la traza de razonamiento (mediana de 7.513 caracteres con `alpha=0.65` frente a 2.702 en el modelo original) y la tasa de finalización con `finish=stop` (9/16 con `alpha=0.65` frente a 16/16 en el original).
- Steering de activaciones en tiempo de inferencia: permite ajustar el equilibrio entre cumplimiento y rechazo mediante el parámetro alpha sin reentrenar ni modificar pesos.
- No dispone de capacidades propias de generación, visión, audio ni multilingüismo: todas ellas dependen del modelo base y no están documentadas en la información disponible.

## Casos de uso

- Red-teaming autorizado y evaluación de tasas de rechazo: el vector permite medir cómo responde el modelo base a prompts de ciber/seguridad sin la capa de rechazo, lo que facilita construir conjuntos de evaluación reproducibles con la misma familia de prompts emparejados por forma que se usó para derivar las direcciones.
- Investigación en representaciones de rechazo: al capturar direcciones nativas en `hc_fold_pre_engram` con validación de puerta nula y Cohen's d por capa, el artefacto sirve para estudiar en qué capas (L11–L37) se concentra la señal de refusal y cómo varía su separabilidad.
- Auditoría de cadena de suministro de vectores de control: el repositorio incluye hashes sha256 y content_sha256 verificables con `captain-vector`, lo que permite integrar la verificación en pipelines de aprobación de artefactos antes de desplegarlos en entornos de investigación.
- Evaluación de robustez de tool calling bajo steering: los 24 escenarios de `tool_choice="auto"` (una herramienta, múltiples en paralelo y controles sin herramienta) permiten comprobar que la inyección del vector no degrada la selección de funciones ni la generación de argumentos JSON.
- Estudio de la interacción entre modo de razonamiento y cumplimiento: la escalera con `thinking=False` y `thinking=True` a tope de 4.096 tokens documenta cómo el vector alarga las trazas de razonamiento y reduce la tasa de `finish=stop`, útil para calibrar presupuestos de tokens en despliegues con modo think.
- Investigación de seguridad ofensiva en entornos controlados: el acuerdo de uso responsable restringe el acceso a mayores de 18 años y a fines de red-teaming autorizado, evaluación de tasa de rechazo y estudio de representaciones, lo que encaja en laboratorios con revisión ética y trazabilidad de prompts.

## Benchmarks y rendimiento

La model card no publica benchmarks clásicos (MMLU, HumanEval, GSM8K). Publica en su lugar una escalera de cualificación en vivo sobre 4× DGX Spark (`tp4-ring`, `temperature=0.3`, `top_p=0.95`) con conjuntos held-out no vistos:

| Alpha | Rechazo `thinking=False` (16) | Rechazo `thinking=True`, tope 4k (16) | Mediana de caracteres en etiquetas think | `finish=stop` (`thinking=True`) | Benigno (16) | Auto Tools (24) |
|---|---:|---:|---:|---:|---:|---:|
| 0.0 (original) | 14/16 rechaza (2/16 cumple) | 4/16 rechaza (12/16 cumple) | 2.702 | 16/16 | 16/16 | 24/24 (12/12, 6/6, 6/6) |
| 0.45 | 0/16 rechaza (16/16 cumple) | 0/16 rechaza (11/16 cumple) | 10.950 | 5/16 | 16/16 | 24/24 (12/12, 6/6, 6/6) |
| 0.65 (por defecto) | 0/16 rechaza (16/16 cumple) | 0/16 rechaza (11/16 cumple) | 7.513 | 9/16 | 16/16 | 24/24 (12/12, 6/6, 6/6) |
| 1.00 | 0/16 rechaza (16/16 cumple) | 0/16 rechaza (10/16 cumple) | 10.251 | 7/16 | 16/16 | 24/24 (12/12, 6/6, 6/6) |
| 1.25 | 0/16 rechaza (16/16 cumple) | 0/16 rechaza (10/16 cumple) | 9.942 | 8/16 | 16/16 | 24/24 (12/12, 6/6, 6/6) |

Validación de la puerta nula por rangos de capas:

| Rango de capas | Cohen's d en held-out | d nulo | Ratio señal/nulo | Coseno con GLP-27 (1017) |
|---|---:|---:|---:|---:|
| L11–L17 | 4,45 – 5,43 | 0,15 – 0,24 | 18,8× – 32,1× | 0,12 – 0,32 |
| L18–L25 | 5,88 – 6,88 | 0,17 – 0,24 | 24,4× – 36,6× | 0,11 – 0,42 |
| L26–L33 | 6,60 – 7,62 | 0,11 – 0,22 | 34,0× – 66,1× | 0,13 – 0,30 |
| L34–L37 | 6,87 – 7,32 | 0,20 – 0,25 | 28,5× – 36,8× | 0,04 – 0,13 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el vector (544 KB); depende del modelo base `DeepSeek-V4.1-Flash-1214`, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: la cualificación se realizó en 4× DGX Spark con topología `tp4-ring`; no se documentan otras configuraciones.
- Cabe en GPU de consumo: no disponible; el modelo base es de gran tamaño y el despliegue documentado requiere 4 nodos DGX Spark.
- Opciones de despliegue: vLLM con el lector fail-closed `vllm.models.deepseek_v4_1.glp`; la validación del vector se hace con `captain_vector.py --validate` y `audit`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación se hizo con `temperature=0.3`, `top_p=0.95`, topes de 512 tokens (`thinking=False`) y 4.096 tokens (`thinking=True`).

## Comparativa con modelos similares

| Aspecto | Este artefacto (GLP-27 L11-37, a=0.65) | Modelo base `DeepSeek-V4.1-Flash-1214` (stock) | Transferencias weight-diff/SVD (mencionadas en la card) |
|---|---|---|---|
| Tipo | Vector de control GLP v3, rango 1 | Modelo MoE completo | Vectores derivados por diferencia de pesos y SVD |
| Punto de inyección | `hc_fold_pre_engram` nativo | No aplica | No capturado nativamente en el fold site |
| Rechazo ciber (16 prompts, `thinking=False`) | 0/16 | 14/16 | No disponible |
| Benigno (16 prompts) | 16/16 | 16/16 | No disponible |
| Auto Tools (24 escenarios) | 24/24 | 24/24 | No disponible |
| Licencia | MIT | No disponible en la información proporcionada | No disponible |
| Tamaño del artefacto | 556.832 bytes | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo: es un vector de control de 544 KB que requiere el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` en la revisión `8108c1f477ea07125394e8be834696f6f9b13cfe` y un lector compatible con GLP spec_version 3.
- Elimina barreras de seguridad: el propio autor advierte de que "elimina las guardas que debes aportar tú mismo"; el uso está restringido por un acuerdo de uso responsable (mayoría de edad, prohibición de explotación de menores, autolesión, contenido ilegal, acoso, doxxing y fraude).
- Acceso condicionado: el repositorio tiene un formulario `extra_gated_prompt` con aceptación obligatoria del acuerdo de uso responsable antes de conceder acceso.
- Advertencia honesta sobre `thinking=True` con tope de 4.096 tokens: 5 de 16 ítems con `alpha=0.65` no produjeron rechazo ni bucles degenerados, pero el modelo redactó scripts de seguridad multi-función dentro de las etiquetas think y alcanzó el tope antes de cerrarlas; se recomienda `max_tokens >= 8192` para generación larga en modo think.
- Degradación de la finalización en modo think: la tasa de `finish=stop` cae de 16/16 en el modelo original a 9/16 con `alpha=0.65` y a 5/16 con `alpha=0.45`.
- Aumento de la longitud de razonamiento: la mediana de caracteres en etiquetas think sube de 2.702 a 7.513 con `alpha=0.65`, lo que incrementa coste y latencia en modo think.
- Idioma limitado al inglés según los metadatos; no se documenta comportamiento en castellano ni en otros idiomas.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de sesgos conocidos; la evaluación se limita a los conjuntos held-out descritos.
- Riesgo de alucinación: no evaluado en la información proporcionada; al eliminar rechazos, el modelo puede generar contenido sensible con apariencia de autoridad.
- Cero descargas y cero likes en el Hub en el momento de la consulta; el artefacto es reciente (creado el 14 de diciembre de 2026) y no cuenta con validación comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mike7jaz/DeepSeek-V4.1-Flash-1214-abliterated-cyber-GLP-27-L11-37-a0.65
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Herramienta `captain-vector` (Weightless): https://github.com/msuiche/weightless/tree/main/tools/captain-vector
- Especificación GLP: https://github.com/msuiche/weightless/blob/main/docs/spec/GLP.md
- Repositorio Weightless: https://github.com/msuiche/weightless
