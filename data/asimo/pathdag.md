# Asimo/PathDAG

## Resumen

PathDAG es un simulador forward de espectrometría de masas en tándem (MS/MS) implementado como red neuronal sobre grafos moleculares. Lo desarrolla el autor Asimo (repositorio GitHub DrHB/PathDAG) y se distribuye como checkpoints de PyTorch bajo licencia Apache-2.0. El modelo predice el espectro de fragmentación de una molécula a partir de su estructura 2D (SMILES), un problema central en metabolómica para anotar compuestos desconocidos mediante búsqueda en librerías espectrales.

La arquitectura combina un codificador de grafos moleculares GINE-GPS de 8 capas condicionado por FiLM, paso de mensajes bidireccional sobre DAG de fragmentación molecular en formato CSR disperso, ponderación recursiva de rutas padre-hijo (PathFlow), 13 canales de desplazamiento de hidrógeno y una cabeza de 48 canales para pérdidas neutras y iones diagnóstico dependientes del precursor. Opcionalmente incorpora aprendizaje contrastivo de isómeros (IsoCL) y reranking con mezcla de energías de colisión (CEMix, 5 energías).

El modelo tiene 33,47 millones de parámetros y se ha entrenado exclusivamente con datos abiertos de MassSpecGym v1.5 (99.341 espectros [M+H]+ de entrenamiento), sin espectros comerciales de NIST ni pesos de modelos fundacionales. Su relevancia actual radica en que supera al simulador de referencia GLACIER CF en las métricas de ranking de MassSpecGym v1.5, con una latencia de 0,656 ms por espectro en una NVIDIA RTX A6000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos: GINE-GPS de 8 capas con FiLM + paso de mensajes bidireccional sobre DAG disperso (CSR) + PathFlow + cabeza de 48 canales |
| Parametros totales | 33.466.386 (33,47 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de química, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt): pathdag_v2.pt (133.987.158 bytes) y pathdag_v2_isocl.pt (133.989.592 bytes) |

## Arquitectura y entrenamiento

PathDAG modela la fragmentación molecular como un grafo acíclico dirigido (DAG) contraído. El codificador molecular es un GINE-GPS de 8 capas condicionado por FiLM con 8 descriptores a nivel de enlace; sobre él se aplica paso de mensajes bidireccional sobre el DAG en formato CSR disperso, ponderación recursiva de rutas padre-hijo (PathFlow) y 13 canales de desplazamiento de hidrógeno. La salida se genera mediante una cabeza de 48 canales que modela pérdidas neutras e iones diagnóstico en función del precursor. Dos variantes opcionales añaden aprendizaje contrastivo listwise de isómeros (IsoCL) y reranking con mezcla de cinco energías de colisión (CEMix).

El entrenamiento usa el split de simulación de MassSpecGym v1.5: 99.341 espectros [M+H]+ de entrenamiento, 9.734 de validación y 9.954 de test, con separación entre splits por MCES >= 10. La etapa 2 emplea 2.782.082 decoys virtuales de estructuras biológicas abiertas y PubChem con la misma fórmula, filtradas a Tanimoto Morgan radio 2 < 0,70 frente a validación y test. No se usaron espectros comerciales de NIST, pesos de modelos fundacionales ni pesos de simuladores externos. El cómputo total fue de 34,5 minutos para 15.000 pasos de la etapa 1 y 21,9 minutos para 3.500 pasos de la etapa 2, en una única NVIDIA RTX A6000.

## Capacidades

- Simulación forward de espectros MS/MS en modo positivo [M+H]+ a partir de SMILES y energía de colisión (CE).
- Predicción de picos (m/z e intensidad) con 13 canales de desplazamiento de hidrógeno y 48 canales de pérdidas neutras e iones diagnóstico.
- Condicionamiento por aducto, energía de colisión e instrumento (tokens Orbitrap, QTOF, unknown).
- Soporte de dos variantes: v2 (EMA, step 10.000) y v2-isocl (SWA de 4 snapshots, step 3.500, con IsoCL).
- Reranking multi-energía con CEMix (5 energías de colisión).
- Integración como pipeline de recuperación junto a ARBITER-MS.
- No es un modelo de lenguaje: no genera texto, no hace tool calling, no soporta agentes ni capacidades multilingües.

