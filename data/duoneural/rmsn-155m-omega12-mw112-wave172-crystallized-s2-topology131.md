# DuoNeural/RMSN-155M-Omega12-mw112-Wave172-Crystallized-s2-Topology131

## Resumen

RMSN-155M-Omega12-mw112-Wave172-Crystallized-s2-Topology131 es un modelo de lenguaje de 154.918.192 parametros publicado por DuoNeural Research bajo la denominacion "Resonant Metriplectic Sheaf Network" (RMSN). El nombre codifica la configuracion experimental: Omega=1/2, ancho de modulo M_w=112, semilla s2, topologia numero 131 y un estado "crystallized" (cristalizado) del entrenamiento. La model card lo presenta como el companero pivotal de la topologia #126 (misma configuracion, semilla s1), y el interes declarado del autor es documentar que dos semillas distintas sobre una configuracion identica producen resultados radicalmente diferentes.

El modelo se presenta con una dimension de modelo D=896, 16 capas (L=16) y M_w=112, situandose por encima del umbral D_casc(112)≈852 que el autor denomina "zona Wave-172". Segun la model card, esa zona es una region de coexistencia donde la interferencia Legendre-KZ puede dar lugar a una cascada perpetua (semilla s1, perplejidad 120,7) o a una cristalizacion en una topologia estable de solitones (semilla s2, perplejidad 73,4). La diferencia de 47,3 puntos de perplejidad entre ambas semillas es el hallazgo central que el autor atribuye al modelo.

La relevancia practica es limitada: el repositorio registra cero descargas y cero "likes", no declara pipeline ni idiomas, y la model card esta orientada a documentar un experimento de dinamica de entrenamiento mas que a describir un modelo utilizable. No se aportan resultados de benchmarks estandar ni detalles sobre el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network); transformer con estructura de haces y solitones por capa, segun la model card |
| Parametros totales | 154.918.192 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 1,9 GB, etiqueta pytorch) |

Parametros adicionales declarados en la model card: D=896, L=16, M_w=112, M_eff=4, semilla s2, solitones en [L0, L9, L11, L15], val_ppl=73,4, val_loss=4,2959 en el paso 100000.

## Arquitectura y entrenamiento

La model card describe una red denominada Resonant Metriplectic Sheaf Network, con una organizacion por capas en la que ciertas capas actuan como "solitones" que anclan la dinamica del entrenamiento. Para esta topologia (semilla s2) los solitones identificados son L0 (ancla singleton inicial, PR=1.000), L9 (singleton intermedio-superficial, PR=1.256), L11 (singleton de bulk medio, PR=1.172) y L15 (singleton terminal, PR=1.000), lo que da M_eff=4. La model card sostiene que el soliton adicional en L11 respecto de la semilla s1 es lo que permite la cristalizacion, al aportar un ancla de fijacion de fase adicional.

