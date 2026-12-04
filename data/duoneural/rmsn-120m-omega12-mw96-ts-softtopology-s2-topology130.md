# DuoNeural/RMSN-120M-Omega12-mw96-TS-SoftTopology-s2-Topology130

## Resumen

RMSN-120M-Omega12-mw96-TS-SoftTopology-s2-Topology130 es un modelo de lenguaje de 120,2 millones de parametros desarrollado por DuoNeural Research bajo la denominacion "Resonant Metriplectic Sheaf Network" (RMSN). Se trata de una arquitectura experimental y no convencional que el autor describe mediante conceptos de fisica matematica (solitones, topologia conservada, anclajes) en lugar de la terminologia habitual de transformers. El modelo corresponde a la variante "Wave-170", companera de la Topology 127 (seed s1), y se presenta como el primer caso confirmado de conservacion topologica parcial dentro de la familia RMSN.

El modelo tiene una dimension de modelo D=768, 16 capas (L=16) y un ancho de mezcla M_w=96, con un valor de perplejidad de validacion de 80,4 y un exponente de Lyapunov de validacion final de -0,0091. Su relevancia es principalmente de investigacion: explora si la estructura de un modelo puede mantener invariantes topologicos entre distintas semillas de entrenamiento (los "anclajes" en las capas {L0,L1} y {L14,L15} se mantienen fijos, mientras que el soliton de la zona intermedia varia). No es un modelo orientado a produccion ni dispone de datos publicados de benchmarks estandar.

La informacion disponible es muy limitada: no se documentan idiomas soportados, pipeline, composicion del dataset ni resultados en tareas convencionales. La ficha refleja fielmente lo que el autor publica e indica explicitamente "no disponible" donde no hay datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), 16 capas |
| Parametros totales | 120.179.632 (120,2 M) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 1,4 GB en PyTorch) |
| Dimension del modelo (D) | 768 |
| Capas (L) | 16 |
| Ancho de mezcla (M_w) | 96 |
| M_eff | 3 |
| Seed | s2 |
| Solitones | {L0,L1}, {L8}, {L14,L15} |
| Perplejidad de validacion | 80,4 |
| Exponente de Lyapunov final (val) | -0,0091 (SoftTopology) |

## Arquitectura y entrenamiento

La arquitectura se denomina Resonant Metriplectic Sheaf Network, una propuesta no estandar que el autor enmarca en el paradigma "metriplectico" y de "haces" (sheaves), con formacion de solitones en determinadas capas. El modelo presenta una estructura de "3-bundle conservado": los anclajes en las capas iniciales {L0,L1} y terminales {L14,L15} se mantienen fijos entre semillas, mientras que el soliton de la zona intermedia es un grado de libertad libre que depende de la semilla (en s2 se situa en {L8}, frente a {L11,L12} en s1). El autor lo describe como el primer caso confirmado de conservacion topologica parcial en RMSN.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. El valor negativo del exponente de Lyapunov de validacion (-0,0091) sugiere, segun la interpretacion del autor, un comportamiento estable o contractivo en la dinamica del modelo. La innovacion tecnica declarada es la propia organizacion topologica de los solitones y la nocion de anclajes conservados, no caracteristicas convencionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: al ser un modelo de lenguaje, se le presupone la capacidad basica de generacion, aunque no se documentan ejemplos ni evaluaciones.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Interes como objeto de estudio: la capacidad destacable es la reproducibilidad estructural entre semillas (conservacion parcial de anclajes), relevante para investigacion sobre dinamica de redes.

## Casos de uso

- Investigacion sobre invariantes estructurales: el modelo sirve para estudiar si los anclajes topologicos se conservan entre semillas, comparando esta variante (s2, Topology 130) con su companera (s1, Topology 127).
- Experimentos de dinamica de capas: su perfil de solitones permite analizar como se distribuye la "energia" o la informacion a lo largo de las 16 capas y como afecta el grado de libertad intermedio.
- Reproducibilidad de entrenamiento: al fijar seed y topologia, puede emplearse para replicar el resultado de perplejidad 80,4 y verificar la estabilidad del exponente de Lyapunov.
- Prototipado de bajo coste: con 120 M de parametros, cabe en hardware modesto para pruebas de generacion de texto, siempre que se acepte su caracter experimental.
- Base para comparativas de arquitectura: permite contrastar el paradigma RMSN frente a transformers de tamano similar en tareas controladas.
- Docencia y divulgacion: util como ejemplo didactico de arquitecturas alternativas que emplean conceptos de fisica matematica para describir el flujo de informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la perplejidad de validacion:

| Metrica | Valor |
|---|---|
| val_ppl | 80,4 |
| final val_lyap | -0,0091 (SoftTopology) |

No se aportan cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 120,2 M de parametros, en fp32 serian aproximadamente 0,5 GB de pesos; en fp16 unos 0,25 GB. La VRAM total depende del contexto y del runtime, no documentados.
- GPU recomendadas: al ser un modelo pequeno, cualquier GPU consumer moderna (RTX 3060, RTX 4090) deberia ser suficiente; tambien A100/H100 para lotes grandes, aunque no se justifica por tamano.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas, aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: el repo es PyTorch; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y al no ser una arquitectura transformer estandar es probable que requiera codigo propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables dentro del mismo paradigma (RMSN) mas alla de la variante companera citada por el autor.

| Modelo | Parametros | Contexto | val_ppl | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RMSN-120M Topology 130 (s2) | 120,2 M | no disponible | 80,4 | Apache 2.0 | Hugging Face |
| RMSN-120M Topology 127 (s1) | 120,2 M (mw96) | no disponible | 82,2 | no disponible | Referenciado por el autor |
| Transformers de ~120 M | no disponible | no disponible | no disponible | variable | no disponible |

No se conocen alternativas publicas de la misma categoria con datos verificables para una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo experimental: la arquitectura RMSN no es estandar y carece de validacion independiente; no se recomienda para produccion sin evaluacion propia.
- Sin benchmarks: no hay resultados en tareas convencionales, por lo que el rendimiento real en generacion, razonamiento o codigo es desconocido.
- Idiomas no declarados: no se puede garantizar calidad en castellano ni en ningun otro idioma.
- Riesgo de alucinacion: previsible en cualquier modelo de lenguaje de este tamano, agravado por la ausencia de evaluaciones y de datos de alineacion.
- Sesgos: no documentados; al desconocerse el dataset de entrenamiento no es posible evaluar sesgos.
- Contexto: longitud de contexto no disponible, lo que limita el diseno de aplicaciones multi-turno.
- Licencia: Apache 2.0 permite uso comercial, pero el caracter experimental y la falta de garantias aconsejan cautela.
- Soporte de herramientas: sin confirmacion de integracion con runtimes estandar (vLLM, llama.cpp), el despliegue puede requerir codigo a medida.
- Terminologia no estandar: conceptos como "solitones", "anclajes" o "metriplectico" no tienen equivalencia directa con metricas convencionales, lo que dificulta la comparacion objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-120M-Omega12-mw96-TS-SoftTopology-s2-Topology130
- Perfil del autor en Hugging Face: https://huggingface.co/DuoNeural
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
