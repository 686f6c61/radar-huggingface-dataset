# Nanami231/yuu-26

## Resumen

`Nanami231/yuu-26` es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2 de Krea, entrenado sobre la variante RAW (Krea-2-Raw) y pensado para invocarse sobre Krea 2 Turbo. El adaptador ensena un unico concepto visual (una entidad o personaje concreto) asociado al token disparador `YUU@26`, de modo que el modelo base reproduzca ese concepto cuando aparece en el prompt.

El repositorio pesa 1,7 GB y se distribuye en formato diffusers, con licencia Apache 2.0. No se trata de un modelo de lenguaje ni de un modelo fundacional: es un peso adicional (adapter) que se carga sobre el pipeline `Krea2Pipeline` mediante `load_lora_weights`. Su relevancia es acotada: permite personalizar la generacion de imagenes del modelo base sin reentrenar, y sirve como ejemplo reproducible de un flujo DreamBooth-LoRA sobre la familia Krea 2.

El autor no publica informacion sobre el dataset de entrenamiento, hiperparametros, numero de pasos ni evaluacion cuantitativa. Las muestras incluidas en la model card se generaron con Krea 2 Turbo a 8 pasos de inferencia y `guidance_scale=0.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen; el modelo base es Krea-2-Raw |
| Parametros totales | No disponible (el repo ocupa 1,7 GB; el desglose de parametros del adaptador no se indica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica: modelo texto-a-imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el prompt de ejemplo esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Diffusers (compatible con `Krea2Pipeline.load_lora_weights`); no se indica si hay GGUF u otros formatos |

## Arquitectura y entrenamiento

Se trata de un LoRA de DreamBooth aplicado sobre Krea 2. El autor indica que el adaptador se entreno sobre Krea 2 RAW y que las demos se ejecutan sobre Krea 2 Turbo. El unico detalle tecnico explicito es el token disparador `YUU@26`, que activa el concepto aprendido; el pipeline de referencia usa `Krea2Pipeline` con `torch_dtype=torch.bfloat16`, 8 pasos de inferencia y `guidance_scale=0.0`.

No hay informacion disponible sobre el numero de imagenes del dataset, la resolucion de entrenamiento, el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni si se aplico alguna tecnica adicional (regularizacion, captions automaticos, etc.). Tampoco se documenta ningun metodo de evaluacion ni comparacion con el modelo base sin adaptador.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el concepto aprendido, activado mediante el token `YUU@26`.
- Personalizacion de un concepto visual concreto (estilo DreamBooth) sobre el modelo base Krea 2.
- Integracion directa en el ecosistema diffusers mediante `Krea2Pipeline` y `load_lora_weights`.
- Compatibilidad declarada con Krea 2 Turbo para inferencia rapida (8 pasos en las muestras).
- Compatibilidad con la familia de plantillas `template:sd-lora`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de codigo: es un adaptador de difusion, no un modelo de lenguaje.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Personalizacion de un personaje consistente en ilustracion: el LoRA fija la apariencia del concepto `YUU@26` y permite generar variaciones de pose, fondo e iluminacion manteniendo la identidad visual.
- Prototipado de assets para videojuegos o narrativa visual: generar variantes del concepto en distintos entornos (interior, exterior, fondo plano) a partir de prompts cortos, tal como muestran los ejemplos de la model card.
- Generacion rapida de bocetos con Krea 2 Turbo: al combinarse con un sampler de 8 pasos y `guidance_scale=0.0`, es adecuado para iteraciones exploratorias de bajo coste computacional.
- Creacion de material de marca o merchandising ficticio: usar el token disparador dentro de prompts descriptivos para obtener representaciones coherentes del concepto en distintos soportes.
- Base para experimentos de investigacion en DreamBooth/LoRA: el repositorio documenta el flujo minimo (token, pipeline, parametros de inferencia) y puede servir como plantilla reproducible para comparar tecnicas de adaptacion de bajo rango.
- Filtrado o ampliacion de datasets sinteticos: generar imagenes etiquetadas del concepto para tareas de aumento de datos o evaluacion cualitativa de modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres imagenes de muestra generadas con Krea 2 Turbo a 8 pasos, sin metricas cuantitativas (FID, CLIP score, similitud de concepto ni evaluaciones humanas).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Depende del modelo base Krea 2 (no documentado en este repositorio) y del adaptador LoRA, de 1,7 GB en disco.
- GPU recomendadas: no disponibles. El ejemplo oficial usa `cuda` con `torch_dtype=torch.bfloat16`, lo que apunta a GPU con soporte bfloat16 (generaciones Ampere o posteriores), pero no se especifica modelo concreto.
- Encaje en GPU de consumo: no confirmado; no hay datos de VRAM ni de resolucion de salida en la model card.
- Opciones de despliegue: diffusers con `Krea2Pipeline` es el unico metodo documentado. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM y no aplicables directamente a este adaptador).
- Latencia y throughput: no disponibles. El unico dato operativo es que las muestras se generaron con 8 pasos de inferencia y `guidance_scale=0.0` sobre Krea 2 Turbo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanami231/yuu-26 | LoRA DreamBooth sobre Krea 2 | No disponible (repo de 1,7 GB) | No aplica | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Krea-2-Raw (modelo base) | Modelo de difusion texto-a-imagen | No disponible | No aplica | No disponible en la informacion | Hugging Face (krea/Krea-2-Raw) |
| Krea-2-Turbo (modelo base para inferencia) | Modelo de difusion texto-a-imagen | No disponible | No aplica | No disponible en la informacion | Hugging Face (krea/Krea-2-Turbo) |

No se dispone de datos comparativos de rendimiento ni de otros LoRA de concepto equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay evaluacion cuantitativa ni validacion independiente: el repositorio tiene 0 descargas y 0 likes, y solo tres imagenes de muestra.
- El adaptador solo reproduce el concepto `YUU@26`; fuera de ese token no aporta capacidades nuevas y puede degradar la calidad del modelo base si se usa con prompts no relacionados.
- Riesgo de sobreajuste al dataset de DreamBooth: no se documenta regularizacion ni numero de imagenes, por lo que la generalizacion a poses, angulos o estilos no vistos no esta garantizada.
- Sesgos conocidos: no documentados. Al heredar el comportamiento del modelo base Krea 2, puede reproducir los sesgos de este en composicion, genero, etnia o estilo.
- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede generar detalles anatomicos o textuales incoherentes; no se ha evaluado.
- Idioma: los prompts de ejemplo estan en ingles; no se documenta el comportamiento con prompts en castellano.
- Licencia: el adaptador declara Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base Krea-2-Raw/Turbo, que no se detalla en esta ficha.
- Formato: solo se documenta diffusers; no hay versiones GGUF ni ONNX para despliegue en entornos sin PyTorch.
- Caveat de produccion: al ser un LoRA de concepto unico y sin mantenimiento documentado (creado y actualizado el 2026-12-25), no es adecuado como dependencia estable sin fijar la revision del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Nanami231/yuu-26
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Modelo base para inferencia (Krea 2 Turbo): https://huggingface.co/krea/Krea-2-Turbo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
