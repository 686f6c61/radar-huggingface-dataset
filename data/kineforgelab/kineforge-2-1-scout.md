# KineforgeLab/KineForge-2.1-Scout

## Resumen

KineForge-2.1-Scout es un modelo de visión-lenguaje-acción (VLA) orientado a robótica, publicado por KineforgeLab. Se trata de un ajuste (adaptador LoRA) sobre Qwen/Qwen3-VL-2B-Instruct, es decir, parte de un backbone multimodal de aproximadamente 2.000 millones de parámetros y le añade las cabeceras o adaptadores necesarios para emitir acciones robóticas en lugar de (o además de) texto.

Su pipeline declarado en Hugging Face es `robotics`, y las etiquetas indican especialización en humanoides, navegación, simulación con MuJoCo y datos sintéticos. Resuelve el problema de traducir observaciones visuales y comandos en lenguaje natural directamente a comandos motores o puntos de trayectoria, lo que permite controlar agentes robóticos mediante instrucciones en inglés sin ingeniería ad hoc por tarea.

Es relevante ahora por dos motivos: primero, la familia VLA está desplazando a los pipelines de percepción-planificación-control en dos piezas, y segundo, el modelo está empaquetado sobre un backbone de 2B parámetros, un tamaño que puede ejecutarse en GPU de gama alta de consumo y en estaciones de trabajo de laboratorio. La información pública disponible es muy escasa en esta ficha: no hay model card detallada, no hay benchmarks publicados y el repositorio figura con 0,0 GB, por lo que los datos técnicos no disponibles se marcan como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador (LoRA) sobre Qwen/Qwen3-VL-2B-Instruct; backbone transformer multimodal de visión-lenguaje |
| Parámetros totales | No disponible (el backbone base es de unos 2.000 millones; el número exacto del adaptador no se indica) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información del repositorio (al estar sobre un backbone Qwen3-VL, sería teóricamente convertible, pero no se documenta) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `kineforge-open-weights-1.0` (etiquetada como `other` en los metadatos de Hugging Face) |
| Formato de pesos | PyTorch (`pytorch`); safetensors no confirmado en la información disponible |
| Tamaño del repositorio | 0,0 GB según Hugging Face (probablemente pesos no subidos o contabilización pendiente) |
| Acceso | Restringido (gated): requiere aceptar las condiciones en la página del modelo |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |
| Librería | PyTorch |
| Fecha de creación | 2026-12-26 |

## Arquitectura y entrenamiento

El modelo se describe mediante metadatos como un adaptador (`base_model:adapter:Qwen/Qwen3-VL-2B-Instruct`) sobre el backbone Qwen3-VL-2B-Instruct. Es decir, conserva la pila transformer multimodal del backbone (codificador visual + torre de lenguaje) y sustituye o complementa la salida textual con una cabeza de acción, práctica habitual en los modelos VLA tipo RT-2, OpenVLA o π0. No se documenta si la cabeza de acción predice acciones continuas, discretizadas en bins o tokens de acción.

En cuanto al entrenamiento, no hay información sobre el número de tokens, la composición del conjunto de datos, el uso de RLHF/DPO o la estrategia de ajuste (congelación parcial, LoRA puro, etc.). Las etiquetas mencionan `mujoco`, `simulation` y `synthetic-data`, lo que sugiere un entrenamiento predominantemente en simulación con datos generados sintéticamente, pero no se ha publicado el detalle del pipeline. No hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o acción chunking.

## Capacidades

