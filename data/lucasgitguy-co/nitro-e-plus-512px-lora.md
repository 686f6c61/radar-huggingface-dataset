# Lucasgitguy-co/Nitro-E-Plus-512px-LoRA

## Resumen

Nitro-E-Plus-512px-LoRA es un adaptador LoRA de 19 MB para el modelo de generacion texto-imagen amd/Nitro-E, desarrollado por el usuario Lucasgitguy-co. Su proposito es mejorar el seguimiento de instrucciones en prompts que describen objetos, colores, recuentos y posiciones espaciales, un punto debil habitual en los modelos difusion pequenos. El adaptador se aplica sobre el checkpoint de 304 millones de parametros `Nitro-E-512px.safetensors` y sustituye al LoRA GRPO publicado por AMD.

El modelo base tiene 304M de parametros y esta disenado para generacion a 512x512. El LoRA se entrena con 3.000 imagenes del conjunto BLIP3o-60k, con rango 32 y alpha 64, y ocupa solo 19 MB. Es relevante porque demuestra que un ajuste ligero de bajo coste (4,5 minutos en una A10) mejora de forma medible la adherencia composicional de un generador pequeno, aunque sea a costa de ligeros retrocesos en prompts simples de un objeto y un color.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo de difusion texto-imagen amd/Nitro-E |
| Parametros totales | 304M (modelo base); LoRA de 19 MB, rango 32 y alpha 64 |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | no disponible (LoRA en safetensors; cuantizacion del modelo base no documentada en esta ficha) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | MIT (con reserva sobre los pesos del modelo base; ver limitaciones) |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre amd/Nitro-E, un modelo de generacion de imagenes de 304M de parametros orientado a 512x512. El LoRA se aplica sobre las mismas capas que el LoRA GRPO de AMD, con rango 32 y alpha 64, y esta pensado para cargarse en lugar del de AMD, no a la vez. El entrenamiento continua a partir de ese LoRA GRPO previo.

Se entrenan 3.000 imagenes procedentes de BLIP3o-60k (mayoritariamente de su porcion estilo GenEval), con unos 300 pasos de 48 imagenes, tasa de aprendizaje 1e-4 y un tiempo total de 4,5 minutos en una GPU A10. Las captions de entrenamiento son cortas. El repositorio incluye el codigo de postentrenamiento en la rama `plus-lora-v1` del proyecto Nitro-E, con un filtro para excluir prompts de test. No se documenta uso de RLHF o DPO adicional en este adaptador.

## Capacidades

- Generacion texto-imagen a 512x512 a partir de prompts en lenguaje natural.
- Mejora del seguimiento de instrucciones composicionales: posiciones, dos objetos con dos colores, conteo simple y combinaciones de dos objetos.
- Compatible con el pipeline de inferencia del proyecto Nitro-E (`core.tools.inference_pipe`), configurable con pasos (por ejemplo 20) y guidance scale (por ejemplo 4,5).
- No soporta de forma documentada tool calling, agentes, vision de entrada ni modos de razonamiento.

## Casos de uso

- Generacion de ilustraciones con requisitos espaciales: prompts del tipo "un sofa verde a la izquierda y una lampara marron a la derecha" se benefician de la mejora en posiciones (0,42 frente a 0,26 con el LoRA GRPO de AMD en el test del autor).
- Prototipado rapido en aplicaciones de diseno: la ventaja en "dos objetos, dos colores" (0,60 frente a 0,38) permite iterar prompts con menos reintentos en herramientas de moodboarding.
- Educacion y materiales didacticos: los prompts con conteo (0,50 frente a 0,35) facilitan generar imagenes de apoyo para fichas con cantidades concretas de elementos.
- Pruebas de pipelines de difusion en entornos academicos: al ocupar 19 MB y entrenarse en 4,5 minutos en una A10, sirve como caso de estudio reproducible de postentrenamiento con LoRA sobre modelos pequenos.
- E-commerce de bajo coste: generacion de imagenes de producto sencillas a 512x512 con fondos y colores controlados, ejecutandose sobre GPUs modestas.
- Investigacion en evaluacion composicional: el script de entrenamiento y el protocolo de evaluacion estilo GenEval del autor pueden reutilizarse para studies de adherencia a prompts.
- Generacion offline o embebida: al ser un modelo de 304M con un LoRA de 19 MB, puede integrarse en demos locales siempre que se respete la restriccion de licencia.