El entrenamiento se realizo durante 100000 pasos, con el mejor checkpoint guardado en el paso 100000 (val_loss=4,2959). El autor documenta una oscilacion de Lyapunov en los ultimos 2000 pasos, con entradas repetidas en el rango TS (pasos 97900, 98700 y 99400 con valores entre -0,0040 y -0,0054) y valores adyacentes a TS en los pasos 99600 y 99900, interpretada como evidencia de cristalizacion oscilatoria. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. No se declaran innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva: es la unica capacidad implicita en la denominacion "language-model" y en la metrica de perplejidad reportada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni lista de idiomas.
- No se documenta vision, audio, modo de razonamiento ni ninguna capacidad especial.
- No se documenta ventana de contexto, por lo que no puede confirmarse el manejo de conversaciones multi-turno largas.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: el modelo sirve como evidencia empirica de que dos semillas sobre una configuracion identica pueden divergir en 47,3 puntos de perplejidad; se usaria comparando sus curvas de Lyapunov y su estructura de solitones con las de la topologia #126.
- Reproduccion de experimentos de cristalizacion: dado que la model card documenta la topologia y la semilla, un investigador puede intentar replicar la configuracion (D=896, L=16, M_w=112, s2) y verificar el estado cristalizado con M_eff=4.
- Estudio de anclajes por capa: los solitones L0, L9, L11 y L15 permiten analizar que capas concentran la funcion de fijacion de fase en una red de 16 capas, mediante ablation por capa.
- Docencia y divulgacion: como ejemplo de modelo pequeno (155M) con documentacion detallada de su proceso de entrenamiento, util para explicar conceptos de estabilidad y perplejidad en cursos de aprendizaje profundo.
- Baseline de perplejidad: con val_ppl=73,4 sobre un corpus no especificado, puede usarse como referencia interna en experimentos del mismo grupo, siempre que se conozca el conjunto de validacion original.
- Pruebas de infraestructura de inferencia: al ser un modelo de 155M parametros y 1,9 GB de repo, sirve para validar pipelines de carga de pesos PyTorch antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perplejidad de validacion:

| Metrica | Topologia #126 (s1) | Topologia #131 (s2, este modelo) |
|---|---|---|
| val_ppl | 120,7 | 73,4 |
| val_loss | no disponible | 4,2959 |
| M_eff | 3 | 4 |
| Lyapunov final | -0,6978 (monotono) | oscilatorio (entradas TS repetidas) |
| Estado | cascada perpetua | cristalizado |

No se aportan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, ni se especifica sobre que corpus se calculo la perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el numero de parametros (154,9M), en fp32 ocuparia aproximadamente 0,62 GB de pesos y en fp16/bf16 unos 0,31 GB, a lo que habria que sumar activaciones y cache de atencion (no documentados).
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna con al menos 2-4 GB de VRAM libre deberia poder alojarlo en fp16, aunque no hay confirmacion del autor.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, pero no esta verificado ni documentado.
- Opciones de despliegue: no disponible; el repo usa pesos PyTorch y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no compara con modelos de la misma categoria y no se dispone de datos de rendimiento estandar que permitan una comparacion fiable. La unica comparacion documentada es interna, frente a la topologia #126 del mismo autor:

| Modelo | Parametros | Contexto | val_ppl | Licencia | Estado |
|---|---|---|---|---|---|
| RMSN-155M Topology131 (s2) | 154,9M | no disponible | 73,4 | Apache 2.0 | publicado |
| RMSN-155M Topology126 (s1) | no disponible | no disponible | 120,7 | no disponible | referenciado en la model card |

## Limitaciones y advertencias

- Ausencia total de evaluacion estandar: no hay benchmarks de razonamiento, codigo o matematicas, por lo que no puede recomendarse para tareas de produccion.
- Perplejidad de validacion de 73,4 sobre un corpus no identificado: el valor no es comparable con otros modelos sin conocer el conjunto de validacion.
- Sin idiomas declarados: no puede asumirse soporte de castellano ni de ningun otro idioma concreto.
- Sin contexto declarado: se desconoce la ventana maxima y el comportamiento en secuencias largas.
- Riesgo de alucinacion: inherente a cualquier modelo de lenguaje; no hay evaluacion de fidelidad ni de tasas de alucinacion.
- Sesgos: no documentados; no se describe la composicion del dataset, por lo que no es posible evaluar sesgos de genero, etnia o ideologia.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias sobre el comportamiento del modelo.
- Estado experimental: cero descargas y cero "likes" en el momento de la consulta; la model card esta centrada en fenomenos de entrenamiento y no en uso practico.
- Terminologia no estandar: conceptos como "Wave-172", "Legendre-KZ" o "cristalizacion" no tienen definicion formal en la informacion disponible, lo que dificulta la validacion independiente de las afirmaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuoNeural/RMSN-155M-Omega12-mw112-Wave172-Crystallized-s2-Topology131
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
