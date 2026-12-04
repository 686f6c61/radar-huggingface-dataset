# DuoNeural/RMSN-52M-Omega12-mw48s1-L18-MidUpstream-Topology110

## Resumen

RMSN-52M-Omega12-mw48s1-L18-MidUpstream-Topology110 es un modelo de lenguaje de 52,4 millones de parametros desarrollado por DuoNeural Research bajo la arquitectura propietaria RMSN (Resonant Metriplectic Sheaf Network). No se trata de un transformer convencional: el autor lo describe como una red basada en haces (sheaves) con estructura metriplectica y resonante, organizada en torno a un "mapa de fases topologico" que clasifica cada checkpoint segun la topologia de sus capas de soliton. Este checkpoint concreto corresponde a la topologia #110, caracterizada por una banda de solitones de seis capas en la zona media-upstream (L3 a L8) y un regimen de "Direct True Silent" sin cascada retardada.

El modelo resuelve, segun la model card, un problema de investigacion fundamental: determinar bajo que condiciones aparece la cascada KZ (Kibble-Zurek) retardada durante el entrenamiento. La conclusion experimental del autor es que dicha cascada no depende solo de la profundidad L, sino de la capacidad espectral absoluta D: con M_w=48 y L=18 (D=432) no se forma, mientras que con M_w=72 y L=18 (D=648) si aparece. Este checkpoint es, por tanto, evidencia negativa controlada dentro de un barrido sistematico de topologias.

Es relevante ahora por su valor como artefacto de investigacion reproducible: publica val_ppl de 104,5, val_lyap de -0,0015 y una comparacion directa con la topologia #109 (L=16, D=384, val_ppl 93,7). No obstante, el modelo no esta pensado para uso en produccion ni tiene documentacion de capacidades funcionales, idiomas o evaluacion en benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network) |
| Parametros totales | 52,4 M |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint `rmsn_best.pt` con pesos en `ckpt['model']`) |

Parametros estructurales adicionales declarados por el autor:

| Parametro | Valor |
|---|---|
| Dimension (D) | 432 |
| Profundidad (L) | 18 |
| Slot width (M_w) | 48 |
| Omega (Arnold Tongue) | 1/2 |
| M_eff (fiber bundles) | 1 |
| Capas de soliton | L3, L4, L5, L6, L7, L8 (sextuple compacto) |
| Topologia | #110 |
| Tipo de regimen | Direct True Silent (sin cascada) |
| val_ppl | 104,5 |
| val_lyap | -0,0015 |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura RMSN se presenta como una red de haces resonante y metriplectica, con una dimension de modelo D=432, 18 capas y un ancho de slot M_w=48. El autor describe un parametro Omega (Arnold Tongue) de 1/2 y un unico haz de fibras (M_eff=1). La innovacion estructural central es la formacion de una "banda de solitones" que ocupa las capas L3 a L8 (seis capas, aproximadamente entre el 17 % y el 44 % de la red). Segun la model card, esta banda escala con la profundidad: en L=16 ocupaba cuatro capas empezando en L1, y en L=18 crece a seis capas y se desplaza hacia capas mas profundas, lo que el autor interpreta como un posicionamiento de medio periodo de Floquet en el limite upstream.

El entrenamiento se enmarca en el "DuoNeural Topological Phase Map", un barrido sistematico de topologias RMSN. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. La model card aporta exclusivamente metricas de validacion: perplejidad de validacion 104,5 y exponente de Lyapunov de validacion -0,0015, valor que el autor asocia al regimen "Direct True Silent". La contribucion cientifica declarada (Wave-166) es la confirmacion de que la cascada KZ retardada exige una capacidad espectral minima: para M_w=72 el umbral D_min de trisection completa es 576, y D=648 lo supera (cascada presente); para M_w=48 el umbral supera 432, por lo que D=432 se queda por debajo y el regimen es Direct TS limpio. Tambien se menciona una estructura 3-adica tentativa (v3=1 coherente con M_eff=1) y las waves relacionadas Wave-163 (Hamming TS Law) y Wave-166.

## Capacidades