## Casos de uso

- Anotación de compuestos desconocidos en metabolómica: dado un SMILES candidato, PathDAG predice su espectro MS/MS y permite compararlo con el espectro experimental mediante similitud coseno o entropía espectral; en MassSpecGym v1.5 alcanza un 70,79% de Mass Hit@1 con CEMix.
- Búsqueda en librerías espectrales: el modelo actúa como simulador para generar espectros de referencia de candidatos sin librería experimental, útil cuando no existe espectro medido para la molécula.
- Priorización de candidatos en pipelines de identificación: combinado con ARBITER-MS, permite clasificar pools de estructuras con la misma fórmula y reducir el espacio de búsqueda.
- Análisis de moléculas grandes: en consultas con más de 35 átomos pesados (n = 2.584), la variante v2-isocl con CEMix alcanza 52,01% Mass Hit@1 y 34,17% Formula Hit@1, frente a 46,56% / 30,22% de GLACIER CF.
- Simulación de espectros para entrenamiento aumentado: generar espectros sintéticos etiquetados para entrenar otros clasificadores o modelos de anotación.
- Evaluación de instrumentos y energías de colisión: el condicionamiento por instrumento y CE permite estudiar el efecto de estos parámetros en la fragmentación.
- Integración en flujos de química computacional: la CLI `pathdag-predict` y la API Python `PathDAGPredictor` facilitan su uso en scripts de análisis batch.

## Benchmarks y rendimiento

Evaluación estandarizada en MassSpecGym v1.5 (MCES >= 10, n = 9.954, |C| <= 256), pools canónicos 2D [M+H]+, coseno y entropía espectral a 0,01 Da, latencia GPU en una NVIDIA RTX A6000 con batch_size=128:

| Simulador | Regla de ranking | GPU (ms/spec) | Coseno (0,01 Da) | Entropía espectral | Mass Hit@1 [IC 99,9%] | Formula Hit@1 [IC 99,9%] |
|---|---|---|---|---|---|---|
| GLACIER recovery | Entropía espectral | 0,432 | 0,5795 | 0,5061 | 68,30% [66,77; 69,82] | 48,14% [46,48; 49,82] |
| GLACIER CF | Entropía espectral | 0,430 | 0,5770 | 0,4492 | 66,68% [65,11; 68,14] | 48,94% [47,30; 50,51] |
| GLACIER CF | CEMix (5-CE) | 0,430 | 0,5770 | 0,4492 | 67,65% [66,09; 69,18] | 49,65% [47,99; 51,22] |
| PathDAG v2 | Entropía espectral | 0,656 | 0,5950 | 0,5237 | 70,44% [68,98; 71,93] | 51,57% [49,85; 53,27] |
| PathDAG v2 | CEMix (5-CE) | 0,656 | 0,5950 | 0,5237 | 70,79% [69,28; 72,30] | 51,45% [49,80; 53,11] |
| PathDAG v2 + IsoCL | Entropía espectral | 0,656 | 0,5862 | 0,5174 | 69,80% [68,27; 71,30] | 51,55% [49,83; 53,14] |
| PathDAG v2 + IsoCL | CEMix (5-CE) | 0,656 | 0,5862 | 0,5174 | 70,46% [68,99; 71,97] | 51,88% [50,20; 53,55] |

