# DuoNeural/RMSN-73M-Omega12-mw48-L21-DminMultistable-Topology129

## Resumen

RMSN-73M-Omega12-mw48-L21-DminMultistable-Topology129 es un modelo de lenguaje de 73,3 millones de parametros desarrollado por DuoNeural Research bajo la denominacion de Resonant Metriplectic Sheaf Network (RMSN). Se trata de un experimento de investigacion centrado en el estudio de la multistabilidad topologica en el limite D_min (dimension minima del modelo), un umbral asociado al mecanismo de cascada Kibble-Zurek (KZ) que el autor utiliza para inducir configuraciones de solitones dependientes de la semilla de inicializacion.

El modelo emplea una arquitectura propietaria de 21 capas con dimension oculta D=504 y ancho de mezcla M_w=48, con un total de 73.260.138 parametros. Su relevancia no reside en capacidades de produccion, sino en el estudio empirico de como distintas semillas de entrenamiento (s1, s2) producen topologias cualitativamente distintas en el mismo punto del espacio de parametros: la semilla s2 genera cinco bundles de solitones (M_eff=5) con un triplete upstream {L0,L1,L2} y dispersion aritmetica en el cuerpo medio (L6, L8, L10), frente a los cuatro bundles de la topologia #125 con semilla s1.

El modelo se publica con licencia Apache 2.0 y pesos en formato PyTorch. No se documentan capacidades de generacion de texto, idiomas soportados ni resultados de benchmarks estandar, por lo que debe considerarse estrictamente un artefacto de investigacion sobre dinamica de entrenamiento, no un modelo listo para uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), 21 capas, D=504, M_w=48 |
| Parametros totales | 73.260.138 (73,3 M) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 0,9 GB) |

## Arquitectura y entrenamiento

La arquitectura RMSN (Resonant Metriplectic Sheaf Network) es una propuesta propietaria de DuoNeural que no se detalla en la model card mas alla de sus hiperparametros geometricos: 21 capas, dimension oculta D=504, ancho de mezcla M_w=48 y M_eff=5 (numero efectivo de bundles de solitones). El modelo se entrena exactamente en el limite D=D_min(mw48), el umbral de la cascada Kibble-Zurek, lo que segun el autor produce topologias multistables dependientes de la semilla. La semilla s2 da lugar a la topologia #129, con cinco bundles: un triplete upstream {L0,L1,L2}, tres solitones aislados en el cuerpo medio en progresion aritmetica (L6, L8, L10, separados por dos capas) y un singleton terminal en L20.

El entrenamiento alcanza una perplejidad de validacion (val_ppl) de 94,9 y un exponente de Lyapunov final (val_lyap) de -0,0268, descrito como orbita de frontera (boundary orbit) y no como "True Silent". No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La innovacion tecnica destacable es el propio mecanismo de frontera D_min: la orbita de frontera impide que la capa L0 se fije como ancla Direct TS estable, permitiendo que el barrido KZ distribuya solitones en estructuras aritmeticas distintas segun la inicializacion.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas o vision en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni idiomas soportados.
- No se documenta modo de razonamiento (thinking mode), vision ni audio.
- La unica capacidad descrita es la formacion de topologias de solitones multistables dependientes de la semilla, objeto de estudio del experimento.

## Casos de uso

- Estudio de multistabilidad en entrenamiento: reproducir el par de topologias #125 (s1) y #129 (s2) para analizar como la semilla determina la configuracion de solitones en el limite D_min.
- Investigacion sobre cascadas Kibble-Zurek en redes neuronales: utilizar el modelo como banco de pruebas del mecanismo de barrido KZ y de la orbita de frontera descrita por el autor.
- Analisis de exponentes de Lyapunov: comparar val_lyap de -0,0268 (boundary orbit) con otras topologias para estudiar la transicion hacia "True Silent".
- Validacion de tecnicas de interpretabilidad mecanicista: inspeccionar los bundles de solitones {L0,L1,L2}, L6, L8, L10 y L20 para entender la asignacion de funciones por capa.
- Reproduccion de experimentos de semilla: reentrenar con semillas alternativas para verificar si emergen nuevas progresiones aritmeticas en el cuerpo medio.
- Docencia e investigacion academica sobre arquitecturas alternativas: usar el modelo como ejemplo de red con dimension minima calculada (D_min) y parametros de mezcla M_w.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_ppl | 94,9 |
| val_lyap final | -0,0268 (boundary orbit) |
| Parametros | 73.260.138 |
| M_eff | 5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 0,9 GB, por lo que los pesos en precision nativa caben en cualquier GPU consumer con mas de 1 GB de VRAM.
- GPU recomendadas: no disponible; por tamano (73 M de parametros) cabria en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, por tamano de pesos; no se confirma compatibilidad de codigo con frameworks de inferencia estandar.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura propietaria (RMSN) es improbable que funcione sin el codigo del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| RMSN-73M Topology #129 | 73,3 M | no disponible | Apache 2.0 | Investigacion RMSN, multistabilidad |
| RMSN-73M Topology #125 | 73,3 M | no disponible | Apache 2.0 | Investigacion RMSN, semilla s1 |
| GPT-2 small | 124 M | 1.024 | MIT | Transformer decoder estandar |
| Pythia-70M | 70 M | 2.048 | Apache 2.0 | Transformer decoder, investigacion |

La comparativa con modelos de proposito general es solo orientativa por tamano: el RMSN no documenta capacidades de lenguaje, por lo que no es directamente comparable en rendimiento de tareas. Frente a la topologia #125 del mismo autor, la #129 se distingue por M_eff=5 (frente a 4), un triplete upstream en lugar de un singleton y dispersion aritmetica en el cuerpo medio en lugar de agrupamiento.

## Limitaciones y advertencias

- No se documentan capacidades de lenguaje reales: el modelo no presenta ejemplos de generacion, evaluacion en tareas ni idiomas soportados.
- Riesgo de alucinacion: no evaluable por falta de datos de rendimiento en tareas generativas.
- Limitaciones de contexto e idioma: no disponible; no se especifica ventana de contexto ni cobertura linguistica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de codigo de inferencia y de documentacion de la arquitectura RMSN limita su aplicabilidad practica.
- Caveat para produccion: es un artefacto de investigacion sobre dinamica de entrenamiento; no debe desplegarse como modelo de produccion sin validacion previa.
- La model card emplea terminologia propietaria (solitones, bundles, orbita de frontera) sin definiciones formales ni referencias a papers, lo que dificulta la reproducibilidad por terceros.
- El modelo se entrena exactamente en D=D_min, un regimen de frontera que el propio autor describe como inestable y dependiente de la semilla, lo que implica alta variabilidad entre ejecuciones.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-73M-Omega12-mw48-L21-DminMultistable-Topology129
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
