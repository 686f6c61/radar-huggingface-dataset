# nekonode/NekoLM-300M-V3-Looped

## Resumen

NekoLM-300M-V3-Looped es una variante experimental del modelo denso bilingue (ruso e ingles) NekoLM-300M-V3, desarrollada por el autor independiente nekonode. Se trata de un transformer denso de aproximadamente 306 millones de parametros entrenado desde cero, cuyo rasgo distintivo es la reutilizacion de bloques intermedios del transformer a traves de multiples pasadas recurrentes, una tecnica conocida como looped transformer. El objetivo es intercambiar computo adicional en inferencia por una mayor profundidad de razonamiento sin incrementar el numero de parametros.

El modelo forma parte de una familia mas amplia (NekoLM-300M-V3) que incluye variantes Base, Instruct, Thinking, Looped y Vision, y convive con una generacion posterior, NekoLM-1B-V4-Omni, de arquitectura MoE y capacidades multimodales. Este checkpoint concreto es un experimento de investigacion orientado a explorar como se comportan los modelos pequenos en pretraining base, SFT, trazas de razonamiento y capas recurrentes.

Es relevante ahora por su caracter abierto (licencia Apache 2.0), su bajo coste de ejecucion y su interes didactico: permite estudiar tecnicas de recurrencia en transformers sobre hardware de consumo. El autor advierte explicitamente de que no esta pensado para sustituir a asistentes de produccion de 7B o mas parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con variante looped (reutilizacion de bloques intermedios en pasadas recurrentes), codigo personalizado (`modeling_nekolm_loop.py`) |
| Parametros totales | 306.535.424 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF para esta variante) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 306M de parametros entrenado desde cero. Su innovacion principal es la recurrencia: en lugar de apilar mas capas, reutiliza los bloques intermedios del transformer en varias pasadas recurrentes, de modo que el mismo conjunto de pesos se aplica repetidamente. Esto permite aumentar la profundidad efectiva del calculo (y potencialmente la capacidad de razonamiento) a cambio de mas computo en inferencia, sin anadir parametros. La implementacion vive en un fichero de modelado propio (`modeling_nekolm_loop.py`), por lo que es obligatorio cargar el modelo con `trust_remote_code=True`.

El entrenamiento se realizo con un presupuesto de computo de tipo hobby/indie, segun indica el autor. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La familia a la que pertenece incluye checkpoints base, instruct y thinking, lo que sugiere que esta variante looped se construye sobre el linaje del modelo base, pero no se especifica el procedimiento exacto de ajuste para este checkpoint.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Razonamiento basico y respuesta a instrucciones mediante plantilla de chat (`apply_chat_template`).
- Exploracion de razonamiento recursivo gracias a las capas looped, que permiten mas pasadas de computo sobre los mismos bloques.
- Capacidad multilingue limitada a ruso e ingles.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso estructurado.
- No se documenta modo thinking nativo en este checkpoint (existe una variante Thinking separada en la familia).
- No dispone de vision ni audio (existe una variante Vision separada y un modelo V4 Omni posterior).

## Casos de uso

- Experimentacion academica con transformers recurrentes: el modelo sirve para estudiar como afecta la reutilizacion de bloques a la calidad de generacion frente a un transformer denso equivalente, ya que expone el mecanismo looped en codigo abierto.
- Prototipado local de asistentes conversacionales en ruso e ingles: con 306M de parametros cabe en GPU de consumo y permite iterar rapidamente sobre prompts y plantillas de chat sin coste de API.
- Educacion y divulgacion: util para demostrar el ciclo completo de un modelo from-scratch (pretraining, SFT, plantilla de chat) en un entorno reproducible y de bajo coste.
- Pruebas de integracion de codigo personalizado en Transformers: sirve como banco de pruebas para validar flujos con `trust_remote_code=True` y modelado propio antes de llevarlos a modelos mayores.
- Generacion de texto de baja latencia en dispositivos modestos: su tamano permite despliegues en entornos con VRAM limitada donde un 7B no cabria.
- Investigacion sobre el equilibrio computo/parametros: permite medir el coste en latencia de anadir pasadas recurrentes frente a aumentar el numero de capas.
- Base para fine-tuning experimental: al ser Apache 2.0 y pequeno, es un punto de partida asequible para adaptar a dominios concretos en ruso o ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,6 GB solo para pesos (306M x 2 bytes), mas overhead de activaciones y cache KV; en la practica un entorno de 2-4 GB es suficiente.
- En cuantizacion de 8 bits o 4 bits el modelo quedaria por debajo de 0,5 GB de pesos, aunque no se documentan ficheros GGUF para esta variante looped.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien tarjetas de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia lenta.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la via documentada. Al requerir codigo de modelado personalizado, el soporte en vLLM, llama.cpp, Ollama o TGI no esta garantizado ni documentado.
- Latencia y throughput estimados: no disponibles. Las pasadas recurrentes anaden coste de computo respecto a un denso equivalente del mismo tamano, por lo que la latencia sera superior a la de un transformer denso de 300M convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| NekoLM-300M-V3-Looped | 306M | No disponible | Denso looped | Apache 2.0 | Experimental, bilingue ru/en, requiere codigo propio |
| NekoLM-300M-V3-Instruct | ~300M | No disponible | Denso | Apache 2.0 | Variante instruct de la misma familia, con GGUF disponible |
| NekoLM-300M-V3-Thinking | ~300M | No disponible | Denso | Apache 2.0 | Variante orientada a trazas de razonamiento, con GGUF |
| NekoLM-1B-V4-Omni-Instruct | ~1B (MoE) | No disponible | MoE multimodal | No disponible en la informacion | Generacion posterior con vision y audio |

La comparacion con modelos de otras familias (por ejemplo, pequenos modelos densos de 300M-500M de otros autores) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo entrenado con presupuesto indie/hobby: cometera errores factuales y tendra dificultades con codigo complejo y cadenas de razonamiento largas, tal como advierte el propio autor.
- Riesgo elevado de alucinacion por su tamano reducido y su limitado volumen de entrenamiento.
- Cobertura idiomatica restringida a ruso e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera pobre.
- Longitud de contexto no documentada; no debe asumirse una ventana larga.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo de modelado del autor; conviene auditar `modeling_nekolm_loop.py` antes de usarlo en entornos sensibles.
- No es adecuado como sustituto de asistentes de produccion de 7B o mas parametros.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la calidad y fiabilidad del modelo no estan garantizadas para produccion.
- Sin soporte documentado de tool calling, agentes ni despliegue en motores de inferencia de alto rendimiento, lo que limita su integracion en pipelines automatizados.
- Las pasadas recurrentes incrementan el coste de inferencia respecto a un denso del mismo tamano, sin que se hayan publicado mediciones de la mejora obtenida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nekonode/NekoLM-300M-V3-Looped
- NekoLM-300M-V3-Base: https://huggingface.co/nekonode/NekoLM-300M-V3-Base
- NekoLM-300M-V3-Instruct: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct
- NekoLM-300M-V3-Instruct-GGUF: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct-GGUF
- NekoLM-300M-V3-Thinking: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking
- NekoLM-300M-V3-Thinking-GGUF: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking-GGUF
- NekoLM-300M-V3-Vision: https://huggingface.co/nekonode/NekoLM-300M-V3-Vision
- NekoLM-1B-V4-Omni-Instruct: https://huggingface.co/nekonode/NekoLM-1B-V4-Omni-Instruct