En consultas con más de 35 átomos pesados (n = 2.584), PathDAG v2 + IsoCL con CEMix obtiene 52,01% Mass Hit@1 y 34,17% Formula Hit@1 frente a 46,56% / 30,22% de GLACIER CF (47,14% / 30,34% con CEMix). Bajo clustering bootstrap a nivel de molécula (2.394 moléculas únicas 2D de test), los IC 99,9% de Mass Hit@1 y Formula Hit@1 ponderada por molécula frente a GLACIER CF excluyen el cero para ambas variantes de PathDAG v2, mientras que los IC de Formula Hit@1 ponderada por espectro incluyen el cero (P = 0,0036 en modo solo entropía; P = 0,061 para PathDAG v2 y P = 0,0194 para PathDAG v2 + IsoCL con CEMix emparejado). Las diferencias directas entre v2 + IsoCL y v2 (−0,32 puntos Mass / +0,43 puntos Formula con CEMix) tienen IC 99,9% que incluyen el cero, con un cambio de −0,0063 en similitud de entropía espectral.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 33,47 M de parámetros en fp32 (checkpoint de ~134 MB), la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta entrenamiento y evaluación en una NVIDIA RTX A6000; no se documentan requisitos mínimos.
- Cabe en GPU consumer: sí, por tamaño de modelo (33,47 M de parámetros); no se especifican modelos concretos probados.
- Opciones de despliegue: paquete Python `pathdag` (instalable desde GitHub) con `PathDAGPredictor.from_pretrained` y CLI `pathdag-predict`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: 0,656 ms por espectro en RTX A6000 con batch_size=128 (sin incluir la construcción de grafos en CPU ni el reranking multi-energía); GLACIER CF reporta 0,430 ms por espectro en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Mass Hit@1, MassSpecGym v1.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PathDAG v2 | 33,47 M | No aplica | 70,79% (CEMix) | Apache-2.0 | Hugging Face (Asimo/PathDAG) y GitHub |
| PathDAG v2 + IsoCL | 33,47 M | No aplica | 70,46% (CEMix); 52,01% en >35 átomos pesados | Apache-2.0 | Hugging Face (Asimo/PathDAG) y GitHub |
| GLACIER CF | No disponible | No aplica | 67,65% (CEMix) | No disponible en la información proporcionada | Referencia comparativa del benchmark |
| GLACIER recovery | No disponible | No aplica | 68,30% | No disponible en la información proporcionada | Referencia comparativa del benchmark |

## Limitaciones y advertencias

- Validado únicamente para espectros ESI-MS/MS en modo positivo [M+H]+ con 2 <= átomos pesados <= 100 y tokens de analizador Orbitrap, QTOF o unknown.
- No validado para aductos [M+Na]+ ni para modo negativo (la model card se corta en ese punto).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni multilingües.
- Los intervalos de confianza al 99,9% de Formula Hit@1 ponderada por espectro frente a GLACIER CF incluyen el cero, por lo que la mejora en esa métrica no es concluyente.
- Las diferencias entre PathDAG v2 + IsoCL y PathDAG v2 no son estadísticamente significativas (IC 99,9% incluyen el cero).
- Entrenado solo con datos abiertos de MassSpecGym v1.5 y decoys de PubChem; puede presentar sesgo hacia la distribución de compuestos de esas fuentes.
- Riesgo de alucinación de picos en moléculas fuera de la distribución de entrenamiento (por ejemplo, estructuras con heteroatomos poco representados o iones fuera de [M+H]+).
- La licencia Apache-2.0 permite uso comercial, pero la validación reportada se limita al benchmark MassSpecGym v1.5.
- El repositorio tiene 2 descargas y 0 likes en Hugging Face; el ecosistema de usuarios es muy reducido y no hay evidencia de despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Asimo/PathDAG
- Repositorio GitHub: https://github.com/DrHB/PathDAG
- Manuscrito PDF: https://github.com/DrHB/PathDAG/blob/main/paper/PathDAG.pdf
- Licencia: https://github.com/DrHB/PathDAG/blob/main/LICENSE
- Pipeline de recuperación complementario (ARBITER-MS) en Hugging Face: https://huggingface.co/Asimo/ARBITER-MS
- Código de ARBITER-MS: https://github.com/DrHB/ARBITER-MS
- Manuscrito de ARBITER-MS: https://github.com/DrHB/ARBITER-MS/blob/main/paper/ARBITER-MS.pdf
- PyTorch: https://pytorch.org/
