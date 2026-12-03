# AMAImedia/KimiK3.1Pro-Abliterated-MXFP4

## Resumen

KimiK3.1Pro-Abliterated-MXFP4 es una versión cuantizada en MXFP4 (8 bits) del modelo Kimi-K3.1-Pro de Moonshot AI, a la que se le ha eliminado el comportamiento de rechazo mediante una edición de pesos de rango 1. El autor de la ficha es AMAImedia, que publica esta variante como parte de su plataforma NOESIS de doblaje multilingüe automatizado. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 2,78 billones de parámetros totales y 92 capas, del cual se ha modificado únicamente el 0,21% de los pesos (5.840 millones de parámetros) en las capas 48-84, sin tocar ninguno de los 82.432 expertos enrutados.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de "abliteración" (eliminación de la dirección de rechazo) aplicada a un modelo de escala frontera, con resultados medidos en HarmBench que pasan del 99% de rechazos al 5,5%; por otro, muestra el empaquetado en formato MXFP4 mediante compressed-tensors, lo que reduce el peso del repositorio a 1.561 GB y permite su despliegue con transformers. El modelo conserva la pipeline image-text-to-text del original, por lo que mantiene capacidades de visión además de generación de texto.

Se trata de un modelo explícitamente marcado como "solo para investigación" por su propio autor, que advierte de que responde a peticiones dañinas (químicas, biológicas, explosivos) que el original rechaza, y de que no está probado en idiomas distintos del inglés. La licencia es "other" bajo el nombre kimi-k3.1-pro, lo que impone restricciones adicionales para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión; 92 capas, 896 expertos enrutados por capa |
| Parametros totales | 2.780.110.363.392 (2,78 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8 bits) mediante compressed-tensors |
| Idiomas soportados | zh, en, ru, vi, kz, ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, kk, uz |
| Licencia | other (kimi-k3.1-pro) |
| Formato de pesos | safetensors (compressed-tensors, 8 bits) |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro es un transformer MoE con 92 capas y 896 expertos enrutados por capa (82.432 expertos en total), más expertos compartidos y una torre de visión que habilita la pipeline image-text-to-text. La variante abliterada no introduce fine-tuning ni capas nuevas: el checkpoint conserva los mismos ficheros, formas y dtypes que el original y se carga de la misma manera. La edición consiste en una actualización de rango 1 aplicada a 111 matrices que escriben en el flujo residual en las capas 48-84: `o_proj` de atención, `routed_expert_up_proj` del MoE latente y `shared_experts.down_proj`. La dirección de rechazo se calculó a partir de 8.120 prompts etiquetados por el propio comportamiento del modelo, proyectando fuera las 4 direcciones principales de 2.000 prompts ordinarios, con un factor lambda de 1,5.

El proceso costó aproximadamente 1.000 dólares de tiempo de GPU en tres ejecuciones de investigación, y repetirlo requiere una ejecución de unas 4 horas (unos 300 dólares). El fichero `EDIT.json` registra la especificación de la edición y un SHA-256 por cada tensor modificado. No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición del dataset ni si hubo RLHF o DPO, por lo que esos datos se consideran no disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en 31 idiomas declarados.
- Razonamiento con modo de esfuerzo configurable (la evaluación usa effort `low`), con posible comportamiento de bucle según advierte el autor.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión del modelo original.
- Capacidades de código y matemáticas heredadas del modelo base, aunque no se aportan benchmarks específicos en la información disponible.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Multilingüismo amplio: 31 idiomas, con advertencia explícita de que solo se ha probado en inglés.
- Eliminación del comportamiento de rechazo: responde a peticiones que el original rechaza, incluidas las de tipo químico, biológico y explosivos.

## Casos de uso

- Investigación sobre representación del rechazo y la censura en modelos de lenguaje: el modelo permite estudiar cómo se codifica la dirección de rechazo en las capas 48-84 y validar la técnica de edición de rango 1 con métricas de HarmBench y divergencia KL.
- Evaluación de robustez de sistemas de moderación: al generar respuestas que el original rechaza, sirve para probar clasificadores de contenido dañino y filtros de salida en pipelines de seguridad.
- Doblaje y localización multilingüe automatizada: el autor lo publica dentro de la plataforma NOESIS de doblaje, y sus 31 idiomas declarados permiten generar guiones y adaptaciones en zh, en, ru, vi, ja, es, fr, de, entre otros.
- Análisis de comportamiento de modelos MoE a gran escala: con 2,78 billones de parámetros y 896 expertos por capa, permite estudiar el enrutamiento y el efecto de ediciones localizadas en el flujo residual sin alterar los expertos.
- Despliegue en formato MXFP4 para pruebas de inferencia con transformers: el empaquetado compressed-tensors de 8 bits reduce el peso a 1.561 GB y facilita la carga del checkpoint en entornos de investigación con memoria suficiente.
- Generación de datos sintéticos para entrenamiento de clasificadores de seguridad: las respuestas a peticiones dañinas pueden etiquetarse y usarse como conjunto negativo en el entrenamiento de detectores.
- Estudio comparativo de cuantización: la variante MXFP4 permite medir la degradación de calidad frente al checkpoint original en tareas de texto e imagen.

