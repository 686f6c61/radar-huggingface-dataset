# mlemes/ft-nemotron-sft-v6

## Resumen

`mlemes/ft-nemotron-sft-v6` es un ajuste fino supervisado (SFT) del modelo `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, desarrollado por Gambi Technologies (@mlemes y @yankaled) en el marco de la White Circle Halo Competition. El modelo está especializado en la revisión de términos de fondos de inversión en portugues e ingles: recibe un caso fechado, las reglas aplicables y una presentacion, y propone un veredicto, pasajes justificativos, citas, ediciones sugeridas y peticiones de informacion faltante.

El problema que aborda es la revision asistida de documentacion regulatoria de fondos (terminos, filings), un flujo tradicionalmente manual y costoso. El modelo no sustituye la revision legal: la propia model card lo describe como "referencia supervisada" experimental, nunca valida para aprobacion automatica ni como asesoramiento juridico. Es relevante porque demuestra el uso de un modelo base grande tipo MoE (30B totales, 3B activos) ajustado con LoRA para una tarea vertical de dominio financiero con evaluacion estricta y datos auditados.

El checkpoint publicado corresponde al paso 29 de entrenamiento, congelado en BF16, y sirve como punto de partida de dos ramas de RL posteriores (A y B) en la competicion. Las etiquetas del Hub indican licencia `openmdw-1.1` y un aviso de revision de derechos pendiente antes de distribucion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (familia `nemotron_h`; transformer hibrido segun el modelo base de NVIDIA) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (variante A3B del modelo base) |
| Longitud de contexto | 98.304 tokens (limite configurado en el entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Portugues (pt), ingles (en) |
| Licencia | OpenMDW 1.1 (etiqueta `license: other` en el Hub); pesos derivados sujetos a los terminos y avisos del modelo base |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un modelo de la familia Nemotron H de NVIDIA con arquitectura hibrida y esquema Mixture-of-Experts de aproximadamente 31,6B parametros totales y unos 3B activos por token. Sobre ese base se aplico un ajuste supervisado con LoRA de rango 32 y alpha 64, tasa de aprendizaje maxima de 0,0001 y un limite de 98.304 tokens de contexto, durante una epoca sobre 3.486 filas de entrenamiento con semilla 42. El entrenamiento se ejecuto con Halo 1.3.0 sobre ocho GPU B200. El checkpoint seleccionado fue el paso 29, elegido por perdida de validacion; no hubo entrenamiento por RL en este checkpoint.

Los datos de entrenamiento provienen del dataset auditado `gambitech/fund-terms-review-sft-audited-3486` (version publica con identificadores personales enmascarados). La evaluacion posterior se realizo sobre 300 casos estrictos fuera de distribucion, de 24 familias, con semillas 0, 1 y 2, servidos en una H100 PCIe de 80 GB con ajustes identicos para cada modelo. La model card advierte que una sola ejecucion de entrenamiento por rama, la limitacion de familias de origen, las ediciones sinteticas y las etiquetas revisadas por modelo limitan la generalizacion.

## Capacidades

- Generacion de texto conversacional en portugues e ingles con contexto largo (hasta 98.304 tokens).
- Revision de terminos de fondos: propuesta de veredicto, extraccion de pasajes justificativos, citas a reglas aplicables y ediciones sugeridas.
- Identificacion de informacion faltante en la presentacion (peticiones de datos adicionales).
- Razonamiento multi-paso sobre documentos regulatorios con estructura de caso + reglas + filing.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible como capacidad general; el flujo multi-paso esta acotado a la tarea de revision.
- Capacidades multilingues: limitadas a portugues e ingles; el resto de idiomas no esta garantizado.
- Modo thinking: no disponible (la model card no menciona etiquetas think).
- Vision y audio: no disponibles.

## Casos de uso

- Revision preliminar de terminos de fondos por abogados internos: el modelo propone un veredicto y citas sobre un caso fechado y las reglas aplicables, que el jurista contrasta manualmente antes de cualquier decision.
- Triaje de filings regulatorios: dado un documento y una lista de reglas, el modelo senala pasajes problemáticos y peticiones de informacion faltante, reduciendo el tiempo de primera lectura.
- Control de calidad de ediciones sugeridas: el equipo legal usa las ediciones propuestas como borrador y verifica cada cambio contra la fuente, aprovechando el formato estructurado de salida.
- Formacion de equipos de compliance: se emplea como referencia supervisada para comparar la decision del modelo con la del analista en casos simulados, siempre con revision humana.
- Extraccion de citas normativas: el modelo localiza y cita reglas aplicables dentro de un contexto de hasta 98.304 tokens, util para documentos extensos que no caben en modelos de contexto corto.
- Prototipado de flujos de revision bilingues (pt/en): permite probar pipelines de revision en ambas lenguas antes de invertir en anotacion y validacion humanas a gran escala.
- Investigacion sobre ajuste fino vertical: sirve como referencia reproducible (checkpoint congelado, datos auditados, evaluacion estricta) para estudiar SFT y RL en dominios regulados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 300 casos fuera de distribucion, 24 familias, semillas 0, 1 y 2 (900 decisiones repetidas), servidos en una H100 PCIe de 80 GB:

| Modelo | Correctas / 900 | F1 estricto por caso | Aprobaciones falsas / 600 |
|---|---:|---:|---:|
| Base | 261 | 4,47% | 0 |
| SFT (este modelo) | 329 | 16,19% | 115 |
| Rama A (RL) | 340 | 21,06% | 202 |
| Rama B (RL) | 355 | 22,61% | 208 |

Datos adicionales de la model card: una lista vacia puntua un 33,33% de F1 medio por caso en este test balanceado; en casos con problemas, el Base obtuvo 5,71%, el SFT 9,95%, la rama A 8,92% y la rama B 9,58%. El SFT coincidio con 97 de 846 hallazgos de referencia (A: 87; B: 95). La mejora de exactitud de las ramas RL sobre el SFT no alcanzo significacion del 5% en tests unilaterales por familia. Las capacidades generales y la revision humana ciega no se midieron.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se publica en BF16 (~63,2 GB de pesos), por lo que requiere al menos 64 GB de VRAM en BF16; en cuantizaciones de 8 bits o 4 bits (no publicadas por el autor) el requisito bajaria aproximadamente a 32 GB o 16-20 GB respectivamente.
- GPU recomendadas: H100 PCIe de 80 GB (configuracion usada en la evaluacion), B200 (usadas en entrenamiento), A100 80 GB.
- Cabe en GPU de consumo: no en BF16; solo con cuantizacion agresiva no documentada por el autor, por lo que no se puede confirmar.
- Opciones de despliegue: no documentadas en la model card; al ser safetensors de la familia Nemotron H, seria compatible con stacks que soporten dicha arquitectura (vLLM, TGI, llama.cpp/Ollama solo si existe conversion GGUF, no publicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ft-nemotron-sft-v6 (este) | ~31,6B totales / ~3B activos | 98.304 | 329/900 correctas; F1 16,19% | OpenMDW 1.1 | Pesos publicos en HF |
| Base NVIDIA Nemotron-3.5-Lightning-30B-A3B | ~31,6B totales / ~3B activos | no disponible | 261/900 correctas; F1 4,47% | terminos NVIDIA | Pesos publicos en HF |
| Rama A (RL, no publicada como checkpoint en esta ficha) | ~31,6B totales / ~3B activos | 98.304 | 340/900 correctas; F1 21,06% | no disponible | no disponible como pesos publicos |
| Rama B (RL, no publicada como checkpoint en esta ficha) | ~31,6B totales / ~3B activos | 98.304 | 355/900 correctas; F1 22,61% | no disponible | no disponible como pesos publicos |

No se dispone de comparaciones con modelos genericos de la misma categoria (p. ej. Llama o Qwen) en esta tarea especifica; la model card solo compara contra el base y las dos ramas RL del mismo experimento.

## Limitaciones y advertencias

- El propio autor califica las salidas como experimentales: nunca deben usarse para aprobacion automatica, asesoramiento juridico ni como prueba de aprobacion regulatoria.
- Riesgo alto de aprobaciones falsas: 115 sobre 600 en el SFT, frente a 0 del base; las ramas RL empeoran este indicador (202 y 208).
- F1 estricto por caso bajo (16,19%) y coincidencia limitada con hallazgos de referencia (97 de 846); una lista vacia ya puntua 33,33% en el test balanceado.
- Generalizacion limitada: una sola ejecucion de entrenamiento, familias de origen restringidas, ediciones sinteticas y etiquetas revisadas por modelo; la mejora de las ramas RL sobre el SFT no es estadisticamente significativa.
- Capacidades generales y revision humana ciega no medidas; el modelo es de proposito unico y no debe evaluarse como modelo generalista.
- Idiomas limitados a portugues e ingles; el rendimiento fuera de esas lenguas no esta garantizado.
- Licencia OpenMDW 1.1 con obligacion de conservar terminos y avisos del modelo base; revision de derechos de los datos pendiente antes de distribucion publica.
- Los documentos fuente (CVM Open Data Portal, SEC EDGAR) tienen terminos propios que deben respetarse.
- Los datos publicos de entrenamiento no son identicos byte a byte a los historicos (identificadores personales enmascarados), aunque los pesos y puntuaciones no cambiaron.
- Halo esta bajo la Halo License y el codigo del proyecto bajo Apache-2.0; conviene revisar ambas antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlemes/ft-nemotron-sft-v6
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento publico: https://huggingface.co/datasets/gambitech/fund-terms-review-sft-audited-3486-public
- Dataset de test estricto: https://huggingface.co/datasets/gambitech/fund-terms-review-strict-oot-audited-300
- Repositorio Halo: https://github.com/whitecircle/halo
- White Circle Halo Competition: https://whitecircle.com/halo/competition
- Write-up de la competicion: https://fund-terms-review.lovable.app/
