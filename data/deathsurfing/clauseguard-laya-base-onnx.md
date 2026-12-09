# DeathSurfing/clauseguard-laya-base-onnx

## Resumen

ClauseGuard Laya base (ONNX) es una exportación al formato ONNX del checkpoint base multilingüe Laya, un modelo desarrollado por convaiinnovations y reempaquetado por el usuario DeathSurfing para el proyecto ClauseGuard, orientado a la revisión local de contratos. El modelo no está afinado para tareas legales: es el checkpoint base, y sus salidas de riesgo no constituyen asesoramiento jurídico ni una declaración sobre la legislación de la India. Su relevancia radica en que ofrece una vía de despliegue en navegador mediante ONNX Runtime Web y WebGPU, con variantes cuantizadas pensadas para ejecución local sin servidor.

El repositorio incluye el modelo en fp32 para servidor y tres variantes para navegador (fp16, int8 e int4), todas con las mismas entradas y salidas. La ventana de contexto es de 1.024 tokens, lo que limita su uso a fragmentos cortos de contrato. El modelo expone tres preguntas de salida: `decision` (accept / redline / escalate), `risk` (low / medium / high / critical) y `review` (yes/no).

La ficha se basa únicamente en la información disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base Laya, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | fp32, fp16, int8 dinamica, int4 (MatMulNBits + GatherBlockQuantized) |
| Idiomas soportados | multilingue (segun checkpoint base; lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data en fp32; variantes fp16, int8 e int4) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del checkpoint base Laya ni el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de exportación: se generó con la herramienta `laya-rust/tools/export_onnx.py` del repositorio de GitHub del proyecto, produciendo un grafo ONNX fusionado con los pesos en `model.onnx.data`. El repositorio incluye un `rl_agent_config.json` que sugiere un componente de agente con refuerzo, pero su contenido no se describe en la información disponible.

La innovación técnica destacable no está en el entrenamiento sino en el empaquetado: la exportación ofrece variantes cuantizadas específicas para WebGPU, con mediciones de latencia en Chrome con ONNX Runtime Web 1.31.1 sobre una RTX 4080 SUPER. La variante int4 emplea cuantización de bloques (`MatMulNBits` y `GatherBlockQuantized`), y la int8 usa cuantización dinámica que, según la model card, provoca que los nodos `MatMulInteger` caigan a la CPU del navegador.

## Capacidades

- Clasificación de decisiones contractuales: produce una etiqueta `decision` con valores accept, redline o escalate.
- Evaluación de riesgo: genera una etiqueta `risk` con niveles low, medium, high o critical.
- Indicador de revisión: emite una marca `review` con valores yes/no.
- Procesamiento multilingüe: heredado del checkpoint base Laya (lista de idiomas no disponible).
- Ejecución local en navegador: soportada mediante ONNX Runtime Web con WebGPU.
- Ejecución en servidor: variante fp32 con runtime ONNX.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Revisión de cláusulas en el navegador: cargar la variante int4 (186 MB) o fp16 (646 MB) con ONNX Runtime Web y evaluar fragmentos de contrato de hasta 1.024 tokens sin enviar datos a un servidor, adecuado para entornos con requisitos de privacidad.
- Filtro previo en pipelines de contratos: usar la salida `review` para decidir qué cláusulas requieren revisión humana y cuáles pueden aceptarse automáticamente, reduciendo el volumen de revisión manual.
- Clasificación de riesgo en herramientas internas: integrar la etiqueta `risk` en un panel de gestión contractual para priorizar cláusulas de riesgo alto o crítico.
- Asistencia a equipos legales con despliegue ligero: ejecutar la variante fp16 en una estación de trabajo con GPU de consumo para obtener respuestas rápidas (77 ms a 1.024 tokens en la RTX 4080 SUPER medida) en tareas de triaje.
- Demostraciones y prototipos web: usar la variante int4 con caché tras la primera descarga para mostrar funcionalidad de análisis contractual en una aplicación web sin backend.
- Evaluación comparativa de cuantizaciones: emplear las cuatro variantes para medir el impacto de la cuantización en la fidelidad de las etiquetas antes de elegir una configuración de producción.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de latencia en navegador con ONNX Runtime Web 1.31.1 WebGPU sobre una RTX 4080 SUPER, con seis marcadores, mediana de tres ejecuciones tras calentamiento:

| Variante | 128 tokens | 512 tokens | 1024 tokens | Veredicto |
|---|---|---|---|---|
| fp32 | 29 ms | 50 ms | 87 ms | baseline |
| fp16 | 41 ms | 58 ms | 77 ms | mejor fidelidad |
| int4 | 48 ms | 127 ms | 264 ms | mejor relacion tamano/velocidad |
| int8 | 674 ms | 2,0 s | 4,2 s | no usar en WebGPU |

En cuanto a fidelidad de etiquetas sobre un conjunto de prueba de dos cláusulas: fp16 coincide exactamente con fp32; int4 acertó 14/16 decisiones, 14/16 niveles de riesgo y 16/16 marcas de revisión; int8 acertó 14/16 decisiones, 10/16 niveles de riesgo y 8/16 marcas de revisión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los pesos orienta: fp32 requiere el mayor espacio (el repositorio completo ocupa 2,5 GB), fp16 646 MB, int8 335 MB e int4 186 MB.
- GPU recomendadas: la medición se realizó en una RTX 4080 SUPER; no se documentan otras GPU.
- GPU de consumo: las variantes fp16 e int4 están pensadas para ejecución en navegador con WebGPU, por lo que caben en GPU de consumo compatibles con WebGPU.
- Despliegue: ONNX Runtime Web (WebGPU) para navegador; runtime ONNX en servidor con la variante fp32. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ver tabla de benchmarks; int8 no es adecuada para WebGPU por la caída de nodos a CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El checkpoint base Laya (convaiinnovations/laya) es el referente directo, pero no se detallan sus parámetros, contexto ni rendimiento en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ClauseGuard Laya base (ONNX) | no disponible | 1.024 tokens | Apache-2.0 | ONNX (fp32/fp16/int8/int4) |
| Laya (upstream) | no disponible | no disponible | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- El modelo es el checkpoint base, no está afinado para tareas legales; sus salidas de riesgo no constituyen asesoramiento jurídico ni una declaración sobre la legislación de la India.
- Ventana de contexto muy limitada (1.024 tokens), insuficiente para contratos completos; requiere fragmentación.
- La variante int8 degrada notablemente la fidelidad (10/16 en riesgo, 8/16 en revisión) y no debe usarse en WebGPU; solo para CPU o WASM.
- La variante int4 pierde algo de fidelidad (14/16 en decisiones y riesgo) frente a fp16, que coincide con fp32 en la prueba documentada.
- No se documentan sesgos conocidos, riesgo de alucinación ni lista de idiomas soportados.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad legal de las salidas.
- El repositorio tiene muy pocas descargas (37) y ningún like, lo que sugiere poca validación comunitaria.
- No se documentan requisitos de hardware fuera de la RTX 4080 SUPER medida.

## Enlaces

- Hugging Face: https://huggingface.co/DeathSurfing/clauseguard-laya-base-onnx
- Modelo upstream Laya: https://huggingface.co/convaiinnovations/laya
- Repositorio GitHub del proyecto: https://github.com/NandhaKishorM/laya
