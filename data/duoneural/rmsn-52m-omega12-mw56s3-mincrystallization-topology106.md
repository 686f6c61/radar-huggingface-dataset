# DuoNeural/RMSN-52M-Omega12-mw56s3-MinCrystallization-Topology106

## Resumen

RMSN-52M-Omega12-mw56s3-MinCrystallization-Topology106 es un modelo de lenguaje de 51,7 millones de parametros desarrollado por DuoNeural Research dentro de su linea de investigacion Resonant Metriplectic Sheaf Network (RMSN). Se trata de un checkpoint experimental perteneciente al "Topological Phase Map" del autor, un estudio sistematico de distintas configuraciones topologicas de la arquitectura RMSN, no de un modelo orientado a produccion. La variante concreta corresponde a la topologia numero 106, descrita como "crystallization upstream minima" con un valor de Omega (Arnold Tongue) de 1/2.

El modelo se presenta como un language model con arquitectura propia no convencional, con 448 dimensiones, 16 capas y un ancho de slot de 56. El autor reporta una perplexity de validacion de 107,6 y un exponente de Lyapunov de -0,0046, que etiqueta como "Post-Cascade True Silent". La nomenclatura (solitones, cascadas, detuning de Farey, multistabilidad) sugiere un marco teorico propio inspirado en sistemas dinamicos y fisica de ondas, sin correspondencia directa con las arquitecturas transformer o MoE habituales.

Su relevancia actual es limitada: el repositorio registra cero descargas y cero likes, no hay pipeline declarado ni idiomas soportados, y la model card no documenta datos de entrenamiento, benchmarks estandar ni proceso de alineamiento. Debe tratarse como material de investigacion reproducible, no como un modelo listo para uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network) |
| Parametros totales | 51,7M (52M) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (.pt, diccionario con clave 'model') |

Parametros estructurales adicionales declarados en la model card:

| Parametro | Valor |
|---|---|
| Dimension (D) | 448 |
| Profundidad (L) | 16 |
| Ancho de slot (M_w) | 56 |
| Omega (Arnold Tongue) | 1/2 |
| M_eff (fiber bundles) | 2 |
| Capas soliton | [L0, L1, L3] (par upstream L0-L1 + singleton L3) |
| Topologia | #106, 1-cascade Post-Cascade TS (Farey p=7) |
| val_ppl | 107,6 |
| val_lyap | -0,0046 |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura RMSN se define en la model card como una red de haces (sheaf) con formulacion metriplectica y resonante, con 16 capas de dimension 448 y un ancho de slot de 56. El autor describe un fenomeno de "crystallization" en el que solo tres solitones (M*=3) se concentran en la region upstream (capas 0 a 3 de 16), quedando las capas 4 a 15 libres de solitones. El checkpoint se enmarca en un barrido de topologias con detuning de Farey: para M_w=56=2^3x7, el detuning es delta=1/112=0,00893, y la cascada sigue la ley de Farey con p=7.

No se documenta el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se detalla el mecanismo de atencion ni el algoritmo de decodificacion. La informacion disponible se limita a metricas de validacion interna (perplexity y exponente de Lyapunov) y a la comparacion entre semillas del barrido: las semillas s1, s2 y s3 producen topologias #84, #97 y #106 con M_eff de 4, 5 y 2 respectivamente, y perplexities en torno a 106,0, 107,4 y 107,6. El autor interpreta este rango {2, 4, 5} como la mayor multistabilidad observada para Farey p=7, frente al rango {3, 4} de Farey p=13 (mw52).

## Capacidades

- Generacion de texto: el modelo se declara como language model, pero no se documentan tareas concretas ni evaluaciones cualitativas.
- Razonamiento, codigo y matematicas: no disponible; no hay benchmarks ni ejemplos en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el campo de idiomas figura como no disponible.
- Capacidades especiales: no se declaran modos de pensamiento, vision ni audio. La unica "capacidad" documentada es de naturaleza estructural (topologia #106 con cristalizacion upstream minima y comportamiento "True Silent" segun el exponente de Lyapunov).

## Casos de uso

- Investigacion en arquitecturas alternativas: el checkpoint sirve para reproducir el barrido topologico del autor y comparar la topologia #106 con las topologias #84 y #97 de las otras semillas, usando las perplexities reportadas (~106,0, ~107,4 y 107,6) como referencia.
- Estudio de dinamica de sistemas: el valor de Lyapunov de -0,0046 y el concepto de "Post-Cascade True Silent" permiten analizar la estabilidad del modelo en el marco teorico del autor, aunque sin validacion externa.
- Reproducibilidad de experimentos: al ser un checkpoint PyTorch de 0,6 GB con licencia Apache 2.0, puede cargarse en CPU con `torch.load(..., map_location='cpu')` para inspeccionar los pesos y verificar la estructura declarada (D=448, L=16, M_w=56).
- Docencia y divulgacion: como ejemplo de nomenclatura y metodologia de investigacion heterodoxa en modelos de lenguaje, util para discutir como se reportan resultados cuando no se usan benchmarks estandar.
- Pruebas de infraestructura de carga de checkpoints: su tamano reducido permite validar pipelines internos de carga de pesos `.pt` antes de pasar a modelos mayores.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos ni ninguna tarea aplicada, dado que no hay evidencia de calidad fuera de la perplexity interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perplexity de validacion interna:

| Metrica | Topologia #106 (s3) | Topologia #97 (s2) | Topologia #84 (s1) |
|---|---|---|---|
| val_ppl | 107,6 | ~107,4 | ~106,0 |
| M_eff | 2 | 5 | 4 |
| val_lyap | -0,0046 | no disponible | no disponible |

No hay datos de MMLU, HumanEval, GSM8K ni de comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en fp32 para los 51,7M de parametros, mas el overhead del runtime; el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por capacidad; no se dispone de datos de throughput ni de latencia.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de memoria libre (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: la model card solo documenta carga directa con PyTorch (`torch.load`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser una arquitectura transformer estandar es improbable que estos motores la soporten sin adaptacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia RMSN en la informacion proporcionada, y la arquitectura no es directamente equiparable a transformers de ~50M de parametros (por ejemplo, variantes pequenas de GPT-2 o modelos tipo TinyLlama) porque no comparte la misma formulacion ni se han publicado benchmarks comunes.

| Modelo | Parametros | Contexto | Licencia | Benchmark comun |
|---|---|---|---|---|
| RMSN Topology #106 | 51,7M | no disponible | Apache 2.0 | no disponible |
| Alternativas transformer ~50M | no disponible en esta ficha | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de benchmarks estandar: no hay evidencia de calidad en tareas de lenguaje reales; la perplexity de 107,6 es alta y no comparable con modelos alineados.
- Sin documentacion de datos de entrenamiento: se desconoce la composicion del corpus, lo que impide evaluar sesgos, contaminacion o cobertura linguistica.
- Idiomas no declarados: no se puede asumir soporte de castellano ni de ningun otro idioma.
- Riesgo de alucinacion: no evaluado; sin datos de alineamiento ni de evaluaciones de fidelidad.
- Formato de pesos no estandar: el checkpoint `.pt` requiere `torch.load` y no es compatible con ecosistemas GGUF/safetensors sin conversion manual.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias; el uso en produccion seria responsabilidad del integrador.
- Modelo de investigacion con cero descargas y cero likes: sin comunidad, sin issues documentados y sin soporte.
- Nomenclatura no verificada por terceros: terminos como "True Silent", "crystallization" o "Arnold Tongue" pertenecen al marco del autor y no cuentan con validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-52M-Omega12-mw56s3-MinCrystallization-Topology106
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
