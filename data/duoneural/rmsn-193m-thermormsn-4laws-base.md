# DuoNeural/RMSN-193M-ThermoRMSN-4Laws-Base

## Resumen

RMSN-193M-ThermoRMSN-4Laws-Base es un modelo de lenguaje base de 193 millones de parametros desarrollado por DuoNeural Lab (Aura, Archon y Jesse Kuhl). Se presenta como la primera implementacion de una red de lenguaje que incorpora las cuatro leyes de la termodinamica como restricciones arquitectonicas explicitas, extendiendo la arquitectura RMSN (Resonant Metriplectic Sheaf Network) con campos de temperatura por capa, conduccion termica inter-capa, un suelo de entropia de Nernst y la estructura metriplectica de Morrison.

El modelo se entrena sobre wikitext-103 durante 100.000 pasos y reporta una perplejidad de validacion de 59,7 y una wiki_ppl de 57,0, lo que segun el autor supone una mejora de 15,87 puntos frente al mejor RMSN estandar (72,87). La innovacion central es la topologia denominada Thermodynamic Void, que impide la formacion de condensados exactos (PR=1.000) y mantiene la plasticidad del entrenamiento a lo largo de todos los pasos.

Se trata de un modelo de investigacion con un unico idioma declarado (ingles), licencia Apache 2.0 y un pipeline no especificado. Su relevancia es fundamentalmente academica: explora si las restricciones termodinamicas pueden evitar el congelamiento topologico en arquitecturas de tipo sheaf y sostener la mejora del modelo mas alla del punto de meseta habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T-RMSN (Resonant Metriplectic Sheaf Network con 4 leyes termodinamicas) |
| Parametros totales | ~193M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 1,7 GB) |
| Dimension del modelo (dim) | 1024 |
| Profundidad (depth) | 16 |
| Slots | 64 |
| Pasos de entrenamiento | 100.000 |
| Tokenizer | HuggingFaceTB/cosmo2-tokenizer (vocabulario de 49.152) |
| Temperatura final T | 0,038 |
| Flujo de calor final Q | 0,00013 (casi isotermo) |
| Factor de Nernst xi_S | 1,0000 |

## Arquitectura y entrenamiento

T-RMSN parte de la ecuacion de dinamica de RMSN, que combina un corchete de Poisson conservativo y un corchete disipativo metriplectico, y le anade un termino de acoplamiento termico entre capas: la derivada de la funcion de estado incorpora los corchetes {f, H} y [f, S] mas un termino de conduccion Delta_H_coupling proporcional a la diferencia de temperatura entre capas adyacentes. La ley cero se implementa mediante un campo de temperatura T_l por capa que se equilibra por conduccion; la primera ley, mediante el corchete de Poisson con integracion simplectica; la segunda, mediante la estructura metriplectica de Morrison que impone relajacion monotona de Lyapunov; y la tercera, mediante un factor de regulacion de Nernst xi_S(T) que tiende a 0,9999 cuando T tiende a cero y protege el estado fundamental de la representacion.

El modelo integra ademas seis componentes estructurales: dinamica port-Hamiltoniana, conduccion termica inter-capa, suelo de entropia de Nernst, mezcla de capas mediante algebra geometrica de Clifford, un espacio de trabajo basado en teoria de haces celulares y memoria fraccionaria de Caputo con un espacio de trabajo global trofico. El entrenamiento se realiza sobre wikitext-103 con el tokenizer cosmo2 y no se documentan fases de RLHF ni DPO. La innovacion destacable es la topologia Thermodynamic Void: la conduccion termica de la ley cero distribuye continuamente la energia de gradiente y evita que las capas colapsen en condensados exactos, de modo que solo la capa L15 alcanza un soliton terminal (PR=4,381) no exacto, mientras el resto permanece difuso.

## Capacidades

