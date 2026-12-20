# dado22/krea-2-misty-teal-dreamscape-lora

## Resumen

Misty Teal Dreamscape es un LoRA de estilo para el modelo de generacion de imagenes Krea 2 Turbo, publicado por el usuario dado22 bajo el identificador `dado22/krea-2-misty-teal-dreamscape-lora`. Forma parte de una serie de mas de 1600 LoRAs de estilo entrenados en la plataforma fal.ai mediante el entrenador `fal-ai/krea-2-trainer`, y su funcion es aplicar una estetica pictorica concreta (tonos teal brumosos, acabado de pintura atmosferica) a las imagenes generadas por el modelo base.

El adaptador se activa anadiendo la frase disparadora `misty teal dreamscape style` al final del prompt. No es un modelo autonomo: requiere cargarse sobre `krea/Krea-2-Turbo` con la libreria `diffusers` o mediante la API de fal.ai. Su relevancia es practica: permite a disenadores y desarrolladores obtener un estilo visual consistente sin reentrenar el modelo base, con un peso de repositorio de solo 0,2 GB y una escala de LoRA recomendada entre 1,0 y 1,25.

Al tratarse de un adaptador de bajo rango sobre un modelo de difusion, no tiene parametros propios comparables a un LLM ni ventana de contexto; su "contexto" es el prompt de texto en ingles que acompana a la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Krea 2 Turbo |
| Parametros totales | no disponible (peso del repositorio: 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | krea-2-community-license (licencia comunitaria Krea 2) |
| Formato de pesos | safetensors (`misty-teal-dreamscape.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de estilo entrenado sobre el modelo base `krea/Krea-2-Turbo`, un modelo de difusion para generacion de imagenes a partir de texto. El entrenamiento se realizo con la herramienta `fal-ai/krea-2-trainer` de fal.ai, con 100 pasos y una tasa de aprendizaje de 3,5e-4, a partir de un conjunto de imagenes de referencia (el autor indica que el entrenador acepta entre 4 y 10 imagenes). La frase disparadora registrada es `misty teal dreamscape style`.

No se dispone de informacion sobre el dataset exacto, el numero de imagenes utilizado, la composicion del mismo ni detalles del rango del LoRA. El modelo base Krea 2 Turbo tampoco incluye en la informacion proporcionada datos sobre su arquitectura interna (tipo de backbone, parametros, resolucion nativa), por lo que esos datos se marcan como no disponibles.

## Capacidades

- Generacion de imagenes text-to-image con un estilo pictorico teal brumoso, activado mediante la frase disparadora `misty teal dreamscape style`.
- Aplicacion de estilo sobre el modelo base Krea 2 Turbo, con escala de LoRA ajustable (recomendada entre 1,0 y 1,25) para controlar la intensidad del efecto.
- Generacion a resoluciones como 1024x1280 (ejemplo de la model card), con control de `image_size` en la API de fal.ai.
- Integracion via `diffusers` (libreria declarada) y via API gestionada de fal.ai (`fal-ai/krea-2/turbo/lora`).
- Soporte de prompts en ingles unicamente (idioma declarado: en).
- No dispone de capacidades de razonamiento, codigo, tool calling, agentes ni vision; es un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion editorial con estetica atmosferica: generar portadas o ilustraciones de articulos con un tono teal brumoso consistente anadiendo la frase disparadora al prompt, usando el LoRA a escala 1,0 para no saturar la composicion.
- Concept art para videojuegos: producir variaciones de escenarios (acantilados, faros, paisajes costeros) con una paleta y atmosfera unificadas, aprovechando la escala 1,0-1,25 para ajustar la intensidad del estilo.
- Creacion de fondos para interfaces y presentaciones: generar fondos de 1024x1280 o similares con una estetica coherente para una marca o producto, mediante la API de fal.ai en un pipeline automatizado.
- Prototipado de direccion de arte: comparar rapido distintas direcciones visuales entrenando o cargando LoRAs de estilo de la misma serie (1600+ disponibles) y evaluando resultados con el mismo prompt base.
- Generacion por lotes en produccion: invocar `fal-ai/krea-2/turbo/lora` desde Python o JavaScript con el path del safetensors y un `scale` fijo para producir imagenes de forma reproducible en un flujo de CI o backend.
- Educacion y demostraciones de fine-tuning: usar el flujo documentado (`fal-ai/krea-2-trainer`, 100 pasos, lr 3,5e-4, 4-10 imagenes) como ejemplo practico para ensenar a entrenar LoRAs de estilo sobre un modelo de difusion.
- Personalizacion de contenido para redes: aplicar el estilo a prompts concretos (por ejemplo, "a lighthouse on a rocky cliff") para mantener una identidad visual reconocible en una cuenta o campana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Krea 2 Turbo, no del LoRA (el adaptador pesa 0,2 GB).
- GPU recomendadas: no disponible. Al ser un LoRA sobre un modelo de difusion, la VRAM vendra determinada por el modelo base y la resolucion de generacion (el ejemplo usa 1024x1280).
- Cabe en consumer GPU: no disponible; debe verificarse frente a los requisitos del modelo base Krea 2 Turbo.
- Opciones de despliegue: `diffusers` (libreria declarada), API gestionada de fal.ai (`fal-ai/krea-2/turbo/lora`), y entrenamiento con `fal-ai/krea-2-trainer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dado22/krea-2-misty-teal-dreamscape-lora | LoRA de estilo sobre Krea 2 Turbo | no disponible (0,2 GB) | no aplica | krea-2-community-license | Hugging Face + fal.ai |
| krea/Krea-2-LoRA-impressionist | LoRA de estilo sobre Krea 2 (referenciado en la licencia) | no disponible | no aplica | krea-2-community-license | Hugging Face |
| krea/Krea-2-Turbo | Modelo base text-to-image | no disponible | no aplica | krea-2-community-license | Hugging Face + fal.ai |

No se dispone de datos de rendimiento ni de parametros del modelo base ni de los LoRAs comparados en la informacion proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un adaptador de estilo, no un modelo autonomo: no funciona sin cargar el modelo base `krea/Krea-2-Turbo`.
- Solo soporta prompts en ingles (idioma declarado: en).
- La licencia es la Krea 2 Community License, no una licencia open source estandar; deben revisarse las restricciones de uso comercial en el PDF enlazado antes de desplegarlo en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion visual ni calidad de generacion en dominios concretos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-20): no hay evidencia de uso ni validacion comunitaria.
- La model card incluye rutas de imagen y de safetensors que apuntan a otro usuario (`ilkerzgi/...`) en lugar del ID del repositorio (`dado22/...`), lo que puede provocar errores al copiar los ejemplos tal cual; conviene verificar las rutas antes de usarlos.
- La escala de LoRA recomendada (1,0 a 1,25) es orientativa; valores superiores pueden saturar el estilo o degradar la fidelidad al prompt.
- No se especifican requisitos de hardware ni latencias, por lo que el dimensionamiento debe hacerse a partir del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/dado22/krea-2-misty-teal-dreamscape-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia (PDF): https://huggingface.co/krea/Krea-2-LoRA-impressionist/blob/main/LICENSE.pdf
- Inferencia en fal.ai: https://fal.ai/models/fal-ai/krea-2/turbo/lora
- Entrenador en fal.ai: https://fal.ai/models/fal-ai/krea-2-trainer
- Plataforma fal: https://fal.ai
