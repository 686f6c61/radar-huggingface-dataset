# MindyMizz/maisie-mee-mai

## Resumen

MindyMizz/maisie-mee-mai es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, entrenado sobre la variante Krea 2 RAW y pensado para usarse sobre Krea 2 Turbo. El adaptador ensena al modelo el concepto visual asociado a la palabra clave (trigger) `Maisie`, de modo que basta incluir ese token en el prompt para reproducir la apariencia de ese sujeto en nuevas imagenes generadas.

El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0, con la etiqueta de plantilla `sd-lora` y la libreria `diffusers`. Al ser un LoRA y no un modelo completo, su relevancia practica radica en que permite personalizar un generador de imagenes de alta calidad con un coste de entrenamiento y almacenamiento muy reducido, sin necesidad de reentrenar el modelo base.

En el momento de la consulta el repositorio registra 0 descargas y 0 likes, y no incluye informacion sobre idiomas, parametros del modelo base ni datos de entrenamiento mas alla del prompt de instancia y de las muestras publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre modelo de difusion texto-a-imagen Krea 2 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no declara cifras) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible (el ejemplo usa `torch.bfloat16`) |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de LoRA compatibles con `diffusers` (peso del repo: 0,8 GB) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango aplicado sobre un modelo de difusion texto-a-imagen de la familia Krea 2. El entrenamiento sigue el metodo DreamBooth, orientado a inyectar un concepto o sujeto concreto en el modelo base mediante un token disparador (`Maisie`). El adaptador se entreno sobre Krea 2 RAW, pero las muestras publicadas se generaron aplicandolo sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`, lo que indica que el adaptador es compatible con la variante destilada de pocos pasos.

No se especifican en la informacion disponible el numero de imagenes de entrenamiento, el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni la composicion del dataset. Tampoco se documenta el uso de tecnicas adicionales como regularizacion, prior preservation o ajuste de hiperparametros.

## Capacidades

- Generacion de imagenes fotorrealistas de un sujeto concreto (`Maisie`) a partir de prompts en lenguaje natural que incluyan el token disparador.
- Personalizacion de conceptos sobre el modelo base Krea 2 sin reentrenar el modelo completo.
- Compatibilidad con el pipeline `Krea2Pipeline` de `diffusers`, cargando el LoRA con `load_lora_weights`.
- Funcionamiento en modo de pocos pasos sobre Krea 2 Turbo (8 pasos en los ejemplos publicados).
- Control de la escena mediante el prompt: las muestras incluyen interiores, exteriores y primeros planos sobre fondo liso.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento, por tratarse de un modelo texto-a-imagen.

## Casos de uso

- Generacion de retratos y fotos de un sujeto concreto: usando el token `Maisie` en el prompt se obtienen imagenes del sujeto en escenas nuevas, util para prototipado visual o material de marca personal.
- Creacion de variaciones de escena para un mismo personaje: el adaptador permite situar al sujeto en interiores, exteriores o fondos neutros cambiando solo el texto del prompt, lo que facilita mantener consistencia visual en una serie de imagenes.
- Ilustracion de ficcion o narrativa: generar imagenes consistentes de un personaje a lo largo de un relato o guion, reduciendo el trabajo manual de edicion.
- Pruebas de concepto de personalizacion: servir de plantilla para evaluar el flujo DreamBooth + LoRA sobre Krea 2 antes de entrenar adaptadores propios con datos privados.
- Integracion en pipelines de generacion con `diffusers`: el adaptador se carga sobre `Krea2Pipeline` en pocas lineas de codigo, lo que permite incorporarlo a scripts de generacion por lotes.
- Experimentacion en investigacion sobre personalizacion de modelos de difusion: comparar el comportamiento de un LoRA entrenado en RAW y aplicado en Turbo con 8 pasos y `guidance_scale=0.0`.
- Generacion rapida en produccion con Krea 2 Turbo: al funcionar con 8 pasos, es adecuado para escenarios donde se prioriza la latencia sobre el maximo detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Krea 2 y de la precision usada (`bfloat16` en el ejemplo). El adaptador LoRA en si ocupa 0,8 GB en disco.
- GPU recomendadas: no disponible. El ejemplo oficial usa `cuda` con `torch.bfloat16`, lo que sugiere GPU con soporte de bfloat16 (por ejemplo, serie RTX 30/40, A100, H100), pero no se confirma.
- Cabe en GPU de consumo: no disponible; no se especifica el requisito de VRAM del modelo base.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` y `load_lora_weights` (unico metodo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.
- Latencia y throughput estimados: no disponible. Las muestras se generaron con 8 pasos de inferencia sobre Krea 2 Turbo, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, este adaptador se compara con otros LoRA de DreamBooth para modelos de difusion texto-a-imagen (misma categoria y mismo flujo de uso), pero no se aportan cifras concretas de alternativas.

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MindyMizz/maisie-mee-mai | LoRA DreamBooth sobre Krea 2 | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas LoRA DreamBooth | LoRA sobre modelos de difusion | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un adaptador entrenado sobre un sujeto concreto, puede reproducir sesgos presentes en los datos de entrenamiento y en el modelo base.
- Riesgo de alucinacion: propio de los modelos de difusion; el adaptador puede generar detalles inconsistentes del sujeto fuera de las condiciones vistas en entrenamiento.
- Limitaciones de contexto o idioma: no se documenta el idioma de los prompts; los ejemplos estan en ingles y no hay informacion sobre soporte multilingue.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base Krea 2, que no se detalla en la informacion disponible.
- Caveat de produccion: el adaptador se entreno sobre Krea 2 RAW y se muestra sobre Krea 2 Turbo; no se documenta su comportamiento sobre otras variantes ni con otros valores de `guidance_scale` o numero de pasos.
- El repositorio no tiene descargas ni likes y no incluye documentacion sobre el dataset de entrenamiento, lo que dificulta evaluar su robustez antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MindyMizz/maisie-mee-mai
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo usada en los ejemplos: https://huggingface.co/krea/Krea-2-Turbo
