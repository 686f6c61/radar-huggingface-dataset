# ayanbandyopadhyay/neuralese-swarms

## Resumen

Neuralese Swarms es un conjunto de checkpoints de traduccion entre familias de modelos, publicado por Ayan Bandyopadhyay como material de respaldo del articulo "Universal Neuralese: Cross-Family KV-Cache Communication for Multi-Agent LLM Swarms" (arXiv, anuncio pendiente). No es un modelo de lenguaje generativo, sino un conjunto de pequenos traductores (unos 18,5 millones de parametros cada uno) que aprenden a proyectar los estados ocultos de un modelo emisor sobre la cache KV de un modelo receptor de otra familia arquitectonica, de modo que varios LLM de distinto origen puedan intercambiar informacion latente en un enjambre multiagente sin pasar por texto intermedio.

El repositorio no incluye los pesos de los modelos base, que permanecen congelados: Qwen2.5-1.5B-Instruct, SmolLM2-1.7B-Instruct, TinyLlama-1.1B-Chat y OLMo-2-1B-Instruct. Los scripts del repositorio de codigo los descargan del Hub. El checkpoint principal, con K = 64 slots, es el usado en la mayoria de experimentos del articulo; tambien se publican variantes con K = 16 y K = 128, baselines especificos para TinyLlama y OLMo-2, y una version afinada en modo Words-Before-KV que, segun el autor, degrada la generacion.

