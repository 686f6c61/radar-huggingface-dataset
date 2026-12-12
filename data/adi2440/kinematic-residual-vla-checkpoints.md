# adi2440/kinematic-residual-vla-checkpoints

## Resumen

Kinematic Residual VLA Checkpoints es una colección de checkpoints de investigación para modelos de visión-lenguaje-acción (VLA) orientados a robótica, publicada por el usuario adi2440. No se trata de un modelo único, sino de un repositorio que agrupa pesos entrenados y ajustados sobre varias arquitecturas base: DynamicVLA/DOM, DOM con condicionamiento de velocidad, KRV100, SmolVLA, VLASH y π0.5, incluyendo variantes con la técnica de "residual cinemático" (KR) y sus correspondientes líneas base para comparaciones emparejadas.

El repositorio está pensado para evaluar y continuar el ajuste fino de estos modelos en tareas de manipulación robótica, con un enfoque en flow matching para la generación de acciones. La contribución principal es la disponibilidad de múltiples snapshots de entrenamiento con procedencia detallada (número de épocas, updates, splits de datos), lo que facilita reproducir comparativas entre variantes con y sin residual cinemático.

El tamaño del repositorio es de 410,1 GB, lo que refleja la acumulación de decenas de checkpoints. La información pública disponible no detalla la arquitectura interna de cada variante ni los hiperparámetros de entrenamiento más allá de los contadores de updates y épocas, por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con flow matching; variantes sobre DynamicVLA/DOM, SmolVLA, VLASH y π0.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other (mixed-upstream-licenses) |
| Formato de pesos | safetensors, pytorch |

## Arquitectura y entrenamiento

Los checkpoints se construyen sobre arquitecturas VLA que combinan un codificador visual, un modelo de lenguaje y un cabezal de acciones. La técnica de flow matching se emplea para generar trayectorias de acción continuas, y la variante "kinematic residual" (KR) introduce un término residual de cinemática sobre el modelo base. Las líneas base incluidas (DOM, SmolVLA, VLASH, π0.5) permiten comparaciones emparejadas con las variantes KR.

El entrenamiento se organiza en varios regímenes de datos: `full` (KRV100, con 203.151 episodios de entrenamiento auditados), `large-audited-197198` (DOMV, con 197.198 episodios retenidos, el 97,066% de los publicados), `20k-fresh` (ajuste sobre un split común de 20.000 episodios partiendo de pesos preentrenados), `20k-continuation` (snapshots continuados sobre el split de 20k conservando la exposición previa en la procedencia) y `mixed-full-then-20k` (ejecuciones que cambiaron de datos completos al split reducido). Los contadores de updates se consideran la referencia autoritativa para determinar el progreso real del entrenamiento. No se detallan en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural (visión-lenguaje-acción).
- Flow matching para producir trayectorias de acción continuas.
- Condicionamiento de velocidad en la variante DOMV.
- Residual cinemático (KR) como mecanismo de corrección sobre el modelo base.
- Evaluación comparativa mediante variantes "gate", que son configuraciones de evaluación y no pesos entrenados distintos.
- Continuación de ajuste fino desde los checkpoints publicados.
- Soporte multilingüe limitado al inglés (`en`).
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en manipulación robótica: los checkpoints permiten reproducir experimentos de VLA con y sin residual cinemático sobre splits de datos controlados, comparando el efecto de la técnica KR frente a las líneas base.
- Ajuste fino continuado: un equipo puede partir de un checkpoint concreto (por ejemplo, `checkpoints/full/krv100/epoch-003-u000196707`) y continuar el entrenamiento sobre su propio dataset, aprovechando la procedencia documentada para saber qué datos vio el modelo.
- Comparativas emparejadas de arquitecturas: al incluir DOM, SmolVLA, VLASH y π0.5 con y sin KR, el repositorio sirve para aislar el efecto de la variante sobre una misma base de datos.
- Evaluación de políticas de acción en simulación: los checkpoints pueden cargarse en entornos de simulación robótica para medir tasas de éxito en tareas de alcance y agarre.
- Auditoría de splits de datos: los regímenes `full`, `large-audited-197198` y `20k-fresh` permiten estudiar cómo afecta el tamaño y la composición del dataset al rendimiento final.
- Reproducibilidad de resultados: los contadores de updates y las épocas completadas permiten reconstruir exactamente el estado de entrenamiento de cada snapshot para verificar publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño de parámetros de cada variante no se documenta).
- GPU recomendadas: no disponible; dado el carácter de investigación y el tamaño del repositorio (410,1 GB), se requiere almacenamiento amplio y probablemente GPU de datacenter para el ajuste fino.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es PyTorch y los pesos están en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kinematic Residual VLA Checkpoints | no disponible | no disponible | other (mixed-upstream-licenses) | Hugging Face, 410,1 GB |
| hzxie/dynamic-vla-DOM (base) | no disponible | no disponible | no disponible | Hugging Face |
| lerobot/pi05_base (base) | no disponible | no disponible | no disponible | Hugging Face |
| lerobot/smolvla_base (base) | no disponible | no disponible | no disponible | Hugging Face |

La comparación se limita a los modelos base declarados, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Repositorio de investigación: los checkpoints no están presentados como modelos listos para producción y muchos snapshots están incompletos (épocas parciales).
- Procedencia heterogénea: los distintos regímenes de datos (`full`, `large-audited-197198`, `20k-fresh`, `mixed-full-then-20k`) no son directamente comparables entre sí; el propio autor advierte que no comparten el mismo split.
- Licencia mixta: la licencia es "other" con nombre "mixed-upstream-licenses", lo que implica que las condiciones de uso comercial dependen de las licencias de los modelos base (DynamicVLA/DOM, π0.5, SmolVLA, VLASH) y deben revisarse en el archivo NOTICES.md antes de cualquier uso comercial.
- Idioma: solo se declara inglés, lo que limita su uso con instrucciones en castellano u otros idiomas.
- Riesgo de alucinación y sesgos: no documentado en la información disponible, pero aplicable como modelo de lenguaje integrado en un VLA.
- Estado de subida: el índice del repositorio lista la release completa prevista, pero un checkpoint solo está disponible cuando todos los archivos de `files.json` aparecen en el repositorio; deben verificarse antes de usarlos.
- Sin métricas publicadas: la ausencia de benchmarks impide evaluar su rendimiento frente a alternativas sin ejecutar experimentos propios.

## Enlaces

- Hugging Face: https://huggingface.co/adi2440/kinematic-residual-vla-checkpoints
- Modelo base DynamicVLA/DOM: https://huggingface.co/hzxie/dynamic-vla-DOM
- Modelo base π0.5: https://huggingface.co/lerobot/pi05_base
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Aviso de licencias: https://huggingface.co/adi2440/kinematic-residual-vla-checkpoints/blob/main/licenses/NOTICES.md
