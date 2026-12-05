# abbuibuibui/MikoIino-Lora

## Resumen

MikoIino-Lora es un LoRA de personaje para modelos de difusion SDXL, entrenado especificamente sobre el checkpoint waiIllustriousSDXL v17 (variante Illustrious de la familia SDXL). Lo publica el usuario abbuibuibui y reproduce el personaje Miko Iino, de la serie *Kaguya-sama: Love is War*. No es un modelo de lenguaje: es un adaptador de bajo rango que se aplica sobre un modelo base de generacion de imagenes para fijar la identidad visual del personaje.

El repositorio contiene dos linajes de entrenamiento distintos. En la raiz estan los pesos del LoRA original sobre WAI/Illustrious, mientras que el subdirectorio `moss/` alberga un LoRA independiente para MOSS-Image, con modelo base y prompts incompatibles entre si. La model card advierte explicitamente de no mezclar ambos linajes.

La relevancia practica del repositorio esta en su documentacion de evaluacion: el autor publica una matriz comparativa de candidatos (R1E3, R2E5, R2E6) a fuerzas de 0.4 a 1.0 sobre 10 escenas, y recomienda R2E5 a fuerza 0.8 como valor por defecto. El dataset de entrenamiento (37 pares imagen/caption) tambien es publico, lo que permite reproducir o auditar el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet y ambos text encoders de SDXL |
| Parametros totales | no disponible (rango de red 32, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion) |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante entrenamiento) |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |
| Modelo base | waiIllustriousSDXL v17 (`waiIllustriousSDXL_v170`) |
| Tamano del repositorio | 3.3 GB |
| Dataset de entrenamiento | 37 pares imagen/caption (`abbuibuibui/MikoIino-Dataset`) |
| Resolucion de entrenamiento | buckets de 1024 px, batch 1, latents cacheados |
| Optimizador | AdamW 8-bit (LR no registrado en logs) |
| Precision | bf16, atencion SDPA |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 32 con alpha 16 aplicado sobre el UNet y los dos text encoders del modelo base waiIllustriousSDXL v17, un checkpoint de la familia Illustrious construido sobre SDXL. El entrenamiento se realizo en bf16 con atencion SDPA, buckets de 1024 px, batch 1 y latents cacheados, usando AdamW de 8 bits. La tasa de aprendizaje no aparece impresa en los logs y la model card declina inventarla.

El dataset consta de 37 pares imagen/caption curados, con `keep_tokens = 2` y `shuffle_caption = true`. Se realizaron dos sesiones de entrenamiento: una primera ronda (`miko_iino-*`) y una ronda de reanudacion (`miko_iino_rE4S639-*`) que parte de la epoca 4, paso 639. El repositorio publica los pesos por epoca de ambas rondas, pero no los checkpoints intermedios por paso ni los estados del optimizador. La seleccion del checkpoint por defecto se hizo mediante una evaluacion horizontal de tres candidatos sobre 10 escenas y cuatro niveles de fuerza (0.4, 0.6, 0.8 y 1.0).

## Capacidades

- Generacion de imagenes de personaje: reproduce la identidad visual de Miko Iino (pelo castano corto, ojos rojos, corte bob o coletas bajas, flequillo recto) sobre el modelo base Illustrious.
- Control de vestuario mediante tokens dedicados: `miko_school_uniform` (29 pares, uniforme con brazalete), `miko_casual` (6 pares) y `miko_dress` (2 pares, poco representado).
- Transferencia de identidad en distintos angulos: retrato frontal, tres cuartos y perfil, documentados en la evaluacion publica.
- Cuerpo completo y poses: imagenes de cuerpo entero con uniforme escolar, ropa casual y sentada.
- Integracion en escenas simples y complejas: fondos neutros y escenas nocturnas con iluminacion compleja.
- Comportamiento a distintas fuerzas: la matriz de evaluacion cubre el rango 0.4 a 1.0, lo que permite ajustar el equilibrio entre fidelidad al personaje y flexibilidad del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es un adaptador de difusion.

## Casos de uso

