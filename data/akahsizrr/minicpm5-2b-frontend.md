# Akahsizrr/MiniCPM5-2B-Frontend

## Resumen

MiniCPM5-2B-Frontend es un ajuste fino de parametros completos de openbmb/MiniCPM5-2B, desarrollado por el usuario Akahsizrr, orientado a la generacion de diseno y codigo frontend autocontenido y sin conexion. El modelo parte de una base de 2.516.756.480 parametros y se ha entrenado con todas sus capas y embeddings destrabados (42 capas transformer mas lm_head) mediante una cadena de posentrenamiento que combina SFT, SFT de reparacion quirurgica con parches y RL online con jueces VLM.

La propuesta es relevante porque ataca un problema concreto de los modelos de codigo pequenos: la generacion de aplicaciones HTML/CSS/JS de una sola pieza sin dependencias externas (sin CDNs, fuentes remotas ni importmap), algo critico en entornos offline, sandboxes y pipelines de evaluacion reproducibles. Ademas introduye un mecanismo de reparacion basado en etiquetas SEARCH que permite iterar sobre artefactos parciales en lugar de regenerar el archivo entero.

El modelo esta publicado bajo licencia Apache 2.0, con pesos en safetensors y arquitectura Llama, aunque la informacion disponible sobre su arquitectura especifica (ratio de atencion lineal, GQA, etc.) es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (42 capas; detalles fine-grained no disponibles) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (YaRN 2.0x sobre 131.072 base) |
| Tipos de cuantizacion | No disponible (numeros no especificados en la model card) |
| Idiomas soportados | Ingles (tag de idioma: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 5.0 GB) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-2B, un transformer de 42 capas con embeddings destrabados (embed_tokens y lm_head independientes), y se ha entrenado con parametros completos: FP32 en pesos maestros y AdamW fusionado FP32 sobre los dos embeddings y las 42 capas. El contexto nativo es de 131.072 tokens, extensible a 262.144 con YaRN 2.0x y rope_theta 5,0e6. Se implementaron megakernels de Triton para cross-entropy troceada y z-loss, evitando la explosion de memoria del logit [T, V] hasta 24.576 tokens en una A100-80GB.

El pipeline de posentrenamiento consta de tres fases: SFT inicial; SFT de reparacion quirurgica de-templated (v5), que ensena a emitir parches incrementales con etiquetas SEARCH; y RL online con un juez VLM (Qwen3-VL-4B-Instruct) usando CISPO con consciencia de signo y Dr.GRPO. Como capa de verificacion se utiliza un verificador unificado con Playwright, axe-core y comprobaciones de Liquid Glass, shadcn/ui, anti-plantilla, propagacion de JS crudo, eco de numeros de linea y dependencias CDN. La model card documenta explicitamente episodios de reward hacking en checkpoints intermedios, donde el modelo colapsaba hacia una sola plantilla liquid_glass_gen; se corrigio en las versiones v4 y v5.

## Capacidades

- Generacion de aplicaciones frontend autocontenidas en HTML, CSS y JavaScript sin dependencias externas (sin CDN, fuentes remotas ni importmap).
- Diseno visual orientado a Liquid Glass, shadcn/ui y rediseno estilo Dribbble.
- Reparacion quirurgica de artefactos parciales mediante etiquetas SEARCH, sin regenerar el archivo completo.
- Modo de razonamiento extenso con etiquetas think cuando enable_thinking esta activo.
- Eficiencia de tokens: reduce la longitud de razonamiento en iteraciones iniciales respecto al modelo base.
- Procesamiento de prompts y artefactos de gran tamano (hasta 262.144 tokens de contexto), lo que permite ciclos iterativos de edicion.
- Generacion de dashboards, formularios, tablas y visualizaciones SVG o canvas de una sola pieza.
- No disponible: tool calling, function calling, uso de agentes con herramientas externas, vision y audio no documentados.

