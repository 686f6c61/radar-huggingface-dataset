# Lythri/Lythri-Gala-7B-GGUF

## Resumen

Lythri-Gala-7B-GGUF es la version cuantizada en formato GGUF del modelo Lythri-Gala-7B, desarrollado por el laboratorio Lythri y disponible en Hugging Face. Se trata de un modelo de generacion de texto orientado a conversacion empatica, soporte emocional y escritura creativa, disenado para ejecutarse en dispositivo (on-device) con llama.cpp y aplicaciones compatibles. Cuenta con 7,46 mil millones de parametros totales y aproximadamente 4,5 mil millones de parametros activos, lo que indica una arquitectura de mezcla de expertos (MoE) construida sobre Gemma 4.

La relevancia del modelo reside en su enfoque de uso cotidiano: combina una ventana de inferencia local con una orientacion concreta hacia conversaciones de acompanamiento y redaccion creativa natural. El repositorio ofrece tres niveles de cuantizacion (Q8_0, Q6_K y Q5_K_M) derivados directamente de los pesos BF16 originales, pensados para equilibrar calidad y memoria segun el hardware disponible.

Con licencia Apache 2.0, 2.153 descargas y un DOI asociado (10.5281/zenodo.23179311), el modelo se plantea como una opcion practica para desarrolladores que quieran integrar un asistente conversacional especializado en el ambito emocional sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Gemma 4 (segun el numero de parametros activos; no se detalla en la informacion disponible) |
| Parametros totales | 7.463.013.674 (7,46B) |
| Parametros activos | Aproximadamente 4,5B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (7,5 GiB), Q6_K (5,8 GiB), Q5_K_M (5,4 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertidos desde BF16) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Gemma 4 con una configuracion de mezcla de expertos: de los 7,46B parametros totales, aproximadamente 4,5B se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad representacional de un modelo mas grande. Todos los ficheros GGUF se convierten directamente desde los pesos BF16 originales, sin cuantizacion intermedia.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, existencia de fases de RLHF o DPO, ni innovaciones tecnicas concretas (decodificacion especulativa, attention lineal, etc.). El autor remite a la model card del modelo base para detalles de entrenamiento, evaluacion y limitaciones.

## Capacidades

- Generacion de texto conversacional con enfoque en soporte emocional y acompanamiento.
- Escritura creativa en lenguaje natural.
- Instrucciones conversacionales de multiples turnos.
- Cuantizacion para inferencia local en llama.cpp y aplicaciones compatibles (Ollama, LM Studio, etc.).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento con etiquetas think.
- Multilingue: no disponible.

## Casos de uso

- Aplicacion de diario personal con acompanamiento emocional: el modelo se ejecuta en local con llama.cpp y gestiona entradas conversacionales de forma privada, sin enviar datos a la nube; la cuantizacion Q8_0 ofrece la maxima calidad dentro de 7,5 GiB.
- Asistente de escritura creativa on-device: integrado en un editor de texto, permite generar borradores de relatos, poemas o correos con tono natural gracias a su orientacion hacia creative-writing.
- Bot de primera escucha en aplicaciones de bienestar: ofrece respuestas empaticas en conversaciones multi-turno para usuarios que buscan desahogarse; su ejecucion local evita problemas de privacidad en datos sensibles.
- Prototipado de sistemas conversacionales en investigacion academica: licencia Apache 2.0 y DOI citado permiten reutilizar y publicar resultados sobre el modelo.
- Evaluacion comparativa de cuantizaciones GGUF: el repositorio publica Q8_0, Q6_K y Q5_K_M desde BF16, lo que permite medir la perdida de calidad por nivel de cuantizacion en un caso real (Gemma 4 MoE).
- Demo offline en ferias o entornos sin conectividad: la ejecucion con Ollama (`ollama run hf.co/Lythri/Lythri-Gala-7B-GGUF:Q8_0`) permite demostraciones locales sin internet.
- Aplicacion de compania en escritorio (escritura y conversacion): LM Studio permite cargar el modelo directamente buscando `Lythri/Lythri-Gala-7B-GGUF` para uso cotidiano en un equipo personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun fichero: Q8_0 ~7,5 GiB, Q6_K ~5,8 GiB, Q5_K_M ~5,4 GiB (mas overhead de contexto y KV cache).
- GPU con al menos 8 GiB de VRAM recomendadas para Q8_0; 6-7 GiB para Q5_K_M y Q6_K.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 3070 8 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4090 24 GB y similares, siempre eligiendo la cuantizacion acorde.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/Lythri/Lythri-Gala-7B-GGUF:Q8_0`), LM Studio (buscando `Lythri/Lythri-Gala-7B-GGUF`).
- Parametros recomendados por el autor: temperatura 0.8, top_p 0.95, top_k 64, repeat_penalty 1.05.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lythri-Gala-7B-GGUF | 7,46B totales / ~4,5B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se proporcionan en la informacion disponible modelos alternativos concretos de la misma categoria para realizar una comparativa rigurosa.

## Limitaciones y advertencias

- El autor advierte que los modelos Lythri son altamente sensibles a la cuantizacion; las cuantizaciones de baja precision funcionan pero no se recomiendan, y el modelo base recomienda usar la cuantizacion mas alta permitida por el hardware.
- Al estar orientado a soporte emocional y acompanamiento, existe riesgo de que el usuario lo interprete como sustituto de ayuda profesional; conviene acompanar su despliegue de avisos y derivacion a servicios de salud mental.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado datos de evaluacion que lo acoten.
- Idiomas soportados no disponibles: la calidad multilingue no esta verificada.
- Longitud de contexto no disponible: no se puede dimensionar para tareas de contexto largo.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines automatizados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se construye sobre Gemma 4, de modo que conviene revisar las condiciones de la licencia de Gemma 4 antes de redistribuir derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lythri/Lythri-Gala-7B-GGUF
- Modelo base: https://huggingface.co/Lythri/Lythri-Gala-7B
- DOI: https://doi.org/10.5281/zenodo.23179311
- Banner: https://huggingface.co/spaces/Lythri/README/resolve/main/Banner_flat.png
