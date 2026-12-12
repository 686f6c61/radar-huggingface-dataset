# abide1622/krea2-lora-lipbiting-v2

## Resumen

Krea 2 Lip Biting LoRA (v2) es un adaptador LoRA de concepto para el modelo de generacion de imagenes Krea 2, desarrollado por el usuario abide1622. Su proposito es anadir una expresion facial concreta: el labio inferior mordido suavemente por los dientes superiores. El adaptador modifica unicamente la zona de la boca y deja intactos el resto de elementos de la imagen (rostro, cabello, ropa, iluminacion y composicion), lo que lo hace compatible con LoRAs de personaje y de estilo.

El modelo se entrena sobre Krea 2 Raw en bf16 mediante ai-toolkit, con una tecnica de mascara de perdida centrada en la boca y un prior de mascara invertida que ancla el resto de la imagen a la prediccion del modelo base. El resultado es un adaptador de rango 16 y 2.000 pasos que se activa con la palabra clave `lpb1te` y funciona en un rango de fuerza de 0,8 a 1,0.

Es relevante para flujos de trabajo de generacion de retratos fotorrealistas donde se necesita control fino de expresiones faciales sin sacrificar la identidad del sujeto ni la estetica del modelo base. El repositorio ocupa 0,3 GB y se distribuye bajo la Krea 2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion (Krea 2), rango 16, alpha 16 |
| Parametros totales | no disponible (adaptador LoRA; repo de 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (entrenado en bf16; el modelo base se cuantiza para entrenamiento) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Krea 2 Community License |
| Formato de pesos | no disponible (repositorio con carpeta `training/` y pesos LoRA; formato concreto no especificado) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre Krea 2 Raw en bf16. El entrenamiento se realizo con ai-toolkit 0.13.41 sobre una unica NVIDIA H200, con 2.000 pasos, batch size 1, optimizador AdamW de 8 bits con learning rate constante de 1e-4, schedule de flow matching con timesteps lineales y resolucion de 1024 con buckets por relacion de aspecto.

La innovacion tecnica principal es el enmascaramiento de la perdida: cada imagen de entrenamiento incluye una mascara de boca revisada manualmente que concentra el aprendizaje en labios y dientes, mientras que el resto de la imagen contribuye con un suelo de 0,2 para que el modelo siga viendo la cara completa. Ademas, se aplica un prior de mascara invertida con peso 0,5 que empuja al LoRA hacia la prediccion del modelo base fuera de la boca, evitando que aprenda las identidades del dataset. El dataset (abide1622/lip-biting-V2, 94 imagenes en los subsets `main`, `legacy` y `strong`) se agrupa en tres conjuntos con repeticiones 3x, 1x y 1x respectivamente, con captions tal cual y un 5% de caption dropout. El run queda documentado en `training-settings.json` y `ai-toolkit-config.json`, con el commit exacto del dataset y el SHA-256 del modelo base.

## Capacidades

- Generacion de retratos text-to-image con una expresion concreta de mordido de labio inferior, activada por la palabra clave `lpb1te`.
- Control de intensidad del efecto mediante la fuerza del LoRA: 0,6 produce un leve pliegue del labio, 0,8-1,0 un mordido claro y 1,2 un mordido mas firme con posible deriva de la expresion.
- Preservacion de la identidad y del resto de la escena gracias al prior de mascara invertida, lo que permite combinarlo con LoRAs de personaje a fuerza 0,8.
- Compatibilidad con checkpoints y merges basados en Krea 2 Turbo ademas de Krea 2 Raw.
- Combinacion con LoRAs de estilo sin interferencias en la zona de la boca.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un adaptador de imagen).

## Casos de uso

