# dduraceii/HH-Asistan-1.7B-LoRA

## Resumen

HH-Asistan-1.7B-LoRA es un adaptador LoRA (entrenado con QLoRA) publicado por el usuario dduraceii sobre el modelo base Qwen/Qwen3-1.7B. Se trata de un ajuste fino de bajo rango con r=16 y alpha=32, empaquetado en formato PEFT y distribuido en safetensors. El adaptador está orientado al idioma turco (etiqueta `language: tr`) y, segun la propia model card, es una demostracion de bootcamp y no el asistente oficial de la marca Hatay Handmade.

El modelo no es un modelo completo, sino un conjunto de pesos delta que requiere cargar el modelo base Qwen3-1.7B para funcionar. Su relevancia es limitada: con 46 descargas y 0 likes en el momento de la consulta, es un artefacto de experimentacion mas que una herramienta de produccion. Resulta util como ejemplo de flujo QLoRA sobre un modelo pequeno de la familia Qwen3, pero no aporta innovaciones arquitectonicas propias.

La informacion disponible es escasa: no hay pipeline declarado, no se detallan idiomas mas alla del turco, no se publican benchmarks ni datos de entrenamiento. Todo lo que sigue se basa en los metadatos del repositorio y en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-1.7B) |
| Parametros totales | No disponible (el adaptador LoRA tiene r=16, alpha=32; el modelo base tiene 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B; no confirmada en la informacion) |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Turco (según la model card); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Los hiperparametros declarados son r=16 y alpha=32, lo que implica una actualizacion de bajo rango sobre las capas del modelo base. No se especifica que modulos se adaptan (q_proj, v_proj, etc.), ni el numero de tokens de entrenamiento, ni la composicion del dataset.

La model card no documenta si hubo RLHF, DPO ni ninguna fase de alineamiento posterior. Tampoco se describen innovaciones tecnicas propias del adaptador. El unico dato adicional es que se trata de una demo de bootcamp y que existe un repositorio hermano (dduraceii/HH-Asistan-1.7B) con el informe del proyecto, las mediciones y las limitaciones, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de texto en turco, presumiblemente ajustada al dominio del proyecto HH (Hatay Handmade), aunque no se detalla.
- Razonamiento y codigo: heredados del modelo base Qwen3-1.7B, sin garantias de mejora por el adaptador.
- Tool calling / function calling: no documentado para el adaptador; depende de lo que soporte el modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card solo declara turco; el comportamiento en otros idiomas no esta verificado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes en turco: el adaptador puede cargarse sobre Qwen3-1.7B para experimentar con respuestas ajustadas a un dominio concreto sin reentrenar el modelo completo.
- Demostracion educativa de QLoRA: sirve como ejemplo reproducible de como aplicar un adaptador de bajo rango sobre un modelo de 1.7B en un entorno con recursos limitados.
- Pruebas de concepto de marca o comercio electronico: el nombre sugiere un asistente para Hatay Handmade, por lo que podria usarse como base para un chatbot de atencion al cliente, siempre que se valide su calidad.
- Investigacion sobre ajuste fino eficiente: util para comparar el efecto de r=16 y alpha=32 frente a otros rangos en tareas de dominio.
- Evaluacion de la familia Qwen3 pequena: permite medir como responde un adaptador LoRA sobre un modelo de 1.7B en tareas de generacion de texto.
- Integracion en pipelines de PEFT: el formato safetensors y la libreria peft facilitan su carga en entornos de experimentacion con Hugging Face Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0.3 GB en disco; el modelo base Qwen3-1.7B requiere aproximadamente 3.4 GB en fp16 y alrededor de 1-1.5 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM puede ejecutar el modelo base en cuantizacion; una RTX 3060, RTX 4060 o superior es suficiente. Para fp16 sin cuantizar se recomienda al menos 8 GB.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con al menos 6 GB de VRAM.
- Opciones de despliegue: Transformers con PEFT para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM si se fusiona y se sirve el modelo completo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HH-Asistan-1.7B-LoRA | Adaptador sobre 1.7B | No disponible | Apache 2.0 | Safetensors (PEFT) | Demo de bootcamp, solo turco declarado |
| Qwen3-1.7B (base) | 1.7B | No disponible en la informacion | Apache 2.0 | Safetensors | Modelo completo, multilingue |
| Otros adaptadores LoRA sobre Qwen3-1.7B | Variable | Depende del base | Variable | Safetensors | No disponible comparativa concreta |

No se dispone de datos de rendimiento para comparar de forma cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3-1.7B para funcionar.
- La model card indica explicitamente que es una demo de bootcamp y no el asistente oficial de Hatay Handmade.
- Solo se declara soporte de turco; el rendimiento en castellano u otros idiomas no esta verificado.
- No hay benchmarks ni mediciones publicadas en la informacion disponible, por lo que no se puede evaluar su calidad frente al modelo base.
- Riesgo de alucinacion inherente a un modelo de 1.7B, probablemente acentuado por un ajuste fino de dominio limitado.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero al ser un adaptador sobre Qwen3-1.7B conviene revisar tambien la licencia del modelo base.
- Para produccion se recomienda validar el adaptador frente al modelo base sin ajustar y considerar la fusion de pesos antes de desplegar.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/dduraceii/HH-Asistan-1.7B-LoRA
- Repositorio del proyecto (informe y mediciones): https://huggingface.co/dduraceii/HH-Asistan-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
