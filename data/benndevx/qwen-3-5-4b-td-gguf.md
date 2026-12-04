# benndevx/qwen-3.5-4b-td-gguf

## Resumen

Qwen 3.5 4B Typed Decisions es un modelo de clasificación de texto derivado de Qwen3.5-4B, afinado por el usuario benndevx y distribuido en formato GGUF de 4 bits. No es un modelo generativo de propósito general, sino un "decision model" especializado en producir decisiones tipadas (typed decisions) a partir de una entrada de texto. El repositorio incluye tanto los pesos del modelo de lenguaje cuantizados como un proyector de visión, lo que sugiere un uso multimodal orientado a la toma de decisiones sobre contenido textual y visual.

El modelo parte de la base unsloth/Qwen3.5-4B, con 4.237.797.892 parámetros totales, y ha sido cuantizado a q4_k_m mediante llama.cpp tras un proceso de fine-tuning realizado con Unsloth. Su principal atractivo es el reducido footprint: 2,74 GB para el modelo principal y 0,34 GB para el proyector de visión, lo que permite despliegue en dispositivos móviles y hardware de borde (edge computing).

La relevancia actual reside en su orientación a inferencia local en dispositivos con recursos limitados, con una huella de RAM estimada de aproximadamente 3,24 GB para el modelo principal. Está publicado bajo licencia LGPL-3.0 y declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), con proyector de vision multimodal |
| Parametros totales | 4.237.797.892 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona 0,5 GB de overhead de contexto, sin cifra de tokens) |
| Tipos de cuantizacion | q4_k_m (modelo principal, 4 bits); q8_0 (proyector de vision, 8 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | LGPL-3.0 |
| Formato de pesos | GGUF (model-Q4_K_M.gguf, mmproj-Q8_0.gguf); repo de 11,9 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3.5-4B, un modelo de 4.237.797.892 parámetros. Sobre esa base se ha realizado un fine-tuning orientado a clasificación y toma de decisiones tipadas, empleando Unsloth para el ajuste y llama.cpp para la compilación y cuantización a GGUF. El repositorio incluye un proyector de visión (mmproj) en cuantización q8_0, lo que indica que el sistema completo incorpora capacidad multimodal, aunque la model card no detalla la arquitectura exacta del proyector ni cómo se combina con el modelo de lenguaje.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de fine-tuning, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La única información técnica concreta es el proceso de cuantización (q4_k_m para el LM, q8_0 para el proyector) y las métricas de despliegue medidas en una GPU NVIDIA L4.

## Capacidades

- Clasificación de texto y toma de decisiones tipadas (typed decisions) a partir de entradas de texto.
- Procesamiento multimodal: el repositorio incluye un proyector de visión (mmproj-Q8_0.gguf), lo que habilita entrada de imágenes junto al texto.
- Inferencia local en dispositivos móviles y hardware de borde mediante llama.cpp o MLC LLM.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema GGUF de llama.cpp.
- Capacidad conversacional declarada en los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede recibir el texto de una incidencia y emitir una decisión tipada (categoría, prioridad, acción recomendada), aprovechando su fine-tuning específico para clasificación y su bajo footprint para desplegarse en el backend de un sistema de helpdesk.
- Moderación de contenido en el borde: al caber en ~3,24 GB de RAM, puede ejecutarse en dispositivos móviles o gateways locales para clasificar contenido entrante antes de enviarlo a la nube, reduciendo latencia y coste de ancho de banda.
- Enrutamiento de consultas en aplicaciones móviles: integrado vía llama.cpp o MLC LLM en apps iOS/Android, el modelo decide a qué flujo o servicio derivar una consulta del usuario, con inferencia totalmente local.
- Análisis de documentos con componente visual: gracias al proyector de visión, puede clasificar formularios, capturas o imágenes escaneadas junto con su texto asociado, útil en apps de digitalización de documentos.
- Preprocesado en pipelines de datos: como clasificador ligero en un pipeline de ingesta, etiquetando registros de texto antes de pasarlos a modelos mayores, reduciendo el coste computacional global.
- Sistemas embebidos y IoT con conectividad intermitente: el modelo puede operar offline en dispositivos con poca memoria, tomando decisiones de clasificación local sin depender de una API externa.
- Prototipado rápido de clasificadores: al estar en GGUF, se puede probar con llama-cli en una sola línea de comandos, lo que facilita validar la idoneidad del modelo antes de integrarlo en producción.

## Benchmarks y rendimiento

La model card incluye métricas de despliegue medidas en una GPU NVIDIA L4, no benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K, etc.):