La relevancia del trabajo esta en el protocolo de comunicacion: sustituye el texto como canal entre agentes por una proyeccion latente de la cache KV, lo que potencialmente reduce tokens y latencia en sistemas multiagente. La contrapartida declarada por el propio autor es que los traductores sirven para enrutamiento pero pierden demasiado detalle para recuperacion de informacion y sintesis de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor de cache KV entre familias (CrossFamilyKVTranslator) sobre modelos transformer congelados; rotaciones Procrustes en forma cerrada |
| Parametros totales | Aproximadamente 18,5 M por traductor (los modelos base, de 1B a 1,7B, no se incluyen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de los modelos base; no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen como state dicts de PyTorch en `torch.save`; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (diccionario de `torch.save` con la clave `translator`; archivos pickle) |

## Arquitectura y entrenamiento

El componente entrenado es un traductor que mapea estados ocultos de un modelo emisor a la cache KV de un modelo receptor de otra familia. Todos los modelos soportados tienen entre 1B y 1,7B parametros y comparten una anchura oculta de 2048, requisito explicito del autor. El diseno usa un numero fijo de slots latentes K (16, 64 o 128 segun el checkpoint) y complementa el modulo aprendido con rotaciones Procrustes calculadas en forma cerrada, que no se almacenan en el repositorio y se reajustan en los scripts en aproximadamente un minuto sin entrenamiento adicional.

El entrenamiento se articula en dos fases segun los scripts publicados: un preentrenamiento de traduccion KV (por ejemplo, `run_kv_pretrain_mbpp.py` para el caso SmolLM2 a Qwen2.5 con K = 16) y una destilacion con hub KV para las familias TinyLlama y OLMo-2 (`run_platos_key_kv_swarm.py`). Existe ademas un experimento de ajuste en modo Words-Before-KV durante 800 pasos que el articulo reporta como perjudicial para la generacion. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Traduccion de cache KV entre familias de modelos con anchura oculta 2048: SmolLM2-1.7B, Qwen2.5-1.5B, TinyLlama-1.1B y OLMo-2-1B.
- Comunicacion latente multiagente: permite que un agente emisor transmita informacion a un receptor sin serializar a texto.
- Enrutamiento entre agentes: el autor indica que los traductores funcionan para tareas de routing.
- Variantes por numero de slots (K = 16, 64, 128) para experimentar con el compromiso entre capacidad del canal y coste.
- Baselines especificos por familia (TinyLlama, OLMo-2) para comparar traduccion aprendida frente a destilacion con hub KV.
- No es un modelo de chat: no genera texto por si mismo ni soporta tool calling, agentes de razonamiento o capacidades multimodales de forma nativa.

## Casos de uso

- Investigacion en comunicacion latente multiagente: usar los checkpoints como base reproducible para experimentos que comparen intercambio de texto frente a intercambio de cache KV entre agentes, gracias a que el repositorio incluye scripts y resultados del articulo.
- Enrutamiento de consultas en un enjambre de modelos pequenos: desplegar un emisor SmolLM2 o Qwen2.5 que transmita su estado latente a un receptor de otra familia para decidir que agente atiende una peticion, aprovechando que el traductor conserva informacion suficiente para routing.
- Reproduccion de resultados academicos: colocar los ficheros en `checkpoints/` y ejecutar `scripts/run_wbk_scale_and_timing.py` u otras evaluaciones del repositorio para verificar las cifras del articulo.
- Estudio de ablaciones de capacidad de canal: comparar K = 16, 64 y 128 con el mismo pipeline para medir cuanto detalle se pierde al comprimir la comunicacion.
- Analisis de interoperabilidad entre familias: evaluar si un modelo TinyLlama u OLMo-2 puede actuar como emisor hacia receptores de otras familias usando los baselines `k64_families/`.
- Docencia y prototipado de sistemas multiagente: al ser checkpoints pequenos (0,4 GB en total) y con licencia MIT, sirven para montar demos de comunicacion latente en entornos academicos sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo y al repositorio de codigo para las cifras, pero no incluye tablas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los traductores suman aproximadamente 18,5 M de parametros cada uno; el coste dominante es el de los modelos base de 1B a 1,7B que se mantienen congelados.
- GPU recomendadas: no especificadas. Por el tamano de los modelos base, una GPU consumer con 8-16 GB de VRAM deberia ser suficiente para ejecutar un par emisor-receptor en precision reducida, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: previsiblemente si, dado que los modelos base son de 1B a 1,7B y los traductores son pequenos; sin cifras oficiales.
- Opciones de despliegue: el flujo documentado es PyTorch con los scripts del repositorio (`pip install -r requirements.txt`, descarga con `hf download` y ejecucion de scripts como `run_wbk_scale_and_timing.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuralese Swarms (este) | ~18,5 M por traductor | No disponible | Traduccion de cache KV entre familias | MIT | Hugging Face, 0 descargas |
| Modelos base incluidos (SmolLM2-1.7B, Qwen2.5-1.5B, TinyLlama-1.1B, OLMo-2-1B) | 1B-1,7B | No disponible en esta ficha | LLM generativos congelados | Segun cada modelo | Hugging Face |
| Otros traductores de cache KV entre modelos | No disponible | No disponible | Comunicacion latente | No disponible | No disponible en la informacion |

No se dispone de informacion sobre alternativas directas de traduccion de cache KV entre familias con las que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no debe evaluarse como un LLM.
- El autor declara que los traductores funcionan para enrutamiento pero pierden demasiado detalle para recuperacion de informacion y sintesis de codigo.
- Requisito estricto de anchura oculta compartida de 2048 entre emisor y receptor; no sirve para modelos con otras dimensiones sin reentrenamiento.
- Solo cubre modelos de 1B a 1,7B; no hay evidencia de generalizacion a modelos mayores.
- Los checkpoints son ficheros pickle (`torch.save`): deben cargarse unicamente desde fuentes de confianza, como advierte el propio autor.
- Las rotaciones Procrustes no se distribuyen; hay que reajustarlas con los scripts antes de reproducir experimentos.
- Sin descargas ni likes en el momento de la consulta y con articulo aun pendiente de anuncio en arXiv: madurez y validacion externa limitadas.
- Licencia MIT, permisiva para uso comercial, pero sin garantias ni soporte del autor.
- No se documentan sesgos, comportamiento multilingue ni riesgos de alucinacion, al no ser un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayanbandyopadhyay/neuralese-swarms
- Repositorio de codigo y experimentos: https://github.com/Ayan-Bandyopadhyay/neuralese-swarms
- Articulo: "Universal Neuralese: Cross-Family KV-Cache Communication for Multi-Agent LLM Swarms" (Ayan Bandyopadhyay; arXiv, anuncio pendiente; sin enlace disponible)
- Modelo base SmolLM2-1.7B-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base TinyLlama-1.1B-Chat: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Modelo base OLMo-2-1B-Instruct: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
