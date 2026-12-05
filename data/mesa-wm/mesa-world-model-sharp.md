# mesa-wm/mesa-world-model-sharp

## Resumen

MESA World Model es un modelo de mundo (*world model*) condicionado por acciones, desarrollado por el usuario `mesa-wm` (con el proyecto MESA, Multi Entity Simulation Architecture, asociado al desarrollador `oggata`). A diferencia de un modelo de lenguaje, su función es aprender la dinámica visual de un entorno: dado el estado visual actual de un residente que camina por una ciudad generada proceduralmente y una acción discreta (avanzar, girar a la izquierda, girar a la derecha, retroceder), predice cómo será la siguiente vista en primera persona. El modelo opera en el espacio de características de un codificador DINOv2 congelado, siguiendo la receta de DINO-WM.

El modelo resuelve el problema de sustituir un renderizador explícito por un simulador aprendido: encadenando predicciones se puede "caminar" por la ciudad dentro de la imaginación del modelo, y con un planificador CEM + MPC se pueden buscar secuencias de acciones que alcancen una imagen objetivo. Es relevante porque demuestra que un modelo de mundo muy pequeño (unos 11M de parámetros entrenables) puede generalizar a ciudades nunca vistas y ejecutarse en CPU, lo que lo convierte en una pieza accesible para investigación en planificación basada en modelo.

