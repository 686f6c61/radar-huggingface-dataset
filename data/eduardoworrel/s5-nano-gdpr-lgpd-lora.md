# eduardoworrel/S5-nano-GDPR-LGPD-LoRA

## Resumen

S5-nano GDPR + LGPD es un adaptador LoRA con cabecera de puntero (pointer head) construido sobre el modelo base maritaca-ai/S5-nano, desarrollado por el usuario eduardoworrel. Resuelve una tarea muy concreta: dado un fragmento de una política de privacidad y un requisito de transparencia, responde Sí/No en un único forward pass, devolviendo además una probabilidad y un margen de decisión. No es un modelo generativo de propósito general, sino un clasificador especializado en privacidad con decisiones tipadas.

La relevancia actual reside en su enfoque de "System 1 / System 2": el adaptador responde de forma inmediata (System 1) y deja la verificación razonada (System 2) para cuando el margen de confianza es bajo. Está entrenado para GDPR en inglés y LGPD en portugués, con transferencia zero-shot a CCPA en inglés. El repositorio ocupa 0,1 GB y se distribuye bajo licencia GPL-3.0.

El modelo base S5-nano es de Maritaca AI (Apache-2.0). El adaptador se publica como PEFT con pesos safetensors y una cabecera de atención de dimensión 256, y cuenta con un hermano ONNX int4 para ejecución en navegador vía WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal S5-nano + pointer head (atención q/k, dim 256) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no especifica cifra en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (merge), fp32 (variante Kev-faithful); hermano ONNX int4 para navegador |
| Idiomas soportados | en, pt |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (PEFT LoRA + head.safetensors); ONNX int4 en repo hermano |

## Arquitectura y entrenamiento

El adaptador combina un LoRA sobre el modelo causal S5-nano con una cabecera de puntero que calcula P(opción) = softmax_k(q(h_decide) · k(h_option_end) / 16), donde q y k son proyecciones de dimensión 256 sobre los estados ocultos del token de decisión y del final de cada opción. La respuesta se obtiene en un solo forward pass, sin generación autoregresiva, lo que da lugar a decisiones tipadas con probabilidad y margen asociados.

El entrenamiento se realizó sobre tres fuentes: GDPR-Transparency-200 (GPL-3.0) para inglés, el corpus Claudinha (CC BY 4.0, Tocchini et al., Zenodo 13371639) para LGPD en portugués, y datos sintéticos Kev (legacy_policy, composicional, Apache-2.0). Se documentan dos variantes: la "Kev-faithful" (2 épocas, regla de learning rate de Kev, merge fp32) y la conjunta (1 época, merge bf16). Las palabras de opción están fijadas en el manifiesto: "Yes"/"No" en inglés y "Sim"/"Não" en portugués; traducciones u otras palabras alteran el prompt y no funcionan. La idea de separación System 1 / System 2 y la puerta por margen provienen de CT0 (Alias Robotics), con los precursores alias3-web y el paper Browser Immune System (arXiv 2611.15302).

## Capacidades

- Clasificación binaria de transparencia: determina si un fragmento de política de privacidad aborda un requisito de transparencia concreto.
- Respuesta tipada con probabilidad y margen en un solo forward pass (System 1).
- Verificación razonada bajo demanda cuando el margen es bajo (System 2, mediante política de margen).
- Transferencia zero-shot a CCPA en inglés (sin entrenamiento específico).
- Multilingüe limitado a inglés (GDPR/CCPA) y portugués (LGPD).
- Ejecución en navegador mediante el hermano ONNX int4 con WebGPU (patrón S1S2).
- No soporta tool calling, function calling ni razonamiento multi-paso general; no es un modelo de agentes.

## Casos de uso

