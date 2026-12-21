# investtherapy/shrismriti_3b_Coder

## Resumen

ShriSmriti Coder 3B es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-3B de Alibaba, publicado por el desarrollador independiente Abhijit Chowdhury bajo el identificador `investtherapy/shrismriti_3b_Coder`. El objetivo declarado es ofrecer un asistente de programación que se ejecute en local, sin conexión a internet, sin clave de API y sin suscripción, sobre equipos de gama baja como un portátil con 4 GB de RAM o un teléfono Android. Se distribuye en formato GGUF y en dos variantes empaquetadas en archivos ZIP (Lite y Pro) que incluyen el modelo, una interfaz y una librería propia.

El proyecto se presenta explícitamente como una beta experimental de una sola persona, orientada a tareas de programación acotadas: funciones y programas pequeños en Python, corrección de errores sencillos, JavaScript para formularios y validación, CSS para maquetación responsiva y páginas HTML de una sola página. El autor publica además resultados internos honestos de pruebas cualitativas (sin benchmarks estandarizados) y reconoce limitaciones como la debilidad en la identidad Hinglish, la invención de detalles no proporcionados y el fallo en algunas tareas interactivas.

Su relevancia radica en el enfoque de despliegue: un modelo de 3B parámetros cuantizado que cabe en memoria de dispositivos muy limitados, con licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial sin restricciones adicionales más allá de las del propio Qwen2.5-Coder-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B; detalles de capas y cabezas no disponibles) |
| Parametros totales | 3B (según el modelo base Qwen2.5-Coder-3B; cifra exacta no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-Coder-3B soporta hasta 32 768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF; variantes Lite (1 929 901 376 bytes) y Pro (2 185 153 920 bytes); niveles de cuantización concretos (Q4_K_M, Q5_K_M, etc.) no disponibles |
| Idiomas soportados | Inglés (`en`) según la model card; respuestas parciales en Hinglish declaradas como capacidad débil |
| Licencia | Apache 2.0 para los pesos; MIT para el código del sistema (agent loop, runner, interfaz, filtro de prompts, retriever) |
| Formato de pesos | GGUF, empaquetado en archivos ZIP (Lite y Pro) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-3B, un transformer decoder-only denso de aproximadamente 3 000 millones de parámetros desarrollado por el equipo Qwen de Alibaba. ShriSmriti Coder es un fine-tune de ese modelo base, pero la model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF, DPO o SFT supervisado. Tampoco se detallan innovaciones técnicas propias más allá del empaquetado del sistema (agent loop, interfaz, filtro de prompts y retriever) que acompaña a los pesos en los ZIP.

El autor describe el proceso como un proyecto unipersonal construido en un portátil de gama baja y un teléfono con herramientas gratuitas, y anuncia una versión V2 con mejor velocidad, mayor soporte de Hinglish y generación web mejorada, sin fecha comprometida. No hay información pública sobre hiperparámetros, duración del entrenamiento ni datos de validación cuantitativos.

## Capacidades

- Generación de funciones y programas pequeños en Python.
- Corrección de errores (bug fixing) en código Python de pequeña escala; el autor indica que la corrección fue parcial en sus pruebas internas.
- Generación de JavaScript para botones, formularios y validación.
- Generación de CSS para barras de navegación, tarjetas, maquetación y diseño responsivo.
- Construcción de sitios HTML de una sola página (panadería, contacto, calculadora, login, portfolio).
- Respuestas a algunas preguntas de programación en Hinglish, aunque el propio autor califica esta capacidad como débil desde los pesos.
- Rechazo de peticiones de trampas en exámenes, ofreciendo ayuda de estudio en su lugar.
- Ejecución completamente offline en dispositivo local, sin API key ni suscripción.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente de programación offline en portátiles de 4 GB de RAM: el modelo se carga en local mediante un runtime GGUF y permite escribir funciones Python o fragmentos JavaScript sin conexión, útil en entornos con conectividad intermitente o con requisitos de privacidad.
- Generación de páginas HTML estáticas de una sola página: el autor reporta resultados correctos en pruebas internas para landing pages, páginas de contacto, calculadoras y formularios de login, lo que lo hace adecuado para prototipado rápido de sitios sencillos.
- Maquetación CSS responsiva: puede generar estilos para barras de navegación, tarjetas y layouts, integrándose en un flujo de edición manual posterior para ajustar detalles.
- Corrección de errores en scripts Python pequeños: útil como primera pasada en scripts de menos de unas decenas de líneas, siempre con revisión humana posterior dado que el autor reporta corrección parcial.
- Educación y ayuda al estudio: el modelo rechaza peticiones de trampas en exámenes y ofrece explicaciones alternativas, lo que permite usarlo como apoyo en entornos educativos con supervisión.
- Prototipado en dispositivos móviles Android: al ejecutarse offline en un teléfono, sirve para probar ideas de código o generar fragmentos HTML/CSS en movilidad sin depender de servicios en la nube.
- Entornos air-gapped o con requisitos de soberanía de datos: al no requerir conexión, el modelo mantiene los datos en el dispositivo, adecuado para organizaciones que no pueden enviar código a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente reporta pruebas cualitativas internas con una puntuación propia sobre 194 puntos:

| Variante | Puntuación interna | Tamaño | Pruebas superadas destacadas |
|---|---:|---:|---|
| ShriSmriti 3B Coder Lite | 129/194 | 1 929 901 376 bytes | Panadería, contar vocales, contar líneas de notes.txt, toggle de contraseña, navbar CSS, página de contacto, Hinglish "largest", calculadora, login |
| ShriSmriti 3B Coder Pro | 133/194 | 2 185 153 920 bytes | Landing page AK Bakery, navbar CSS, Hinglish "largest", estructura de portfolio |

Fallos reportados por el autor: explicación de `IndexError` fallida en Lite; detalles inventados en el portfolio y fallo de la página de login como código Python en Pro. Estas cifras provienen de una evaluación propia no reproducible públicamente, por lo que no deben compararse con benchmarks estándar.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica que funciona en un portátil con 4 GB de RAM y en un teléfono Android; la variante Lite (1,8 GB en ZIP) es la recomendada para 4 GB de RAM y la Pro (2,0 GB en ZIP) requiere algo más de memoria y es más lenta en dispositivos de gama baja.
- GPU recomendadas: no se especifican GPU concretas; el enfoque es CPU y dispositivos de gama baja. No hay datos sobre rendimiento en A100, H100 ni RTX 4090.
- GPU de consumo: no hay información sobre compatibilidad con GPU de consumo; el proyecto está orientado a ejecución en CPU y móvil.
- Opciones de despliegue: el proyecto se distribuye con su propio sistema (agent loop, runner, interfaz, filtro de prompts y retriever) empaquetado en los ZIP; no se menciona compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI, aunque el formato GGUF es compatible con runtimes GGUF habituales.
- Latencia y throughput: no disponibles; el autor advierte que la velocidad depende del calor del dispositivo, la RAM y el tamaño del prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ShriSmriti Coder 3B | ~3B | No disponible | Apache 2.0 (pesos) / MIT (código) | Hugging Face (ZIP, GGUF) | Fine-tune de Qwen2.5-Coder-3B, orientado a offline y gama baja |
| Qwen2.5-Coder-3B | ~3B | 32 768 tokens (según documentación del modelo base) | Apache 2.0 | Hugging Face | Modelo base; sin el empaquetado de sistema de ShriSmriti |
| Qwen2.5-Coder-1.5B | ~1,5B | 32 768 tokens (según documentación del modelo base) | Apache 2.0 | Hugging Face | Alternativa más ligera para dispositivos muy limitados |
| DeepSeek-Coder-1.3B | ~1,3B | 16 384 tokens (según documentación del modelo base) | DeepSeek License | Hugging Face | Alternativa de tamaño similar para código, con licencia propia |

La comparativa se limita a modelos de la misma familia y tamaño porque no hay benchmarks públicos de ShriSmriti que permitan comparaciones de rendimiento fiables frente a otros modelos de código.

## Limitaciones y advertencias

- El autor califica el modelo como beta experimental y prototipo, no como producto terminado; puede generar código incorrecto, incompleto o inseguro.
- Riesgo de alucinación: el autor reporta invención de detalles cuando no se proporcionan (por ejemplo, en la generación de un portfolio).
- Identidad Hinglish débil desde los pesos; el soporte multilingüe se limita al inglés declarado y a respuestas parciales en Hinglish.
- Algunas páginas interactivas pueden fallar; la página de login falló como código Python en las pruebas del autor.
- La explicación de `IndexError` falló en la variante Lite.
- La longitud de contexto no está documentada en la model card; no debe asumirse un valor concreto sin verificar el modelo base.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el código del sistema es MIT y el proyecto no está afiliado a Alibaba, Qwen, Google, Meta, Microsoft ni OpenAI.
- El autor desaconseja su uso en trabajos críticos (banca, pagos, medicina, seguridad o datos reales de usuarios) sin pruebas seguras previas.
- No hay garantía de resultados: velocidad, precisión y calidad varían según dispositivo, tarea, prompt, RAM y temperatura.
- El proyecto tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/investtherapy/shrismriti_3b_Coder
- Repositorio GitHub: https://github.com/investtherapy/shrismriti_3b_Coder
- Descarga Lite (ZIP): https://huggingface.co/investtherapy/shrismriti_3b_Coder/resolve/main/ShriSmriti-3B-Coder-Lite.zip
- Descarga Pro (ZIP): https://huggingface.co/investtherapy/shrismriti_3b_Coder/resolve/main/ShriSmriti-3B-Coder-Pro.zip
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor: https://paypal.me/abhijitchowdhury013