El componente central es un Transformer de dinámica directa de 6 capas y anchura 384 sobre tokens de parche de DINOv2 ViT-S/14, con un contexto de 3 fotogramas. Incluye además una cabeza de dinámica inversa (de dos fotogramas recupera la acción) y un decodificador que convierte características predichas en imágenes de 128×128 para visualizar el "sueño" del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-norm para dinámica directa sobre características DINOv2 ViT-S/14 congelado; cabeza de dinámica inversa y decodificador de imagen |
| Parametros totales | 11,0M entrenables en el modelo de mundo (el codificador DINOv2 ViT-S/14 de 21M se carga congelado y no se almacena en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3 fotogramas (768 tokens de parche) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, ja (según metadatos; el modelo no procesa texto, la etiqueta refleja el idioma de la documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema DINO-WM. Un codificador DINOv2 ViT-S/14 congelado transforma una imagen de 224×224 en 16×16 tokens de parche de 384 dimensiones. El modelo de mundo es un Transformer encoder pre-norm de anchura 384, 6 capas y 8 cabezas, que recibe un contexto de 3 fotogramas (768 tokens) y una incrustación de acción sumada a cada token. Una máscara causal a nivel de fotograma permite que el fotograma *i* atienda solo a los fotogramas 0..*i*, y la salida predice un residuo sobre las características del siguiente fotograma. Una cabeza de dinámica inversa recupera la acción a partir del par (z_t, z_{t+1}), y un decodificador independiente reconstruye imágenes de 128×128 solo para inspección visual, nunca para planificación.

El entrenamiento se realizó sobre 64 ciudades generadas proceduralmente y se evaluó en 16 ciudades no vistas, lo que indica que el modelo aprende la dinámica del movimiento de la cámara y no un mapa memorizado. El pipeline completo se entrena desde cero en un cuaderno de Colab en unos 40–60 minutos sobre una A100. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Predicción de vídeo en primera persona condicionada por acciones discretas (avanzar, girar a la izquierda, girar a la derecha, retroceder).
- Simulación aprendida: encadenamiento de predicciones para recorrer la ciudad dentro del modelo sin renderizador explícito.
- Generalización a entornos no vistos (16 ciudades de evaluación distintas de las 64 de entrenamiento).
- Dinámica inversa: recuperación de la acción ejecutada entre dos fotogramas (vídeo a acción).
- Planificación en la imaginación: búsqueda de secuencias de acciones con CEM + MPC a partir de una imagen objetivo, ejecutables después en el entorno real.
- Decodificación de características a imágenes de 128×128 para visualizar las predicciones.
- Ejecución ligera: funciona en una Space de CPU gratuita.
- No incluye generación de texto, tool calling, capacidades de agente conversacional ni procesamiento de audio.

## Casos de uso

- Investigación en planificación basada en modelo: usar el modelo como simulador interno para comparar CEM y MPC frente a planificadores que consultan el entorno real, reduciendo el coste de interacción.
- Desarrollo de agentes en entornos simulados: entrenar políticas que imaginen trayectorias antes de actuar, aprovechando que el modelo predice el resultado de cada acción sin renderizar.
- Aumento de datos sintéticos: generar secuencias de vistas en primera persona encadenando predicciones para ampliar datasets de navegación visual.
- Prototipado rápido de modelos de mundo: el pipeline se entrena desde cero en 40–60 minutos en una A100, lo que permite iterar sobre variantes de arquitectura o de datos con bajo coste.
- Demostración educativa de world models: la Space muestra en paralelo el renderizador real y la imaginación del modelo, útil para explicar la diferencia entre simulación explícita y aprendida.
- Aprendizaje por imitación y etiquetado automático de acciones: la cabeza de dinámica inversa permite anotar pares de fotogramas con la acción correspondiente sin sensores adicionales.
- Validación de generalización en robótica o conducción simulada: el esquema (codificador congelado + Transformer de dinámica) es transferible a otros dominios con acciones discretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica cualitativamente que el modelo generaliza a 16 ciudades no vistas y que el pipeline completo entrena en 40–60 minutos sobre una A100.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo de mundo tiene 11M de parámetros y el codificador DINOv2 ViT-S/14 congelado 21M, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: A100 para reentrenar desde cero (40–60 minutos según la model card); cualquier GPU consumer (RTX 3060 o superior) para inferencia.
- Cabe en GPU consumer: sí, sin problemas; también se ejecuta en una Space de CPU gratuita.
- Opciones de despliegue: PyTorch nativo, `torch.hub` para cargar DINOv2, y la Space de Hugging Face como referencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica que es apto para ejecución en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MESA World Model (este) | 11M entrenables + 21M congelados | 3 fotogramas | Dinámica visual en espacio DINOv2, acciones discretas | Apache 2.0 | Hugging Face, Space y demo |
| DINO-WM (referencia) | No disponible | No disponible | Receta original de world model sobre DINOv2 | No disponible | Paper arXiv:2411.04983 |
| DINOv2 ViT-S/14 | 21M | No aplica | Codificador visual congelado usado como base | No disponible en la información | `facebookresearch/dinov2` vía `torch.hub` |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no procesa texto ni lenguaje natural; las etiquetas de idioma (en, ja) reflejan la documentación, no capacidades lingüísticas.
- El espacio de acciones es muy reducido (cuatro acciones discretas) y el contexto se limita a 3 fotogramas, lo que restringe la complejidad de las tareas que puede representar.
- Los errores se acumulan al encadenar predicciones: la propia model card advierte que, si se deja de reimaginar desde lo realmente visible, la deriva crece con el tiempo.
- La generalización se ha validado solo en ciudades del mismo generador procedural (64 de entrenamiento, 16 de prueba); no hay evidencia de transferencia a otros dominios visuales.
- Riesgo de alucinación visual: el decodificador genera imágenes plausibles que pueden no corresponder a la realidad del entorno.
- No se documentan sesgos específicos, pero al entrenarse en un entorno sintético concreto puede heredar los sesgos de su generador de mapas y texturas.
- Licencia Apache 2.0, que permite uso comercial; aun así, conviene revisar las licencias del codificador DINOv2 y de los datos del proyecto MESA antes de un despliegue en producción.
- No hay métricas publicadas de precisión de predicción ni de éxito de planificación, por lo que la idoneidad para producción no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesa-wm/mesa-world-model-sharp
- Perfil del autor en Hugging Face: https://huggingface.co/oggata
- Demo (Space): https://huggingface.co/spaces/oggata/mesa-world-model-sim
- Repositorio GitHub del renderizador: https://github.com/oggata/mesa-clouds-renderer
- Blog del proyecto: https://zenn.dev/oggata/books/fccaa80b4c38bb
- Vídeo de demostración: https://www.youtube.com/watch?v=jidF7Oky-XU
- Emisión en directo 24/7: https://www.youtube.com/live/MXz9-ZCeH6w
- Paper DINO-WM: https://arxiv.org/abs/2411.04983
- Paper DINOv2: https://arxiv.org/abs/2304.07193
