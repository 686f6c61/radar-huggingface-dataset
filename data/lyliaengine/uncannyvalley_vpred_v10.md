# LyliaEngine/UncannyValley_Vpred_v10

## Resumen

UncannyValley_Vpred_v10 es un LoRA de difusion para generacion de imagenes texto-a-imagen publicado por el usuario LyliaEngine en Hugging Face. Se construye como adaptador sobre el modelo base OnomaAIResearch/Illustrious-xl-early-release-v0, un modelo de la familia SDXL orientado a ilustracion anime. El repositorio ocupa 7.0 GB y se distribuye en formato diffusers con la etiqueta de plantilla `template:diffusion-lora`.

La model card indica que esta version concreta corresponde a una variante "v-pred" del autor, sin caracteristicas tecnicas especiales mas alla de una mejor representacion en escenarios de baja luminosidad. El ajuste recomendado por el autor es de 10 a 25 pasos de muestreo con CFG scale 1, usando los samplers Euler a y beta, y prompts positivos con descriptores de calidad como "masterpiece, best quality, amazing quality, very aesthetic, absurdres".

Es relevante para desarrolladores e investigadores que trabajen con pipelines de generacion de imagenes estilizadas en entornos de codigo abierto, especialmente porque la prediccion v (v-prediction) solo es compatible con herramientas que la soportan explicitamente, lo que restringe su uso a determinados backends de diffusers, ComfyUI o Forge. El modelo no publica resultados de benchmarks, descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion (adaptador sobre modelo texto-a-imagen; base OnomaAIResearch/Illustrious-xl-early-release-v0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | cdla-permissive-2.0 |
| Formato de pesos | diffusers (repositorio de 7.0 GB) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de difusion enmarcado en la libreria diffusers, con la etiqueta `text-to-image` y `template:diffusion-lora`. La model card lo describe como un modelo v-pred: utiliza prediccion v en lugar de la prediccion epsilon habitual en los modelos de difusion SDXL. El modelo base es OnomaAIResearch/Illustrious-xl-early-release-v0, que a su vez deriva de la arquitectura SDXL, aunque el repositorio no detalla la variante exacta ni la configuracion de capas.

No se publican datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como DPO, RLHF o fine-tuning con refuerzo. La model card menciona historial de versiones previas del mismo autor (etiquetas "ilxl1.0+noob", "noob V2" y "noob V3") con mejoras en iluminacion y muestra de prompts positivos y negativos, pero no incluye informacion tecnica sobre el proceso de entrenamiento del adaptador v-pred actual.

## Capacidades

- Generacion de imagenes texto-a-imagen de estetica anime/ilustracion, heredada del modelo base Illustrious XL.
- Pintura y composicion mediante prompts descriptivos en ingles, con enfasis en escenas nocturnas y baja luminosidad, segun la model card.
- Mejora del autor en la representacion de luz baja ("improved low-light depiction") respecto a versiones previas del adaptador.
- Compatibilidad con samplers Euler a y beta y valores de CFG bajos (1), lo que sugiere un comportamiento de modelo v-pred.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo exclusivamente de difusion de imagen.
- No dispone de modo de razonamiento (thinking mode), vision de entrada, audio ni otras modalidades.

## Casos de uso

- Generacion de ilustraciones estilizadas de bajo presupuesto: el LoRA se aplica sobre Illustrious XL para producir imagenes con un estilo concreto del autor, usando 10-25 pasos y CFG 1, lo que reduce mucho el coste de inferencia.
- Escenas nocturnas y con poca luz: la model card enfatiza la mejora en "low-light depiction", por lo que resulta adecuado para bocetos y fondos con iluminacion tenue (temas "night theme", "night sky").
- Creacion de assets para proyectos personales o prototipos rapidos: al ser un LoRA que se apoya en un base XL, se puede combinar con otros LoRAs de la comunidad para ampliar estilos.
- Pruebas de investigacion sobre prediccion v en pipelines de difusion: sirve como caso de estudio para desarrolladores que integran modelos v-pred en ComfyUI, Forge o diffusers y quieren evaluar su comportamiento con CFG bajo.
- Pipelines de arte generativa en lote: el autor comenta que usa el modelo con generacion de baja resolucion en menos de 10 segundos, lo que sugiere su uso en flujos de produccion rapida de ideas visuales antes de un render final.
- Experimentacion con prompts complejos de personajes y composicion: los ejemplos de la model card incluyen prompts con etiquetas de personajes, expresiones y planos ("looking at viewer", "back-to-back", "from above"), utiles para guiones graficos o storyboards preliminares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al montarse sobre un modelo base SDXL/Illustrious (familia con aproximadamente 6.6 mil millones de parametros en U-Net, segun la arquitectura conocida de la familia), cabe esperar requisitos de VRAM tipicos de SDXL, aunque la model card no lo confirma.
- GPU recomendadas: no disponibles en la informacion proporcionada; para modelos SDXL en la practica se suele partir de GPUs con 8-12 GB, pero no hay dato oficial de este adaptador.
- Cabe en GPU de consumo: no confirmado por la model card; el autor menciona generar imagenes de baja resolucion en menos de 10 segundos, lo que sugiere hardware de consumo, pero no especifica modelo.
- Opciones de despliegue: libreria diffusers (etiqueta oficial), ademas de herramientas compatibles con v-pred como ComfyUI o Forge, segun indica el autor al advertir de que "solo esta disponible en herramientas que soportan v-pred".
- Latencia y throughput: no disponible; unica referencia cualitativa del autor a generaciones de baja resolucion en menos de 10 segundos, sin cifras de throughput ni resolucion concreta.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UncannyValley_Vpred_v10 | LoRA de difusion (v-pred) | Illustrious-xl-early-release-v0 | no disponible | no disponible | cdla-permissive-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Versiones previas del mismo autor (ilxl1.0+noob, noob V2, noob V3) | LoRA de difusion | Ilustrious XL / NoobAI | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| Adaptadores LoRA para Illustrious XL de la comunidad | LoRA de difusion | Illustrious XL | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos cuantitativos (parametros, contexto, benchmarks) de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a aspectos de tipo, base y licencia.

## Limitaciones y advertencias

- Compatibilidad restringida: al usar prediccion v, solo funciona en herramientas que soportan v-pred; no es un modelo estandar epsilon y puede fallar o dar imagenes incorrectas en interfaces que no lo admiten.
- Dependencia del modelo base: requiere cargar OnomaAIResearch/Illustrious-xl-early-release-v0 como base; no es un modelo autocontenido.
- Idiomas: no se declara un listado de idiomas; los prompts de ejemplo estan en ingles, y no hay informacion sobre soporte de prompts en castellano.
- Sesgos conocidos: no disponibles; se heredan de la base Illustrious XL y del dataset del autor, no descrito.
- Riesgo de alucinacion/artefactos: no se documenta; la model card recomienda prompts negativos en algunas versiones, pero para la version v-pred indica explicitamente "negative prompt: none".
- Restricciones de licencia: el repositorio declara CDLA-Permissive-2.0; no se detallan restricciones adicionales en la informacion disponible.
- Sin datos de rendimiento ni benchmarks: no hay evidencia cuantitativa de calidad frente a alternativas.
- Uso comercial: la licencia CDLA-Permissive-2.0 es permisiva, pero el modelo base puede tener sus propias condiciones; no se especifica en la ficha.
- Repositorio recien creado (31 de diciembre de 2026) con 0 descargas y 0 likes: sin validacion de la comunidad disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LyliaEngine/UncannyValley_Vpred_v10
- Modelo base: https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
- Libreria diffusers: https://huggingface.co/docs/diffusers
- Licencia CDLA-Permissive-2.0: https://cdla.dev/permissive-2-0/
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
