# jungseob/GLANCE-Qwen3-VL-8B

## Resumen

GLANCE-Qwen3-VL-8B es un cabezal de borrador (drafter) de difusión por bloques para decodificación especulativa sin pérdida sobre el modelo objetivo Qwen/Qwen3-VL-8B-Instruct. Lo desarrolla un equipo académico liderado por Jungseob Lee (Universidad de Corea, con apoyo del programa IITP del gobierno surcoreano) y se publica bajo licencia MIT. No es un modelo generativo autónomo: es un componente de 1,05B de parámetros que se acopla a un target congelado de 8B para acelerar la inferencia sin alterar la salida.

La idea central es que el drafter lee los estados ocultos fusionados de visión y lenguaje del propio target en las capas 1, 9, 17, 25 y 33, rellena un bloque completo de 16 tokens candidatos en una sola pasada y convierte las marginales por posición en un árbol de candidatos amplio (presupuesto 63, branch-k 8) que el target verifica en una única pasada. A temperatura 0 la salida es idéntica token a token a la decodificación greedy del target.

Su relevancia actual es de eficiencia: en la tabla principal del paper, GLANCE acepta bloques más largos que EAGLE3-VL, EAGLE-2, ViSpec y Medusa en cinco tareas de VQA con una sola pasada de borrador por ronda, y dentro de SGLang 0.5.6 sobre una RTX A6000 decodifica entre un 10,6 % y un 11,0 % más rápido que EAGLE3-VL en InfographicVQA, DocVQA y ChartQA, alcanzando 3,05x la velocidad de la decodificación autorregresiva en ChartQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de borrador por difusion de bloques (`DFlashDraftModel`), 5 capas, block size 16 |
| Parametros totales | 1,05B (bf16); 1.048.626.432 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del target Qwen3-VL-8B-Instruct, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el paper reporta pruebas en fp32) |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code`) |
| Modelo objetivo | Qwen/Qwen3-VL-8B-Instruct, congelado y sin modificar |
| Capas del target leidas | 1, 9, 17, 25, 33 |
| Punto de operacion | Arbol de candidatos con presupuesto 63, branch-k 8 |
| Tamano del repo | 2,1 GB |
| Descargas / likes | 49 descargas, 0 likes |

## Arquitectura y entrenamiento

El componente es un cabezal de difusion por bloques de 5 capas y 1,05B de parametros, inspirado en DFlash (arXiv:2602.06036, MIT), que el paper cita en lugar de reclamarlo como propio. En lugar de predecir token a token de forma autorregresiva, el drafter rellena un bloque de 16 tokens en una sola pasada condicionado por los estados ocultos fusionados de visión y lenguaje que extrae de cinco capas intermedias del target congelado. Las marginales por posición del bloque se convierten después en un árbol de candidatos de presupuesto 63 que el target verifica en una única pasada, lo que permite comprometer varios tokens por paso de verificación sin sacrificar exactitud.

El entrenamiento se hizo con 16.000 filas teacher-forced de las salidas greedy del target (256 tokens nuevos por fila) sobre 8.000 prompts de COCO y 8.000 de TextVQA. Se entrenó durante 1 época con AdamW a learning rate 4e-5, con inicialización cálida desde el cabezal DFlash de Qwen3-8B, función de pérdida de entropía cruzada de cobertura con peso de desplazamiento 0,8^j y enmascarado variable de prefijo de bloque. No se reporta RLHF ni DPO, ya que el drafter se entrena por imitación de las salidas del target y no genera respuestas propias evaluables por preferencia.

## Capacidades

- Decodificación especulativa sin pérdida para modelos visión-lenguaje: a temperatura 0 reproduce exactamente la salida greedy del target, token a token.
- Borrador de bloques de 16 tokens en una sola pasada, con árbol de candidatos de presupuesto 63 y branch-k 8.
- Verificación en una única pasada del target sobre el árbol completo de candidatos.
- Integración con SGLang (probado en la versión 0.5.6) y con el paquete `glance-vlm[decode]` del repositorio oficial.
- Carga independiente con Transformers mediante `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- Compatibilidad con el pipeline `image-text-to-text` y con endpoints compatibles de text-generation-inference.
- No es un modelo de propósito general: no genera texto por sí solo, no hace tool calling ni razonamiento multi-paso, y no tiene capacidades multilingües declaradas. Todas las capacidades de respuesta (VQA, OCR, descripción de imágenes, etc.) provienen del target Qwen3-VL-8B-Instruct.

