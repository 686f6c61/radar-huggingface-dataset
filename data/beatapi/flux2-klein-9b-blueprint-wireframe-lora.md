# beatapi/flux2-klein-9b-blueprint-wireframe-lora

## Resumen

`beatapi/flux2-klein-9b-blueprint-wireframe-lora` es un adaptador LoRA de estilo (rank 32, pesos BF16 de 158,03 MB) para el modelo de difusion texto-a-imagen `black-forest-labs/FLUX.2-klein-9B`. Lo publica el usuario `beatapi`, que lo reempaqueta a partir de los pesos originales de `DeverStyle/Flux.2-Klein-Loras` con nombre de fichero normalizado, verificacion SHA-256 y un flujo de trabajo listo para ComfyUI (`workflow_comfyui.json`). El adaptador no es un modelo autonomo: requiere cargar el checkpoint base FLUX.2 Klein 9B para funcionar.

El LoRA especializa la generacion en un unico dominio estetico: planos tecnicos tipo cianotipo, con lineas de wireframe CAD blancas y nitidas sobre papel de dibujo azul prusia profundo. Cubre vehiculos, edificios, productos de hardware y conjuntos mecanicos. Se activa mediante el token disparador `dvr_wf_style`, que debe anteponerse al prompt.

Su relevancia practica es acotada pero clara: permite generar maquetas visuales de concepto (automocion, arquitectura, diseno industrial) sin GPU local a traves de APIs en la nube, o en local con ComfyUI y pesos de 158 MB adicionales sobre el modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara metadatos de idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusion FLUX.2 Klein 9B |
| Parametros totales | No disponible para el adaptador; el modelo base es de 9B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo texto-a-imagen) |
| Tipos de cuantizacion | BF16 en los pesos del LoRA; cuantizaciones del base no disponibles |
| Idiomas soportados | No disponibles (el prompt de la model card esta en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`flux2_klein_9b_blueprint_wireframe.safetensors`) |

Datos adicionales verificados del adaptador: rango 32, 224 tensores, tamano 158,03 MB, SHA-256 con prefijo `4157aeb1c3c8...`. Tamano total del repositorio: 0,2 GB. Libreria declarada: `diffusers`. Pipeline: `text-to-image`.

## Arquitectura y entrenamiento

El fichero es un adaptador LoRA de rango 32 con 224 tensores en BF16, pensado para inyectarse en las capas de atencion del modelo base FLUX.2 Klein 9B. No hay informacion sobre el dataset de entrenamiento, el numero de imagenes, el numero de pasos ni si se aplicaron tecnicas de regularizacion o captions sinteticos. Tampoco se documenta si el entrenamiento se hizo contra la variante destilada de 4 pasos o contra la base de 28 pasos; la model card ofrece hiperparametros para ambas.

Los ajustes de inferencia recomendados son: token disparador `dvr_wf_style` al inicio del prompt, fuerza del LoRA entre 0,8 y 1,0 (0,9 por defecto), 1,0 para papel cianotipo puro y 0,7 para superposiciones hibridas de wireframe. Para la variante destilada de 9B: 4 pasos con guidance 1,0. Para la variante base de 9B: 28 pasos con guidance 3,5. Resoluciones sugeridas: 1024x1024 o 1280x720.

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo plano tecnico cianotipo con wireframe CAD.
- Render de vehiculos en vista isometrica con arcos de construccion geometricos y topologia de malla.
- Render de arquitectura: alzados y perspectivas de pabellones, museos, cerchas estructurales y escalinatas.
- Render de producto industrial: vistas explosionadas isometricas, optica y mecanica de precision.
- Control de intensidad del estilo mediante el escalar de fuerza del LoRA (hibridos a 0,7).
- Compatible con ComfyUI (flujo incluido) y con la libreria `diffusers`.
- No dispone de tool calling, modo thinking, vision, audio ni capacidad agentica: es exclusivamente un adaptador de estilo de imagen.
- Soporte multilingue del prompt no documentado.

## Casos de uso

