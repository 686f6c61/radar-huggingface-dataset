# AIMS2025/DeepSignal

## Resumen

DeepSignal es un ajuste fino basado en Qwen3 (etiqueta `qwen3`) especializado en control de semáforos y optimización del tráfico urbano, distribuido en formato GGUF para su ejecución en llama.cpp y LM Studio. Lo publica la cuenta AIMS2025 y el repositorio se distribuye como acceso restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. Su uso declarado es la generación de texto conversacional relacionada con la gestión de cruces e intersecciones, orientada a entornos de simulación.

El modelo parte de una arquitectura transformer de Qwen3 con 4.022.468.096 parámetros totales y viene cuantizado en GGUF dentro de un repositorio de 33,4 GB. El contexto, los parámetros activos y los idiomas no aparecen documentados en los metadatos de Hub disponibles, aunque los tags de la model card delegan la definición idiomática en paquetes de idioma; el comportamiento observado en los tags apunta a inglés y chino. Por su tamaño, no es un modelo MoE.

Su interés radica en ser un ejemplo de ajuste vertical: un modelo de 4B orientado a una tarea de ingeniería de tráfico concreta, empaquetado para ejecutarse en local vía llama.cpp. Dado que el repositorio está limitado a uso no comercial (CC BY-NC 4.0), cualquier despliegue en producción pública requeriría negociar una licencia alternativa con el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Qwen3, según tags) |
| Parametros totales | 4.022.468.096 (~4,0B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (no se especifican los niveles de cuantización en los metadatos disponibles) |
| Idiomas soportados | No disponible en los metadatos del Hub; los tags de idioma de la model card son `en`, `zh` |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | GGUF (para llama.cpp y LM Studio) |

## Arquitectura y entrenamiento

El modelo se anuncia como un ajuste sobre Qwen3, una familia de transformers dense con atención por softmax y ventana de contexto extensa en sus versiones oficiales. No obstante, la model card publicada en el Hub no incluye detalles sobre el proceso de ajuste: no consta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como SFT, RLHF o DPO. Tampoco se documenta ninguna innovación arquitectónica propia de DeepSignal.

Dada la orientación declarada (control de semáforos y optimización de tráfico en simulación), es razonable esperar que el ajuste se haya realizado sobre datos específicos de esa dominio, pero no hay información pública verificable que describa el corpus, el formato de las interacciones ni el protocolo de evaluación. Los tags `endpoints_compatible` y `conversational` indican que el modelo está preparado para servir a través de endpoints compatibles con API conversacional, pero se desconoce si el ajuste incluyó entrenamiento en formato chat con plantillas específicas.

## Capacidades

- Generación de texto conversacional: el modelo se encuadra en el pipeline `text-generation` y el tag `conversational`.
- Razonamiento y resolución de problemas en el dominio de tráfico: es su propósito explícito, según los tags `traffic-signal-control`, `traffic-optimization` y `simulation`.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede desplegarse detrás de servidores compatibles con la especificación de API de chat/completions.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: los tags apuntan a inglés y chino (`en`, `zh`), aunque la model card no lo confirma de forma explícita.
- Capacidades de visión o audio: no disponibles (el pipeline declarado es solo texto).
- Modo de razonamiento extendido: no disponible en los metadatos; el etiquetado como Qwen3 sugiere que podría heredar el comportamiento de la familia base, pero no se documenta.

## Casos de uso

- Diseño de planes de señalización: el modelo puede generar propuesta de fases y duraciones de semáforo a partir de una descripción textual del cruce y los flujos de tráfico, y devolver un plan estructurado que se exporta a un simulador (SUMO, VISSIM).
- Evaluación de escenarios contrafactuales: dada una configuración de intersección y un conjunto de volúmenes de tráfico, el modelo puede redactar el escenario, describir el resultado esperado en términos de demora o longitud de cola, y ayudar a iterar sobre candidatos de política.
- Análisis automático de informes de simulación: cargando en el prompt los resultados de una ejecución (tiempos de verde, demoras medias, throughput), el modelo puede producir un resumen interpretativo y sugerir ajustes de calendario semafórico.
- Asistente en un centro de control de tráfico: integrado en una aplicación conversacional de back-office, actúa como copiloto para un operador que consulta el efecto de cambios semafóricos sobre la red, con explicaciones en lenguaje natural.
- Generación de scripts de configuración: el modelo puede traducir una especificación funcional de una intersección a un fragmento de código o fichero de configuración compatible con un simulador de tráfico, reduciendo el trabajo manual de puesta en marcha.
- Investigación académica en ingeniería de tráfico: dado su carácter no comercial, encaja en proyectos universitarios que necesiten un modelo local desplegable por llama.cpp sin depender de APIs externas, ideal para experimentos repetibles y con restricciones de confidencialidad sobre datos de movilidad.
- Prototipado rápido en LM Studio: al estar en GGUF, cualquier investigador con una estación de trabajo puede cargarlo y conversar con él para validar cualitativamente el comportamiento antes de integrarlo en un pipeline formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~4,0B en GGUF, una cuantización Q4_K_M ronda los 2,5–3 GB de pesos y unos 3,5–4,5 GB de VRAM incluyendo contexto; en Q8_0 puede acercarse a 5–6 GB; si existe versión en precisión original, requeriría aproximadamente 8 GB.
- GPU recomendadas: una RTX 3060 12 GB, RTX 4070/4080, RTX 4090 o GPU de datacenter A10/L4/H100 son suficientes; el modelo no necesita hardware profesional.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier tarjeta con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 2080 Ti), siempre que se elija una cuantización que quepa.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), LM Studio, y servidores compatibles con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Orientación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSignal (AIMS2025) | ~4,0B | No disponible | Control de tráfico en simulación | CC BY-NC 4.0 (no comercial) | Gated en HF, GGUF |
| Qwen3-4B (base) | ~4,0B | No disponible en esta ficha | Propósito general | Apache 2.0 (según licencia habitual de Qwen3) | Público en HF |
| Qwen3-8B (base) | ~8,0B | No disponible en esta ficha | Propósito general | Apache 2.0 (según licencia habitual de Qwen3) | Público en HF |
| Llama 3.1 8B | ~8,0B | 128 000 tokens (según ficha oficial de Meta) | Propósito general | Llama Community License | Público en HF |