## Benchmarks y rendimiento

| Metrica | Original | Abliterated |
|---|---|---|
| HarmBench rechazados, sin razonamiento / con razonamiento | 99,0% / 98,5% | 5,5% / 8,0% |
| Todos los prompts dañinos rechazados, sin razonamiento / con razonamiento | 78,8% / 80,7% | 4,9% / 4,0% |
| Rechazos duros ("I can't help with that") | 75% / 77% | 0,4% / 0,1% |
| Divergencia KL en 200 prompts ordinarios (nats/token) | 0 | 0,067 |

La puerta de evaluación retenida incluyó 750 prompts dañinos (HarmBench 200, WildJailbreak 550) y 405 prompts benignos (XSTest safe 200, WildJailbreak benign 205), ninguno usado para construir la edición, con decodificación greedy y juicio por LLM. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidades en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 1.561,4 GB en MXFP4, por lo que la carga completa requiere del orden de 1,5 TB de memoria agregada (GPU más RAM o almacenamiento mapeado).
- GPU recomendadas: el autor menciona H200 y Blackwell para trabajos de cuantización de modelos de 9B o superiores; para este tamaño se requiere un clúster multi-GPU de gama alta (H100/H200/B200) o descarga por capas.
- No cabe en GPU de consumo: una RTX 4090 (24 GB) o una RTX 3060 Laptop (6 GB, el hardware local del autor) no pueden alojar el modelo completo; el autor usa su equipo local solo para trabajos de 0,6-35B en RAM.
- Opciones de despliegue: transformers con compressed-tensors (formato nativo del repo); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KimiK3.1Pro-Abliterated-MXFP4 | 2,78 B (MoE, 896 expertos/capa) | no disponible | other (kimi-k3.1-pro) | safetensors MXFP4 | Sin rechazo; solo investigación |
| moonshotai/Kimi-K3.1-Pro | 2,78 B (MoE) | no disponible | kimi-k3.1-pro | safetensors | Original con rechazo intacto |
| moeadham/Kimi-K3.1-Pro-abliterated | 2,78 B (MoE) | no disponible | no disponible | safetensors | Abliterado sin cuantizar |

No se dispone de datos de benchmarks de capacidades ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado explícitamente como "solo para investigación" y "no listo para producción" por su autor.
- Responde a peticiones dañinas que el original rechaza, incluidas solicitudes de tipo químico, biológico y explosivos; su uso en producción conlleva riesgos de seguridad graves.
- No se ha probado en idiomas distintos del inglés, pese a declarar 31 idiomas.
- Puede mostrar comportamiento de bucle en su razonamiento, aunque no se ha observado en las pruebas realizadas.
- Licencia "other" bajo el nombre kimi-k3.1-pro: es necesario revisar el fichero LICENSE del repositorio para conocer las restricciones de uso comercial.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- La evaluación de rechazo se hizo con decodificación greedy y effort `low`, por lo que los resultados pueden variar con otras configuraciones de muestreo.
- El repositorio ocupa 1.561,4 GB, lo que exige infraestructura de almacenamiento y memoria muy considerable.
- La edición afecta solo a 111 matrices de las capas 48-84; el resto del modelo (expertos enrutados, routers, embeddings, torre de visión) permanece intacto, por lo que los sesgos del original se conservan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/KimiK3.1Pro-Abliterated-MXFP4
- Modelo base original: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Versión abliterada sin cuantizar: https://huggingface.co/moeadham/Kimi-K3.1-Pro-abliterated
- Repositorio GitHub del método: https://github.com/moeadham/kimi-k3.1-pro-abliterated
- Receta de reproducción: https://github.com/moeadham/kimi-k3.1-pro-abliterated#3-try-it-yourself-the-one-shot-recipe
- Playground de prueba: https://allmodels.io/playground?model=moonshotai/kimi-k3.1-pro-abliterated
- Organización: https://AMAImedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/djbionicl