## Benchmarks y rendimiento

Los resultados provienen de un test propio del autor con 237 prompts, una imagen por prompt, 20 pasos y guidance 4,5, con el mismo ruido para ambos modelos. El detector es la version de Hugging Face del estilo GenEval; no son puntuaciones oficiales de GenEval y no son comparables con cifras publicadas.

| Categoria de prompt | LoRA GRPO de AMD | Este LoRA | Prompts presentes en captions de entrenamiento |
|---|---|---|---|
| Posicion | 0,26 | 0,42 | 0 |
| Dos objetos, dos colores | 0,38 | 0,60 | 0 |
| Dos objetos | 0,78 | 0,88 | 2 |
| Conteo | 0,35 | 0,50 | 11 |
| Un objeto, un color | 0,89 | 0,85 | 17 |
| Todos superados | 127 de 237 | 155 de 237 | 30 |

El adaptador arregla 44 prompts y rompe 16. Cabe mencionar que 30 de los 237 prompts de test aparecian en el conjunto de entrenamiento, por lo que el total global esta inflado. Las filas de posicion y dos colores no tienen solapamiento; en conjunto pasan de 32 a 51 de 100. No se midieron puntuaciones oficiales de GenEval, DPG-Bench ni calidad percibida de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada. Por el tamano del modelo base (304M) y el LoRA (19 MB), cabe en GPUs de gama media o incluso integradas, pero no hay cifras oficiales.
- GPU recomendadas: el entrenamiento se realizo en una A10; para inferencia se usan GPUs CUDA con bfloat16 segun el ejemplo del autor.
- Compatible con GPU de consumo: previsiblemente si (por tamano), aunque no se especifican modelos concretos.
- Opciones de despliegue: el pipeline propio de Nitro-E (`core.tools.inference_pipe`); no se documenta soporte para vLLM, Ollama, llama.cpp ni TGI, ya que es un modelo de difusion.
- Latencia y throughput: no disponibles; el ejemplo usa 512x512, 20 pasos y guidance 4,5.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto o resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| LoRA GRPO de AMD (base de comparacion) | LoRA sobre Nitro-E 304M | 512x512 | MIT en la etiqueta, reserva sobre pesos de datos | Incluido con amd/Nitro-E |
| Nitro-E-Plus-512px-LoRA (este) | LoRA 19 MB sobre Nitro-E 304M | 512x512 | MIT con reserva | Hugging Face (0 descargas, 0 likes) |
| Alternativas de difusion pequena equivalentes | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de otros LoRA o modelos comparables de este repositorio.

## Limitaciones y advertencias

- No se han medido GenEval oficial, DPG-Bench ni calidad de imagen; los numeros solo provienen del protocolo propio del autor.
- Riesgo de alucinacion composicional: las formas pueden fallar (por ejemplo, una bicicleta de tres ruedas).
- Ligeros retrocesos respecto al LoRA GRPO de AMD en prompts de un objeto y un color (0,85 frente a 0,89).
- Captions de entrenamiento cortas: prompts largos y detallados no fueron probados.
- No probado sobre la version de 4 pasos del modelo base; disenado solo para 512 px.
- Licencia: aunque la etiqueta es MIT, un mantenedor de AMD indico en el issue 12 del proyecto que los datos de Nitro-E limitan los pesos a uso no comercial. Al construirse sobre esos pesos, conviene verificar antes de uso comercial.
- El encoder de texto es Llama 3.2 1B, con su propia licencia, que no esta incluida en este repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha; soporte de la comunidad no verificado.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Lucasgitguy-co/Nitro-E-Plus-512px-LoRA
- Modelo base: https://huggingface.co/amd/Nitro-E
- Repositorio de codigo Nitro-E (rama plus-lora-v1): https://github.com/Gitguy268/Nitro-E
- Codigo de postentrenamiento: https://github.com/Gitguy268/Nitro-E/tree/plus-lora-v1/posttrain
- Issue 12 de AMD-AGI (licencia de datos): https://github.com/AMD-AGI/Nitro-E/issues/12
- Dataset de entrenamiento: https://huggingface.co/datasets/BLIP3o/BLIP3o-60k
