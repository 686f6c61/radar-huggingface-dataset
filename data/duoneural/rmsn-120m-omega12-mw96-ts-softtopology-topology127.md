# DuoNeural/RMSN-120M-Omega12-mw96-TS-SoftTopology-Topology127

## Resumen

RMSN-120M-Omega12-mw96-TS-SoftTopology-Topology127 es un modelo de lenguaje de 120,2 millones de parametros desarrollado por DuoNeural Research bajo la denominacion "Resonant Metriplectic Sheaf Network" (RMSN). Se trata de un experimento de investigacion sobre el comportamiento de redes neuronales en la denominada "TS Wedge" (una ventana estrecha de capacidad arquitectonica), no de un modelo orientado a produccion. El modelo tiene 16 capas con dimension oculta de 768 y un parametro de ancho de mezcla M_w=96, y se presenta como la confirmacion reproducible de la "topologia suave" (Soft Topology) a ese ancho.

La relevancia del modelo es exclusivamente cientifica: el autor documenta que a M_w=96 la ventana TS ocupa solo 6,5 unidades de capacidad (768 ≤ D < 774,5), de modo que D=768 queda exactamente en el limite inferior. Esto produce una estructura de solitones con M_eff=3 y una exponente de Lyapunov de validacion de -0,0080, justo por encima del umbral TS, lo que el autor clasifica como "Soft Topology" en lugar de "Cement" o "Direct TS". El modelo se publica como evidencia de que la clase topologica depende de la semilla de entrenamiento.

No hay informacion sobre el proceso de entrenamiento, el dataset, los idiomas soportados ni resultados de benchmarks estandar. La model card se centra en metricas internas de la investigacion (val_ppl=82,2, val_lyap=-0,0080) y en la estructura de solitones detectada, sin ofrecer evaluaciones de capacidades generativas convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), transformer con estructura de solitones; 16 capas |
| Parametros totales | 120.179.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 1,4 GB; safetensors no confirmado) |
| Dimension oculta (D) | 768 |
| Capas (L) | 16 |
| Ancho de mezcla (M_w) | 96 |
| M_eff | 3 |
| Solitones | {L0,L1}, {L11,L12}, {L14,L15} |
| val_ppl | 82,2 |
| val_lyap | -0,0080 |

## Arquitectura y entrenamiento

La arquitectura es una RMSN (Resonant Metriplectic Sheaf Network), una variante de transformer con 16 capas y dimension oculta de 768, disenada para estudiar la formacion de solitones (pares de capas adyacentes con comportamiento acoplado) en funcion del ancho de mezcla M_w. En esta configuracion (M_w=96) el modelo presenta tres pares de solitones en tres zonas simetricas de la red: {L0,L1} en la zona de entrada, {L11,L12} en el cuerpo medio y {L14,L15} en la zona terminal. El parametro M_eff resultante es 3.

