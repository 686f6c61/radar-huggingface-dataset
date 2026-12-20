# LiberalMind/vla-flat

## Resumen

ECHO Villa Grounded R3 es un modelo de política visomotora (visuomotor policy) para robótica, publicado por LiberalMind bajo el identificador `LiberalMind/vla-flat`. El modelo recibe un único fotograma RGB de cámara fija junto con un prompt corto en lenguaje natural y produce movimientos locales de objetos cercanos dentro del simulador Villa. Soporta cuatro acciones (approach, face, retreat e inspect) sobre 25 objetos conocidos del simulador.

El release es un artefacto de investigación orientado exclusivamente a simulación, no un modelo de propósito general. El repositorio contiene un adaptador `adapter.safetensors` que integra una CNN RGB congelada y dos cabezales numéricos proyectados, junto con ficheros de configuración (`runtime.json`) y métricas (`metrics.json`). No se trata de un LoRA de Gemma ni de un modelo directamente cargable en Transformers.

Su relevancia radica en que muestra un enfoque ligero de grounding visomotora sin coordenadas 3D explícitas en tiempo de inferencia: la política procesa la imagen y el prompt localmente en el navegador. Los resultados reportados se limitan a poses iniciales preparadas con objetivos visibles en el encuadre, por lo que su utilidad práctica fuera del simulador es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN RGB congelada con dos cabezales numéricos proyectados (política visomotora) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: un fotograma RGB y un prompt corto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card consiste en una CNN RGB congelada que alimenta dos cabezales numéricos proyectados. La política procesa la imagen y la información de objeto y acción derivada del prompt de forma local, sin que entren coordenadas 3D de objetos en tiempo de inferencia. El simulador mantiene un guardia de colisión, y la geometría exacta de la simulación se usó tanto para generar los datos de profesor (teacher data) como para la evaluación.

Los datos de entrenamiento no están detallados: no se indica el número de tokens, la composición del dataset ni si se empleó RLHF, DPO u otra técnica de ajuste. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio ocupa 0.0 GB según los metadatos de Hugging Face, lo que sugiere un artefacto muy pequeño, coherente con una CNN congelada y cabezales ligeros.

## Capacidades

- Generación de movimiento local de objetos cercanos en el simulador Villa a partir de un fotograma RGB y un prompt corto.
- Soporte de cuatro acciones: approach, face, retreat e inspect.
- Reconocimiento y grounding sobre 25 objetos conocidos del simulador Villa.
- Procesamiento local en el navegador: la imagen y el prompt se procesan sin enviar coordenadas 3D al modelo.
- Límites de traslación configurados: 0.37 m para approach, 0.43 m para retreat y 0.41 m para inspect; face permanece en el sitio.
- "Inspect" se define como un acercamiento corto y un gesto de señalamiento, no como agarre ni manipulación.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, razonamiento multi-turno ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en políticas visomotoras en simulación: el modelo sirve como referencia reproducible para estudiar grounding de objetos y acciones a partir de una sola imagen y un prompt, gracias a sus métricas publicadas en `metrics.json`.
- Evaluación comparativa de configuraciones: los resultados de R3 (81/100 y 80/100 en dos suites de 100 casos factibles) permiten comparar frente a la configuración previa (71/100 y 74/100) en el mismo entorno controlado.
- Prototipado de demos en navegador: el runtime procesa imagen y prompt localmente, lo que facilita integrar una demo interactiva del simulador Villa sin infraestructura de servidor.
- Docencia y divulgación en robótica: un ejemplo compacto de cómo una CNN congelada más cabezales numéricos puede resolver tareas de alcance y orientación en un simulador.
- Generación de datos de profesor para simulación: la geometría exacta del simulador se usó para producir datos de entrenamiento, lo que permite reproducir el pipeline en entornos sintéticos propios.
- Estudio de límites de generalización: las suites de evaluación con poses preparadas y objetivos visibles permiten analizar explícitamente dónde falla el modelo (poses arbitrarias, objetos no vistos, oclusión).
- No se recomienda su uso en robots físicos ni en aplicaciones de seguridad crítica, según advierte la propia model card.

## Benchmarks y rendimiento

| Evaluación | ECHO Grounded R3 | Configuración previa |
|---|---:|---:|
| Suite factible de 100 casos (misma) | 81/100 | 71/100 |
| Suite factible de 100 casos (distinta) | 80/100 | 74/100 |
| Suite de evaluación anterior | 76/100 | 74/100 |

Estos resultados corresponden a suites con poses iniciales preparadas, objetivos conocidos y dentro del encuadre, y movimiento factible para el profesor. La model card advierte explícitamente que no establecen operación fiable desde poses arbitrarias, sobre objetos no vistos ni con oclusión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es muy pequeño (repositorio de 0.0 GB) y el runtime está pensado para ejecutarse en navegador.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto, aunque no hay datos oficiales.
- Opciones de despliegue: runtime de navegador propio descrito en la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es un modelo de lenguaje Transformers).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La única comparación documentada es frente a la configuración previa del propio ECHO Grounded R3 (71/100 y 74/100 frente a 81/100 y 80/100 en las dos suites de 100 casos).

## Limitaciones y advertencias

- Release exclusivamente de simulación: la model card prohíbe explícitamente usar sus puntuaciones como afirmaciones sobre robots físicos o seguridad de hardware.
- Los resultados solo cubren poses iniciales preparadas con objetivos conocidos y visibles en el encuadre; no hay evidencia de operación fiable desde poses arbitrarias, con objetos no vistos o con oclusión.
- Solo soporta inglés y 25 objetos conocidos del simulador Villa.
- "Inspect" no implica agarre ni manipulación: es un acercamiento corto con señalamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- No es un LoRA de Gemma ni un modelo cargable en Transformers; requiere el runtime específico descrito en la model card.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es 0.0 GB, lo que sugiere un release muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LiberalMind/vla-flat
- Página de release original: https://huggingface.co/LiberalMind/echo-villa-grounded-r3/tree/main
- Simulador Villa (demo): https://liberalmind.space/echo-demo/
- Fichero de pesos: `adapter.safetensors` (en el repositorio)
- Configuración: `runtime.json` (en el repositorio)
- Métricas: `metrics.json` (en el repositorio)
- Página de release HTML: `README.html` (en el repositorio)
