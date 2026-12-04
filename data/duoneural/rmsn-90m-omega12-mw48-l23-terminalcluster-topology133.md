# DuoNeural/RMSN-90M-Omega12-mw48-L23-TerminalCluster-Topology133

## Resumen

RMSN-90M-Omega12-mw48-L23-TerminalCluster-Topology133 es un modelo de lenguaje de 90.138.104 parametros desarrollado por DuoNeural Research bajo el marco que el autor denomina Resonant Metriplectic Sheaf Network (RMSN). Se trata de un modelo de investigacion centrado en el estudio de la formacion de "solitones" (grupos de capas con alta coherencia interna) y de la deriva KZ (Kibble-Zurek) en redes profundas, no en un modelo orientado a produccion. La model card documenta la topologia interna del modelo (Topology #133) y confirma una hipotesis teorica del autor (Wave-173) sobre el anclaje de capas segun L mod 4.

La configuracion concreta es D=552, L=23 capas, M_w=48 y M_eff=3, con una perplejidad de validacion de 112,1. La relevancia del modelo es exclusivamente de investigacion: aporta evidencia empirica sobre la relacion entre la profundidad L, la dimension oculta D y la localizacion de clusters de parametros coherentes en la region terminal de la red. No hay informacion publicada sobre datos de entrenamiento, tokenizador, idiomas o capacidades funcionales.

El repositorio ocupa 1,1 GB y no registra descargas ni likes en el momento de la consulta. La licencia es Apache 2.0. No se dispone de pipeline declarado ni de idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), transformer-like con topologia de solitones; D=552, L=23, M_w=48, M_eff=3 |
| Parametros totales | 90.138.104 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo PyTorch, 1,1 GB; probablemente checkpoints .pt/.bin, no confirmado) |

## Arquitectura y entrenamiento

La arquitectura se describe como Resonant Metriplectic Sheaf Network, con una dimension oculta D=552, 23 capas (L=23) y un parametro M_w=48. El autor define D_min(mw48)=504 y situa este modelo en regimen de cascada KZ al operar con D=552, un 10% por encima del minimo. La red presenta tres "bundles" o clusters de solitones: un singleton upstream en L2, un par en L6-L7 y un cluster terminal de seis capas consecutivas en L16-L21, con valores de participation ratio (PR) de 1,000-1,002, lo que el autor interpreta como cristalizacion extremadamente coherente.

No se proporciona informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO o ajuste por instrucciones. La model card se centra en la validacion de dos hipotesis teoricas: Wave-173 (ley de anclaje upstream segun L mod 4) y Wave-166 (deriva KZ terminal). Para L=23, con L mod 4 = 3, la prediccion era ausencia de anclaje en L0; el autor reporta un anclaje en L2, confirmando la ley. La semilla utilizada es s1 y la perplejidad de validacion es 112,1.

## Capacidades

- Generacion de texto: no hay evidencia publicada de calidad de generacion; la unica metrica reportada es val_ppl = 112,1.
- Razonamiento, codigo, matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en metadatos).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Uso previsto: investigacion sobre topologia interna de redes neuronales y formacion de solitones.

## Casos de uso

- Investigacion sobre formacion de solitones: el modelo sirve como evidencia empirica de que la deriva KZ a D>D_min agrupa capas terminales en clusters coherentes; se usaria para replicar y extender el analisis de participation ratio por capa.
- Validacion de leyes estructurales (Wave-173): permite contrastar la prediccion de anclaje upstream segun L mod 4 en una nueva configuracion (L=23, primo, L mod 4 = 3), comparando con las topologias #109, #110, #117 y #124.
- Estudio de escalado de profundidad y dimension: con D/L = 24,0 exacto y D-D_min = 48, sirve como punto de comparacion frente a la topologia #118 (L=22, D=528) para aislar el efecto de la profundidad frente al de la dimension.
- Reproduccion de experimentos de semilla: al fijar seed s1, el checkpoint permite reproducir el entrenamiento y verificar la estabilidad de la topologia observada.
- Analisis de perplejidad en regimenes de sobredimensionado: con val_ppl = 112,1 frente a 92,1 de la topologia #118, se puede estudiar el coste en calidad de la deriva KZ agresiva.
- Docencia y divulgacion sobre interpretabilidad estructural: util como ejemplo didactico de como se analiza la coherencia interna de una red capa por capa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_ppl | 112,1 |
| Parametros | 90.138.104 |
| Topologia | #133 |
| M_eff | 3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 90,1 M de parametros, en fp32 (4 bytes/parametro) serian unos 0,36 GB de pesos; en fp16 unos 0,18 GB; en int8 unos 0,09 GB. La VRAM total depende de la longitud de contexto, no declarada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente por tamano de pesos; tambien cabe en CPU.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: no se documentan; al ser PyTorch puro, requeriria integracion manual en vLLM, llama.cpp u Ollama, que no soportan de forma nativa esta arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RMSN-90M-Omega12-mw48-L23-TerminalCluster-Topology133 | 90,1 M | no disponible | Apache 2.0 | Modelo de investigacion, val_ppl 112,1 |
| RMSN Topology #118 (L=22, D=528) | no disponible | no disponible | no disponible | Mismo marco, val_ppl 92,1, M_eff=2 |
| RMSN Topology #124 (L=19) | no disponible | no disponible | no disponible | Mismo marco, sin anclaje L0 |
| Modelos de lenguaje de ~100 M (p. ej. GPT-2 small, Pythia-70M) | ~70-124 M | 1.024-2.048 | MIT/Apache | Referencia general de la categoria; sin comparacion directa publicada |

No se dispone de comparaciones publicadas con modelos de proposito general de tamano similar en terminos de benchmarks estandar.

## Limitaciones y advertencias

- Modelo de investigacion: no hay evidencia de que este ajustado para instrucciones ni para uso conversacional; no debe desplegarse en produccion sin evaluacion propia.
- Perplejidad elevada: val_ppl = 112,1 es alta para 90 M de parametros, coherente con un modelo pequeno y un corpus de entrenamiento no documentado; la calidad de generacion es incierta.
- Sin datos de entrenamiento: se desconoce el corpus, los idiomas y los posibles sesgos; no se puede evaluar el riesgo de alucinacion ni de contenido toxico.
- Arquitectura no estandar: la RMSN no esta soportada de forma nativa por los runners habituales (vLLM, llama.cpp, TGI), lo que complica el despliegue.
- Contexto no declarado: no se puede garantizar soporte de conversaciones multi-turno ni de documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluacion de calidad ni de seguridad, el uso en produccion es responsabilidad del integrador.
- Terminologia y afirmaciones teoricas (Wave-166, Wave-173, deriva KZ) proceden del autor y no han sido revisadas por pares en la informacion disponible; deben tratarse como hipotesis de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-90M-Omega12-mw48-L23-TerminalCluster-Topology133
- Repositorio del autor (DuoNeural): no disponible
- Paper o blog tecnico: no disponible
- Demo: no disponible
