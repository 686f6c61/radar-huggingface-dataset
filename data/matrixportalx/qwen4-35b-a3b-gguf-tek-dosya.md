# matrixportalx/Qwen4-35B-A3B-GGUF-tek-dosya

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen, distribuido bajo licencia Apache 2.0. El repositorio aquí descrito, `matrixportalx/Qwen4-35B-A3B-GGUF-tek-dosya`, no es el modelo original sino un espejo en formato GGUF que reempaqueta las cuantizaciones UD (Unsloth Dynamic) IQ1_M e IQ2_XXS publicadas por Unsloth en un único fichero por cuantización. El autor indica que la conversión consiste en fusionar los dos fragmentos originales (modelo principal y tabla n-gram/engram) en un solo GGUF, sin modificar capas ni metadatos salvo las claves `split.*`.

El modelo base emplea una arquitectura MoE con 35 mil millones de parámetros nominales y 3 mil millones activos por token (de ahí el sufijo A3B). El dato real de safetensors del repositorio refleja 56.376.690.560 parámetros totales, lo que sugiere que la denominación comercial "35B" no coincide con el recuento efectivo de pesos. La relevancia de este repositorio es práctica: permite ejecutar el modelo con llama.cpp en un solo fichero, algo útil para aplicaciones que abren el modelo mediante un único descriptor de fichero, como las aplicaciones Rüya y Esin del propio autor.

El repositorio tiene 466 descargas, 45,7 GB de tamaño total y se actualizó el 4 de diciembre de 2026. Requiere soporte del tokenizador qwen4 en llama.cpp (upstream 74e7f446 o Rüya 2.2.2-test2), lo que implica que las versiones antiguas de llama.cpp no podrán cargarlo correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors); denominacion comercial 35B |
| Parametros activos | 3B (según el sufijo A3B; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ1_M (IQ1_M) y UD-IQ2_XXS (IQ2_XXS), ambas de Unsloth Dynamic |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero por cuantizacion); pesos originales en safetensors segun metadatos del repo |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo es de tipo Mixture-of-Experts y que el repositorio incluye una tabla n-gram/engram junto al modelo principal, lo que apunta a un mecanismo auxiliar de memoria o recuperación de n-gramas integrado en el diseño. No se detallan el número de capas, la dimensión oculta, el número de expertos ni la estrategia de enrutamiento. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o similares.

El repositorio en sí no aporta información de entrenamiento: es una conversión de formato. La innovación técnica relevante aquí es la fusión de los dos fragmentos GGUF originales de Unsloth (modelo principal y tabla engram) en un único fichero, preservando capas y metadatos salvo las claves de partición. Las cuantizaciones UD (Unsloth Dynamic) aplican una asignación de bits no uniforme por tensor, priorizando precisión en capas sensibles; IQ1_M e IQ2_XXS son variantes de muy baja precisión (en torno a 1-2 bits por peso) pensadas para minimizar el uso de memoria a costa de calidad.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio indica un ajuste orientado a diálogo.
- Razonamiento y matemáticas: capacidades esperables en la familia Qwen4, aunque no se documentan explícitamente en la información disponible.
- Generación de código: no confirmado en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card está redactada en turco, pero no se especifican idiomas soportados por el modelo.
- Modo thinking: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Despliegue en aplicaciones de escritorio con un único fichero de modelo: las aplicaciones Rüya y Esin del autor abren el modelo mediante un solo descriptor de fichero; este repositorio elimina la necesidad de gestionar fragmentos múltiples, lo que simplifica el empaquetado y la distribución.
- Inferencia en equipos con poca VRAM: la cuantización IQ1_M reduce el peso a un rango manejable para GPUs de consumo, permitiendo ejecutar un MoE de 56B parámetros totales con 3B activos en hardware modesto.
- Prototipado rápido con llama.cpp: al requerir solo la versión upstream 74e7f446 o superior, sirve para validar flujos conversacionales antes de invertir en infraestructura mayor.
- Espejo de respaldo para producción: el repositorio se mantiene explícitamente como reflejo para que las aplicaciones sigan funcionando aunque los repositorios de origen se eliminen o se oculten, lo que aporta continuidad operativa.
- Evaluación de cuantizaciones extremas: comparar IQ1_M frente a IQ2_XXS sobre el mismo modelo permite medir la pérdida de calidad por debajo de 2 bits por peso en tareas conversacionales.
- Experimentación con arquitecturas MoE en local: útil para investigadores que quieren estudiar el comportamiento de un MoE con enrutamiento disperso sin acceso a clústeres multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un GGUF IQ1_M de un modelo con ~56B parámetros totales suele ocupar del orden de 10-15 GB en disco, e IQ2_XXS algo más; la VRAM necesaria depende de la longitud de contexto y del número de capas descargadas a CPU.
- GPU recomendadas: no disponible. Por el perfil de cuantización, cabe esperar que funcione en GPUs de consumo con 12-24 GB de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) combinando descarga parcial a CPU, y con holgura en A100/H100.
- Cabe en GPU de consumo: probablemente sí con IQ1_M y descarga parcial; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (requiere soporte del tokenizador qwen4, upstream 74e7f446 o Rüya 2.2.2-test2). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, GGUF) | 56.376.690.560 | 3B (según denominación) | no disponible | Apache 2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (origen) | mismo modelo base | 3B (según denominación) | no disponible | Apache 2.0 | GGUF en 2 fragmentos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables directos (mismo tamaño o misma tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización IQ1_M opera en torno a 1 bit por peso; la degradación de calidad frente al modelo original en safetensors puede ser significativa, especialmente en tareas de razonamiento y código.
- El repositorio es un espejo no oficial: no lo mantiene Alibaba Qwen ni Unsloth, y el autor no garantiza paridad con el modelo original más allá de la fusión de fragmentos.
- Requiere una versión específica de llama.cpp (upstream 74e7f446 o Rüya 2.2.2-test2); versiones anteriores fallarán al cargar el tokenizador qwen4.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original de Alibaba Qwen antes de desplegarlo en producción.
- El dato de parámetros totales (56,4B) no coincide con la denominación comercial (35B); conviene validar el recuento real antes de dimensionar infraestructura.
- No hay información sobre el contexto máximo soportado, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matrixportalx/Qwen4-35B-A3B-GGUF-tek-dosya
- Repositorio de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/matrixportalx
- llama.cpp (upstream): no disponible en la información proporcionada
- Paper del modelo base: no disponible en la información proporcionada