| Formato / despliegue | Tiempo de carga (s) | VRAM pico (GB) | Latencia de inferencia (s/muestra) | Plataforma objetivo |
|---|---|---|---|---|
| 16-bit nativo | 15,95 | 18,63 | 0,1329 | Nube de alto rendimiento / APIs |
| Carga cuantizada 4-bit | 16,66 | 14,42 | 0,1722 | Hardware de consumo / escritorio local |
| GGUF 4-bit (móvil) | no disponible (llama.cpp) | ~3,24 (RAM) | muy baja (sin cifra) | Móvil / edge con recursos limitados |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14,42 GB en carga cuantizada 4-bit; 18,63 GB en 16-bit nativo (medido en NVIDIA L4).
- RAM estimada para el despliegue GGUF móvil: ~3,24 GB para el modelo principal (2,74 GB de pesos + 0,5 GB de contexto) y ~0,84 GB para el proyector de visión (0,34 GB + 0,5 GB).
- GPU recomendadas: NVIDIA L4 para las mediciones publicadas; en 16-bit se requiere una GPU con al menos ~19 GB de VRAM (A100, H100, RTX 4090 de 24 GB). En 4-bit, una GPU con ~15 GB o más.
- ¿Cabe en GPU de consumo? Sí en cuantización 4-bit GGUF: el footprint de ~3,24 GB de RAM permite ejecución en CPU y en GPU de consumo con suficiente memoria unificada o dedicada (por ejemplo, RTX 3060 de 12 GB o superiores para la variante 4-bit; en móvil, ejecución en RAM).
- Opciones de despliegue: llama.cpp (llama-cli), MLC LLM, cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints estándar.
- Latencia y throughput: 0,1329 s/muestra en 16-bit y 0,1722 s/muestra en 4-bit sobre NVIDIA L4; latencia móvil descrita como "extremadamente baja" sin cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen 3.5 4B TD (este) | 4,24 B | no disponible | GGUF q4_k_m + mmproj q8_0 | LGPL-3.0 | Hugging Face, 653 descargas |
| Qwen3.5-4B (base) | 4,24 B (aprox.) | no disponible | safetensors | según modelo base | Hugging Face (unsloth) |
| Alternativas de clasificación de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de calidad para comparar con alternativas de la misma categoría. La comparación con el modelo base es estructural (mismo número de parámetros), pero no se documentan diferencias de rendimiento.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no cuantificado; al ser un modelo de clasificación, el riesgo se manifiesta como decisiones incorrectas o etiquetas inventadas fuera del esquema tipado.
- Licencia LGPL-3.0: permite uso comercial, pero impone obligaciones de copyleft sobre la biblioteca modificada; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- Contexto: no se especifica la longitud de contexto en tokens; el overhead de 0,5 GB es una estimación de memoria, no una cifra de ventana.
- Datos de entrenamiento no documentados: no se detalla el dataset de fine-tuning ni el proceso de evaluación, lo que dificulta estimar la robustez fuera de la distribución de entrenamiento.
- El repositorio es de 11,9 GB, muy superior al tamaño del GGUF de 4 bits (2,74 GB), lo que sugiere que contiene artefactos adicionales no descritos.
- Sin likes ni documentación de validación por terceros: 0 likes y 653 descargas indican adopción limitada; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/benndevx/qwen-3.5-4b-td-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
