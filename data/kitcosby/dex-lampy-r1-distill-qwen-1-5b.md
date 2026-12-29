# kitcosby/dex-lampy-r1-distill-qwen-1.5b

## Resumen

Dex es una conversión a GGUF y Ollama del modelo DeepSeek-R1-Distill-Qwen-1.5B, publicada por el usuario kitcosby dentro de un proyecto personal denominado clase Lampy. Se trata de un modelo destilado de 1.777.088.000 parámetros (aproximadamente 1,78 mil millones) y 1,1 GB de peso en el repositorio, pensado para ejecutarse en local mediante Ollama en un entorno doméstico de administración de sistemas.

La única modificación aportada respecto al modelo base es la plantilla de prompt: se sustituye la plantilla conversacional de Qwen por una plantilla de finalización bruta (`TEMPLATE {{ .Prompt }}`), de modo que el modelo debe invocarse como continuación de texto y no como chat multi-turno. Esta decisión implica que el formato de entrada condiciona por completo el comportamiento del modelo.

Su relevancia es acotada: no es un modelo nuevo ni un fine-tuning, sino una distribución reproducible de un destilado conocido de la familia R1, con licencia MIT y compatible con endpoints. Resulta útil para quien quiera reproducir exactamente la configuración de la clase Lampy o experimentar con modelos pequeños de razonamiento en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen (destilado de DeepSeek-R1); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.777.088.000 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio distribuye un unico archivo GGUF; no se detallan los niveles de cuantizacion disponibles) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | MIT (segun el autor; los pesos subyacentes de Qwen son Apache-2.0) |
| Formato de pesos | GGUF, con `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo es un destilado de DeepSeek-R1 sobre la base Qwen de 1.5B, distribuido en formato GGUF. La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base: no se especifican número de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO. Por la denominación "R1-Distill" se infiere que hereda el proceso de destilación de razonamiento de la familia DeepSeek-R1, pero no hay datos técnicos publicados en esta ficha que lo cuantifiquen.

La innovación aportada por esta conversión es mínima y de carácter operativo: el `Modelfile` incluido define una plantilla de finalización bruta (`TEMPLATE {{ .Prompt }}`) en lugar de la plantilla de chat del modelo base. El autor indica que la línea `FROM` se adaptó para apuntar al archivo GGUF incluido y que el resto del `Modelfile` es idéntico al usado en su entorno. El SHA-256 del GGUF base es `d7dcb06319db8d4be3886c0f7c62e49562be60a5a1e5edc928b1a9197c3013f9`.

## Capacidades

- Generación de texto en inglés mediante continuación de prompt (estilo completion), no mediante chat.
- Razonamiento de tipo cadena de pensamiento heredado del destilado R1, invocado con etiquetas think si el modelo base las usa; la model card no las documenta explícitamente.
- Capacidad de seguir instrucciones cuando se formulan como texto a continuar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado más allá del propio razonamiento interno del destilado.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el pipeline conversacional del Hub, aunque la plantilla real es de finalización bruta.

## Casos de uso

- Reproducción de la clase Lampy: cargar el `Modelfile` y el GGUF con `ollama create dex -f Modelfile` para replicar el entorno exacto de entrenamiento del proyecto.
- Experimentación con modelos pequeños de razonamiento en local: ejecutar el destilado R1 de 1.5B en una máquina doméstica para estudiar su comportamiento en tareas de lógica y matemáticas sin depender de la nube.
- Prototipado de asistentes de administración de sistemas: usar el modelo como componente de bajo coste en scripts que generan comandos o textos de configuración, siempre con validación humana.
- Banco de pruebas de plantillas de prompt: comparar el efecto de la plantilla de finalización bruta frente a la plantilla de chat original del modelo base.
- Evaluación de cuantizaciones GGUF: emplear el archivo distribuido como referencia para medir calidad y latencia en Ollama frente a otras cuantizaciones del mismo modelo base.
- Docencia y talleres: ilustrar cómo una única línea de `Modelfile` cambia el modo de interacción de un modelo en Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,1 GB para el archivo GGUF distribuido; el consumo real depende de la cuantizacion concreta y de la longitud de contexto, que no se especifica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; el modelo cabe con holgura en GTX 1660, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en practicamente cualquier GPU moderna de gama media o superior; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (soportado oficialmente mediante el `Modelfile` incluido); llama.cpp y otros runtimes compatibles con GGUF de forma indirecta; vLLM y TGI no están documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kitcosby/dex-lampy-r1-distill-qwen-1.5b | 1,78 B | No disponible | MIT | GGUF + Modelfile | Conversión de plantilla de finalización bruta sobre el destilado R1 |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | No disponible | MIT (pesos Qwen Apache-2.0) | Safetensors / GGUF | Modelo base original, con plantilla de chat |
| Qwen/Qwen2.5-1.5B | 1,5 B | No disponible | Apache-2.0 | Safetensors / GGUF | Alternativa generalista sin destilación de razonamiento R1 |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- La plantilla de finalización bruta obliga a formular las tareas como texto a continuar; usar formato de chat produce respuestas degradadas o incoherentes.
- Modelo de 1,78 B parámetros: capacidad limitada de razonamiento y alta probabilidad de alucinación en tareas complejas.
- Solo inglés según la etiqueta de idioma; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- Sin benchmarks publicados que respalden calidad o robustez.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- Licencia MIT declarada por el autor; los pesos subyacentes de Qwen son Apache-2.0, por lo que conviene verificar el cumplimiento de ambas condiciones en uso comercial.
- No apto para producción sin evaluación propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/kitcosby/dex-lampy-r1-distill-qwen-1.5b
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Proyecto The Academy: https://github.com/kitcosby/gwen-training
- Proyecto Lampy: https://github.com/kitcosby/lampy-ecosystem-notes
- Perfil del autor: https://github.com/kitcosby
