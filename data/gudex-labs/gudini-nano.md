# Gudex-Labs/Gudini-Nano

## Resumen

Gudini-Nano es un modelo de lenguaje publicado por Gudex-Labs en Hugging Face bajo licencia Apache 2.0. Segun los metadatos del repositorio, emplea la arquitectura etiquetada como `qwen3_5`, lo que sugiere una variante o derivado de la familia Qwen, y cuenta con 2.274.069.824 parametros totales (aproximadamente 2,27 mil millones) almacenados en formato safetensors, con un tamano de repositorio de 4,6 GB.

El modelo se distribuye sin pipeline declarado y sin idiomas explicitamente indicados en la informacion disponible, y la model card publicada es practicamente vacia: solo contiene la declaracion de licencia. Esto implica que no hay documentacion oficial sobre datos de entrenamiento, contexto, cuantizaciones soportadas ni capacidades verificadas.

Por su tamano, se situa en la categoria de modelos pequenos, aptos para inferencia en GPU de consumo, lo que lo hace relevante para experimentacion local y prototipado. No obstante, la ausencia de benchmarks, de model card detallada y de cualquier senal de adopcion (0 descargas, 0 likes en el momento de la consulta) obliga a tratar cualquier evaluacion de rendimiento como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tag del repositorio; detalles no disponibles) |
| Parametros totales | 2.274.069.824 (aprox. 2,27 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica informacion disponible sobre la arquitectura es el tag `qwen3_5` del repositorio, que apunta a una base de la familia Qwen en su variante 3.5, presumiblemente un transformer decoder-only. No se especifica numero de capas, dimension oculta, numero de cabezas de atencion, tipo de atencion (completa, lineal o hibrida) ni si incorpora componentes de mezcla de expertos.

Tampoco hay datos sobre el proceso de entrenamiento: no se indica el volumen de tokens, la composicion del corpus, la existencia de fases de ajuste supervisado, RLHF o DPO, ni tecnicas de optimizacion como decodificacion especulativa. La model card no aporta ninguna innovacion tecnica documentada. Cualquier afirmacion sobre el entrenamiento seria especulativa y no debe asumirse.

## Capacidades

- Generacion de texto: capacidad esperable por tratarse de un modelo de lenguaje, aunque no verificada en la informacion disponible.
- Razonamiento y matematicas: no disponible; no hay benchmarks ni descripcion que lo confirme.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: con 2,27 mil millones de parametros, el modelo puede cargarse en GPU de consumo para experimentar con pipelines de chat antes de comprometerse con modelos mayores; la licencia Apache 2.0 facilita este uso sin restricciones.
- Evaluacion comparativa interna: util como linea base pequena en pruebas A/B de calidad frente a otros modelos de tamano similar, siempre que se validen sus respuestas con un conjunto propio, dado que no hay benchmarks publicados.
- Fine-tuning especifico de dominio: su tamano reducido permite ajuste fino con LoRA o QLoRA en una sola GPU, por ejemplo para clasificacion de tickets o extraccion de entidades en un vertical concreto.
- Generacion de texto en entornos con recursos limitados: despliegue en estaciones de trabajo o servidores sin aceleradores de gama alta, aprovechando el formato safetensors para conversion a GGUF y ejecucion en CPU.
- Tareas de resumen y reescritura de documentos cortos: uso tipico de modelos de esta escala, condicionado a validar la calidad y la ventana de contexto real, que no esta documentada.
- Base para investigacion sobre arquitecturas Qwen: util para estudiar el comportamiento de variantes pequenas de la familia, comparando activaciones y salidas frente a los modelos oficiales de Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 4,5 GB solo para pesos (2,27 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,3-2,5 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1,2-1,5 GB para pesos.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas en FP16 y en tarjetas con 4 GB en cuantizacion de 4 bits, aunque estos calculos son estimaciones basadas en el numero de parametros y no en pruebas publicadas.
- Opciones de despliegue: al distribuirse en safetensors, es compatible con frameworks estandar como Transformers, vLLM o TGI tras verificar la configuracion; para llama.cpp u Ollama seria necesaria una conversion a GGUF no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gudini-Nano | 2,27 mil millones | no disponible | Apache 2.0 | Hugging Face, sin adopcion registrada |
| Qwen2.5-1.5B | 1,54 mil millones | 32.768 tokens (segun documentacion oficial de Qwen) | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-3B | 3,09 mil millones | 32.768 tokens (segun documentacion oficial de Qwen) | Qwen license | Hugging Face, ampliamente adoptado |
| Llama 3.2 1B | 1,24 mil millones | 128.000 tokens (segun documentacion oficial de Meta) | Llama 3.2 Community License | Hugging Face, ampliamente adoptado |

La comparativa se limita a parametros y licencia porque Gudini-Nano no publica contexto ni benchmarks; los datos de los modelos alternativos provienen de su documentacion oficial y no de una evaluacion conjunta.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni evaluaciones, lo que impide auditar el modelo.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no puede descartarse un comportamiento deficiente en tareas de facto.
- Ventana de contexto desconocida: no es posible planificar casos de uso con documentos largos sin medirla empiricamente.
- Idiomas no declarados: se desconoce si el modelo rinde correctamente en castellano u otros idiomas distintos del ingles.
- Adopcion nula en el momento de la consulta (0 descargas, 0 likes): no hay comunidad que haya validado su calidad ni reportado problemas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo en produccion.
- Fecha de creacion futura en los metadatos (2026-12-10): conviene verificar la autenticidad y procedencia del repositorio antes de integrarlo en cualquier sistema.

## Enlaces

- Hugging Face: https://huggingface.co/Gudex-Labs/Gudini-Nano
