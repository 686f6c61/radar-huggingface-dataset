# eduardoworrel/SmolLM3-3B-GDPR-LGPD-LoRA

## Resumen

SmolLM3-3B GDPR + LGPD privacy specialist es un adaptador LoRA con cabeza de puntero (pointer head) construido sobre el modelo base HuggingFaceTB/SmolLM3-3B, desarrollado por el usuario eduardoworrel. El modelo resuelve una tarea muy concreta de clasificación de texto: dada una cláusula de política de privacidad y un requisito de transparencia, responde Sí o No en un único forward pass, devolviendo además una probabilidad y un margen asociados a la decisión. Está especializado en el reglamento europeo GDPR (en inglés) y en la ley brasileña LGPD (en portugués).

La relevancia actual del modelo reside en su enfoque de eficiencia: en lugar de generar texto libre, utiliza una cabeza tipada que lee los estados ocultos del token de decisión y de los tokens de cada opción, calculando la probabilidad mediante un producto escalar entre query y key de dimensión 256. Esto permite un patrón "System 1" (respuesta rápida y tipada con margen) con la posibilidad de invocar un "System 2" bajo demanda, según el autor.

El adaptador tiene un tamaño de repositorio de 0,1 GB y se distribuye bajo licencia GPL-3.0, condicionada por el corpus de entrenamiento GDPR-Transparency-200. Existe un sibling ONNX int4 preparado para ejecución en navegador vía WebGPU a través de la librería s1s2. El modelo no genera texto: clasifica y devuelve una etiqueta con métricas de confianza.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (SmolLM3-3B) con pointer head tipada (q/k de dimensión 256) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene 3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El adaptador se distribuye en safetensors (fp32 tras merge); existe sibling ONNX int4 |
| Idiomas soportados | Inglés (GDPR) y portugués (LGPD) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (adaptador LoRA + head.safetensors); ONNX int4 en el sibling |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre SmolLM3-3B (transformer decoder de Hugging Face, Apache-2.0), al que se añade una cabeza de puntero que proyecta los estados ocultos en queries y keys de dimensión 256. La probabilidad de cada opción se calcula como softmax sobre el producto escalar entre la query del token de decisión y la key del token final de cada opción, escalado por 16. Las opciones están fijadas literalmente: " Yes" y " No" en inglés, y " Sim" y " Não" en portugués; cualquier otra palabra cambia el prompt y rompe el funcionamiento de la cabeza.

Los datos de entrenamiento combinan el corpus GDPR-Transparency-200 (inglés, GPL-3.0), el corpus Claudinha (portugués, CC BY 4.0) y datos sintéticos Kev (legacy_policy y composicionales, Apache-2.0). La variante principal reportada usa 2 épocas con la regla de learning rate de Kev y merge en fp32; existe también una variante de 1 época con merge en fp32. La innovación técnica destacable es el patrón System 1 / System 2 con puerta de margen, heredado del proyecto CT0 de Alias Robotics y del paper Browser Immune System.

## Capacidades

- Clasificación binaria tipada de cláusulas de política de privacidad frente a requisitos de transparencia (GDPR en inglés, LGPD en portugués).
- Respuesta en un único forward pass con probabilidad y margen asociados a la decisión.
- Transferencia zero-shot al régimen CCPA (inglés), sin entrenamiento específico.
- Patrón System 1 / System 2: respuesta rápida con puerta de margen y derivación a un modo de razonamiento más costoso bajo demanda.
- Ejecución en navegador mediante el sibling ONNX int4 y WebGPU a través de la librería s1s2.
- Soporte de dos idiomas: inglés y portugués.
- No realiza generación de texto libre, tool calling, agentes ni razonamiento multi-paso general.

## Casos de uso

