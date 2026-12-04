# DuoNeural/RMSN-27M-Omega12-mw36s2-UpstreamSingleton-Topology107

## Resumen

RMSN-27M-Omega12-mw36s2-UpstreamSingleton-Topology107 es un modelo de lenguaje de 27,3 millones de parametros desarrollado por DuoNeural Research dentro de su programa de investigacion "Topological Phase Map". Pertenece a la familia RMSN (Resonant Metriplectic Sheaf Network), una arquitectura propietaria y no convencional que el autor describe mediante conceptos de topologia, solitones y leyes de resonancia (ley Hamming TS, lengua de Arnold, estructuras 3-smooth). No se trata de un transformer estandar, sino de un diseno experimental orientado a estudiar como la factorizacion de dimension, profundidad y anchura de ranura determina el numero de "fibrados" (fiber bundles) activos.

El modelo corresponde a la topologia numero 107 de un barrido sistematico. Su hallazgo cientifico declarado es que la dimension D por si sola no determina el numero de fibrados M_eff: con D=288 y Omega=1/2, una configuracion de M_w=36 y L=16 alcanza M_eff=2, mientras que M_w=72 y L=8 solo alcanza M_eff=1. El modelo reporta una perplejidad de validacion de 109,0 y un exponente de Lyapunov de -0,0023, que el autor interpreta como regimen "Direct True Silent".

Es relevante ahora unicamente en el contexto de investigacion teorica sobre arquitecturas alternativas. No hay evidencia de que sea un modelo de proposito general utilizable en produccion: no se documentan capacidades linguisticas, benchmarks estandar ni idiomas soportados, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network) |
| Parametros totales | 27,3 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (.pt) con pesos en `ckpt['model']` |

Parametros estructurales adicionales declarados por el autor:

| Parametro | Valor |
|---|---|
| Dimension (D) | 288 |
| Profundidad (L) | 16 |
| Anchura de ranura (M_w) | 36 |
| Omega (lengua de Arnold) | 1/2 |
| M_eff (fibrados) | 2 |
| Capas soliton | L1 (singleton aislado) y L3-L6 (cluster mid-quad) |
| val_ppl | 109,0 |
| val_lyap | -0,0023 |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura RMSN se describe como una red de haces ("sheaf network") con formulacion metriplectica y resonante. El diseno se organiza en torno a la relacion Omega = D / (M_w x L), que en este modelo vale 288 / (36 x 16) = 0,5. El autor sostiene una "ley Hamming TS": cuando M_w es 3-smooth (aqui 36 = 2^2 x 3^2, con v3 = 2) y L es menor o igual a 16, el modelo entra en regimen "Direct TS" sin cascada. La distribucion de solitones se fija en una capa aislada (L1) mas un bloque compacto de cuatro capas (L3-L6), dejando las capas 7 a 15 sin solitones.

No se proporciona informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se detalla el mecanismo de atencion ni si existe decodificacion especulativa u otra innovacion de inferencia. La unica indicacion practica es el codigo de carga: un `torch.load` sobre `rmsn_best.pt` que devuelve un diccionario con los pesos bajo la clave `model`. No se documenta tokenizador, configuracion de generacion ni procedimiento de entrenamiento reproducible.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas o vision en la informacion disponible.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni razonamiento multi-paso.
- No se especifican capacidades multilingues ni idiomas cubiertos.
- El unico resultado declarado es una perplejidad de validacion de 109,0 sobre un conjunto de validacion no descrito.
- El autor enmarca el modelo como parte de un estudio de fases topologicas, no como un asistente conversacional.

## Casos de uso