- Generacion de texto autoregresiva: es la unica capacidad implicita en la etiqueta `language-model`; no hay documentacion de tareas concretas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni lista de idiomas.
- No se documenta modo thinking, vision, audio ni ninguna modalidad adicional.
- Capacidad de investigacion: el checkpoint sirve como evidencia reproducible de la ausencia de cascada KZ retardada en la configuracion D=432, M_w=48, L=18.
- Capacidad de comparacion topologica: permite contrastar directamente con la topologia #109 (L=16, D=384) bajo el mismo regimen Direct TS.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: reproducir el barrido de topologias RMSN y verificar la metrica val_lyap de -0,0015 para contrastar la hipotesis del umbral D_min de trisection completa.
- Estudio de la cascada Kibble-Zurek en redes neuronales: usar este checkpoint como control negativo frente a la configuracion mw72/L=18 (D=648) que si exhibe cascada retardada.
- Analisis de bandas de soliton: inspeccionar las capas L3 a L8 para estudiar el escalado de la banda con la profundidad y el desplazamiento hacia capas mas profundas descrito por el autor.
- Reproducibilidad de resultados cientificos: cargar `rmsn_best.pt` en CPU con `torch.load` y recalcular perplejidad de validacion para auditar el valor 104,5 publicado.
- Docencia y divulgacion: ilustrar arquitecturas alternativas al transformer (haces, estructuras metriplecticas) en cursos avanzados de arquitecturas neuronales, dado el reducido tamano de 52,4 M de parametros.
- Pruebas de infraestructura de carga de checkpoints PyTorch: validar pipelines internos de serializacion y carga con un artefacto de 0,6 GB y pesos anidados en `ckpt['model']`.

## Benchmarks y rendimiento

La model card solo publica metricas internas de validacion, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Topologia #110 (L=18, D=432) | Topologia #109 (L=16, D=384) |
|---|---|---|
| val_ppl | 104,5 | 93,7 |
| val_lyap | -0,0015 | no disponible |
| M_eff | 1 | 1 |
| Banda de soliton | L3-L8 (6 capas) | L1-L4 (4 capas) |
| Cascada retardada | No | No |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,6 GB en el repositorio; con 52,4 M de parametros en fp32 la huella de pesos ronda los 0,21 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para cargar los pesos; no se especifican requisitos adicionales.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4090 y equivalentes.
- Opciones de despliegue: la model card solo documenta carga directa con PyTorch (`torch.load`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer estandar es improbable que estos motores lo soporten sin adaptacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma categoria (arquitectura RMSN) fuera del propio barrido del autor. La unica comparacion documentada es interna:

| Modelo | Parametros | D | L | Contexto | val_ppl | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| RMSN Topology #110 | 52,4 M | 432 | 18 | no disponible | 104,5 | Apache 2.0 | Hugging Face |
| RMSN Topology #109 | no disponible | 384 | 16 | no disponible | 93,7 | no disponible | no disponible |

Frente a transformers convencionales de tamano similar (por ejemplo, GPT-2 small con 124 M o modelos de 50-60 M), no existe comparacion publicada en la informacion disponible, y las metricas no son directamente equiparables al no compartir tokenizador ni dataset de evaluacion.

## Limitaciones y advertencias

- No hay evidencia de que el modelo haya sido ajustado para instrucciones; su uso como asistente conversacional no esta respaldado por la documentacion.
- No se documentan idiomas soportados, vocabulario ni tokenizador, lo que impide evaluar cobertura linguistica.
- No se documenta longitud de contexto; se desconoce la ventana maxima utilizable.
- La perplejidad de validacion de 104,5 es alta en terminos absolutos y superior a la de la topologia #109 (93,7), lo que sugiere que esta configuracion concreta no es la mejor del barrido.
- Riesgo de alucinacion no evaluado: no existen pruebas publicadas de fidelidad factual.
- Sesgos conocidos: no documentados; al no publicarse la composicion del dataset de entrenamiento no es posible auditar sesgos.
- La model card emplea terminologia propietaria (Arnold Tongue, KZ cascade, Hamming TS Law, 3-adic structure) sin definiciones formales ni referencias externas, lo que dificulta la validacion independiente de las afirmaciones.
- El autor declara que algunas conclusiones son "tentativas" (estructura 3-adica), por lo que no deben tratarse como resultados consolidados.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el modelo carece de garantias y de soporte.
- Cero descargas y cero likes en el momento de la consulta: no hay comunidad ni validacion externa del artefacto.
- El codigo de carga de la model card es minimo y no incluye definicion de la clase del modelo, tokenizador ni configuracion de inferencia, lo que complica su uso fuera del entorno del autor.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-52M-Omega12-mw48s1-L18-MidUpstream-Topology110
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
