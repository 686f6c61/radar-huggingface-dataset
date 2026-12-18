# Kushagraaaaa05/IssueLens-Qwen3-0.6B

## Resumen

IssueLens-Qwen3-0.6B es un adaptador LoRA (PEFT) publicado por Kushagraaaaa05 sobre el modelo base Qwen/Qwen3-0.6B, un transformer causal de 0,6 mil millones de parametros. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) para una tarea muy concreta: clasificar issues de GitHub en una de tres categorias predefinidas (bug, documentacion y enhancement) y devolver el resultado como JSON estructurado.

El modelo resuelve el problema de la triage manual de issues en repositorios: en lugar de que un mantenedor lea y etiquete cada incidencia, el adaptador genera una salida JSON como `{"category": "bug"}` de forma consistente (100 % de tasa de JSON valido en el conjunto de test). Es relevante porque demuestra un flujo completo de fine-tuning parametro-eficiente con hardware modesto (una NVIDIA Tesla T4) y porque publica metricas de evaluacion comparando baseline, V1 y V2.

El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador LoRA y los ficheros del tokenizer, no un modelo fusionado independiente. La informacion disponible no incluye datos sobre licencia, idiomas soportados ni longitud de contexto especifica del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3-0.6B) con adaptador LoRA |
| Parametros totales | 0,6 mil millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + ficheros de tokenizer |

## Arquitectura y entrenamiento

El modelo es un transformer causal basado en Qwen3-0.6B al que se ha aplicado un adaptador LoRA mediante la libreria PEFT. El entrenamiento se realizo con SFT (supervised fine-tuning) usando PyTorch, Transformers, PEFT y TRL sobre una GPU NVIDIA Tesla T4, segun la model card.

El pipeline experimental descrito por el autor incluye preparacion y preprocesado del dataset, division en train/validation/test, evaluacion del baseline, fine-tuning con LoRA, dos iteraciones de experimentacion (V1 y V2), evaluacion con metricas de clasificacion y matrices de confusion, y seleccion final del adaptador V1. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el formato de salida estructurado en JSON y la especializacion en una tarea de clasificacion de issues.

## Capacidades

- Clasificacion de issues de GitHub en tres categorias: bug, documentation y enhancement.
- Generacion de texto conversacional (pipeline text-generation) heredada del modelo base Qwen3-0.6B.
- Salida en JSON estructurado con tasa de validez del 100 % en el conjunto de test evaluado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Triage automatizado de issues en GitHub: el adaptador recibe el texto de una issue y devuelve `{"category": "bug"}`, `{"category": "documentation"}` o `{"category": "enhancement"}`, permitiendo etiquetar automaticamente la cola de entrada de un repositorio y reducir el trabajo manual del mantenedor.
- Herramientas de productividad para desarrolladores: integracion en extensiones o bots que clasifican issues antes de asignarlas a un equipo o milestone, usando la salida JSON como entrada para reglas de enrutamiento.
- Flujos de mantenimiento de software: clasificacion masiva de issues historicas de un repositorio para limpiar etiquetas obsoletas o generar informes de composicion de la cola (por ejemplo, porcentaje de bugs frente a peticiones de mejora).
- Categorizacion de issues en plataformas internas: el modelo puede desplegarse en un servicio ligero que procese issues de sistemas de ticketing con la misma taxonomia de tres categorias.
- Asistencia a la gestion de proyectos con IA ligera: dado su tamano reducido (0,6 B), puede ejecutarse en infraestructura modesta para preetiquetar issues en proyectos pequenos o en entornos con recursos limitados.
- Filtrado previo en pipelines de CI/CD o automatizacion: usar la clasificacion para decidir si una issue requiere atencion inmediata (bug) o puede pasar a una cola de backlog (enhancement), siempre con revision humana posterior.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de test de 265 muestras, segun la model card:

| Metrica | Baseline | Fine-Tuned V1 | Fine-Tuned V2 |
|---|---:|---:|---:|
| Accuracy | 66,79 % | 66,04 % | 63,40 % |
| Macro Precision | 69,18 % | 67,70 % | 65,10 % |
| Macro Recall | 54,12 % | 69,67 % | 67,53 % |
| Macro F1 | 52,08 % | 65,99 % | 62,89 % |
| Tasa de JSON valido | 100 % | 100 % | 100 % |

El autor destaca una mejora relativa del 26,71 % en Macro F1 respecto al baseline y un incremento de 15,55 puntos porcentuales en Macro Recall. La version V1 es la seleccionada por su mejor Macro F1, aunque su accuracy es ligeramente inferior a la del baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo base de 0,6 B, la huella es reducida, pero no se publican cifras concretas.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una NVIDIA Tesla T4.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el adaptador es compatible con el ecosistema Transformers y PEFT; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es un adaptador LoRA especializado en clasificacion de issues sobre Qwen3-0.6B; no se han encontrado alternativas equivalentes con metricas publicadas en el material disponible.

## Limitaciones y advertencias

- Solo soporta tres categorias predefinidas (bug, documentation, enhancement); cualquier issue fuera de esa taxonomia se clasificara incorrectamente.
- Puede clasificar mal issues ambiguas o con categorias solapadas.
- El recall de la clase bug sigue siendo un area de mejora segun el autor.
- Se requiere evaluacion adicional antes de un despliegue en produccion.
- El repositorio contiene pesos de adaptador LoRA y ficheros de tokenizer, no un modelo fusionado independiente; es necesario cargar el modelo base Qwen3-0.6B para usarlo.
- La seleccion de V1 se baso en la comparacion sobre el conjunto de test reportado; se recomienda evaluacion independiente para confirmar la generalizacion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; la tasa de JSON valido del 100 % no garantiza que la categoria asignada sea correcta.
- Limitaciones de contexto o idioma: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kushagraaaaa05/IssueLens-Qwen3-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Perfil de GitHub del autor: https://github.com/kushagranayak55-web
