# enricocaliolo/tcc-verificacao-ncm-qwen3-4b-hibrido

## Resumen

El modelo `tcc-verificacao-ncm-qwen3-4b-hibrido` es un adaptador LoRA (entrenado con QLoRA segun el nombre interno) publicado por el usuario enricocaliolo sobre el modelo base Qwen/Qwen3-4B. Se trata de un fine-tuning supervisado (SFT) realizado con la libreria TRL, empaquetado en formato PEFT sobre safetensors, con un tamano de repositorio de 0,6 GB que corresponde exclusivamente a los pesos del adaptador, no al modelo completo.

El nombre del modelo ("tcc-verificacao-ncm") sugiere un uso orientado a la verificacion de NCM (Nomenclatura Comun del Mercosur), es decir, tareas de clasificacion o validacion de codigos arancelarios, aunque la model card no documenta explicitamente el dataset, el dominio ni el objetivo del entrenamiento. La model card es practicamente la plantilla automatica generada por TRL, sin secciones de datos, evaluacion ni limitaciones.

Por su naturaleza de adaptador sobre Qwen3-4B, hereda la arquitectura transformer densa y la ventana de contexto del modelo base, pero anade una capa de especializacion que puede degradar capacidades generales si el dataset de SFT fue muy estrecho. Es relevante para quien necesite un punto de partida especializado en dominio aduanero o de verificacion, siempre que asuma la falta de documentacion y de evaluacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | no disponible (adaptador de 0,6 GB; el modelo base Qwen3-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el entrenamiento fue QLoRA segun el nombre) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft (compatible con transformers y TRL) |
| Modelo base | Qwen/Qwen3-4B |
| Framework de entrenamiento | TRL 1.9.2, PEFT 0.20.0, Transformers 5.14.1, PyTorch 2.5.1 |
| Metodo de entrenamiento | SFT (supervised fine-tuning) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-4B, un transformer denso de 4.000 millones de parametros. El adaptador se entreno mediante SFT con TRL, segun la model card, y el nombre del repositorio indica que se uso QLoRA (cuantizacion de 4 bits durante el entrenamiento). No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO posteriores. Tampoco se especifican los hiperparametros del LoRA (rango, alpha, modulos objetivo).

La unica innovacion tecnica reseñable es el uso de la pila moderna de TRL/PEFT/Transformers, que permite cargar el adaptador sobre el modelo base sin duplicar pesos. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones. El nombre "hibrido" en el identificador no se explica en la model card y no debe interpretarse como una arquitectura hibrida (SSM/transformer) sin confirmacion.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B.
- Especializacion probable en verificacion de NCM (codigos arancelarios), inferida del nombre del repositorio, no confirmada en la model card.
- Soporte de tool calling y function calling: no documentado para el adaptador; depende de si el SFT preservo estas capacidades del modelo base.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades multilingues: no documentadas.
- Modo thinking: no documentado; Qwen3-4B base lo soporta, pero el adaptador puede haberlo alterado.
- Vision y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Verificacion de codigos NCM en pipelines aduaneros: el adaptador podria usarse para validar o sugerir codigos arancelarios a partir de descripciones de productos, si el SFT se realizo con datos de ese dominio. Requiere validacion humana por la ausencia de evaluacion publica.
- Asistente interno de clasificacion arancelaria: integrado en una herramienta de back-office para que operadores contrasten descripciones de mercancias contra la nomenclatura, con el modelo como primer filtro y revision posterior.
- Generacion de borradores de dictamenes o fichas tecnicas: el modelo puede redactar textos preliminares sobre clasificacion, siempre que se revise la exactitud normativa.
- Prototipado rapido de un clasificador de dominio: al ser un adaptador pequeno (0,6 GB), permite experimentar con bajo coste de almacenamiento y despliegue sobre el modelo base.
- Fine-tuning iterativo: sirve como punto de partida para nuevos ciclos de SFT si el equipo dispone de mas datos etiquetados de NCM.
- Evaluacion comparativa de adaptadores: util en investigacion para medir como un SFT estrecho afecta a las capacidades generales de Qwen3-4B.
- Despliegue en entornos con GPU consumer: al combinarse con el modelo base cuantizado, puede ejecutarse en una unica GPU de gama media para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador solo ocupa 0,6 GB, pero requiere cargar Qwen3-4B completo. En fp16, aproximadamente 8-9 GB; en cuantizacion de 4 bits (GGUF o bitsandbytes), en torno a 3-4 GB.
- GPU recomendadas: A100 o H100 para produccion con throughput alto; RTX 4090 o RTX 3090 para inferencia en fp16; RTX 3060/4060 Ti (12-16 GB) para cuantizacion 4-bit.
- Cabe en GPU consumer: si, con cuantizacion 4-bit en GPUs de 6-8 GB o superiores.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (requiere fusionar el adaptador o usar soporte LoRA), llama.cpp/Ollama (tras fusionar y convertir a GGUF), TGI con soporte de adaptadores.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tcc-verificacao-ncm-qwen3-4b-hibrido | 4B (base) + adaptador | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador de dominio sin evaluacion publica |
| Qwen/Qwen3-4B | 4B | no disponible en la informacion | no disponible en la informacion | Hugging Face, ampliamente usado | Modelo base generalista, con benchmarks publicados por el autor |
| Adaptadores LoRA comunitarios sobre Qwen3-4B | 4B (base) + adaptador | heredado del base | variable | Hugging Face | Calidad y documentacion muy heterogeneas |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, el objetivo y la evaluacion: no es posible verificar la calidad ni la utilidad real del adaptador.
- Riesgo elevado de sobreajuste al dominio si el SFT uso un corpus pequeno; puede degradar capacidades generales del modelo base.
- Riesgo de alucinacion en codigos arancelarios: cualquier sugerencia de NCM debe validarse contra la normativa vigente.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y verificar la licencia del modelo base Qwen3-4B.
- Idiomas no declarados: se desconoce si el adaptador conserva el multilingüismo del base.
- Cero descargas y cero likes: sin senales de validacion por parte de la comunidad.
- El termino "hibrido" del nombre no esta explicado y no debe interpretarse como arquitectura hibrida.
- Fecha de creacion futura (2026-12-05) en los metadatos: posible error de marcado temporal, conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/enricocaliolo/tcc-verificacao-ncm-qwen3-4b-hibrido
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Libreria TRL: https://github.com/huggingface/trl
- Libreria PEFT: https://github.com/huggingface/peft