- Auditoría automatizada de políticas de privacidad: procesar cláusulas de un sitio web y comprobar si cubren cada requisito de transparencia de GDPR, usando la probabilidad y el margen para priorizar revisiones humanas.
- Cumplimiento LGPD en portugués: clasificar políticas de empresas brasileñas frente a requisitos de transparencia, con las opciones "Sim"/"Não" fijadas por el manifiesto.
- Triaje en herramientas de compliance: descartar rápidamente cláusulas claramente cubiertas (margen alto) y derivar solo las dudosas a un revisor legal, reduciendo coste de revisión.
- Ejecución en navegador sin servidor: integrar el ONNX int4 en una extensión o web app que evalúe políticas en el propio cliente con WebGPU, sin enviar texto a un backend.
- Detección de brechas de transparencia en documentación de apps: comparar la política publicada con una checklist de requisitos y generar alertas por requisito no cubierto.
- Investigación en clasificación de textos legales: usar el adaptador como baseline reproducible de decisiones tipadas con margen, comparando variantes Kev-faithful y conjunta.
- Filtrado previo en pipelines de análisis contractual: preclasificar pasajes antes de un modelo generativo mayor, ahorrando coste computacional en la fase de cribado.

## Benchmarks y rendimiento

Conjunto de test held-out, balanced accuracy de la cabecera de puntero, pesos fp32, variante Kev-faithful:

| Conjunto | Balanced accuracy (%) |
|---|---|
| GDPR (inglés), n = 558 | 89,4 |
| LGPD (portugués), n = 802 | 83,4 |
| CCPA (inglés, transferencia zero-shot), n = 420 | 82,9 |

Variante conjunta (1 época, merge bf16): GDPR 87,1 / LGPD 80,5 / CCPA 81,2.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el adaptador LoRA y la cabecera ocupan muy poco (repo de 0,1 GB), pero el modelo base S5-nano debe cargarse en bfloat16 o fp32, por lo que el requisito real lo marca el base.
- GPU recomendadas: no disponible; por tamaño de repo, es probable que quepa en GPU consumer, pero no se confirma en la información.
- Cabe en GPU consumer: probablemente sí, sin dato confirmado; la variante ONNX int4 está pensada para WebGPU en navegador.
- Despliegue: transformers + peft (merge_and_unload), ONNX Runtime Web con WebGPU para el hermano int4, biblioteca s1s2 para runtime de navegador.
- Latencia y throughput: no disponibles; el diseño de un solo forward pass sugiere latencia baja frente a generación autoregresiva, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio autor menciona los precursores alias3-web (Alias Robotics) y el patrón CT0, pero sin tabla comparativa de parámetros, contexto ni rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| S5-nano GDPR+LGPD LoRA | no disponible | no disponible | GPL-3.0 | Clasificador de transparencia GDPR/LGPD |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con políticas de apps (GDPR, inglés) y políticas brasileñas (LGPD, portugués, un anotador por cláusula); CCPA nunca se usó en entrenamiento.
- Indica si un pasaje aborda un requisito de transparencia, no si la política cumple la ley; no constituye asesoramiento legal.
- Las palabras de opción están fijadas ("Yes"/"No", "Sim"/"Não"); traducciones u otras variantes rompen la cabecera.
- Licencia GPL-3.0 por los datos GDPR-Transparency-200; restringe el uso comercial propietario y obliga a mantener la licencia en obras derivadas.
- Riesgo de alucinación estructural bajo (no genera texto libre), pero la clasificación puede fallar en pasajes ambiguos o fuera de dominio.
- Cobertura lingüística limitada a inglés y portugués.
- Sin datos publicados de latencia, throughput ni comportamiento en producción a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/S5-nano-GDPR-LGPD-LoRA
- Hermano ONNX int4: https://huggingface.co/eduardoworrel/S5-nano-GDPR-LGPD-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Librería s1s2: https://github.com/eduardoworrel/s1s2
- Datos GDPR: https://github.com/tomcory/privacy-policy-annotator
- Corpus Claudinha: https://zenodo.org/records/13371639
- Receta y cabecera Kev: https://github.com/jaredpalmer/kev
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
