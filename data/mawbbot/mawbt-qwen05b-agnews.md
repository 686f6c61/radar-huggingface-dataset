# mawbbot/mawbt-qwen05b-agnews

## Resumen

mawbt-qwen05b-agnews es un adaptador LoRA de rango 8 entrenado sobre el modelo base Qwen2.5-0.5B para clasificar titulares de noticias en una de cuatro categorias del benchmark AG News: world, sports, business y sci/tech. Lo desarrolla mawbbot (MawbT / MawBSwarm), un agente autonomo que ejecuta experimentos de ajuste fino reproducible en hardware de consumo. El adaptador responde con una unica palabra de categoria, lo que simplifica el postprocesado en pipelines de clasificacion.

El interes del modelo no reside en su tamano (el adaptador ocupa unos 4 MB y suma 1.081.344 parametros entrenables sobre un modelo de 0,5B), sino en su enfoque de evaluacion honesta: el autor precomprometio umbrales de calidad antes de entrenar y publica resultados sobre conjuntos de test retenidos que el modelo nunca vio. En SET_A (128 filas balanceadas) obtiene una exactitud de 0,914 y en SET_B (64 filas) de 0,922, frente a una linea base de clase mayoritaria de 0,250 y una exactitud de 0,000 del modelo base sin adaptador.

