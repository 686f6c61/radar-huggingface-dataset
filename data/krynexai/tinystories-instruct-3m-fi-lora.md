# KrynexAI/TinyStories-Instruct-3M-FI-LoRA

## Resumen

TinyStories-Instruct-3M-FI-LoRA es un adaptador LoRA (PEFT) publicado por KrynexAI que se acopla al modelo base roneneldan/TinyStories-Instruct-3M, un transformer GPT-Neo de tan solo 3 millones de parametros. El adaptador se ha entrenado con el objetivo de mejorar la capacidad del modelo base para seguir instrucciones sencillas en finlandes (codigo de idioma fi), partiendo de datos sinteticos extraidos del dataset jejeso/suomi-synth-instruct-250k.

La caracteristica mas destacable del proyecto es su metodologia: el entrenamiento del LoRA se ha realizado en NumPy puro, sin utilizar un bucle de entrenamiento de PyTorch, y en una CPU de telefono movil con un tiempo total de unos 33 minutos. Es un experimento compacto orientado a demostrar que es viable adaptar modelos diminutos a otro idioma con recursos minimos.

Su relevancia es eminentemente didactica y experimental: no compite con modelos de produccion, pero sirve como ejemplo reproducible de entrenamiento LoRA de bajo coste y como banco de pruebas para investigar los limites de los modelos de 3M de parametros en tareas de seguimiento de instrucciones multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-Neo (modelo base); adaptador LoRA sobre atencion y MLP |
| Parametros totales | 3M en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Finlandes (fi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo base es roneneldan/TinyStories-Instruct-3M, un transformer de arquitectura GPT-Neo con 3 millones de parametros, disenado originalmente para generar historias infantiles en ingles. Sobre el se aplica un adaptador LoRA con rango r=16 y alpha=32, que modifica los modulos q_proj, k_proj, v_proj, out_proj, c_fc y c_proj del mecanismo de atencion y de las capas feed-forward.

El entrenamiento se realizo en NumPy puro, sin bucle de entrenamiento de PyTorch, sobre un subconjunto de 6.000 ejemplos sinteticos del dataset jejeso/suomi-synth-instruct-250k. Se ejecuto una sola epoca durante aproximadamente 33 minutos en la CPU de un telefono. La loss de evaluacion evoluciono de 10,9603 a 3,9463. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni se detalla la composicion exacta del dataset ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto en finlandes con seguimiento basico de instrucciones sencillas.
- Experimentacion con entrenamiento LoRA en NumPy puro como referencia metodologica.
- Adaptacion de un modelo base entrenado en ingles a instrucciones en otro idioma.
- Capacidad de razonamiento, matematicas, codigo o vision: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al finlandes segun los tags del modelo.

## Casos de uso

- Experimentacion academica y didactica: sirve como ejemplo reproducible de como entrenar un LoRA en NumPy puro sobre un modelo de 3M de parametros, util para ensenar tecnicas de ajuste fino con recursos minimos.
- Validacion de pipelines PEFT: permite verificar rapidamente la integracion de adaptadores LoRA con la libreria peft y transformers en un entorno de pruebas ligero.
- Investigacion sobre seguimiento de instrucciones en modelos diminutos: util para estudiar hasta que punto un modelo de 3M de parametros puede obedecer instrucciones simples antes de saturarse.
- Pruebas de tokenizacion y generacion en finlandes: sirve para experimentar con prompts en finlandes y observar el comportamiento del tokenizador del modelo base.
- Benchmarking de infraestructura de bajo coste: el entrenamiento en CPU de telefono marca una referencia de coste y tiempo para proyectos LoRA de juguete.
- Educacion sobre adaptadores PEFT: ejemplo practico para explicar que es un LoRA, que modulos se adaptan y como se carga con PeftModel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la evolucion de la loss de evaluacion durante el entrenamiento (10,9603 a 3,9463) y el tiempo de entrenamiento (~33 minutos en CPU de telefono).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable; un modelo de 3M de parametros en precision completa ocupa unos pocos megabytes, por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna puede ejecutar la inferencia.
- Cabida en GPU consumer: si, en cualquier GPU consumer (incluso integradas) y tambien en CPU.
- Opciones de despliegue: transformers junto con peft (metodo documentado en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyStories-Instruct-3M-FI-LoRA | 3M (base) + adaptador | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| roneneldan/TinyStories-Instruct-3M | 3M | No disponible | No disponible | Hugging Face (modelo base) |
| KrynexAI/TinyStories-Instruct-1M-FI-LoRA | 1M (base) + adaptador | No disponible | No disponible | Hugging Face (modelo relacionado del mismo autor) |

No hay datos de rendimiento comparativo disponibles en la informacion proporcionada. Los tres modelos son de la misma familia experimental y no existen benchmarks publicados que permitan comparar su calidad.

## Limitaciones y advertencias

- Modelo base muy pequeno (3M) con un LoRA tambien pequeno: las respuestas pueden ser incorrectas, repetitivas o fuera de tema.
- Los datos de entrenamiento son sinteticos y basados en plantillas, lo que introduce sesgos de estilo y vocabulario.
- No apto para uso factual, medico, legal ni para aplicaciones criticas de seguridad.
- El idioma de entrenamiento se limita al finlandes; no se detalla el soporte real de otros idiomas.
- Entrenamiento con una sola epoca sobre 6.000 ejemplos: la calidad del ajuste es limitada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero la calidad del modelo no lo hace recomendable para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexAI/TinyStories-Instruct-3M-FI-LoRA
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-3M
- Dataset: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Organizacion: https://huggingface.co/KrynexAI
- Indice de releases: https://huggingface.co/spaces/KrynexAI/public-release-index
- Modelo relacionado: https://huggingface.co/KrynexAI/TinyStories-Instruct-1M-FI-LoRA
