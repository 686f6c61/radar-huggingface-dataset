# Archemimi/sono

## Resumen

Archemimi/sono es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, entrenado sobre el checkpoint Krea 2 RAW de Krea. Su funcion es incorporar un concepto visual concreto, invocado mediante el token `sono`, de modo que el modelo base pueda generar imagenes coherentes de ese concepto en distintos contextos (interiores, exteriores, fondos neutros). Se distribuye como pesos LoRA compatibles con la libreria diffusers y se engancha sobre la variante Turbo del modelo base para inferencia rapida.

El repositorio es de reducido tamano (1.0 GB) y cuenta con un volumen de descargas muy bajo (47) y ningun "me gusta" en el momento de la consulta, lo que lo situa como un recurso experimental o de nicho mas que como un adaptador ampliamente validado por la comunidad. La model card es escueta: se limita a documentar el token de activacion, tres prompts de ejemplo y un fragmento de codigo de uso con diffusers.

La relevancia practica es acotada: sirve como ejemplo de flujo de trabajo DreamBooth-LoRA sobre Krea 2 y como pieza reutilizable si el concepto `sono` encaja en un proyecto creativo. No aporta informacion sobre datos de entrenamiento, hiperparametros ni evaluacion cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Krea 2 |
| Parametros totales | no disponible (el repo ocupa 1.0 GB; el numero de parametros del adaptador no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | pesos LoRA para diffusers (safetensors presumiblemente; no confirmado en la informacion) |

## Arquitectura y entrenamiento

El adaptador se presenta como un DreamBooth-LoRA para Krea 2, entrenado sobre Krea 2 RAW y mostrado en Krea 2 Turbo. DreamBooth es una tecnica de ajuste fino con pocas imagenes que asocia un token unico (`sono`) a un concepto, y LoRA introduce matrices de bajo rango que modifican las proyecciones del modelo base sin reentrenar todos sus pesos. La combinacion permite personalizar el modelo de difusion de forma ligera y reversible.

La informacion proporcionada no detalla el numero de imagenes de entrenamiento, el rango de las matrices LoRA, la tasa de aprendizaje, el numero de pasos ni la composicion del dataset. Tampoco se documenta si hubo regularizacion con imagenes de clase ni que variante exacta de Krea 2 (RAW frente a Turbo) se uso durante el entrenamiento mas alla de la mencion de que se entreno sobre RAW y se evalua sobre Turbo. Las muestras de la model card se generaron en Turbo con 8 pasos de inferencia y `guidance_scale=0.0`.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token `sono` para invocar el concepto aprendido.
- Personalizacion de conceptos sobre el modelo base Krea 2 sin reentrenar el modelo completo.
- Composicion en escenas variadas: las muestras cubren interiores (mesa de madera), exteriores (hierba) y primer plano con fondo neutro.
- Inferencia rapida sobre Krea 2 Turbo con 8 pasos y `guidance_scale=0.0`.
- Integracion con diffusers mediante `load_lora_weights`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio (no aplica a un modelo texto-a-imagen).
- Capacidades multilingues: no disponibles; los prompts de ejemplo estan en ingles.

## Casos de uso

- Prototipado creativo de un concepto concreto: usar el token `sono` para generar variaciones del concepto en distintos entornos y evaluar si el adaptador captura la identidad visual deseada antes de invertir en un entrenamiento propio.
- Ilustracion de producto o bodegon: los prompts de ejemplo (objeto sobre mesa de madera, en exterior, primer plano) encajan en flujos de fotografia sintetica de producto donde se necesita el mismo sujeto en multiples escenarios.
- Generacion de material para moodboards: producir un conjunto de imagenes coherentes de un mismo concepto para presentaciones de direccion de arte.
- Prueba de concepto de personalizacion LoRA: servir como referencia tecnica para validar el pipeline DreamBooth-LoRA sobre Krea 2 en un entorno diffusers antes de escalar a un dataset propio.
- Integracion en pipelines de generacion por lotes: cargar el adaptador con `load_lora_weights` en un script de diffusers y generar variaciones con 8 pasos en Turbo para reducir coste computacional.
- Experimentacion en investigacion sobre adaptadores: comparar el efecto de un LoRA de bajo rango sobre la fidelidad del concepto y la composicion de escena en el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Krea 2, no del adaptador LoRA, cuyo repositorio ocupa 1.0 GB.
- GPU recomendadas: no disponibles en la informacion; el codigo de ejemplo usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que requiere una GPU compatible con bfloat16.
- Compatibilidad con GPU de consumo: no confirmada; depende de los requisitos del modelo base Krea 2 Turbo, no documentados aqui.
- Opciones de despliegue: diffusers (unica via documentada, con `Krea2Pipeline` y `load_lora_weights`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion texto-a-imagen en este contexto).
- Latencia y throughput: no disponibles; las muestras se generaron con 8 pasos de inferencia en Turbo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA comparables para Krea 2 ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconocen los sesgos del concepto aprendido y su posible sobrerrepresentacion en las generaciones.
- Riesgo de sobreajuste al concepto: los LoRA DreamBooth con pocas imagenes pueden producir el token `sono` de forma rigida o contaminar otras generaciones si se usa sin el token.
- Ambito limitado: el adaptador solo aporta el concepto `sono`; no mejora capacidades generales del modelo base.
- Idiomas: no se documenta soporte multilingue; los prompts de ejemplo estan en ingles y no hay evidencia de comportamiento con prompts en castellano.
- Licencia apache-2.0 declarada para el adaptador, pero el uso comercial efectivo depende tambien de la licencia del modelo base Krea 2, que no se detalla en la informacion.
- Validacion comunitaria practicamente nula (47 descargas, 0 likes), por lo que no hay evidencia externa de calidad o estabilidad.
- No se especifica el formato exacto de los pesos ni si hay versiones GGUF u otras; la unica integracion documentada es diffusers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Archemimi/sono
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo usada en los ejemplos: https://huggingface.co/krea/Krea-2-Turbo
