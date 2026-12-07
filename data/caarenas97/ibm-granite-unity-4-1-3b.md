# caarenas97/ibm-granite-unity-4.1-3b

## Resumen

`ibm-granite-unity-4.1-3b` es un ajuste fino (fine-tune) del modelo IBM Granite 4.1 3B, publicado por el usuario caarenas97 en Hugging Face, orientado a asistencia de programación para el motor de videojuegos Unity. El modelo parte de la base de IBM y se ha adaptado mediante LoRA/QLoRA para cubrir C# idiomático, la API de Unity, patrones de gameplay y buenas prácticas del motor. El resultado se distribuye exclusivamente en formato GGUF, lo que lo hace consumible directamente con llama.cpp y herramientas compatibles.

El problema que aborda es concreto: los modelos generalistas suelen generar código C# sintácticamente válido pero semánticamente incorrecto para Unity (APIs obsoletas, uso indebido de `Update` frente a `FixedUpdate`, mal manejo de `Rigidbody`, etc.). Este fine-tune busca reducir ese desajuste en tareas de scripting, herramientas de editor y patrones de juego, manteniendo las capacidades generales de razonamiento del modelo base.

Con 3.402.836.480 parámetros (aproximadamente 3,4 mil millones), se posiciona como un modelo pequeño pensado para asistencia local rápida. El repositorio ocupa 5,7 GB e incluye cuantizaciones Q4_K_M y Q8_0. No se dispone de información sobre la longitud de contexto efectiva tras el fine-tune, aunque hereda la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de IBM Granite 4.1 3B) |
| Parametros totales | 3.402.836.480 (~3,4 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar en la model card) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | Ingles y espanol como mejores casos; otros idiomas pueden degradar la calidad del codigo generado |
| Licencia | Hereda la licencia de IBM Granite 4.1 3B (consultar repositorio original de IBM) |
| Formato de pesos | GGUF (convertido con Unsloth); no se publican safetensors en este repo |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `ibm-granite/granite-4.1-3b`, un transformer decoder-only de aproximadamente 3,4 mil millones de parámetros. El fine-tune se realizó con LoRA/QLoRA usando Unsloth, una técnica de entrenamiento con bajo consumo de memoria que congela los pesos base e inyecta adaptadores de bajo rango. Posteriormente, los pesos fusionados se convirtieron a GGUF para su uso con llama.cpp.

El dataset de entrenamiento consiste en pares instrucción-respuesta centrados en programación C# para Unity: scripts de gameplay, componentes, sistemas, herramientas de editor, corrección de bugs y explicaciones. El formato es conversacional con plantilla de chat Jinja, lo que habilita el flag `--jinja` en llama.cpp. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas propias más allá del ajuste de dominio.

## Capacidades

