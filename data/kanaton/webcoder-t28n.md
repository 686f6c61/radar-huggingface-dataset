# kanaton/webcoder-t28n

## Resumen

WebCoder 1.5B (webcoder-t28n) es un ajuste fino por LoRA del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario kanaton y publicado bajo licencia Apache-2.0. El modelo está especializado en desarrollo web —PHP, HTML, CSS, SQL y JavaScript— y se distribuye exclusivamente en formato GGUF Q8_0 (~1,65 GiB) para su uso con llama.cpp en CPU, sin necesidad de GPU, con un objetivo de 8 GB de RAM. La adaptación se ha fusionado en los pesos y cuantizado, de modo que el repositorio contiene únicamente el artefacto GGUF listo para inferencia.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-1.5B-Instruct, con 1.543.714.304 parámetros totales. Su rasgo más distintivo no es técnico sino de empaquetado: la identidad "WebCoder" se implementa mediante una plantilla de chat propia (`webcoder_no_tools.jinja`) incluida en el repositorio, no en los pesos. Sin esa plantilla, llama.cpp aplica la plantilla de Qwen y el modelo responde identificándose como Qwen. Además, la plantilla define un formato de salida tipo "worker" con bloques `file:CHEMIN` para cada fichero modificado.

Es relevante ahora porque cubre un nicho concreto: asistentes de código locales, ligeros y ejecutables en CPU para tareas de desarrollo web acotadas, sin dependencia de servicios en la nube ni de hardware especializado. No es un modelo agéntico ni soporta tool calling, y el propio autor advierte que generar aplicaciones web completas desde cero queda fuera de su alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en llama-server; el modelo base soporta mas, pero la ficha solo documenta 4096) |
| Tipos de cuantizacion | GGUF Q8_0 (unico publicado) |
| Idiomas soportados | fr, en (segun metadatos del modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`webcoder-t28n-q8_0.gguf`, ~1,65 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA (técnica PEFT), posteriormente fusionado en los pesos y cuantizado a GGUF Q8_0. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO específicas para este ajuste.

La innovación destacable es de empaquetado y uso: la identidad "WebCoder" y el formato de salida estructurado (bloques `file:CHEMIN` con el contenido completo de cada fichero modificado) viven en la plantilla de chat `webcoder_no_tools.jinja`, no en los pesos. Esto implica que el comportamiento del modelo depende críticamente de cargar esa plantilla con `--chat-template-file` en llama-server o asignándola a `tok.chat_template` en transformers. La cuantización Q8_0 prioriza fidelidad sobre reducción de tamaño, lo que encaja con el objetivo de ejecución en CPU con 8 GB de RAM.

## Capacidades

- Generación de código para desarrollo web: PHP, HTML, CSS, SQL y JavaScript.
- Generación de texto conversacional en francés e inglés.
- Salida estructurada en formato worker: un bloque `file:CHEMIN` por fichero modificado, con el contenido completo del fichero.
- Identidad configurable mediante plantilla de chat (WebCoder, atribuido a Pierre Jean Duvivier).
- Ejecución en CPU pura mediante llama.cpp (`--n-gpu-layers 0`).
- Servidor HTTP compatible con la API de llama-server (`endpoints_compatible`).
- No soporta tool calling ni function calling (la plantilla se denomina explícitamente `webcoder_no_tools`).
- No es agéntico ni soporta razonamiento multi-paso autónomo.
- Sin capacidades de visión ni audio.

## Casos de uso

- Asistencia de código PHP en local: el modelo puede generar o completar funciones y ficheros PHP completos en formato `file:CHEMIN`, adecuado para desarrolladores que trabajan en entornos sin GPU y quieren un asistente offline integrado en el editor mediante llama-server.
- Edición de hojas de estilo y maquetación: generación de bloques CSS y HTML completos para iterar sobre plantillas web, aprovechando el formato de salida por fichero para aplicar los cambios directamente.
- Consultas y generación de SQL: redacción de consultas y esquemas SQL en un contexto de 4096 tokens, suficiente para tablas y consultas de tamaño moderado.
- Scripting JavaScript para front-end: generación de fragmentos y ficheros JavaScript en tareas acotadas (validación de formularios, manipulación del DOM), con la salvedad de que el código no está garantizado como seguro.
- Servicio HTTP local de generación de código: despliegue con `llama-server` en `127.0.0.1:8081` con `--parallel 1` y 4 hilos, útil para prototipos de herramientas internas que consuman la API compatible con endpoints.
- Entornos con hardware restringido: estaciones de trabajo o portátiles sin GPU con 8 GB de RAM donde no es viable ejecutar modelos mayores, gracias a la cuantización Q8_0 y la ejecución en CPU.
- Soporte bilingüe francés-inglés: asistencia a equipos que trabajan en francés e inglés, dado que son los dos idiomas declarados en los metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB (diseñado para CPU pura con `--n-gpu-layers 0`).
- RAM objetivo: 8 GB (según la model card).
- Tamaño del artefacto: ~1,65 GiB para el GGUF Q8_0.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. No se documenta uso con GPU.
- Cabe en GPU de consumo: no se documenta; el autor no lo plantea para GPU.
- Opciones de despliegue: llama.cpp (`llama-server`), con `--ctx-size 4096 --parallel 1 --threads 4 --host 127.0.0.1 --port 8081`; también utilizable desde `transformers` asignando la plantilla de chat a `tok.chat_template`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| webcoder-t28n (este modelo) | 1.543.714.304 | 4096 (config. recomendada) | GGUF Q8_0 | Apache-2.0 | Desarrollo web (PHP, HTML, CSS, SQL, JS) en CPU |
| Qwen2.5-Coder-1.5B-Instruct (base) | ~1.500 millones | no disponible en esta ficha | safetensors y otras | Apache-2.0 | Código general, sin especialización web |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base es la más informativa: webcoder-t28n añade especialización en desarrollo web y un formato de salida por fichero, a costa de perder tool calling y de quedar atado a la plantilla de chat para la identidad. No se dispone de datos de benchmarks que permitan comparar rendimiento con el modelo base ni con otras alternativas.

## Limitaciones y advertencias

- No es agéntico: no soporta tool calling ni function calling; la plantilla incluida se llama explícitamente `webcoder_no_tools`.
- Generar aplicaciones web completas desde cero queda fuera de su alcance, según el propio autor.
- El código generado no está garantizado como seguro; requiere revisión antes de llevarlo a producción.
- La identidad "WebCoder" solo se activa con la plantilla `webcoder_no_tools.jinja`; sin ella, el modelo responde como Qwen. Esto puede confundir en despliegues mal configurados.
- Contexto documentado de 4096 tokens en la configuración recomendada; insuficiente para ficheros o conversaciones muy largas.
- Idiomas declarados: francés e inglés. El rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a un modelo de 1.500 millones de parámetros, especialmente en tareas de código complejas o APIs poco comunes.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el código generado.
- El repositorio es pequeño (1,6 GB) y tiene muy poca tracción (176 descargas, 1 like), lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanaton/webcoder-t28n
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