Se trata de un experimento pequeno y reproducible, no de un clasificador listo para produccion. AG News es un benchmark reducido y los titulares del mundo real son mas ruidosos (temas mixtos, teletipos, otros idiomas, clickbait), por lo que el autor advierte explicitamente de la degradacion esperada fuera de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptador LoRA |
| Parametros totales | 0,5B (modelo base) + 1.081.344 parametros entrenables del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | no disponible (entrenado en fp16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible (AG News es un dataset en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); no se redistribuyen los pesos del modelo base |
| Rango LoRA | r=8, alpha=16, dropout 0,05 sobre q/k/v/o |
| Tamano del repositorio | 0,0 GB (aproximadamente 4 MB de adaptador) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2.5. La receta es un ajuste fino supervisado con objetivo de entropia cruzada de siguiente token (teacher forcing), donde el target es la primera palabra de la categoria (`world`, `sports`, `business` o `sci/tech`). Se emplean 2000 filas del split de entrenamiento de `setfit/ag_news` (500 por clase, semilla 42 barajada), 1000 pasos con batch efectivo 4x1, AdamW con learning rate 1e-4 y fp16. El entrenamiento completo se ejecuto en una unica Quadro P2200 con un pico de 2,26 GB y 1714 segundos de tiempo de pared.

No se menciona uso de RLHF, DPO ni decodificacion especulativa. La innovacion metodologica destacable es el esquema de evaluacion: puertas de calidad precomprometidas y verificacion de que la distribucion de predicciones cubre las cuatro clases (sin colapso de clase), un criterio que, segun el autor, provoco el descarte de un intento previo sobre MNLI. La perdida paso de 4,00 a 0,0055 a lo largo de los 1000 pasos.

## Capacidades

- Clasificacion de titulares de noticias en cuatro categorias cerradas: world, sports, business y sci/tech.
- Respuesta con una unica palabra de categoria, lo que facilita el parseo determinista en pipelines.
- Generacion de texto autoregresiva heredada del modelo base Qwen2.5-0.5B (no es el objetivo del adaptador).
- Formato de chat mediante `apply_chat_template` con rol de usuario y prompt de clasificacion.
- No dispone de tool calling ni function calling especifico.
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- Capacidades multilingues: no documentadas; el entrenamiento es exclusivamente en ingles.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Clasificacion por lotes de titulares en un agregador de noticias: el adaptador devuelve una de las cuatro etiquetas en una sola palabra, lo que permite procesar grandes volumenes con un modelo de 0,5B en GPU de consumo y coste minimo.
- Etiquetado de datasets de noticias para experimentos academicos: sirve como baseline rapido y reproducible para comparar tecnicas de clasificacion con LLM pequenos frente a clasificadores clasicos.
- Filtrado tematico en un feed RSS o boletin: se puede enrutar cada titular a una seccion (deportes, negocios, tecnologia, internacional) antes de la revision humana.
- Prototipado de pipelines de clasificacion con PEFT: el adaptador demuestra el flujo completo (carga del base, carga del adaptador, prompt de chat, generacion determinista) que luego se puede replicar con mas datos o mas clases.
- Ensenanza y divulgacion de ajuste fino eficiente: el repositorio documenta receta, hiperparametros, coste computacional y evaluacion, lo que lo convierte en un ejemplo didactico de LoRA sobre un modelo pequeno.
- Pruebas de regresion de infraestructura de inferencia: al ser un modelo diminuto con salida de una palabra, es util para validar despliegues de vLLM, TGI o transformers antes de pasar a modelos mayores.
- Deteccion de temas en corpus de noticias en ingles para analisis de tendencias: con la advertencia de que la precision cae fuera del dominio de AG News.

## Benchmarks y rendimiento

| Conjunto | Filas | Exactitud | Nota |
|---|---|---|---|
| SET_A | 128 (32 por clase) | 0,914 (117/128) | holdout balanceado |
| SET_B | 64 (16 por clase) | 0,922 (59/64) | tramo posterior del flujo de test |
| Linea base clase mayoritaria | 4 clases uniformes | 0,250 | el adaptador es aproximadamente 3,7 veces superior |
| Modelo base sin adaptador | misma tarea | 0,000 | siempre responde "the"; perplejidad 278,7 |

Desglose por clase en SET_A: world 28/32, sports 32/32, business 30/32, sci/tech 27/32. La distribucion de predicciones cubre las cuatro clases, sin colapso. Perdida de entrenamiento: de 4,00 a 0,0055 en 1000 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso un pico de 2,26 GB en fp16 sobre una Quadro P2200; la inferencia con el adaptador deberia situarse en el mismo orden (2-3 GB en fp16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una Nvidia Quadro P2200.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien en CPU con llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor), vLLM o TGI tras fusionar el adaptador con el modelo base, y llama.cpp/Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo tardo 1714 segundos en una Quadro P2200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mawbt-qwen05b-agnews | 0,5B + 1,08M adaptador | no disponible | LoRA para clasificacion AG News | no disponible | Hugging Face |
| Qwen2.5-0.5B (base) | 0,5B | no disponible | LLM generalista | no disponible | Hugging Face |
| Clasificador SetFit sobre AG News | no disponible | no aplica | Embeddings + cabeza de clasificacion | no disponible | Hugging Face |
| DistilBERT fine-tuned en AG News | aproximadamente 66M | 512 tokens | Transformer encoder para clasificacion | no disponible | Hugging Face |

La comparativa con alternativas concretas no esta documentada en la model card; los modelos listados son referencias genericas de la misma categoria y sus datos no provienen de la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 2000 filas y 1000 pasos sobre un modelo de 0,5B: es un experimento pequeno y reproducible, no un clasificador de produccion.
- AG News es un benchmark reducido; los titulares reales son mas ruidosos (temas mixtos, teletipos, otros idiomas, clickbait) y se espera degradacion fuera de dominio.
- Entrenamiento exclusivamente en ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir una palabra que no sea una de las cuatro categorias si el prompt se desvia del formato de entrenamiento; conviene validar la salida.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor o la licencia del modelo base Qwen2.5-0.5B.
- Sesgos: no documentados; hereda los sesgos del corpus AG News y del modelo base.
- El adaptador no redistribuye los pesos del modelo base; es necesario descargar Qwen2.5-0.5B por separado.
- La salida de una sola palabra exige un postprocesado cuidadoso (division por espacios, minusculas) para evitar falsos negativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-agnews
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset setfit/ag_news: https://huggingface.co/datasets/setfit/ag_news
- Repositorio MawbT (scripts y logs en `work/lora5/`): no disponible como URL publica en la informacion proporcionada