- Auditoría automatizada de políticas de privacidad: dado un corpus de políticas de apps o webs, el modelo evalúa cada cláusula frente a un requisito de transparencia y devuelve una etiqueta con probabilidad y margen, permitiendo priorizar revisiones humanas por nivel de confianza.
- Cumplimiento GDPR en inglés: verificación sistemática de si una política aborda requisitos concretos de transparencia del reglamento europeo, integrándose en pipelines de revisión legal interna.
- Cumplimiento LGPD en portugués: análisis de políticas brasileñas con el mismo patrón, útil para equipos de privacidad que operan en Brasil.
- Triaje previo a revisión legal: uso del margen de decisión como señal de incertidumbre para enrutar solo los casos dudosos a abogados, reduciendo el volumen de revisión manual.
- Monitorización continua de cambios en políticas publicadas: ejecución periódica sobre políticas actualizadas para detectar cláusulas que dejen de cubrir un requisito de transparencia.
- Evaluación en navegador sin backend: despliegue del sibling ONNX int4 con WebGPU para demos, formación o herramientas de análisis local que no envían datos de políticas a un servidor.
- Investigación sobre clasificación tipada y puertas de margen: el adaptador y su receta sirven como referencia reproducible para estudiar patrones System 1 / System 2 en modelos pequeños.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test held-out, balanced accuracy de la cabeza de puntero, pesos fp32, variante Kev-faithful (2 épocas), con intervalos de confianza del 95 % por cluster-bootstrap:

| Conjunto | Balanced accuracy (%) |
|---|---|
| GDPR (inglés), n = 558 | 83,7 [81,1; 85,7] |
| LGPD (portugués), n = 802 | 81,0 [75,8; 87,2] |
| CCPA (inglés, zero-shot), n = 420 | 75,2 [71,3; 79,2] |

Variante alternativa (1 época, adaptador conjunto con merge fp32), mismo test held-out: GDPR 83,9 / LGPD 80,5 / CCPA 74,0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,1 GB y el modelo base SmolLM3-3B requiere aproximadamente entre 6 y 7 GB en bf16, y en torno a 2 GB en cuantización int4.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en bf16; el sibling ONNX int4 está pensado para ejecución en navegador con WebGPU.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más para bf16, y en configuraciones menores con int4.
- Opciones de despliegue: transformers + peft para el adaptador safetensors; ONNX Runtime GenAI con WebGPU para el sibling int4; la librería s1s2 para el patrón tipado con margen.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base SmolLM3-3B (Apache-2.0, 3B parámetros) es el punto de partida sobre el que se construye este adaptador; el adaptador añade la tarea específica de clasificación GDPR/LGPD con cabeza tipada y licencia GPL-3.0.

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| SmolLM3-3B GDPR + LGPD (este) | Adaptador sobre 3B | No disponible | Clasificación GDPR/LGPD tipada | GPL-3.0 |
| SmolLM3-3B (base) | 3B | No disponible | Generación de texto general | Apache-2.0 |
| Alternativas de clasificación de políticas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo indica si un pasaje aborda un requisito de transparencia, no si la política cumple la ley; no constituye asesoramiento legal.
- Entrenado solo con políticas de apps (GDPR en inglés) y políticas brasileñas (LGPD en portugués, un anotador por cláusula); CCPA nunca se usó en entrenamiento, solo en evaluación zero-shot.
- Las opciones están fijadas literalmente (" Yes"/" No" en inglés, " Sim"/" Não" en portugués); traducciones u otras palabras rompen el funcionamiento de la cabeza.
- Licencia GPL-3.0 impuesta por los datos de entrenamiento GDPR-Transparency-200; esto condiciona el uso comercial y la redistribución.
- Riesgo de alucinación inherente a la clasificación: el margen y la probabilidad deben usarse como señal de incertidumbre, no como certeza.
- Sin soporte de generación de texto, tool calling ni agentes generales; es una herramienta de clasificación especializada.
- Sesgos no documentados en la información disponible.
- Limitaciones de contexto e idioma: solo inglés y portugués, y no se especifica la longitud máxima de pasaje soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/SmolLM3-3B-GDPR-LGPD-LoRA
- Sibling ONNX int4: https://huggingface.co/eduardoworrel/SmolLM3-3B-GDPR-LGPD-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Librería s1s2: https://github.com/eduardoworrel/s1s2
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
- Corpus LGPD Claudinha: https://zenodo.org/records/13371639
- Herramienta de anotación GDPR: https://github.com/tomcory/privacy-policy-annotator
- Repositorio Kev: https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