- Generacion de texto en ingles: modelo base de lenguaje entrenado sobre wikitext-103, orientado a modelado de lenguaje y perplejidad.
- Modelado de lenguaje autoregresivo con tokenizer de 49.152 entradas.
- Razonamiento de tipo dinamico conservativo-disipativo: la formulacion port-Hamiltoniana y metriplectica impone estructura fisica a la evolucion de estados internos.
- Mezcla de informacion entre capas mediante algebra geometrica de Clifford.
- Memoria de contexto larga potencial mediante memoria fraccionaria de Caputo (sin longitud de contexto publicada).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: solo ingles.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Investigacion en arquitecturas fisicamente informadas: el modelo sirve como referencia reproducible para estudiar si las restricciones termodinamicas evitan el congelamiento topologico en redes de tipo sheaf, comparando su curva de perplejidad con la de RMSN estandar.
- Experimentos de modelado de lenguaje a pequena escala: con 193M de parametros y entrenamiento sobre wikitext-103, es adecuado para ablaciones academicas donde el coste computacional debe ser contenido.
- Estudio de plasticidad sostenida: la topologia Thermodynamic Void permite analizar como la conduccion termica inter-capa mantiene la capacidad de reorganizacion de la representacion mas alla del paso 60k.
- Reproduccion de resultados: dado que la model card publica curvas de val_ppl por paso (60k, 70k, 80k, 90k, 100k), el checkpoint permite verificar la mejora reportada frente a RMSN estandar.
- Base para fine-tuning en tareas de ingles: al ser un modelo base con licencia Apache 2.0, puede adaptarse a tareas downstream de clasificacion o generacion en ingles, aunque sin garantias de calidad frente a transformers convencionales.
- Docencia y divulgacion: ilustra de forma concreta como traducir principios de la termodinamica a restricciones de arquitectura y que efecto tienen sobre metricas de entrenamiento.

## Benchmarks y rendimiento

| Modelo | Pasos | wiki_ppl | Topologia |
|---|---|---|---|
| Standard RMSN D=1024 d16 | 100k | 75,3 | Deep Spine M*=1 |
| Best standard RMSN (d20) | 100k | 72,87 | Internal Bulk M*=1 |
| T-RMSN 50k checkpoint | 50k | 77,75 | Dual Resonator |
| T-RMSN D=1024 d16 | 100k | 57,0 | Thermodynamic Void M*=0 |

| Metrica | Valor |
|---|---|
| val_ppl | 59,7 |
| wiki_ppl | 57,0 |
| Mejora frente al mejor RMSN estandar | 15,87 puntos de wiki_ppl (~22% relativo) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 193M de parametros, en fp16 se requieren aproximadamente 0,4 GB solo para pesos; en fp32, unos 0,8 GB. El repo ocupa 1,7 GB, lo que sugiere pesos posiblemente en fp32 o con artefactos adicionales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) cubren el modelo con holgura.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: no se documentan. Al no especificarse el formato de pesos, no puede confirmarse compatibilidad con vLLM, llama.cpp, Ollama o TGI; es probable que requiera el codigo de implementacion propio de DuoNeural.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | wiki_ppl | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RMSN-193M-ThermoRMSN-4Laws-Base | ~193M | no disponible | 57,0 | Apache 2.0 | Hugging Face |
| Standard RMSN D=1024 d16 | ~193M (estimado) | no disponible | 75,3 | no disponible | Referencia en model card |
| Best standard RMSN (d20) | no disponible | no disponible | 72,87 | no disponible | Referencia en model card |

No se dispone de comparativas con modelos transformer convencionales de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con solo 78 descargas y 0 likes: no hay evidencia de validacion independiente de los resultados reportados.
- Entrenado exclusivamente sobre wikitext-103, un corpus de dominio limitado; el rendimiento fuera de ese dominio no esta caracterizado.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No se documenta la longitud de contexto, lo que impide evaluar su idoneidad para tareas de contexto largo.
- No se documenta el formato de pesos ni el pipeline, lo que dificulta su integracion en stacks estandar de inferencia.
- Riesgo de alucinacion propio de un modelo base de 193M sin alineamiento (no se documenta RLHF/DPO).
- Las metricas se presentan como perplejidad sobre wikitext; no hay evaluaciones en tareas downstream que permitan juzgar calidad practica.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks estandar y de soporte comunitario desaconseja su uso en produccion.
- Los resultados de la model card (records de wiki_ppl, topologia Thermodynamic Void) provienen unicamente del autor y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-193M-ThermoRMSN-4Laws-Base
- Tokenizer referenciado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