El autor situa el modelo en la "Wave-170" de su programa de investigacion, que estudia la "zona de coexistencia de alto M_w". Segun la model card, M_w=96 se encuentra en el borde de la "TS Wedge" (Wave-171): la capacidad de cascada D_casc(96) es aproximadamente 774,5, mientras que D=768 representa el 99,2 % de ese techo, dejando una ventana TS de solo 6,5 unidades. Esta proximidad al limite explica el caracter de "topologia suave": la estructura de solitones cristaliza pero el exponente de Lyapunov se mantiene justo por encima del suelo TS (-0,0080), en lugar de alcanzar valores negativos grandes propios de la fase "Cement". El autor indica ademas que la clase topologica es dependiente de la semilla: una ejecucion previa (Topologia #74) con la misma configuracion pero distinta semilla tambien dio comportamiento adyacente a TS, mientras que la semilla s2 produce cascada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones como decodificacion especulativa o atencion lineal. La model card no documenta el corpus ni el procedimiento de optimizacion.

## Capacidades

- Generacion de texto: el modelo es un language model de 120 M de parametros, por lo que puede generar texto, aunque no hay evaluaciones publicadas de calidad generativa.
- Razonamiento y matematicas: no disponible; no se han publicado resultados en tareas de razonamiento o aritmetica.
- Codigo: no disponible; no se documenta soporte ni evaluacion en generacion de codigo.
- Tool calling / function calling: no disponible; la model card no menciona soporte de llamadas a herramientas.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se especifican idiomas.
- Capacidades especiales: el interes del modelo es el analisis de estructura interna (solitones, exponente de Lyapunov, topologia), no capacidades funcionales adicionales como vision, audio o modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre dinamica de redes neuronales: el modelo sirve como punto de datos reproducible para estudiar la "TS Wedge" a M_w=96 y verificar la dependencia de la clase topologica respecto a la semilla de entrenamiento.
- Reproduccion de experimentos de solitones: permite analizar la formacion de pares de capas acopladas en las zonas de entrada, cuerpo medio y salida, y comparar con configuraciones de menor M_w.
- Estudio de la transicion Soft Topology / Cement: con val_lyap=-0,0080, el modelo es util para calibrar el umbral que separa ambas fases en funcion de M_eff y del exponente de Lyapunov.
- Validacion de tecnicas de analisis de Lyapunov en transformers pequenos: sus 120 M de parametros permiten ejecutar analisis de estabilidad en hardware modesto.
- Baseline en experimentos de escalado de ancho de mezcla: sirve como referencia para comparar D_casc y D_iso en configuraciones cercanas al limite de capacidad.
- Docencia y divulgacion: modelo lo bastante pequeno (1,4 GB de repo) para ilustrar conceptos de topologia de redes y formacion de estructuras internas en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es interna al programa de investigacion:

| Metrica | Valor |
|---|---|
| val_ppl | 82,2 |
| val_lyap | -0,0080 |
| M_eff | 3 |
| D / D_casc(96) | 768 / ~774,5 (99,2 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp16 para los 120 M de parametros, mas overhead de activaciones y contexto; el repo completo ocupa 1,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede alojar el modelo con holgura. Para analisis de Lyapunov y experimentos de entrenamiento se recomienda al menos 8-12 GB de VRAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura RMSN no estandar, no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI; lo mas probable es que requiera el codigo de inferencia propio del autor. No se documentan herramientas de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos publicos comparables de la familia RMSN ni alternativas directas con la misma arquitectura y objetivo de investigacion. Como referencia de tamano, un transformer convencional de ~120 M de parametros (por ejemplo, variantes pequenas de GPT-2 o Pythia-160M) seria el equivalente funcional mas cercano, pero no se dispone de datos que permitan una comparacion rigurosa con este modelo.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni se han evaluado sus capacidades generativas.
- Sin datos de entrenamiento: se desconoce el corpus, los idiomas y la posible presencia de sesgos; no se puede evaluar el riesgo de sesgo.
- Riesgo de alucinacion: no evaluado; al ser un modelo pequeno y sin ajuste documentado, es previsible un comportamiento generativo limitado.
- Contexto e idiomas desconocidos: no se especifica la ventana de contexto ni los idiomas soportados, lo que impide garantizar su uso multilingue.
- Arquitectura no estandar: la RMSN no es compatible con las herramientas habituales de inferencia y despliegue, lo que anade coste de integracion.
- Resultados no reproducibles fuera del laboratorio: las metricas reportadas (val_lyap, M_eff) dependen de la semilla y del procedimiento interno del autor, sin codigo de evaluacion publicado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un artefacto de investigacion sin garantias, su uso en produccion no esta respaldado por evaluaciones.
- val_ppl de 82,2: es una perplejidad alta para estandares de modelos de lenguaje modernos, coherente con un modelo pequeno y un objetivo experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuoNeural/RMSN-120M-Omega12-mw96-TS-SoftTopology-Topology127
- Perfil del autor en Hugging Face: https://huggingface.co/DuoNeural
- Paper, blog o repositorio del proyecto: no disponible en la informacion proporcionada.
