# HollowBytez/RajuMistri-V1

## Resumen

RajuMistri-V1 es un adaptador LoRA (PEFT) publicado por HollowBytez que se presenta como un motor de arquitectura voxel para Minecraft. Se construye mediante fine-tuning supervisado sobre el modelo base Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros, y esta orientado a generar estructuras tridimensionales en formato de tokens voxel que respetan criterios de profundidad, estructura de marcos y pendientes de tejado. El autor declara un entrenamiento sobre mas de 11.000 esquematicos reales de Minecraft.

El interes del modelo es de nicho: no compite en capacidades generales de razonamiento o codigo, sino que se especializa en un dominio muy concreto (construccion de estructuras en Minecraft) con exportacion directa a los formatos `.litematic` (mod Litematica) y `.schem` (Sponge/WorldEdit v2). Esto lo hace relevante para herramientas de automatizacion de construccion, generadores de mapas y pipelines creativos dentro del ecosistema del juego.

La ficha se basa unicamente en la informacion publica disponible en Hugging Face: la model card es muy breve y no aporta detalles sobre hiperparametros de entrenamiento, composicion del dataset, evaluaciones o requisitos de inferencia, por lo que buena parte de las especificaciones tecnicas se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA sobre Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA) que se aplica sobre Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros especializado en codigo. El autor indica que el fine-tuning se realizo sobre mas de 11.000 esquematicos reales de Minecraft, lo que sugiere un corpus de datos de estructura voxel serializada como tokens. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango del adaptador LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion declarada es la sintesis de "tokens voxel estructurales" que respetan restricciones geometricas (profundidad, marcos, pendientes de tejado) y la exportacion directa a `.litematic` y `.schem`. No hay informacion publica sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de estructuras voxel tridimensionales para Minecraft a partir de instrucciones en lenguaje natural (en ingles).
- Produccion de tokens estructurales que respetan criterios de profundidad, framing y pendientes de tejado, segun la model card.
- Exportacion a formato `.litematic` (mod Litematica).
- Exportacion a formato `.schem` (Sponge/WorldEdit v2).
- Especializacion en arquitectura de construccion dentro del dominio Minecraft.
- Capacidades generales de codigo y razonamiento heredadas del modelo base Qwen2.5-Coder-0.5B-Instruct (no evaluadas en este adaptador).
- Soporte de tool calling, agentes, vision, audio o thinking mode: no disponible.

## Casos de uso

- Generacion automatica de planos de construccion: un usuario describe en ingles una casa, torre o granja y el modelo produce una estructura voxel exportable a `.litematic` para cargarla en Litematica.
- Automatizacion de mapas y servidores: integracion en pipelines que generan esquematicos `.schem` para WorldEdit v2 y los despliegan en servidores de Minecraft.
- Herramientas creativas para jugadores: asistentes que proponen variantes de diseno (pendientes de tejado, profundidad de fachada) y las exportan directamente al juego.
- Prototipado rapido de estructuras: generacion de borradores arquitectonicos que el jugador refina manualmente dentro de Minecraft.
- Datasets sinteticos para entrenamiento: produccion de esquematicos etiquetados que alimenten otros modelos o sistemas de generacion procedural.
- Educacion y demostraciones: ejemplos didacticos de arquitectura voxel generados bajo demanda para tutoriales o streams.
- Integracion en mods o plugins: al ser un adaptador PEFT ligero sobre un modelo de 0,5B, puede ejecutarse en entornos con recursos limitados, aunque no se han publicado requisitos oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible oficialmente. Como referencia, el modelo base de 0,5B en FP16 requiere aproximadamente 1 GB de pesos, y el adaptador anade una cantidad no especificada (el repositorio ocupa 1,2 GB en total).
- GPU recomendadas: no disponibles. Por tamano, el modelo base cabe en GPUs consumer modestas (GTX 1660, RTX 3060, RTX 4060) en FP16 o cuantizado, pero no hay confirmacion del autor.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo base, aunque sin validacion publicada.
- Opciones de despliegue: PEFT con transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La exportacion a `.litematic`/`.schem` requiere herramientas externas no especificadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables especializados en generacion de estructuras Minecraft con exportacion a `.litematic`/`.schem`. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RajuMistri-V1 (adaptador) | 0,5B (base) | no disponible | MIT | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | 0,5B | 32K (segun model card del base) | Apache 2.0 | Hugging Face |
| Alternativas especializadas en Minecraft | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card es extremadamente breve: no documenta hiperparametros, dataset, evaluaciones ni limitaciones conocidas.
- Solo soporta ingles segun el campo `language`; no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinacion estructural: no hay validacion publicada de que las estructuras generadas sean siempre validas o cargables en Litematica/WorldEdit.
- El modelo base es muy pequeno (0,5B), lo que limita la complejidad de instrucciones que puede manejar correctamente.
- No se especifica el rango LoRA ni el proceso de merge; la integracion con el modelo base puede requerir pasos manuales.
- Licencia MIT declarada, lo que permite uso comercial, pero conviene verificar la licencia del modelo base (Apache 2.0) y de los esquematicos usados en el entrenamiento, cuyo origen no se detalla.
- Sin datos de sesgos, robustez ni comportamiento fuera del dominio Minecraft.
- El repositorio tiene 94 descargas y 0 likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HollowBytez/RajuMistri-V1
- GitHub del autor: https://github.com/hollowbytez
- YouTube del autor: https://www.youtube.com/@hollowbytez
- Instagram del autor: https://www.instagram.com/hollowbytez
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
