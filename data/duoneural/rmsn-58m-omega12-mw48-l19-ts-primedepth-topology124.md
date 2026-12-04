# DuoNeural/RMSN-58M-Omega12-mw48-L19-TS-PrimeDepth-Topology124

## Resumen

RMSN-58M-Omega12-mw48-L19-TS-PrimeDepth-Topology124 es un modelo de lenguaje experimental de 58,8 millones de parametros desarrollado por DuoNeural Research bajo la denominacion de Resonant Metriplectic Sheaf Network (RMSN). Se trata de una variante de investigacion dentro de un barrido sistematico de profundidades (el llamado "mw48 depth sweep") con Omega=1/2, en el que el autor explora como la profundidad de capas (L) y su relacion aritmetica con el ancho (M_w=48) afectan a la configuracion interna de "solitones" (bundles de capas activas).

La relevancia de este checkpoint no reside en su rendimiento bruto, sino en su caracter documental: es la primera profundidad prima (L=19) del barrido y completa la imagen por debajo del umbral D_min=504 de las topologias TS directas. El autor formula una conjetura estructural (la "L0 Anchor Law", segun la cual L mod 4 = 0 implica que la capa 0 actua como ancla ascendente) que este modelo, con L mod 4 = 3, contribuye a refutar o matizar.

Con 58.804.468 parametros, perplexidad de validacion de 125,9 y un regimen declarado de Lyapunov estable en los ultimos 1000 pasos, el modelo esta claramente orientado a experimentacion arquitectonica, no a produccion. La model card no documenta composicion del dataset, numero de tokens de entrenamiento ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), transformer con topologia de solitones; D=456, L=19, M_w=48, M_eff=3 |
| Parametros totales | 58.804.468 |
| Parametros activos | no disponible (M_eff=3 hace referencia a bundles de capas, no a expertos MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,7 GB, presumiblemente PyTorch; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura declarada es una RMSN (Resonant Metriplectic Sheaf Network), una variante de transformer con una organizacion de capas en "solitones": subconjuntos de capas que se agrupan funcionalmente. En este checkpoint, con profundidad L=19 (prima), los solitones son tres —[L1, L5, L7]— y todos estan aislados, sin pares adyacentes, lo que el autor interpreta como la configuracion mas "atomizada" del barrido mw48. La dimension del modelo es D=456 y el ancho de referencia M_w=48.

El autor propone una conjetura estructural, la "L0 Anchor Law": cuando L mod 4 = 0, la capa 0 actua como ancla ascendente de los solitones; cuando L mod 4 ≠ 0 (como aqui, L=19, L mod 4 = 3), el anclaje se desplaza a L1 o superior. La interpretacion fisica sugerida es una alineacion cuaternaria entre la estructura de capas y M_w=48=4×12. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. Tampoco se detalla el mecanismo de atencion ni si se emplean tecnicas como decodificacion especulativa o attention lineal. El unico dato de entrenamiento disponible es la perplexidad de validacion (125,9) y la estabilidad de Lyapunov (100 % de los ultimos 1000 pasos).

## Capacidades

- Generacion de texto autoregresiva a nivel de modelo de lenguaje base (no se documenta ajuste por instrucciones).
- Razonamiento y codigo: no disponible; no hay evaluaciones publicadas que lo confirmen.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales: no se declaran modos de razonamiento, vision ni audio. La unica caracteristica diferencial es la organizacion estructural en solitones y la conjetura L0 Anchor Law.

## Casos de uso

- Investigacion en arquitecturas de transformer: el modelo sirve como punto de datos en el barrido de profundidades mw48, permitiendo contrastar la conjetura L0 Anchor Law con L=16, L=18 y L=20.
- Estudio de estabilidad dinamica: con Lyapunov estable declarado en los ultimos 1000 pasos, es util para analizar regimenes de entrenamiento estables en redes pequenas.
- Reproduccion de experimentos: al estar bajo Apache 2.0 y pesar 0,7 GB, se puede replicar el entrenamiento y las mediciones de perplexidad en hardware modesto.
- Docencia y divulgacion: su tamano (58,8 M de parametros) permite ejecutarlo en una unica GPU consumer para demostrar conceptos de perplexidad y estabilidad.
- Pruebas de hipotesis estructurales: util para validar o refutar la relacion entre L mod 4 y el anclaje de solitones en topologias TS directas (D < D_min=504).
- Baseline para modelos pequenos: sirve como referencia de perplexidad (125,9) en tareas de modelado de lenguaje a escala reducida.
- No se recomienda su uso en produccion, atencion al cliente ni generacion de codigo, dado que no hay evidencia de calidad en esas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perplexidad de validacion:

| Metrica | Valor |
|---|---|
| val_ppl | 125,9 |
| Estabilidad de Lyapunov (ultimos 1000 pasos) | Estable 100 % |
| Parametros | 58.804.468 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: con 58,8 M de parametros, en FP32 ocupa aproximadamente 235 MB; en FP16 unos 118 MB; en cuantizacion de 8 bits unos 59 MB. El repo de 0,7 GB sugiere que puede incluir checkpoints u optimizador, no solo pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien cabe en CPU.
- Cabe en GPU consumer: si, con amplio margen en cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo PyTorch personalizado, probablemente requiera el codigo del autor para cargar la topologia de solitones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma familia RMSN ni alternativas con topologia de solitones. Como referencia de escala, un modelo denso de ~58 M de parametros es comparable en tamano a variantes pequenas de GPT-2 (124 M) o a modelos tipo TinyLlama, pero no hay datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo de investigacion: no hay evidencia de ajuste por instrucciones ni de calidad en tareas practicas; la perplexidad de 125,9 es alta para estandares de produccion.
- Sesgos conocidos: no documentados; al no declararse composicion del dataset ni idiomas, no es posible evaluar sesgos.
- Riesgo de alucinacion: no evaluado; al ser un modelo base sin alineamiento documentado, el riesgo es presumiblemente alto.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar su uso en conversaciones multi-turno o en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset subyacente impide verificar la procedencia de los datos de entrenamiento.
- Caveat para produccion: la arquitectura RMSN con topologia de solitones es no estandar; es probable que requiera codigo especifico del autor para cargar y ejecutar el modelo, lo que anade riesgo de mantenimiento.
- Fecha de creacion inusual (2026-11-29) y cero descargas/likes: el checkpoint no cuenta con validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-58M-Omega12-mw48-L19-TS-PrimeDepth-Topology124
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
