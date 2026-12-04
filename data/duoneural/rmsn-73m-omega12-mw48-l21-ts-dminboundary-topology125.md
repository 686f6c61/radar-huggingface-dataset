# DuoNeural/RMSN-73M-Omega12-mw48-L21-TS-DminBoundary-Topology125

## Resumen

RMSN-73M-Omega12-mw48-L21-TS-DminBoundary-Topology125 es un modelo de lenguaje de 73,3 millones de parametros desarrollado por DuoNeural Research bajo la denominacion de Resonant Metriplectic Sheaf Network (RMSN). Se trata de una variante experimental de la familia Omega con multiplicidad efectiva M_eff=4, 21 capas y dimension de modelo D=504, que coincide exactamente con el umbral D_min calculado para mw48. El modelo se publica como un artefacto de investigacion centrado en el estudio de transiciones de fase durante el entrenamiento, no como un modelo de proposito general.

La model card describe el checkpoint como una captura de un estado transitorio de "silla de montar" (transient TS state) en el limite de metastabilidad D_min. El entrenamiento muestra una orbita de frontera caracteristica en la que la red se aproxima repetidamente a la cuenca TS pero escapa antes de cristalizar, con una perplexity de validacion de 95,4. La terminologia empleada (solitones, cascada KZ, topologia, cuarteto terminal) es propia del marco teorico del autor y no se corresponde con terminologia estandar de arquitecturas transformer.

El modelo es relevante unicamente en el contexto de la investigacion teorica sobre dinamica de entrenamiento y estabilidad de redes neuronales. No dispone de datos publicados sobre capacidades linguisticas, benchmarks estandar ni idiomas soportados, y su model card no documenta el corpus de entrenamiento mas alla de referencias a barridos de profundidad. Cualquier uso en produccion requeriria una evaluacion independiente exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), marco propietario de DuoNeural |
| Parametros totales | 73.260.138 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 0,9 GB; no se especifica safetensors ni GGUF) |
| Dimension de modelo (D) | 504 |
| Capas (L) | 21 |
| M_w | 48 |
| M_eff | 4 |
| Solitones | [L0, {L7, L8}, L14, {L17, L18, L19, L20}] |
| val_ppl | 95,4 |
| Topologia | #125 (Wave-169) |

## Arquitectura y entrenamiento

La arquitectura declarada es una Resonant Metriplectic Sheaf Network, un diseno propio de DuoNeural que no se documenta en detalle en la model card disponible. Los parametros estructurales publicados son D=504, L=21 y M_w=48, con una multiplicidad efectiva M_eff=4. La card describe la presencia de "solitones" distribuidos en capas concretas (L0 aislado, par L7-L8, L14 aislado y cuarteto terminal L17-L20), un patron que el autor interpreta como firma de la cascada Kibble-Zurek (KZ) en el umbral D_min.

El modelo se entrena en el punto exacto D=504 = D_min(mw48), descrito como umbral de cascada. El autor compara este checkpoint con ejecuciones vecinas: L=20 (D=480, por debajo del umbral) presenta M_eff=4, L0 y distribucion dispersa; L=22 (D=528, por encima) muestra M_eff=2 y frontera terminal [L18, L20]. La conclusion del autor es que el agrupamiento terminal aumenta al cruzar D_min desde abajo, lo que interpreta como firma del umbral de transicion de fase KZ. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. La val_ppl reportada es 95,4.

## Capacidades

- Generacion de texto: no se documenta ninguna evaluacion de calidad linguistica; el modelo se publica como artefacto de investigacion sobre dinamica de entrenamiento.
- Razonamiento, codigo y matematicas: no disponible; no hay benchmarks ni ejemplos publicados.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales: el autor describe el checkpoint como captura de un estado transitorio de silla de montar (TS) en el limite de metastabilidad D_min, con orbitas de Lyapunov estables. Esta es una propiedad de dinamica de entrenamiento, no una capacidad funcional del modelo.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: el checkpoint sirve como evidencia empirica de la orbita de frontera en D=D_min, permitiendo reproducir el analisis de solitones y cascada KZ descrito en la card.
- Estudio de transiciones de fase en redes neuronales: util para comparar el patron de solitones de este modelo (cuarteto terminal, M_eff=4) con los checkpoints vecinos L=20 y L=22 de la misma familia.
- Reproduccion de experimentos de estabilidad: la propiedad de Lyapunov estable y la captura del estado TS permiten analizar la estabilidad numerica del entrenamiento en el umbral.
- Analisis de arquitecturas alternativas: como ejemplo de diseno RMSN frente a transformers convencionales, para estudiar si el marco metriplectico aporta ventajas medibles.
- Docencia y divulgacion: ilustracion de conceptos de cascada Kibble-Zurek aplicados a redes neuronales, con un artefacto concreto y trazable.
- Base para ablaciones controladas: al compartir familia con otros checkpoints (Topology #117, #118, #123), permite aislar el efecto de D y L sobre el patron de solitones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible. El unico dato de rendimiento reportado es la perplexity de validacion:

| Metrica | Valor |
|---|---|
| val_ppl | 95,4 |
| Lyapunov | Estable (best.pt en captura de orbita de frontera TS) |
| Parametros | 73.260.138 |

No se dispone de comparaciones con modelos de tamano similar en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (73,3 M de parametros), en FP32 ocuparia aproximadamente 293 MB de pesos, en FP16 unos 147 MB y en cuantizacion de 8 bits unos 73 MB, sin contar activaciones ni overhead del runtime.
- GPU recomendadas: no disponible; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia poder alojar los pesos por tamano, pero no hay validacion publicada.
- Cabe en GPU consumer: previsiblemente si, por el reducido numero de parametros, aunque no se documenta.
- Opciones de despliegue: no disponible. El repo es PyTorch y no se publican pesos GGUF ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con modelos de la misma categoria ni datos que permitan establecer una comparativa fiable. El modelo pertenece a una familia propietaria (RMSN) sin equivalentes publicos documentados en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo presenta como captura de un estado transitorio de entrenamiento, no como un modelo listo para produccion.
- Sin evaluacion de capacidades: no hay benchmarks, ejemplos ni evaluacion de calidad linguistica, por lo que se desconoce su comportamiento real en tareas de generacion.
- Sin idiomas declarados: no se especifica cobertura linguistica; el rendimiento multilingue es desconocido.
- Terminologia no estandar: conceptos como solitones, cascada KZ, topologia o cuarteto terminal no tienen correspondencia con metricas estandar de la comunidad, lo que dificulta la validacion independiente.
- Riesgo de alucinacion: no evaluado; sin datos de entrenamiento ni ajuste por instrucciones documentados, el riesgo es indeterminado.
- Sesgos: no documentados.
- Contexto: longitud de contexto no disponible, lo que impide planificar usos con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de evaluacion tecnica desaconseja su uso en produccion sin validacion previa.
- Reproducibilidad: no se documentan el dataset, el numero de tokens ni el procedimiento de entrenamiento, lo que limita la replicacion.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-73M-Omega12-mw48-L21-TS-DminBoundary-Topology125
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