- Ilustracion de fan art: generar imagenes del personaje en distintos angulos y vestuarios aplicando el LoRA sobre waiIllustriousSDXL v17 a fuerza 0.8, con los tokens de identidad y vestuario en el prompt.
- Creacion de hojas de personaje: producir retratos frontales, de tres cuartos y de perfil de forma consistente, usando la matriz de evaluacion publicada como referencia de parametros.
- Prototipado de escenas narrativas: combinar el token de identidad con descripciones de escena (por ejemplo, calle nocturna) para bocetos de comic o storyboard, ajustando la fuerza del LoRA segun el grado de fidelidad requerido.
- Generacion de variantes de vestuario: usar `miko_school_uniform` o `miko_casual` para explorar looks alternativos manteniendo la identidad facial, util en diseno de merchandising no oficial.
- Pruebas de pipelines de difusion: servir como caso de estudio reproducible para evaluar el efecto de la fuerza del LoRA y del CLIP skip en la fidelidad de un personaje, gracias al dataset y a la evaluacion publicados.
- Investigacion sobre entrenamiento de LoRA de personaje: el repositorio documenta rango, alpha, optimizador, precision y estrategia de captions, lo que permite reproducir el flujo con un dataset propio.
- Filtrado de deriva de identidad: emplear los negativos recomendados (guardas de color de pelo y ojos) para evitar que el personaje derive hacia rasgos genericos en prompts con solo el nombre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye una evaluacion cualitativa comparativa (matriz de candidatos R1E3, R2E5 y R2E6 sobre 10 escenas y fuerzas de 0.4 a 1.0), pero sin metricas cuantitativas como FID, CLIP score o similitud facial.

| Criterio evaluado | Resultado documentado |
|---|---|
| Checkpoint recomendado | R2E5 (`miko_iino_rE4S639-000005.safetensors`) |
| Fuerza recomendada | 0.8 |
| Comparativa de candidatos | R1E3, R2E5 y R2E6 en 10 escenas x 4 fuerzas |
| Justificacion | R2E5 equilibra mejor limpieza facial y fidelidad del uniforme/brazalete a 0.8; R2E6 se bloquea mas a 1.0 |

## Requisitos de hardware

- El LoRA en si ocupa una fraccion pequena del repositorio de 3.3 GB; el peso real en VRAM depende del modelo base SDXL sobre el que se aplique.
- Inferencia SDXL en bf16: en torno a 8-12 GB de VRAM con optimizaciones (atencion eficiente, offload); sin optimizaciones puede superar los 12 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para generacion a 1024 px con margen; GPUs de 8 GB pueden funcionar con cuantizacion del modelo base y atencion eficiente, a costa de velocidad.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con el modelo base en fp16/bf16 y atencion SDPA; en 8 GB requiere cuantizacion o offload.
- Opciones de despliegue: diffusers (libreria declarada), Automatic1111/Forge, ComfyUI y otros frontends compatibles con LoRA de SDXL; no aplica vLLM, llama.cpp ni Ollama, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto/datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MikoIino-Lora (este) | LoRA de personaje | waiIllustriousSDXL v17 | 37 pares imagen/caption, rango 32 | creativeml-openrail-m | Hugging Face y ModelScope |
| LoRA de personaje generico sobre SDXL | LoRA de personaje | SDXL o Illustrious | variable segun autor | variable | Hugging Face, Civitai |
| MOSS-Image LoRA (subdirectorio `moss/`) | LoRA de personaje | MOSS-Image | no disponible | creativeml-openrail-m | Incluido en este repositorio |

No se dispone de datos de benchmarks comparativos con otros LoRA de personaje en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial: los derechos del personaje y de la obra original pertenecen a Aka Akasaka y Shueisha; no es un producto oficial.
- La licencia creativeml-openrail-m impone restricciones de uso comercial que deben revisarse antes de cualquier explotacion economica.
- El LoRA esta ajustado a waiIllustriousSDXL v17; usarlo sobre otros checkpoints puede degradar la fidelidad o introducir artefactos.
- A fuerza baja, los prompts que solo incluyen el nombre del personaje pueden derivar hacia rasgos genericos; se recomienda incluir los tokens de identidad y vestuario completos.
- El vestuario `miko_dress` solo cuenta con 2 pares de entrenamiento, por lo que su fidelidad es limitada.
- Riesgo de fuga de color: la model card recomienda negativos especificos (pelo rubio, verde, rosa o negro; ojos azules o morados) para evitar contaminacion cromatica.
- No mezclar los pesos de la raiz con el LoRA de `moss/`: usan modelos base y prompts distintos.
- El dataset es pequeno (37 pares), lo que limita la variedad de poses y expresiones cubiertas.
- No se publican checkpoints por paso ni estados del optimizador, lo que dificulta una reproduccion exacta del entrenamiento.
- La tasa de aprendizaje no esta documentada, lo que complica la replicacion del proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/MikoIino-Lora
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/MikoIino-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/MikoIino-Dataset
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/MikoIino-Dataset
- Registro de evaluacion: `evaluation/横向测评记录.md` (incluido en el repositorio)
- Modelo base: waiIllustriousSDXL v17 (`waiIllustriousSDXL_v170`), no disponible como enlace directo en la informacion proporcionada