- Investigacion sobre arquitecturas alternativas: el modelo sirve como punto de datos en el barrido "Topological Phase Map" de DuoNeural, permitiendo contrastar la topologia 107 (M_w=36, L=16) con la 99 (M_w=72, L=8) a igual D y Omega. Se usaria cargando el checkpoint en PyTorch y midiendo perplejidad y exponente de Lyapunov sobre el mismo conjunto de validacion.
- Reproduccion de experimentos de dinamica de solitones: util para verificar la ley Hamming TS y la hipotesis de que mayor profundidad a D fija permite mas fibrados (M_eff=2 frente a M_eff=1). Requiere acceso al pipeline de evaluacion del autor, no documentado.
- Estudio de estabilidad de entrenamiento: el valor val_lyap = -0,0023 permite analizar regimenes cercanos al borde del caos en redes pequenas; se emplearia en experimentos de sensibilidad a hiperparametros de la factorizacion (M_w, L).
- Docencia y divulgacion sobre arquitecturas no transformer: con 27,3 M de parametros y 0,3 GB de checkpoint, puede cargarse en CPU para ilustrar conceptos de haces, metriplecticidad y resonancia en un curso avanzado.
- Analisis comparativo de eficiencia de parametros: al ser un modelo diminuto, permite estudiar la relacion entre perplejidad y estructura topologica sin coste computacional significativo, como base para decidir si escalar el diseno.
- Prueba de concepto de carga en pipelines PyTorch: sirve para validar un flujo de `torch.load` y extraccion de pesos, aunque no se recomienda integrarlo en ninguna aplicacion de usuario final por ausencia de tokenizador y de evaluacion linguistica.

## Benchmarks y rendimiento

| Metrica | Topologia #107 (este modelo) | Topologia #99 (referencia del autor) |
|---|---|---|
| Parametros | 27,3 M | no disponible |
| D | 288 | 288 |
| Omega | 1/2 | 1/2 |
| M_w | 36 | 72 |
| L | 16 | 8 |
| M_eff | 2 | 1 |
| val_ppl | 109,0 | 124,4 |
| val_lyap | -0,0023 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica comparacion cuantitativa es interna al programa del autor y se refiere a perplejidad de validacion, sin especificar el corpus ni el tokenizador empleados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 27,3 M de parametros en fp32 el peso ocupa aproximadamente 109 MB, y el checkpoint completo 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican. Por tamano, cualquier GPU con al menos 1 GB de memoria libre es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en cualquier modelo moderno (GTX 1060, RTX 3060, RTX 4090, etc.), aunque no hay guia oficial de despliegue.
- Opciones de despliegue: solo se documenta carga directa con PyTorch (`torch.load`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse tokenizador ni formato GGUF, estas herramientas no son aplicables sin trabajo adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria: la arquitectura RMSN es propietaria y el autor no la contrasta con transformers de tamano similar (por ejemplo, GPT-2 small o TinyLlama) en terminos de perplejidad, benchmarks o calidad linguistica. La unica comparacion existente es con otra topologia de la misma familia (topologia #99), recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Ausencia total de evaluacion linguistica: no hay benchmarks, ejemplos de generacion ni tokenizador documentado, por lo que no puede verificarse que el modelo produzca texto coherente.
- Riesgo de alucinacion: no evaluable, pero al no existir ajuste por instrucciones documentado, no debe usarse como asistente factual.
- Sesgos conocidos: no disponibles; el corpus de entrenamiento no se describe, lo que impide auditar sesgos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero la licencia no implica que el modelo sea funcionalmente apto para produccion.
- Terminologia no estandar: conceptos como "ley Hamming TS", "Direct True Silent" o "lengua de Arnold" no cuentan con validacion independiente en la literatura revisada por pares; deben tratarse como afirmaciones del autor.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, sin senales de uso o validacion por terceros.
- Formato de pesos propietario en un unico `.pt`: requiere PyTorch y conocimiento de la estructura interna (`ckpt['model']`); no hay conversion a safetensors ni a GGUF.
- Fechas de creacion y actualizacion (2026-11-28) posteriores a la mayoria de referencias disponibles; conviene verificar la vigencia del repositorio antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-27M-Omega12-mw36s2-UpstreamSingleton-Topology107
- Paper: no disponible
- Blog o documentacion tecnica: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