## Casos de uso

- Prototipado rapido de interfaces offline: generar una app interactiva completa en HTML/CSS/JS que funcione sin conexion a internet, apta para demos en ferias, entornos air-gapped o presentaciones sin wifi.
- Generacion de paginas de captacion para marketing: producir landing pages con estetica Liquid Glass o shadcn/ui sin depender de frameworks externos que fallen por problemas de CDN.
- Reparacion incremental de frontends generados por otros modelos: usar el modo SEARCH para parchear solo los campos defectuosos de un artefacto existente sin regenerar todo, reduciendo coste y latencia.
- Generacion de dashboards ejecutivos y CRM: el modelo es capaz de emitir tablas pobladas con datos de ejemplo, inserciones SVG y estados con badges, como muestran sus ejemplos de evaluacion.
- Educacion y ensenanza de frontend: producir ejemplos autocontenidos y ejecutables localmente para ilustrar patrones CSS y JS sin dependencias.
- Pipelines de evaluacion y benchmarking: como generador reproducible en sandboxes de Chromium headless, ya que el modelo evita solicitudes HTTP externas y ello permite bloqueo a nivel de red.
- Rediseno visual de paginas existentes: transformar un wireframe basico en una interfaz estetica de nivel editorial o de producto, como se documenta en la comparativa Specialist-6.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo base con la version final (v5) en modo de razonamiento maximo. La evaluacion se ejecuto en Chromium headless offline con 0 solicitudes externas y un conjunto de prompts excluidos de cualquier entrenamiento.

### Core-10 (10 prompts de frontend offline)

| Modelo | Strict Pass | Completados | Iteraciones medias | Tokens de finalizacion totales | Think iter-1 medio / mediano | Parches quirurgicos | Plantilla / JS crudo / eco / CDN |
|---|---|---|---|---|---|---|---|
| openbmb/MiniCPM5-2B (base) | 0 / 10 | 10 / 10 | 6,00 | 964.676 | 137.800c / 97.562c | 5 | no disponible |
| Stage-1 SFT | 0 / 10 | 10 / 10 | 6,00 | 191.500 | 6.060c / 678c | 7 | 0 / 0 / no disponible / 0 |
| MiniCPM5-2B-Frontend (v5) | 2 / 10 | 9 / 10 | 5,44 | 301.341 (3,2x menos) | 11.865c / 654c (mediana 149x mas corta) | 12 | 0 / 0 / 0 / 0 |

Nota: 10_neon_tower_defense alcanzo el timeout de pared de 1500 s durante la iteracion 3; su mejor artefacto cerrado fue promovido y auditado. Los aciertos (05_solar_system_3d y 08_physics_sandbox) pasaron via reparacion SEARCH.

### Specialist-6 (Liquid Glass, shadcn/ui, rediseno Dribbble)

| Modelo | Strict Pass | Iteraciones medias | r_prog medio | r_craft medio | Tokens de finalizacion | Think iter-1 medio | Parches quirurgicos | JS crudo / eco / CDN / filter-ID residual |
|---|---|---|---|---|---|---|---|---|
| openbmb/MiniCPM5-2B (base) | 1 / 6 | 3,50 | 0,4618 | 0,7204 | 156.943 | 2.479,8c | 0 | no disponible |
| MiniCPM5-2B-Frontend (v5) | 0 / 6 | 4,00 | 0,4846 | 0,9576 (+32,9%) | 95.756 (-39,0%) | 782,2c (-68,5%) | 6 | 0 / 0 / 0 / 2 |