## Casos de uso

- Aceleración de pipelines de VQA en producción: el drafter se acopla al target Qwen3-VL-8B-Instruct para reducir el número de pasadas de verificación por token generado, con ganancias medidas de 3,05x frente a decodificación autorregresiva en ChartQA sobre una RTX A6000.
- Servicio de atención al cliente con imágenes adjuntas: al ser sin pérdida a temperatura 0, se puede desplegar en flujos donde la reproducibilidad de la respuesta es requisito (tickets, reclamaciones, verificación de documentación) sin cambiar el comportamiento del modelo base.
- Procesamiento de documentos (DocVQA, InfoVQA): el punto de operación con árbol de 63 candidatos rinde especialmente en tareas de lectura densa, donde el paper reporta longitudes de aceptación de 3,76 y 3,75 tokens por pasada de verificación respectivamente.
- Extracción de datos de gráficos y tablas (ChartQA): caso donde la ganancia de velocidad es máxima (3,05x) y la aceptación media alcanza 5,12 tokens por pasada, útil para pipelines de digitalización de informes.
- Despliegue en servidores con GPUs de gama profesional limitada: al añadir solo 1,05B de parámetros al target de 8B, permite servir un VLM de 8B con latencia reducida en hardware como la RTX A6000 sin necesidad de un segundo modelo grande.
- Investigación en decodificación especulativa: el checkpoint sirve como referencia reproducible (código en GitHub, 60 prompts auditados con salida bit a bit idéntica en fp32) para comparar métodos de drafting en modelos visión-lenguaje.
- Evaluación comparativa de cabezales de borrador: permite medir longitud de aceptación frente a EAGLE3-VL, EAGLE-2/ViSpec y Medusa bajo el mismo target y presupuesto de verificación de 32 tokens.

## Benchmarks y rendimiento

Longitud de aceptación (tokens comprometidos por pasada del target) sobre Qwen3-VL-8B, decodificación greedy, tabla principal del paper. GLANCE usa el árbol de presupuesto 63.

| Borrador (pasadas de draft por ronda) | Parametros | Caption | TextVQA | InfoVQA | DocVQA | ChartQA | Sin perdida |
|---|---:|---:|---:|---:|---:|---:|---|
| EAGLE3-VL (5) | 0,40B | 2,13 | 2,66 | 2,48 | 2,56 | 2,92 | exacta |
| EAGLE-2, base ViSpec (3) | 0,23B | 2,41 | 2,45 | 2,38 | 2,54 | 2,89 | exacta, auditada |
| ViSpec, receta oficial (3) | 0,31B | 2,45 | 2,43 | 2,45 | 2,46 | 2,95 | exacta, auditada |
| Medusa, base ViSpec (1) | 0,08B | 1,51 | 1,52 | 1,47 | 1,53 | 1,61 | exacta, auditada |
| GLANCE (1) | 1,05B | 3,09 | 3,46 | 3,75 | 3,76 | 5,12 | exacta, auditada |

Datos adicionales reportados en la model card: dentro de SGLang 0.5.6 sobre una RTX A6000, con el mismo presupuesto de verificación de 32 tokens que EAGLE3-VL, GLANCE decodifica entre un 10,6 % y un 11,0 % más rápido que EAGLE3-VL en InfographicVQA, DocVQA y ChartQA, y alcanza 3,05x la velocidad de la decodificación autorregresiva en ChartQA. En fp32 la salida es bit a bit idéntica a la decodificación greedy en los 60 prompts auditados.

## Requisitos de hardware

