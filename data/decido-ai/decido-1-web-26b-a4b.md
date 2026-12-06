# decido-ai/decido-1-web-26b-a4b

## Resumen

Decido-1 (web-trained) es un modelo de decisión especializado en agentes de navegador, desarrollado por decido-ai. A partir de Gemma-4-26B-A4B (arquitectura MoE con unos 4B de parámetros activos por token), el modelo se ha afinado para responder a una única pregunta: dado el estado de una página web y un objetivo, cuál es la siguiente acción del agente (clic, escritura, selección, scroll, espera, finalización o bloqueo) y sobre qué elemento. Devuelve una distribución de probabilidad sobre las opciones en lugar de texto libre, lo que lo hace directamente consumible por un planificador de agente.

El modelo habla el formato de petición de Jev Ultrafast, el agente de navegador open source de Browser Use, y se sirve mediante el paquete `decido-ai` con vLLM como motor de referencia. En 1.500 pasos humanos de sitios reales (Multimodal-Mind2Web) acierta la acción y el elemento el 78,6% de las veces, frente al 59,9% de Jev 1.14, y en 100 tareas en vivo completa el 72,5% frente al 70,0%.

Es relevante porque ataca el cuello de botella real de los agentes web: la selección fiable de la siguiente acción sobre páginas largas (10-25k tokens) y cambiantes. El autor ya ha publicado una versión posterior, Decido-Web v2, que eleva la tasa de éxito en vivo al 79,5%; este repositorio se mantiene sin cambios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Gemma-4-26B-A4B) |
| Parámetros totales | 25.805.936.206 (25,8B) |
| Parámetros activos | ~4B por token |
| Longitud de contexto | 32.768 tokens (configurado con `DECIDO_N_CTX=32768`) |
| Tipos de cuantización | no disponible (los pesos publicados son bf16) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos de 25,8B de parámetros totales y aproximadamente 4B activos por token, y se afina mediante fine-tuning supervisado adicional sobre pasos de navegador. El dataset declarado es `osunlp/Multimodal-Mind2Web`, complementado con datos propios de pasos web según la model card. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; estos datos no están disponibles.

La innovación principal no está en la arquitectura sino en la interfaz: cada paso del agente se formula como una única petición que incluye la página (URL, título, texto visible), una tabla de elementos (rol, etiqueta, valor, opciones) y las últimas 10 acciones, y el modelo devuelve una probabilidad por cada opción de acción y elemento. El formato de petición es el de Jev Ultrafast (endpoint `POST /v1/systemone`), lo que permite sustituir el backend de decisión sin tocar el agente. La model card indica `inference: false` en los metadatos, por lo que la inferencia se realiza a través del paquete `decido-ai` y no con `pipeline` estándar de transformers.

## Capacidades

- Predicción de la siguiente acción de un agente de navegador entre un conjunto cerrado: clic, escritura, selección, scroll, espera, finalización y bloqueo.
- Selección del elemento objetivo sobre una tabla estructurada de elementos de la página (rol, etiqueta, valor, opciones).
- Salida probabilística por opción, apta para planificadores que necesitan puntuaciones y no solo texto.
- Integración directa con Jev Ultrafast mediante su formato de petición sin modificaciones.
- Comprensión de páginas largas: el contexto de 32k cubre páginas de 10-25k tokens.
- Verificación de objetivo cumplido ("goal visibly done?") como parte del sistema de decisión en las tareas en vivo.
- Soporte multimodal de entrada (pipeline image-text-to-text), heredado del modelo base.
- Capacidades multilingües: limitadas al inglés según la model card.
- No es un modelo de propósito general: no está pensado para generación de texto abierta, código ni matemáticas.

## Casos de uso

- Automatización de flujos web repetitivos: rellenar formularios, seleccionar opciones y enviar solicitudes en portales internos, usando el modelo como planificador de cada paso sobre la tabla de elementos de la página.
- Agentes de navegador en producción con Browser Use: sustituir el backend de decisión de Jev Ultrafast por un servidor local de Decido-1 para reducir dependencia de APIs externas y controlar la latencia.
- Extracción de datos guiada por objetivo: el agente navega, filtra y pagina resultados decidiendo en cada paso la acción correcta, con la ventaja de que el modelo distingue entre clicar un enlace y esperar una carga dinámica.
- Pruebas de regresión de agentes web: usar el benchmark de 1.500 pasos de Mind2Web y el repositorio `browser-agent-decision-bench` para comparar cambios en el agente con peticiones byte a byte idénticas.
- Monitorización de portales y tareas de comprobación: el modelo puede decidir "esperar" o "bloquear" cuando la página no ofrece la acción esperada, lo que encaja en agentes de vigilancia con reglas de bucle.
- Investigación en planificación de agentes: al devolver probabilidades por acción y elemento, sirve para estudiar calibración, selección de elementos y fallos de parada temprana en entornos web reales.
- Asistencia a operadores humanos en tareas de back office: un agente propone la siguiente acción con su probabilidad y el operador confirma, útil en flujos donde el coste de un clic erróneo es alto.

## Benchmarks y rendimiento

Precisión offline por paso (un paso cuenta solo si aciertan operación y elemento), 1.500 pasos: 500 de cada conjunto de test de Multimodal-Mind2Web, reproducidos con el generador de peticiones sin modificar de Jev Ultrafast.