La mejora en artesania visual (r_craft) del 32,9% se obtiene a costa de un estricto pass rate que pasa de 1/6 a 0/6 due a errores de runtime en apps interactivas de 17K-51K caracteres. Los pares residuales filter-ID aparecen en los prompts liquid-glass 11 y 12.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible numericamente en la model card, pero para 2.517B de parametros se espera que una cuantizacion de 8 bits ronde 3 GB y una de 16 bits ronde 6 GB; los megakernels de entrenamiento se validaron en A100-SXM4-80GB con secuencias de 14.336-24.576 tokens.
- GPU recomendadas: A100-SXM4-80GB para reproducir el pipeline completo y evaluaciones con contexto largo (262.144 tokens); H100 o H200 para producir-callback en tiempos menores; RTX 4090 / 3090/4080 como opcion consumer razonable si el contexto se limita (no confirmado en la model card).
- Caben en GPU consumer: si, en principio, con cuantizaciones habituales de pesos (no se detallan cuantizaciones especificas en la model card).
- Opciones de despliegue: Transformers con safetensors; vLLM y llama.cpp/Ollama son compatibles con arquitecturas Llama y pesos safetensors, aunque no se mencionan explicitamente en la informacion proporcionada.
- Latencia y throughput: no disponible, aunque el modelo reporta 301.341 tokens totales en 10 prompts del Core-10 y 95.756 en Specialist-6, cifras utiles para estimar coste por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Frontend | 2.516.756.480 | 262.144 (YaRN 2.0x) | Frontend offline autocontenido + reparacion SEARCH | Apache 2.0 | HF |
| openbmb/MiniCPM5-2B | No disponible (base de 2,5B aprox.) | 131.072 nativo | Modelo base generalista de razonamiento | Apache 2.0 (segun tag) | HF |
| Qwen3-VL-4B-Instruct | No disponible | No disponible | Juez VLM usado en evaluacion, no en despliegue | No disponible | No disponible |
| Modelos equivalentes de 2-3B para codigo frontend | No disponible | No disponible | Varios | Varios | No disponible |

La unica comparativa cuantitativa documentada es con el propio modelo base (ver tabla de benchmarks), donde la version ajustada mejora en estrictos (2/10 frente a 0/10), reduce tokens y acorta el razonamiento, aunque pierde el unico acierto estricto en Specialist-6 a cambio de una mejora sustancial en calidad visual. No se han publicado comparativas frente a terceros en la informacion disponible.

## Limitaciones y advertencias

- Strict pass rate bajo: 2/10 en Core-10 y 0/6 en Specialist-6. Se recomienda validacion automatica (Playwright, axe-core) antes de publicar artefactos generados.
- Fiabilidad en artefactos grandes: en aplicaciones de 17K-51K caracteres persisten errores de runtime JS que dejan la pantalla en blanco (por ejemplo, 09_product_configurator).
- Sesgos y alucinaciones: no disponibles en la documentacion; los evaluadores deben asumir que los datos de ejemplo generados (filas de CRM, cifras financieras) son sinteticos.
- Encaje de idioma: el tag de idioma es en; no hay datos sobre rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion sin restricciones de uso, siempre que se mantengan avisos de copyright.
- Dependencias internas: el modelo esta entrenado para evitar CDNs, fuentes remotas e importmaps; si se requiere integracion con librerias externas, puede que la salida no incluya los enlaces oportunos.
- Reproducibilidad: la evaluacion se ejecuto en Chromium headless con bloqueo de red; sin ese bloqueo los resultados no son directamente extrapolables.
- Madurez: modelo con 0 descargas y 0 likes; no hay garantia de soporte ni mantenimiento por parte del autor.
- Arrastre de datos de entrenamiento: la model card reconoce que la version v5 conserva cadenas residuales de filter-id (liquidRefract) y literales de la etapa SFT, lo que puede contaminar salidas en prompts de liquid-glass.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Akahsizrr/MiniCPM5-2B-Frontend
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Juez VLM mencionado: Qwen3-VL-4B-Instruct (link no disponible en la informacion)
- Repositorio de evaluacion (run_frontend_bench.py): referenciado en la model card, URL no disponible
- Paper o blog tecnico del modelo: no disponible