- Generación de texto y razonamiento multimodal heredados del backbone Qwen3-VL-2B-Instruct.
- Interpretación de imágenes y comprensión visual,incluyendo la observación de escenas robóticas.
- Producción de acciones robóticas para control (categoría VLA): según las etiquetas, orientado a humanoides y navegación.
- Control guiado por instrucciones en lenguaje natural (en inglés).
- Uso esperado en entornos simulados (MuJoCo) y, presumiblemente, transferencia a entornos reales no documentada.
- Soporte de tool calling / function calling: no disponible (el pipeline es `robotics`, no se documenta interacción con herramientas de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el propio paradigma VLA implica un bucle cerrado percepción-acción.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales: no se documentan modos de pensamiento, visión más allá del backbone ni audio.

## Casos de uso

- **Control de navegación en interiores**: el modelo recibe las imágenes de las cámaras del robot y un comando como "ve a la cocina", y emite comandos de movimiento. La combinación de percepción visual y salida de acción en un único modelo elimina la latencia de un pipeline separado de SLAM-planificador, aunque el control de bajo nivel (evitación de obstáculos reactiva) seguirá siendo necesario por seguridad.
- **Manipulación con humanoides en simulación**: dado que las etiquetas citan `humanoid` y `mujoco`, el caso natural es entrenar y validar políticas de manipulación o locomoción en MuJoCo antes de desplegar en hardware. El modelo actúa como política generalista que toma la imagen renderizada y la instrucción.
- **Generación masiva de datos sintéticos para entrenamiento**: el modelo puede ejecutarse como "profesor" en simulador para anotar trayectorias y acciones de miles de episodios, etiqueta consistente con `synthetic-data`.
- **Prototipado de interfaces robot-lenguaje en laboratorio**: investigadores que quieran evaluar un VLA sin entrenar desde cero pueden cargar este adaptador sobre Qwen3-VL-2B-Instruct y comparar frente a su propia línea base.
- **Evaluación de generalización a instrucciones abiertas**: al partir de un backbone de instrucciones, es adecuado para experimentos sobre cuánto de la capacidad lingüística del backbone sobrevive tras el ajuste a acciones, un aspecto que se mide mal con modelos pequeños entrenados desde cero.
- **Integración en bucles de control de bajo coste**: al tener 2B parámetros de backbone, puede servir como política rápida en un simulador de tiempo real o en un robot con GPU embarcada, dejando la planificación de alto nivel a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de éxito en simulación (tasa de éxito de MuJoCo, por ejemplo), ni comparaciones con OpenVLA, π0 o RT-2 en la información del repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un backbone de 2B parámetros en fp16, la inferencia requiere del orden de 4-6 GB de pesos más memoria de activaciones y del codificador visual; en cuantización de 4 bits podría bajar del rango de 2-3 GB. Son estimaciones basadas en el tamaño del backbone, no cifras publicadas por el autor.
- GPU recomendadas: para fp16, una RTX 4090 (24 GB), RTX A6000 o A100 funcionarán; también una RTX 3090/4080 de 16 GB deberían ser suficientes. No se detalla soporte para GPUs embarcadas tipo Jetson.
- GPU de gama de consumo: plausible por el tamaño del backbone (2B), aunque no confirmado por el autor.
- Opciones de despliegue: no documentadas. El repositorio declara `pytorch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF no está confirmado. Al ser un modelo gated, descarga e integración requieren aceptación previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone / tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KineForge-2.1-Scout | VLA (LoRA sobre VL) | Qwen3-VL-2B-Instruct (~2B) | No disponible | kineforge-open-weights-1.0 | Gated en HF |
| OpenVLA | VLA | Prismatic-7B (~7B) | No disponible en esta ficha | MIT (según información pública) | Público |
| π0 (Physical Intelligence) | VLA | PaliGemma + flow matching (~3B) | No disponible en esta ficha | No abierta | No público |
| Qwen3-VL-2B-Instruct | LVLM (sin acción) | ~2B | No disponible | Licencia Qwen | Público en HF |

La comparativa se limita a datos de tipo y tamaño, ya que no hay benchmarks publicados para KineForge-2.1-Scout y los datos de contexto/licencia de los comparables deben verificarse en sus fichas originales. La diferencia principal de KineForge frente a Qwen3-VL-2B-Instruct es la cabeza de acción; frente a OpenVLA, un tamaño de backbone tres veces menor a costa de una licencia propia y de acceso restringido.

## Limitaciones y advertencias

- Solo inglés: cualquier instrucción en castellano u otro idioma no está soportada.
- Sesgos: no se documentan análisis de sesgo, ni de seguridad física. En robótica, la ausencia de un análisis de fallos de acción es una advertencia seria para uso real.
- Riesgo de alucinación: el backbone Qwen3-VL puede generar texto plausible sin base visual; en un VLA el equivalente es una acción inverosímil. No hay documentación sobre mecanismos de salvaguarda.
- Contexto y secuencias: no se documenta la longitud máxima de contexto ni la capacidad de memoria histórica; probablemente limitada a la ventana del backbone.
- Licencia: `kineforge-open-weights-1.0` etiquetada como `other`; los términos reales de uso comercial no están disponibles sin aceptar el acceso restringido en Hugging Face. El acceso es gated, con lo que no es permisible la redistribución sin revisión de términos.
- Repositorio de 0,0 GB: no se puede confirmar que los pesos estén realmente disponibles, y la ficha carece de model card técnica.
- Sin verificación de transferencia sim-to-real: cualquier uso en hardware físico debe validarse con protocolos de seguridad.
- Fecha de publicación muy reciente y sin descargas ni likes: no hay evidencia de uso en comunidad.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/KineforgeLab/KineForge-2.1-Scout
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- No se encontraron papers, blogs, repositorios ni demos adicionales en la información disponible.