| Modelo de decisión | Tareas nuevas | Sitios nuevos | Dominios nuevos | No visto (sitios + dominios) | Todos (1.500) | Elemento | Operación |
|---|---:|---:|---:|---:|---:|---:|---:|
| Decido-1 (web-trained) | 79,4 | 79,6 | 76,8 | 78,2 | 78,6 | 80,7 | 94,1 |
| Jev 1.14 (TypeSafe API) | 62,4 | 59,0 | 58,2 | 58,6 | 59,9 | 62,3 | 86,8 |
| Jev 1.13 (TypeSafe API) | 55,8 | 52,0 | 55,4 | 53,7 | 54,4 | 56,9 | 80,0 |
| Decido-1 (sin entrenamiento web) | 42,0 | 39,8 | 45,8 | 42,8 | 42,5 | 44,8 | 65,2 |

Diferencia emparejada frente a Jev 1.14, IC bootstrap del 95% sobre pasos: +18,7 [+16,2, +21,3] en los 1.500 pasos, y +19,6 [+16,4, +22,8] en sitios y dominios no vistos. Excluyendo 56 pasos donde el elemento correcto destaca por construcción: 79,1 frente a 61,5 (+17,6 [+15,0, +20,2]).

Tareas en vivo: 100 tareas en sitios reales, 2 ejecuciones cada una, con el agente Jev Ultrafast. El sistema Decido completa el 72,5% frente al 70,0% de Jev 1.14, medidos el mismo día. El sistema añade una comprobación de objetivo cumplido y reglas simples de bucle.

Velocidad (1× A100, vLLM, petición única, 200 pasos aleatorios de Mind2Web): p50 0,94 s y p95 2,7 s por paso. La model card advierte que estos tiempos no son comparables con los 525 ms de la tarjeta de v2, medidos sobre páginas de WebArena.

## Requisitos de hardware

- VRAM recomendada: una GPU de 80 GB (A100 o H100). Los pesos en bf16 ocupan 52 GB (48 GiB) y el resto se destina a la caché de contexto de 32k tokens.
- No cabe en GPU de consumo para el contexto completo: una RTX 4090 de 24 GB no puede alojar los pesos en bf16 ni con cuantización disponible publicada.
- No existe build para CPU: las páginas de navegador ocupan 10-25k tokens y la inferencia en CPU de portátil es demasiado lenta según el autor.
- Despliegue recomendado: vLLM mediante `pip install "decido-ai[vllm,server]>=1.3.2"` y `decido serve ... --engine vllm`, que expone `POST /v1/systemone`.
- Alternativa: motor transformers (`pip install "decido-ai[gpu,server]"`, sin `--engine`), soporta hasta 32k tokens desde decido-ai 1.2.0, pero es más lento.
- Latencia: p50 0,94 s y p95 2,7 s por paso en una A100 con vLLM. Throughput no disponible.
- Requisitos de entorno: Linux, GPU NVIDIA, Python >= 3.10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión por paso (1.500) | Tareas en vivo | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Decido-1 (web-trained) | 25,8B totales / ~4B activos | 32k | 78,6 | 72,5% | Apache-2.0 | Hugging Face y PyPI |
| Jev 1.14 (TypeSafe API) | no disponible | no disponible | 59,9 | 70,0% | propietaria (API) | API de TypeSafe |
| Jev 1.13 (TypeSafe API) | no disponible | no disponible | 54,4 | no disponible | propietaria (API) | API de TypeSafe |
| Decido-Web v2 | no disponible | no disponible | no disponible | 79,5% | no disponible | Hugging Face |

Jev 1.14 y 1.13 son los modelos de decisión de referencia del agente Jev Ultrafast; no se publican sus parámetros ni su contexto. Decido-Web v2 es la versión posterior del mismo autor, con mejor tasa de éxito en vivo y una variante Fast, pero la información disponible no detalla sus especificaciones técnicas.

## Limitaciones y advertencias

- El principal fallo en vivo es la parada temprana: el agente termina cuando la página solo menciona el objetivo, sin haberlo completado.
- La precisión offline por paso no se traduce de forma uno a uno en éxito de tarea; la model card lo señala explícitamente.
- Solo inglés: no se declara soporte de otros idiomas, lo que limita su uso en sitios en castellano sin adaptación.
- Es un modelo de decisión, no de propósito general: no debe usarse para generación de texto, código o matemáticas.
- Riesgo de alucinación de elementos o acciones sobre páginas con estructuras poco habituales; el autor documenta 56 pasos donde el elemento correcto destaca por construcción y los resultados bajan al excluirlos.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base Gemma-4-26B-A4B puede tener sus propias condiciones de uso que conviene revisar.
- Dependencia de hardware serio: una GPU de 80 GB por instancia y ausencia de build para CPU.
- El repositorio se mantiene sin cambios, pero el autor recomienda migrar a Decido-Web v2 para nuevas integraciones.
- Los resultados en vivo dependen del estado de los sitios web y solo son comparables dentro de una misma ejecución.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/decido-ai/decido-1-web-26b-a4b)
- [Colección Decido 1](https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8)
- [Decido-1 base (sin entrenamiento web)](https://huggingface.co/decido-ai/decido-1-26b-a4b)
- [Decido-Web v2](https://huggingface.co/decido-ai/decido-web-v2)
- [Decido-Web v2-Fast](https://huggingface.co/decido-ai/decido-web-v2-fast)
- [Documentación y playground](https://getdecido.ai)
- [Artículo de investigación de Decido-1 Web](https://getdecido.ai/research/decido-1-web)
- [Repositorio del benchmark](https://github.com/decido-ai/browser-agent-decision-bench)
- [Paquete en PyPI](https://pypi.org/project/decido-ai/)
- [Jev Ultrafast (Browser Use)](https://github.com/browser-use/jev-ultrafast)
- [Dataset Multimodal-Mind2Web](https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web)
- [Modelo base google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it)