- Generación de código C# para Unity: clases `MonoBehaviour`, `ScriptableObject`, corrutinas, `async/await`, eventos, delegados, propiedades y serialización.
- Uso de la API del motor: `Transform`, `Rigidbody`, `Collider`, `Input System`, `Animator`, `Physics`, `AudioSource`, `Time`, `Mathf`, `Vector2/3`.
- Interfaces de usuario: `Canvas`, UI Toolkit (UXML/USS) y TextMeshPro.
- Patrones de diseño habituales en juegos: object pooling, máquinas de estado, singleton controlado, `EventSystem`, Observer y service locator.
- Sistemas de gameplay: movimiento de personajes, física, colisiones, spawners, sistemas de salud, inventarios e interacción con el mundo.
- Herramientas de editor: `Editor`, `CustomEditor`, `MenuItem`, `ScriptableWizard`, `PropertyDrawer`, `SerializedProperty`.
- Optimización: distinción entre `Update` y `FixedUpdate`, uso de `Profiler`, `ObjectPool`, reducción de asignaciones y presión sobre el GC.
- Shaders y VFX básicos: Shader Graph, VFX Graph y partículas.
- DOTS/ECS y Jobs a nivel básico: `IJob`, `SystemBase`, `Entity`, `Baker`.
- Multijugador y redes a nivel básico: Netcode for GameObjects, RPCs y sincronización.
- Conversación multi-turno con plantilla de chat Jinja.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistencia de scripting en el editor: un desarrollador integra el modelo vía llama.cpp u Ollama dentro de su IDE o editor para generar y explicar scripts de `MonoBehaviour` mientras trabaja, aprovechando la especialización en la API de Unity para reducir errores de compilación.
- Generación de prototipos de gameplay: creación rápida de sistemas de movimiento, salud, inventario o spawners con patrones idiomáticos, útil en fases de prototipado donde la velocidad prima sobre la arquitectura final.
- Herramientas de editor personalizadas: generación de clases `Editor`, `CustomEditor` y `PropertyDrawer` para automatizar flujos de trabajo internos del estudio, un área donde los modelos generalistas suelen fallar por desconocer las clases concretas.
- Revisión y corrección de código existente: el modelo puede explicar por qué un script usa `Update` para física o detectar patrones problemáticos como singletons mal implementados, sirviendo como primera pasada antes de la revisión humana.
- Formación y onboarding: un asistente local que responde dudas sobre la API de Unity y patrones de diseño en inglés o español, útil para nuevos miembros del equipo que se incorporan a un proyecto Unity.
- Optimización de rendimiento guiada: consultas sobre reducción de asignaciones, uso de `ObjectPool` o interpretación de resultados del `Profiler`, con sugerencias concretas adaptadas al contexto del script aportado.
- Asistencia offline en entornos restringidos: al distribuirse en GGUF y ejecutarse localmente, encaja en estudios con políticas estrictas de confidencialidad que no permiten enviar código a APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para Q4_K_M, aproximadamente 2,5-3 GB de VRAM/peso en memoria; para Q8_0, en torno a 3,5-4 GB. Hay que sumar el espacio para el contexto KV cache, que crece con la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M con contexto moderado (RTX 3060, RTX 4060, RTX 2070). Para Q8_0 y contextos largos, se recomienda 8 GB o más (RTX 3070/4070, RTX 4060 Ti 16 GB).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6-8 GB de VRAM; también puede ejecutarse en CPU con llama.cpp, con latencia mayor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (importando el GGUF), y cualquier frontend compatible con GGUF. No se documenta soporte para vLLM o TGI en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| caarenas97/ibm-granite-unity-4.1-3b | ~3,4 B | no disponible | Fine-tune Unity/C# | Hereda IBM Granite 4.1 3B | GGUF |
| ibm-granite/granite-4.1-3b (base) | ~3,4 B | no disponible | Generalista | IBM Granite | safetensors y otros |
| Modelos de codigo de ~3 B (p. ej. Qwen2.5-Coder-3B) | ~3 B | no disponible en esta ficha | Codigo generalista | segun modelo | multiples |

La comparación directa con alternativas de código de tamaño similar no puede establecerse con datos de rendimiento porque no se han publicado benchmarks para este fine-tune. La ventaja diferencial frente al modelo base es la especialización en Unity; la desventaja es que no se publican pesos en safetensors ni métricas que cuantifiquen la mejora.

## Limitaciones y advertencias

- Modelo de 3B parámetros: puede alucinar APIs inexistentes o detalles de versión menores de Unity; requiere revisión humana en arquitecturas grandes o código crítico.
- No sustituye las pruebas en el editor ni la revisión de código.
- El conocimiento de versiones muy recientes de Unity puede ser limitado; conviene verificar contra la documentación oficial.
- Mejor rendimiento en inglés y español; otros idiomas pueden degradar la calidad del código generado.
- No está pensado para sustituir buenas prácticas de arquitectura ni decisiones de diseño de gameplay.
- La licencia hereda la de IBM Granite 4.1 3B; es imprescindible consultar los términos del repositorio original de IBM antes de uso comercial.
- El repositorio es de un autor individual (caarenas97), con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.
- Solo se distribuyen cuantizaciones GGUF; no hay pesos completos ni safetensors en este repositorio.
- No se documenta la longitud de contexto efectiva tras el fine-tune.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/caarenas97/ibm-granite-unity-4.1-3b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Unsloth (herramienta de entrenamiento y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
