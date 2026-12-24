# investtherapy/shrismriti_3b_Coder

## Resumen

ShriSmriti Coder 3B es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-3B, publicado por el usuario investtherapy (Abhijit Chowdhury) en Hugging Face. Se trata de un modelo especializado en generación de código, empaquetado en formato GGUF y distribuido junto a una interfaz propia, pensado para ejecutarse de forma totalmente offline en dispositivos con pocos recursos, como portátiles con 4 GB de RAM o teléfonos Android.

El autor lo presenta como una alternativa de código abierto para entornos sin conexión, sin claves API y sin suscripciones tras la descarga. El repositorio incluye dos variantes empaquetadas en ZIP: Lite (1.929.901.376 bytes sin comprimir, 1.8 GB en ZIP) y Pro (2.185.153.920 bytes sin comprimir, 2.0 GB en ZIP), diferenciadas por tamaño y velocidad en hardware limitado.

Su relevancia radica en la propuesta de ejecución local en dispositivos de gama baja y su licencia no comercial derivada de Qwen Research, lo que lo sitúa como una pieza experimental de investigación y evaluación más que como un modelo listo para producción. El modelo tiene 3.000 millones de parámetros nominales (heredados de la base) y su contexto no está especificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder-3B); detalles de capas y atención no disponibles |
| Parametros totales | 3B nominales (según el modelo base Qwen2.5-Coder-3B); recuento exacto del fine-tune no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; niveles concretos de cuantización no disponibles |
| Idiomas soportados | Inglés (etiqueta `en`); el autor menciona respuestas parciales en Hinglish |
| Licencia | Qwen Research License Agreement (uso no comercial para investigación y evaluación; uso comercial requiere licencia aparte de Alibaba Cloud) |
| Formato de pesos | GGUF, empaquetado en archivos ZIP (Lite y Pro) |

## Arquitectura y entrenamiento

ShriSmriti Coder 3B es un fine-tune de Qwen2.5-Coder-3B, un transformer decoder-only de la familia Qwen2.5-Coder desarrollada por el equipo Qwen de Alibaba. La información disponible no detalla el número de capas, la configuración de atención (GQA/MQA), el tokenizador ni la longitud de contexto máxima de la base.

Tampoco se especifican los datos de entrenamiento del ajuste: no se indica el volumen de tokens, la composición del dataset, ni si se emplearon técnicas como SFT, RLHF o DPO. El autor describe el modelo como una "beta honesta" y experimental, y menciona que la versión V2 está planificada con mejoras de velocidad, soporte de Hinglish y generación de sitios web. El repositorio separa la licencia de los pesos (Qwen Research) de la del código del sistema (MIT), que incluye el bucle de agente, el runner, la interfaz, el filtro de prompts y el retriever.

## Capacidades

- Generación de funciones y pequeños programas en Python.
- Corrección de errores (bug-fix) en código Python de pequeña escala.
- Generación de JavaScript para botones, formularios y validación.
- Generación de CSS para barras de navegación, tarjetas, layouts y diseño responsivo.
- Creación de páginas HTML de una sola página (panadería, contacto, calculadora, login, portafolio).
- Respuesta a algunas preguntas de programación en Hinglish.
- Rechazo de peticiones de copia en exámenes, ofreciendo ayuda de estudio en su lugar.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Generación de utilidades Python locales en entornos sin conexión: el modelo puede escribir funciones pequeñas y programas breves ejecutándose en un portátil de 4 GB de RAM con las variantes Lite o Pro, sin depender de servicios en la nube.
- Prototipado rápido de componentes web: generación de HTML, CSS y JavaScript para páginas sencillas (formularios de contacto, calculadoras, pantallas de login) que se pueden revisar y probar en local.
- Corrección de errores en scripts Python de pequeña escala: el autor documenta que la corrección de bugs funciona de forma parcial, por lo que es adecuado como asistente de primera pasada en código acotado, siempre con revisión humana.
- Asistencia educativa en programación: el modelo rechaza peticiones de copia en exámenes y ofrece ayuda de estudio, lo que lo hace apropiado para entornos de aprendizaje supervisados.
- Despliegue en teléfonos Android y dispositivos de gama baja: la distribución GGUF y los tamaños de 1.8 GB y 2.0 GB en ZIP permiten ejecución local sin conexión, útil para demostraciones y entornos con conectividad limitada.
- Evaluación e investigación de fine-tunes pequeños: al estar bajo Qwen Research License, es adecuado para experimentos académicos de ajuste y comparación de modelos de 3B en tareas de código, sin uso comercial.
- Generación de maquetas CSS responsivas: el autor reporta resultados positivos en barras de navegación CSS y estructura de portafolio, útil para esbozos de interfaz que luego se refinan manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona únicamente una puntuación interna propia sobre 194 puntos:

