# ambitionmagician/packminer-super-smollm3-3b-lora

## Resumen

PackMiner SUPER es un adaptador LoRA (rango 32, aproximadamente 242 MB) entrenado sobre el modelo base SmolLM3-3B de Hugging Face, desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research). Su proposito es actuar como clasificador de primera pasada de licencias dentro de pipelines de curacion de datasets: recibe un registro de fuente y emite un veredicto entre ALLOW, INHOUSE_ONLY o REJECT antes de que el material entre en un pack de entrenamiento.

El adaptador se distribuye como demo gratuita en Hugging Face, mientras que el kit completo (adaptador, configuracion, tokenizer, script de ejecucion, ejemplos y receipt) se comercializa por 29 dolares en Gumroad. El modelo base SmolLM3-3B aporta la ventana de contexto y las capacidades de generacion de texto sobre las que se aplica el ajuste fino.

La relevancia actual radica en que la contaminacion de licencias en datasets de entrenamiento es un riesgo legal y comercial creciente para equipos pequenos que construyen modelos o kits vendibles a partir de fuentes mixtas. PackMiner SUPER propone automatizar esa separacion previa al entrenamiento. No obstante, el propio autor advierte que el repositorio gratuito tiene el archivo de pesos del adaptador pendiente de subida a fecha de 14 de diciembre de 2026, y que la herramienta es un clasificador, no un asesor legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre SmolLM3-3B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA r32 de ~242 MB; base SmolLM3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base SmolLM3-3B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Adaptador PEFT/LoRA (safetensors presumible, no confirmado); base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 (r32) aplicado sobre SmolLM3-3B, un transformer decoder-only de 3.000 millones de parametros de Hugging Face. El adaptador pesa aproximadamente 242 MB y se carga con las librerias `transformers`, `peft` y `torch`. El modelo base se descarga de Hugging Face en la primera ejecucion (unos 6 GB) y despues puede ejecutarse completamente offline.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un "sealed exam" de 300 elementos held-out nunca vistos durante el entrenamiento, lo que sugiere una evaluacion controlada, pero no se detalla el procedimiento de entrenamiento mas alla del ajuste LoRA.

## Capacidades

- Clasificacion de registros de fuente en tres categorias de licencia: ALLOW, INHOUSE_ONLY y REJECT.
- Generacion de texto en el dominio especifico de analisis de licencias y curacion de datasets.
- Evaluacion de primera pasada para separar material comercial, de uso interno y prohibido antes del entrenamiento.
- Ejecucion offline tras la descarga inicial del modelo base.
- Capacidades generales heredadas de SmolLM3-3B (generacion de texto), aunque el ajuste LoRA esta orientado a la tarea de clasificacion de licencias.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Curacion de datasets de entrenamiento: el modelo recibe cada registro de fuente y emite un veredicto ALLOW, INHOUSE_ONLY o REJECT, permitiendo separar material comercial, de uso interno y prohibido antes de que entre en un pack de entrenamiento.
- Construccion de kits de modelos vendibles: equipos pequenos que comercializan modelos o adaptadores pueden usar el clasificador como filtro previo para evitar incorporar material sin licencia a un producto.
- Auditoria de fuentes mixtas: al combinar fuentes de origenes diversos, el adaptador actua como primera pasada de triaje que reduce el volumen de revision manual antes de una verificacion legal.
- Pipelines de CI/CD de datos: el adaptador puede integrarse como paso automatizado en un flujo de ingestion que rechace registros con licencias incompatibles antes de la fase de entrenamiento.
- Prototipado de sistemas de compliance de datos: el modelo sirve como componente inicial en una arquitectura de gobernanza de datos que luego escala a revision humana o asesoria legal.
- Investigacion sobre clasificacion de licencias: el receipt con F1 de 0,8833 y precision de veredicto de 1,000 en 300 elementos held-out permite reproducir y comparar el enfoque en entornos academicos.
- Filtrado de material no comercial en proyectos internos: el veredicto INHOUSE_ONLY permite conservar material valido para uso interno sin exponerlo a distribucion comercial.

## Benchmarks y rendimiento

| Metrica | Base (SmolLM3-3B) | PackMiner SUPER (LoRA) | Ganancia |
|---|---|---|---|
| F1 (sealed exam, 300 items held-out) | 0,0716 | 0,8833 | +0,8117 |
| Precision de veredicto de licencia | No disponible | 1,000 (60/60 ALLOW, 60/60 INHOUSE_ONLY, 60/60 REJECT) | No disponible |

Los datos provienen del "receipt" del autor sobre un examen sellado de 300 elementos nunca vistos durante el entrenamiento. El autor advierte que estos resultados prueban un rendimiento fuerte en la distribucion de la tarea para la que se entreno el especialista, no inteligencia general ni rendimiento en formatos no relacionados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador LoRA ocupa unos 242 MB y el modelo base SmolLM3-3B descarga unos 6 GB, por lo que se requiere espacio suficiente para cargar el base (en cuantizacion FP16/BF16 serian del orden de 6 GB de pesos, mas overhead de inferencia).
- GPU recomendadas: no se especifican modelos concretos; el autor indica que se recomienda una GPU y que CPU funciona lentamente.
- Cabe en GPU de consumo: no confirmado, pero un modelo de 3B en cuantizacion baja es compatible con GPUs de consumo con suficiente VRAM; no se aportan datos especificos.
- Opciones de despliegue: `transformers` + `peft` + `torch` con el script de ejecucion incluido en el kit. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores de licencias sobre modelos de 3B) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El repositorio gratuito de Hugging Face tiene el archivo de pesos del adaptador pendiente de subida a fecha de 14 de diciembre de 2026; la model card y el receipt estan publicados, pero los pesos pueden no estar disponibles en el momento de la consulta.
- El receipt proviene de un examen sellado en la misma distribucion de tarea del entrenamiento; no garantiza rendimiento en formatos o dominios no relacionados.
- El autor advierte explicitamente que PackMiner SUPER es una herramienta de clasificacion, no un abogado: hay que verificar las salidas antes de confiar en ellas y obtener asesoria legal cualificada para decisiones de licencias de alto riesgo.
- Licencia no disponible en la informacion proporcionada, lo que impide confirmar si el uso comercial del adaptador esta permitido.
- Idiomas soportados no disponibles.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo de generacion de texto aplicado a clasificacion, las salidas deben validarse.
- El kit completo se distribuye de forma comercial (29 dolares en Gumroad); la demo gratuita es solo el adaptador y el receipt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ambitionmagician/packminer-super-smollm3-3b-lora
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kit completo en Gumroad: https://drbrentallenjensen.gumroad.com/l/ojeqx
