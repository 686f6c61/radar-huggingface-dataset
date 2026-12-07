# eduardoworrel/SmolLM3-3B-LGPD-LoRA

## Resumen

SmolLM3-3B-LGPD-LoRA es un adaptador LoRA con una cabeza de clasificación (pointer head) desarrollado por eduardoworrel sobre el modelo base SmolLM3-3B de Hugging Face. Su propósito es especializar el modelo en la evaluación de requisitos de transparencia en políticas de privacidad brasileñas conforme a la LGPD (Lei Geral de Proteção de Dados). Dado un pasaje en portugués y un requisito de transparencia, el modelo responde "Sim" o "Não" en un único forward pass, devolviendo además una probabilidad y un margen de decisión.

El modelo resuelve un problema muy concreto: la verificación automática de si un fragmento de política de privacidad aborda o no un requisito de transparencia específico, sin necesidad de generación autoregresiva. Para ello combina un adaptador LoRA sobre el transformer base con una cabeza de tipo pointer que puntúa las opciones " Sim" y " Não" mediante producto escalar entre representaciones ocultas. Es relevante porque ofrece una alternativa ligera y determinista a los pipelines de clasificación basados en LLM generativos, con un coste de inferencia de un solo paso.

El adaptador ocupa aproximadamente 0,1 GB en el repositorio y se distribuye bajo licencia CC BY 4.0. Está pensado para ejecutarse tanto en servidor (vía PEFT y transformers) como en navegador mediante un hermano ONNX int4 con WebGPU. Su alcance es deliberadamente acotado: clasificación binaria de transparencia en portugués, con transferencia zero-shot evaluada en inglés (GDPR y CCPA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (SmolLM3-3B) + pointer head (q/k, dim 256) |
| Parametros totales | No disponible (adaptador LoRA de ~0,1 GB; base SmolLM3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (merge en la variante lgpd_only); int4 disponible en el hermano ONNX |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (adaptador PEFT + head.safetensors); ONNX int4 en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre SmolLM3-3B, un transformer decoder de 3.000 millones de parámetros. Sobre las representaciones del modelo base se añade una pointer head que calcula P(opción) = softmax_k(q(h_decide) · k(h_option_end) / 16), donde q y k son proyecciones de dimensión 256. La cabeza puntúa directamente los tokens de opción " Sim" y " Não" (con espacio inicial), de modo que la decisión se obtiene en un único forward pass sin generación autoregresiva. El prompt incluye marcadores de decisión y de fin de opción cuyo layout exacto se documenta en el manifest.pt.json del repositorio ONNX hermano.

El entrenamiento se realizó sobre políticas de privacidad brasileñas del corpus Claudinha (Tocchini et al., Zenodo 13371639, CC BY 4.0), con un anotador por cláusula, complementado con datos sintéticos Kev (legacy_policy, compositional). La variante evaluada, `lgpd_only`, se entrenó durante 1 epoch con merge en bf16. No se entrenó con datos GDPR ni CCPA; las evaluaciones en inglés son transferencia zero-shot. La separación System 1 / System 2 y la política de margen provienen de la idea CT0 de Alias Robotics, y el patrón de respuesta tipada con margen se implementa en la librería s1s2.

## Capacidades

- Clasificación binaria de transparencia: responde "Sim" o "Não" a si un pasaje de política de privacidad aborda un requisito de transparencia concreto.
- Salida tipada con probabilidad y margen: devuelve la probabilidad softmax sobre las dos opciones y un margen de decisión, útil para umbrales y abstención.
- Decisión en un solo forward pass (System 1): no requiere decodificación autoregresiva, lo que reduce latencia y coste.
- System 2 bajo demanda: el patrón s1s2 permite invocar razonamiento adicional cuando el margen es bajo.
- Transferencia zero-shot a inglés: evaluación en GDPR y CCPA sin entrenamiento específico.
- Ejecución en navegador: el hermano ONNX int4 con WebGPU permite inferencia local en el cliente.
- No soporta tool calling, agentes multi-paso ni visión; es un clasificador especializado, no un asistente general.

## Casos de uso

- Auditoría de transparencia en políticas de privacidad: dado un requisito de transparencia y un fragmento de política en portugués, el modelo indica si el pasaje lo aborda, con probabilidad y margen para priorizar revisiones humanas.
- Triaje previo a revisión legal: clasificar automáticamente cientos de cláusulas y derivar solo las de margen bajo o respuesta negativa a un revisor humano, reduciendo el coste de auditoría.
- Monitorización de cambios normativos: al actualizarse la LGPD o sus guías, ejecutar el modelo sobre el corpus de políticas para detectar qué fragmentos dejan de cubrir los requisitos.
- Cumplimiento en el navegador: usando el ONNX int4 con WebGPU, ejecutar la clasificación en el cliente sin enviar el texto de la política a un servidor, lo que encaja con requisitos de privacidad.
- Investigación comparada de marcos regulatorios: aprovechar la transferencia zero-shot a GDPR y CCPA para estudiar la cobertura de transparencia entre jurisdicciones, con la cautela de que no fue entrenado en esos marcos.
- Generación de datasets etiquetados: usar las salidas con margen alto como etiquetas débiles para preentrenar o evaluar otros clasificadores de cumplimiento.
- Filtrado en pipelines de extracción documental: integrar la cabeza como etapa de clasificación tras un extractor de cláusulas, descartando pasajes irrelevantes antes de un análisis más costoso.

## Benchmarks y rendimiento

Resultados en conjunto de test held-out, balanced accuracy de la pointer head, bf16, variante `lgpd_only` (1 epoch, merge bf16):

| Conjunto de test | Balanced accuracy (%) |
|---|---|
| LGPD (portugués), n = 802 | 78,2 |
| GDPR (inglés, transferencia zero-shot), n = 558 | 75,3 |
| CCPA (inglés, transferencia zero-shot), n = 420 | 74,5 |

La variante `lgpd_only_k` (2 epochs, merge fp32) no fue evaluada en el conjunto de test held-out. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA y la cabeza son ligeros (~0,1 GB); el modelo base SmolLM3-3B en bf16 requiere aproximadamente 6 GB de VRAM, y en int4 alrededor de 2 GB.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para servidor de gama alta en consumer.
- Cabe en GPU consumer: sí, el modelo base en bf16 cabe en GPUs con 8 GB o más; en int4 puede ejecutarse en GPUs de 4-6 GB.
- Despliegue: transformers + PEFT para el adaptador safetensors; ONNX Runtime con WebGPU para el hermano int4 en navegador; vLLM o TGI no aplican directamente porque la salida es clasificación con cabeza pointer, no generación.
- Latencia y throughput: no disponibles de forma publicada; al ser un único forward pass, la latencia es sustancialmente menor que la de un LLM generativo del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-LGPD-LoRA | Base 3B + LoRA + head | No disponible | Clasificación de transparencia LGPD | CC BY 4.0 | Hugging Face |
| SmolLM3-3B (base) | 3B | No disponible | Generación general | Apache-2.0 | Hugging Face |
| alias3-web (Alias Robotics) | No disponible | No disponible | Clasificación web / seguridad | No disponible | Hugging Face |
| Clasificadores BERT de políticas | ~0,1-0,3B | 512 tokens típicamente | Clasificación de texto | Variable | Hugging Face |

La comparación con clasificadores BERT es orientativa: el enfoque pointer head sobre un decoder de 3B ofrece mayor capacidad de representación pero mayor coste que un encoder pequeño. No se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con políticas de privacidad brasileñas (corpus Claudinha, un anotador por cláusula); GDPR y CCPA nunca se usaron en entrenamiento, por lo que los resultados en inglés son transferencia zero-shot y no garantizan generalización.
- El modelo indica si un pasaje aborda un requisito de transparencia, no si la política cumple la ley; no constituye asesoramiento legal.
- Las palabras de opción están fijadas exactamente a " Sim" y " Não" (con espacio inicial); traducciones u otras variantes cambian el prompt y rompen la cabeza.
- Riesgo de alucinación bajo en la tarea binaria, pero la probabilidad y el margen deben calibrarse por dominio antes de usarse como umbrales automáticos.
- Un solo anotador por cláusula en el corpus de entrenamiento puede introducir sesgo de anotación.
- La licencia CC BY 4.0 exige atribución; el modelo base SmolLM3-3B es Apache-2.0 y los datos Kev y Claudinha mantienen sus atribuciones respectivas.
- El alcance es acotado: no es un asistente general, no soporta tool calling ni agentes, y su uso fuera de la clasificación de transparencia en portugués no está validado.
- La variante `lgpd_only_k` no fue evaluada en held-out, por lo que no se recomienda su uso en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/SmolLM3-3B-LGPD-LoRA
- Hermano ONNX int4: https://huggingface.co/eduardoworrel/SmolLM3-3B-LGPD-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Librería s1s2: https://github.com/eduardoworrel/s1s2
- Corpus Claudinha: https://zenodo.org/records/13371639
- Receta de entrenamiento Kev: https://github.com/jaredpalmer/kev
- Predecesor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