| Variante | Puntuación interna | Tamaño sin comprimir |
|---|---|---|
| ShriSmriti 3B Coder Lite | 129/194 | 1.929.901.376 bytes |
| ShriSmriti 3B Coder Pro | 133/194 | 2.185.153.920 bytes |

Pruebas internas reportadas por el autor: Lite superó casos de panadería, contar vocales, contar líneas de `notes.txt`, alternar contraseña, barra de navegación CSS, página de contacto, "Hinglish largest", calculadora y login; la corrección de bugs fue parcial y falló la explicación de `IndexError`. Pro superó la landing de AK Bakery, barra de navegación CSS, "Hinglish largest" y estructura de portafolio; inventó detalles no proporcionados en el portafolio y falló la página de login como código Python. Estas pruebas no son comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica ejecución en portátiles con 4 GB de RAM y teléfonos Android; Lite (1.8 GB en ZIP) es la opción recomendada para 4 GB de RAM, Pro (2.0 GB en ZIP) es más grande y lenta en dispositivos de gama baja.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: no se especifica compatibilidad con GPU concretas; el enfoque declarado es CPU/RAM en dispositivos de gama baja.
- Opciones de despliegue: el repositorio distribuye archivos ZIP con modelo GGUF, sistema ShriSmriti, interfaz, librería y guía paso a paso; no se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput: no disponibles; el autor indica que la velocidad depende del calor del dispositivo, la RAM y el tamaño del prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShriSmriti 3B Coder (Lite/Pro) | 3B nominales | No disponible | 129/194 y 133/194 en evaluación interna propia | Qwen Research (no comercial) | Hugging Face (ZIP), GitHub |
| Qwen2.5-Coder-3B (base) | 3B | No disponible en la información | No disponible | Qwen Research / Qwen License según variante | Hugging Face |
| Otras alternativas de 3B para código | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible en la información disponible es con su modelo base Qwen2.5-Coder-3B, del que hereda arquitectura y licencia; no hay datos públicos de benchmarks para comparar el fine-tune con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor la describe explícitamente como una beta experimental y no un producto terminado; puede generar código incorrecto, incompleto o inseguro.
- Riesgo de alucinación documentado: Pro inventó detalles no proporcionados en la generación de un portafolio web; el autor advierte de que se pueden omitir o inventar detalles exactos.
- La identidad en Hinglish desde los pesos es débil; el soporte multilingüe es limitado y no se garantiza fuera del inglés.
- Fallos documentados: la corrección de bugs es parcial, la explicación de `IndexError` falló en Lite y la página de login falló como código Python en Pro.
- La generación de webs multipágina y LaTeX queda pospuesta a la V2.
- Restricción de licencia: los pesos están bajo Qwen Research License Agreement, solo para investigación y evaluación no comercial; el uso comercial requiere licencia adicional de Alibaba Cloud y la redistribución debe incluir el acuerdo, atribución y avisos de modificación.
- El código del sistema (agente, runner, interfaz, filtro de prompts, retriever) está bajo licencia MIT, separada de la licencia de los pesos.
- No debe usarse en trabajos críticos (banca, pagos, medicina, seguridad o datos reales de usuarios) sin pruebas seguras; uso bajo responsabilidad del usuario y sin garantía.
- El modelo no está afiliado a Alibaba, Qwen, Google, Meta, Microsoft ni OpenAI.
- Descargas registradas: 0 en el momento de la consulta, con 1 like, lo que indica una adopción mínima y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/investtherapy/shrismriti_3b_Coder
- Descarga variante Lite: https://huggingface.co/investtherapy/shrismriti_3b_Coder/resolve/main/ShriSmriti-3B-Coder-Lite.zip
- Descarga variante Pro: https://huggingface.co/investtherapy/shrismriti_3b_Coder/resolve/main/ShriSmriti-3B-Coder-Pro.zip
- Repositorio GitHub: https://github.com/investtherapy/shrismriti_3b_Coder
- Modelo base Qwen2.5-Coder-3B: https://huggingface.co/Qwen/Qwen2.5-Coder-3B (referenciado en los metadatos del repositorio)