- Moodboards de concepto en automocion: generar vistas isometricas de un coupe electrico con lineas de construccion para presentar la idea en una reunion de diseno antes de modelar en CAD.
- Laminas de presentacion arquitectonica: producir alzados y perspectivas wireframe de un pabellon con cerchas de acero para portadas de memoria de proyecto o diapositivas de concurso.
- Vistas explosionadas de producto industrial: ilustrar el despiece de una lente mecanica o un ensamblaje con anillos opticos para manuales tecnicos divulgativos.
- Prototipado visual rapido en agencias: iterar variaciones de estilo blueprint a 1024x1024 o 1280x720 para clientes de diseno industrial sin coste de licencia adicional (Apache-2.0).
- Material editorial y cientifico-tecnico: portadas, ilustraciones de articulos y graficos de apoyo con estetica de plano de ingenieria.
- Integracion en pipelines ComfyUI: cargar `workflow_comfyui.json` junto con el LoRA para lotes de conceptos con el token `dvr_wf_style` fijo y fuerza de 0,9.
- Generacion sin GPU local: delegar la generacion en una API REST en la nube cuando no hay hardware para el modelo base de 9B.

## Benchmarks y rendimiento

"No se han publicado resultados de benchmarks en la informacion disponible." No hay metricas objetivas (CLIP score, FID, evaluacion humana) ni comparativas publicadas para este adaptador.

## Requisitos de hardware

- El LoRA ocupa 158,03 MB en BF16; el requisito real depende del modelo base FLUX.2 Klein 9B, cuyas necesidades de VRAM no se detallan en la informacion disponible.
- No hay datos de VRAM especificos ni de GPUs recomendadas (A100, H100, RTX 4090, etc.) en la model card.
- No se confirma si el base cabe en GPU de consumo; no disponible.
- Opciones de despliegue documentadas: ComfyUI (con el flujo incluido) y la libreria `diffusers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion de imagen.
- Latencia y throughput no disponibles. Se indica 4 pasos (variante destilada) o 28 pasos (base) como regimen de inferencia, pero sin tiempos medidos.
- Alternativa sin hardware local: generacion mediante API REST en la nube.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beatapi/flux2-klein-9b-blueprint-wireframe-lora` | LoRA de estilo sobre FLUX.2 Klein 9B | Adaptador de 158,03 MB (base 9B) | No aplica | Apache-2.0 | Hugging Face, ComfyUI |
| `DeverStyle/Flux.2-Klein-Loras` | LoRA de estilo original del que deriva | No disponible en la informacion | No aplica | No disponible en la informacion | No disponible en la informacion |
| `black-forest-labs/FLUX.2-klein-9B` | Modelo base texto-a-imagen | 9B | No aplica | No disponible en la informacion | Hugging Face |

No se dispone de otros adaptadores comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del modelo base: el LoRA no funciona por si solo y necesita `black-forest-labs/FLUX.2-klein-9B` cargado.
- El estilo es monodominio: plano tecnico cianotipo con lineas blancas. Fuera de ese registro la calidad de la adaptacion puede degradarse.
- Sesgos conocidos: no documentados. Al tratarse de un LoRA de estilo entrenado sobre un modelo de difusion hereda los sesgos del base, no evaluados aqui.
- Riesgo de alucinacion de contenido: los wireframes generados son estilisticos, no planos tecnicos dimensionalmente fiables; no deben usarse como documentacion de ingenieria ni para fabricacion.
- No hay metadatos de idioma; el token `dvr_wf_style` es obligatorio y sensible a mayusculas y a la posicion al inicio del prompt.
- Licencia Apache-2.0 para el adaptador, pero el uso comercial queda condicionado por la licencia y los terminos del modelo base, no disponibles en la informacion.
- El autor incluye promocion de servicios de API propios en la model card; no son necesarios para usar los pesos del LoRA.
- Repositorio sin traccion (0 descargas, 0 likes) y publicado el 2026-12-31: no hay evidencia comunitaria de calidad ni de reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beatapi/flux2-klein-9b-blueprint-wireframe-lora
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Pesos originales citados en la model card: `DeverStyle/Flux.2-Klein-Loras`
- API de imagen FLUX 3.1 (mencionada por el autor): https://beatapi.io/flux-3-1-image-api
- API Midjourney (mencionada por el autor): https://beatapi.io/midjourney-api
- Panel de claves API (mencionado por el autor): https://beatapi.io/dashboard/apikeys
