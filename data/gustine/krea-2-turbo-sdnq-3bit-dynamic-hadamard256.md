# gustine/Krea-2-Turbo-SDNQ-3bit-dynamic-hadamard256

## Resumen

Krea-2-Turbo-SDNQ-3bit-dynamic-hadamard256 es una version cuantizada a 3 bits del modelo de generacion de imagenes Krea 2 Turbo (krea/Krea-2-Turbo), publicada por el usuario gustine. La cuantizacion se ha realizado con SDNQ (Self-Distilled Neural Quantization) empleando cuantizacion dinamica UINT3 y rotacion de Hadamard con tamano de grupo 256. El objetivo es reducir la huella de memoria del modelo base para facilitar su ejecucion en hardware con menos VRAM, manteniendo la fidelidad de generacion.

El modelo base cuenta con 5.789.665.868 parametros y se distribuye en formato diffusers/safetensors con un tamano de repositorio de 10,0 GB. Se trata de un modelo text-to-image que se usa a traves de `Krea2Pipeline` de la libreria diffusers, con CFG 0 y 8 pasos de inferencia recomendados por el autor.

Su relevancia radica en que permite desplegar un modelo de generacion de imagenes de gran tamano en entornos con restricciones de VRAM, algo habitual en GPUs de consumo, a costa de una perdida de precision controlada mediante tecnicas de rotacion Hadamard que reducen el error de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion text-to-image, pipeline Krea2Pipeline) |
| Parametros totales | 5.789.665.868 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | UINT3 dinamica con rotacion de Hadamard (grupo 256) |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Krea 2 Turbo en la documentacion proporcionada. Se trata de un modelo de difusion para generacion de imagenes a partir de texto, ejecutable mediante `Krea2Pipeline` de diffusers.

La innovacion tecnica destacable de esta variante es el proceso de cuantizacion con SDNQ: cuantizacion dinamica a 3 bits (UINT3) combinada con rotacion de Hadamard de grupo 256. La rotacion de Hadamard distribuye la energia de los pesos de forma mas uniforme antes de la cuantizacion, lo que reduce el error de cuantizacion frente a una cuantizacion escalar directa. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image) en alta resolucion.
- Soporte de prompts descriptivos complejos con multiples elementos (personajes, composicion, iluminacion, estilo artistico).
- Inferencia rapida: el autor recomienda CFG 0 y 8 pasos, lo que indica un modelo destilado para pocos pasos.
- Ejecucion mediante diffusers `Krea2Pipeline`.
- No se documentan capacidades de edicion de imagen, inpainting, vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Prototipado de ilustracion conceptual: generar bocetos de personajes y escenarios a partir de descripciones largas en menos de 10 pasos, util en fases tempranas de diseno de videojuegos.
- Generacion de assets para produccion creativa: crear ilustraciones de estilo cel-shaded o fantasy para campanas, con prompts detallados y coherencia cromatica.
- Despliegue en equipos con VRAM limitada: al estar cuantizado a 3 bits, permite ejecutar un modelo de ~5,8 mil millones de parametros en GPUs de consumo donde la version en fp16 no cabria.
- Automatizacion de contenido editorial: generar imagenes de acompanamiento para articulos o redes sociales mediante un pipeline scriptable con diffusers.
- Investigacion en cuantizacion: servir como referencia para evaluar la calidad de SDNQ con rotacion de Hadamard frente a otros esquemas de cuantizacion.
- Demos interactivas locales: ejecutar generacion de imagenes en local con requisitos de memoria reducidos gracias al formato cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio cuantizado ocupa 10,0 GB, frente a los aproximadamente 23 GB que exigiria el modelo en fp16 (5,79 mil millones de parametros).
- VRAM estimada para inferencia: no disponible de forma exacta, pero al tratarse de pesos en 3 bits (UINT3) mas tensores auxiliares, deberia quedar sustancialmente por debajo de la version fp16, previsiblemente en el rango de 8-10 GB en funcion del overhead de activaciones.
- GPUs recomendadas: no disponibles. Por el volumen, deberia poder ejecutarse en GPUs de consumo con 12-16 GB de VRAM (por ejemplo RTX 3060 12GB, RTX 4070 Ti, RTX 4080); las tarjetas de 24 GB (RTX 4090) o datacenter (A100, H100) ejecutarian con mayor holgura.
- Opciones de despliegue: diffusers (Git) con la plantilla `Krea2Pipeline`; el autor requiere SDNQ 0.2.0 y Triton, lo que limita el despliegue a entornos con esas dependencias instaladas. No se cita soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica 8 pasos de inferencia, lo que reduce el tiempo frente a modelos de difusion con 20-50 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Turbo-SDNQ-3bit-dynamic-hadamard256 | 5,79 B (3 bits) | no aplica | no disponible | krea-2-community-license | Hugging Face (diffusers) |
| krea/Krea-2-Turbo (modelo base) | ~5,79 B | no aplica | no disponible | krea-2-community-license | Hugging Face |
| SamuelTallet/Krea-2-Turbo-SDNQ-3bit-dynamic-hadamard256 | ~5,79 B (3 bits) | no aplica | no disponible | krea-2-community-license | Hugging Face |

La comparativa se limita a variantes del mismo modelo base: no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada. El modelo base sin cuantizar ocupa mas memoria (formato fp16 de referencia), mientras que esta variante reduce el tamano del repo a 10,0 GB. La otra cuantizacion disponible es una variante publicada por SamuelTallet con la misma configuracion SDNQ 3-bit.

## Limitaciones y advertencias

- Riesgo de alucinacion y artefactos propios de la cuantizacion a 3 bits: aunque la rotacion de Hadamard reduce el error, puede haber perdida de detalle fino frente al modelo base en fp16.
- Compatibilidad restringida: requiere diffusers desde Git, SDNQ 0.2.0 y Triton, lo que limita su uso en entornos legacy.
- Licencia: krea-2-community-license, sujeta a terminos especificos recogidos en el PDF enlazado desde la model card; es imprescindible revisar las restricciones antes de uso comercial.
- La model card indica CFG 0 y 8 pasos; desviarse de estos parametros puede degradar la calidad.
- Idiomas soportados no documentados: el prompt de ejemplo esta en ingles; no se garantiza un buen rendimiento con prompts en castellano.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de estabilidad en produccion.
- No se documentan datos de sesgo ni de composicion del dataset de entrenamiento.
- El enlace de licencia de la model card apunta a un repositorio de otro autor (SamuelTallet), lo que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/gustine/Krea-2-Turbo-SDNQ-3bit-dynamic-hadamard256
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Repositorio SDNQ: https://github.com/Disty0/sdnq
- Licencia (PDF): https://huggingface.co/SamuelTallet/Krea-2-Turbo-SDNQ-3bit-dynamic-hadamard256/blob/main/LICENSE.pdf
- Variante cuantizada alternativa: https://huggingface.co/SamuelTallet/Krea-2-Turbo-SDNQ-3bit-dynamic-hadamard256
