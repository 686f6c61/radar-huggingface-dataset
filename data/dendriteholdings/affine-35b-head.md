# dendriteholdings/Affine-35B-head

## Resumen

Affine-35B-head es un repositorio de checkpoints de pesos publicado por dendriteholdings que replica, byte a byte y con el acuerdo de Affine, los pesos de la "head" del modelo Affine (Bittensor subnet 120). Segun la model card, Ingot (subnet 97) cuantiza estos checkpoints y los utiliza para puntuar a sus mineros, de modo que el repositorio funciona como espejo de los pesos que se evaluan en ese subnet. El identificador y las etiquetas del Hub apuntan a una arquitectura `qwen4_moe`, es decir, un modelo de mezcla de expertos de la familia Qwen 4.

Los metadatos del Hub indican 56.823.261.843 parametros totales en los pesos y un tamano de repositorio de 113,7 GB, por lo que el nombre comercial "35B" no coincide con el numero de parametros almacenados. No se publican en la informacion disponible la licencia, los idiomas soportados, la longitud de contexto, los tipos de cuantizacion ni resultados de benchmarks. El interes actual del repositorio es operativo: sirve como referencia de versiones de pesos para el ecosistema Bittensor (subnets 120 y 97) mas que como una ficha de modelo lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (`qwen4_moe` segun etiquetas del Hub) |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible solo identifica la arquitectura a traves de la etiqueta `qwen4_moe` del Hub, que sugiere un transformer de mezcla de expertos de la familia Qwen 4. No se detallan el numero de capas, la dimension oculta, el numero de expertos, la tasa de activacion ni el mecanismo de enrutamiento. El recuento de parametros de los metadatos (mas de 56.000 millones) es sustancialmente mayor que el "35B" del nombre del repositorio, lo que puede deberse a pesos almacenados en precision extendida o a componentes adicionales; no hay informacion que lo aclare.

Tampoco se publica informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, etapas de ajuste (RLHF, DPO u otras) ni innovaciones tecnicas. La model card unicamente describe el proposito del repositorio: replicar cada commit de pesos de la head de Affine y publicar un `schedule.json` con los commits y el momento en que cada uno pasa a ser el modelo contra el que se puntua a los mineros de Ingot. Incluye ademas un directorio `tokenizer-compat/` con el tokenizador del modelo original, que Ingot usa para renderizar prompts.

## Capacidades

- Generacion de texto y procesamiento de lenguaje natural como modelo base de tipo MoE (inferido de la etiqueta `qwen4_moe`; no confirmado en la model card).
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.
- Verificacion de integridad de pesos para evaluacion de mineros: el repositorio replica los checkpoints byte a byte y publica un calendario de commits.

## Casos de uso

- Evaluacion de mineros en Bittensor: el repositorio proporciona los pesos exactos de la head de Affine que Ingot puntua, de modo que los operadores pueden cargar el checkpoint correspondiente a cada ventana temporal indicada en `schedule.json` y reproducir la evaluacion.
- Reproducibilidad de resultados de subnet: al fijar cada commit de pesos junto con su marca temporal, se puede reconstruir que modelo estaba activo en una fecha concreta y auditar decisions de scoring.
- Renderizado consistente de prompts: el directorio `tokenizer-compat/` permite aplicar exactamente el mismo tokenizador que usa Ingot, evitando discrepancias de plantilla entre entrenamiento y evaluacion.
- Cuantizacion y despliegue de checkpoints: los pesos en safetensors se pueden convertir a formatos cuantizados (por ejemplo GGUF o AWQ) para servir el modelo en infraestructura propia, siempre que la licencia lo permita.
- Investigacion sobre mezclas de expertos: el checkpoint permite inspeccionar el reparto de parametros y el comportamiento de enrutamiento de un MoE de gran tamano para estudios de eficiencia.
- Integracion en pipelines de inferencia autoalojada: con 113,7 GB de pesos, el modelo se puede servir en nodos con memoria agregada suficiente mediante motores de inferencia que soporten safetensors y arquitecturas MoE.
- Archivado y auditoria de versiones: el espejo conserva el historial de commits de pesos, util para trazabilidad de modelos en entornos descentralizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; como referencia, un repositorio de 113,7 GB en safetensors implica que la carga en precision nativa requiere al menos esa cantidad de memoria agregada (VRAM o RAM) mas el espacio de trabajo del contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; con 113,7 GB de pesos en precision nativa no cabe en una unica GPU de consumo, y requeriria cuantizacion o descarga a memoria del sistema.
- Opciones de despliegue: no se indican motores concretos; los pesos estan en safetensors, por lo que serian compatibles con frameworks que carguen ese formato y soporten la arquitectura `qwen4_moe`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta publicada en los metadatos ni en la model card; no se puede confirmar el uso comercial sin consultar a los titulares.
- Los idiomas soportados no estan documentados.
- No se especifica la longitud de contexto ni los parametros activos, datos criticos para planificar el despliegue.
- El nombre "35B" no coincide con el recuento de parametros de los metadatos del Hub (56.823.261.843), lo que exige verificar la configuracion real del checkpoint antes de dimensionar infraestructura.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- La model card esta orientada al flujo de evaluacion de subnets y no documenta el comportamiento del modelo como asistente; no debe asumirse que este ajustado para instrucciones.
- El repositorio incluye dos etiquetas de subnet distintas (Affine, subnet 120, e Ingot, subnet 97); hay que usar `schedule.json` para determinar que checkpoint corresponde a cada momento de evaluacion.
- El tamano del repositorio (113,7 GB) implica costes significativos de almacenamiento y transferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dendriteholdings/Affine-35B-head
- Sitio de Affine: https://affine.io