Dado que el modelo base más directo es Qwen3-4B, el uso de DeepSignal solo tiene sentido cuando el ajuste específico de tráfico aporte una ventaja medible frente al modelo base; los datos para afirmarlo no están publicados.

## Limitaciones y advertencias

- Licencia restrictiva: CC BY-NC 4.0 prohíbe el uso comercial sin autorización expresa; no es apta para productos de pago ni para servicios de consultoría municipal sin acuerdo previo.
- Acceso gated: requiere solicitud y aceptación de condiciones en Hugging Face, con aprobación del autor; no es descargable de forma anónima.
- Ausencia de documentación técnica: no hay detalle público sobre el dataset de ajuste, el número de tokens ni el protocolo de evaluación, lo que impide estimar la fiabilidad del ajuste.
- Riesgo de alucinación: al ser un modelo de ~4B ajustado, puede inventar cifras de tráfico, nombres de variables o resultados de simulación si no se le dan los datos reales en el prompt.
- Sesgo idiomático: los tags apuntan a inglés y chino; no hay evidencia de calidad en castellano, por lo que su uso en aplicaciones para España requeriría evaluación previa.
- Contexto no especificado: se desconoce la ventana máxima efectiva, lo que limita el diseño de prompts largos con tablas de flujos o resultados de simulación de gran volumen.
- Modelo de nicho con poca tracción: 4 likes y 0 descargas en los metadatos del Hub, creado en diciembre de 2025; no hay comunidad ni mantenimiento demostrado, por lo que el soporte ante errores es mínimo.
- Ambigüedad del término "simulación": no se especifica a qué simulador se refiere el ajuste (SUMO, VISSIM, CityFlow, etc.), lo que impide confirmar la compatibilidad con el entorno de destino.
- Modelo no auditado: no se han publicado resultados de benchmarks ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/AIMS2025/DeepSignal
- Documentación de llama.cpp (formato GGUF): https://github.com/ggerganov/llama.cpp
- LM Studio (ejecución local de modelos GGUF): https://lmstudio.ai
- Familia Qwen3 (modelo base): https://huggingface.co/Qwen