- Retratos editoriales de moda: el LoRA anade una expresion sutil y natural en sesiones de fotografia generada, manteniendo la iluminacion y el estilismo del prompt original, como demuestra el ejemplo con look Kodak Portra 400.
- Generacion de personajes consistentes: combinado con un LoRA de personaje a 0,8, permite producir variaciones de un mismo rostro con la expresion de mordido sin perder la identidad, util para storyboards o series de imagenes.
- Contenido para redes sociales y avatares: permite crear retratos con una expresion atractiva y concreta a partir de un prompt descriptivo, con control de la intensidad del gesto mediante la fuerza del adaptador.
- Pruebas de concepto en pipelines de difusion: sirve como ejemplo de entrenamiento con mascaras localizadas y prior invertido, replicable para otros gestos faciales (guiño, sonrisa leve, ceño fruncido).
- Ilustracion de personajes para narrativa visual: en encuadres de busto a cuerpo medio, el efecto se integra en escenas con iluminacion low-key y profundidad de campo reducida.
- Experimentacion con merges de Krea 2 Turbo: al funcionar sobre checkpoints Turbo, permite iteraciones rapidas de 8 pasos con sampler euler y CFG 1 para previsualizar el gesto antes de renderizar en alta calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del checkpoint base de Krea 2 empleado. El adaptador en si ocupa 0,3 GB.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA H200; para inferencia se recomienda una GPU con VRAM suficiente para el modelo base completo (no confirmado en la informacion).
- Cabe en GPU de consumo: no confirmado; depende del checkpoint base y de la cuantizacion aplicada al mismo.
- Opciones de despliegue: el LoRA es compatible con el ecosistema de difusion que soporte Krea 2; las herramientas concretas (ComfyUI, Diffusers, etc.) no se detallan en la informacion.
- Latencia y throughput: no disponibles; los ejemplos se renderizaron en un merge fotorealista basado en Krea 2 Turbo con 8 pasos, sampler euler, scheduler simple y CFG 1 a 1184x1760.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abide1622/krea2-lora-lipbiting-v2 | LoRA de concepto sobre Krea 2 | no disponible (rango 16) | no aplica | Krea 2 Community License | Hugging Face |
| LoRAs de expresion para otros modelos de difusion | Adaptadores de concepto | no disponible | no aplica | variable | no disponible |
| Krea 2 Raw (modelo base) | Transformer de difusion text-to-image | no disponible | no aplica | Krea 2 Community License | Hugging Face (krea/Krea-2-Raw) |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros LoRAs de expresion en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere que el prompt incluya una cara; sin rostro en la escena, la palabra clave puede renderizarse como texto (por ejemplo, en un cartel).
- Las imagenes de entrenamiento son retratos de mujeres adultas; el efecto funciona mejor en encuadres de cabeza y hombros a cuerpo medio y puede debilitarse en planos amplios o con otros sujetos.
- Prompts que piden sonrisas amplias o boca abierta compiten con el efecto y lo anulan.
- A fuerza 1,2 la expresion puede empezar a desviarse; si la cara deriva, se recomienda bajar la fuerza.
- Riesgo de alucinacion y sesgos: no documentados en la informacion; al ser un adaptador de concepto, hereda los sesgos del modelo base Krea 2.
- Restricciones de licencia: se distribuye bajo la Krea 2 Community License; es necesario revisar el PDF de licencia para uso comercial y obligaciones de atribucion.
- El formato exacto de los pesos y las herramientas de despliegue no se detallan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abide1622/krea2-lora-lipbiting-v2
- Dataset: https://huggingface.co/datasets/abide1622/lip-biting-V2
- Commit del dataset: https://huggingface.co/datasets/abide1622/lip-biting-V2/tree/811aa3bf477296fba5cfb9fd025bcf0672830ae1
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia (PDF): https://huggingface.co/abide1622/krea2-lora-lipbiting-v2/blob/main/LICENSE-Krea-2.pdf
- ai-toolkit: https://github.com/ostris/ai-toolkit
- Workflow package krea2-lora v4: https://huggingface.co/abide1622/ldc-workflow-krea2-lora/tree/v4
- Configuracion de entrenamiento: https://huggingface.co/abide1622/krea2-lora-lipbiting-v2/blob/main/training/ai-toolkit-config.json