- VRAM estimada para el drafter: 1,05B de parámetros en bf16 equivalen a unos 2,1 GB de pesos, mas el estado de activaciones del árbol de candidatos (presupuesto 63, branch-k 8), no cuantificado en la ficha.
- VRAM total del sistema: el target Qwen3-VL-8B-Instruct congelado domina el consumo (del orden de 16 GB en bf16, no confirmado en la ficha); el drafter añade aproximadamente un 13 % sobre el peso del target.
- GPU recomendadas: el paper reporta pruebas en una RTX A6000 (48 GB) con SGLang 0.5.6. No se publican mediciones en A100, H100 ni en GPUs de consumo.
- Cabe en GPU de consumo: no disponible; no hay datos de despliegue en RTX 4090 u otras tarjetas de 24 GB o menos.
- Opciones de despliegue: SGLang 0.5.6 (con el que se midieron las cifras de velocidad), paquete `glance-vlm[decode]` instalado desde el repositorio de GitHub, y carga del cabezal con Transformers usando `trust_remote_code=True`. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se publican valores absolutos en tokens por segundo; solo las ganancias relativas (10,6 % a 11,0 % frente a EAGLE3-VL y 3,05x frente a autorregresiva en ChartQA).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion media (Caption / ChartQA) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| GLANCE (este) | 1,05B | No disponible | 3,09 / 5,12 | MIT | Hugging Face, GitHub |
| EAGLE3-VL | 0,40B | No disponible | 2,13 / 2,92 | No disponible | No disponible en la informacion |
| EAGLE-2 (base ViSpec) | 0,23B | No disponible | 2,41 / 2,89 | No disponible | No disponible en la informacion |
| ViSpec (receta oficial) | 0,31B | No disponible | 2,45 / 2,95 | No disponible | No disponible en la informacion |
| Medusa (base ViSpec) | 0,08B | No disponible | 1,51 / 1,61 | No disponible | No disponible en la informacion |

La comparación es en la misma categoría funcional (cabezales de borrador para decodificación especulativa sobre un VLM de 8B) y con el mismo target y presupuesto de verificación. GLANCE es el de mayor número de parámetros del grupo, pero también el que más tokens acepta por pasada de verificación en las cinco tareas evaluadas. Como alternativas de modelo completo (no de drafter) puede citarse el propio target Qwen3-VL-8B-Instruct, y como otro checkpoint de la familia, jungseob/Qwen2.5-VL-7B-GLANCE-b16 para el target Qwen2.5-VL-7B-Instruct.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere siempre el target Qwen/Qwen3-VL-8B-Instruct congelado; no puede usarse para generar respuestas por sí solo.
- Licencia MIT, permisiva para uso comercial, pero el modelo base Qwen3-VL-8B-Instruct tiene su propia licencia que debe verificarse por separado antes de un despliegue comercial.
- La garantía de salida idéntica a greedy se declara a temperatura 0 y en fp32 (60 prompts auditados); a temperaturas mayores o en bf16 no se documenta la equivalencia exacta.
- El entrenamiento del drafter se limita a 16.000 filas sobre COCO y TextVQA, por lo que la longitud de aceptación fuera de dominios de VQA general (documentos muy largos, dominios especializados, idiomas distintos del inglés) no está evaluada.
- Sesgos: al heredar las salidas del target, el drafter no introduce sesgos propios, pero tampoco los corrige; los sesgos del modelo objetivo se trasladan íntegramente.
- Riesgo de alucinación: idéntico al del target en decodificación greedy; la decodificación especulativa no aumenta ni reduce la tasa de alucinación mientras se cumpla la condición de sin pérdida.
- Idiomas: no declarados en la ficha; la cobertura multilingüe depende exclusivamente de Qwen3-VL-8B-Instruct.
- Requiere `trust_remote_code=True` para cargar el cabezal con Transformers, lo que implica ejecutar código del repositorio; conviene auditar `dflash.py` antes de desplegarlo.
- El soporte de servidores de inferencia documentado se limita a SGLang 0.5.6; la integración con vLLM, TGI o llama.cpp no está confirmada en la información disponible.
- El repositorio tiene un uso muy bajo (49 descargas, 0 likes) y una fecha de creación reciente (19 de diciembre de 2026); el ecosistema de herramientas alrededor del checkpoint puede ser inmaduro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungseob/GLANCE-Qwen3-VL-8B
- Modelo base (target): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Checkpoint hermano para Qwen2.5-VL-7B: https://huggingface.co/jungseob/Qwen2.5-VL-7B-GLANCE-b16
- Paper GLANCE (arXiv:2609.00355): https://arxiv.org/abs/2609.00355
- Paper DFlash (arXiv:2602.06036): https://arxiv.org/abs/2602.06036
- Repositorio GitHub: https://github.com/js-lee-AI/GLANCE
- Página del proyecto: https://js-lee-ai.github.io/GLANCE/
- Proyecto DFlash: https://z-lab.ai/projects/dflash/
