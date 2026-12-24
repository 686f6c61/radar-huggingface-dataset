# BurnyCoder/diffusion-hyperconnections-attention-residuals-llm

## Resumen

Diffusion-hyperconnections-attention-residuals-llm es una coleccion de checkpoints de investigacion publicados por BurnyCoder (Hypercurious Lab, Libor "Burny" Burian) que compara variantes de arquitecturas residuales aplicadas a difusion de texto: residuales estandar (Plain), hyper-connections con manifold (mHC), Block Attention Residuals (AttnRes), un hibrido de ambos y Multi-Stream Attention Residuals (MSAR). Cada modelo tiene entre 6,10 y 6,55 millones de parametros y esta entrenado desde cero para continuar historias cortas en ingles del dataset TinyStories.

El objetivo es experimental: medir si dos mecanismos distintos para transportar informacion entre capas (mHC, que mantiene varios estados, y AttnRes, que lee capas anteriores) mejoran la misma prediccion cuando se combinan. Los resultados publicados indican que el hibrido supera a AttnRes solo en difusion, pero no supera de forma estadisticamente significativa a mHC solo; en autoregresion, mHC + AttnRes supera a ambos hibridos de difusion. FineWeb-Edu se uso unicamente para evaluacion.

Es relevante como material reproducible de investigacion sobre alternativas a las conexiones residuales clasicas en transformers de difusion, con codigo, paper y demos interactivas publicadas. No es un modelo listo para produccion: carece de instruccion tuning, licencia declarada y soporte multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con difusion de texto y conexiones residuales alternativas (Plain, mHC, AttnRes, hibrido mHC+AttnRes y MSAR) |
| Parametros totales | 6,10-6,55 M por checkpoint |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye pesos en ONNX y safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento

Los checkpoints comparten un backbone transformer pequeno de aproximadamente 6,1-6,55 millones de parametros y difieren en el mecanismo de conexion entre capas. Plain usa residuales estandar; mHC (Manifold-constrained hyper-connections, arXiv:2512.24880) mantiene varios estados entre capas; AttnRes (Block Attention Residuals, arXiv:2603.15031) permite leer las salidas de capas anteriores; el hibrido suma ambas senales y MSAR es una variante de streams multiples. Se evaluan tres objetivos: difusion enmascarada (masked), difusion por bloques (block) y autoregresion (AR).

El entrenamiento se hizo desde cero sobre TinyStories (karpathy/tinystories-gpt4-clean) en ingles, con varios seeds emparejados. FineWeb-Edu solo se empleo para evaluar transferencia. No se documenta instruction tuning, RLHF ni DPO. La innovacion principal es el estudio controlado de como combinar dos familias de residuales avanzadas y su significacion estadistica con correccion de comparaciones multiples.

## Capacidades

- Generacion de texto autoregresiva y por difusion (enmascarada y por bloques) en ingles.
- Continuacion y finalizacion de historias cortas estilo TinyStories.
- Comparacion experimental entre arquitecturas residuales (Plain, mHC, AttnRes, hibrido, MSAR).
- Inferencia de pesos en safetensors y ONNX, con scripts para reproducir checkpoints.
- No dispone de: tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio, modo thinking ni capacidades multilingues.

## Casos de uso

- Investigacion academica sobre conexiones residuales: comparar en igualdad de condiciones mHC, AttnRes y su hibrido con residuales estandar en un benchmark controlado (TinyStories) y con varios seeds.
- Reproduccion de experimentos: los scripts del repositorio permiten reentrenar cada variante y replicar las tablas de loss y tiempos de entrenamiento.
- Estudio de modelos de difusion de texto: usar las variantes masked y block diffusion para analizar el efecto del objetivo de difusion frente a autoregresion con los mismos datos.
- Prototipado de demos educativas: la demo web de chat permite completar historias y mostrar el comportamiento de cada arquitectura.
- Prueba de transferencia a texto web: evaluar los checkpoints entrenados en TinyStories sobre FineWeb-Edu para medir generalizacion de arquitectura.
- Experimentos de bajo presupuesto de computo: modelos de ~6 M de parametros tienen costes de entrenamiento e inferencia muy reducidos, adecuados para laboratorios con recursos limitados.
- Punto de partida para investigar nuevas combinaciones de residuales: el codigo y las configuraciones de entrenamiento sirven de base para probar variantes adicionales.

## Benchmarks y rendimiento

Los datos de la model card son losses en nats por token en TinyStories (menor es mejor), con el tiempo de entrenamiento en minutos entre parentesis.

| Ruta | Masked loss | Block loss | AR loss |
|---|---|---|---|
| Plain | 2,0816 (12,89) | 1,8711 (21,47) | 1,4564 (12,32) |
| mHC | 2,0410 (32,07) | 1,8322 (66,15) | 1,4363 (31,19) |
| AttnRes | 2,0558 (24,46) | 1,8541 (48,31) | 1,4454 (23,57) |
| Hibrido | 2,0449 (46,16) | 1,8323 (94,48) | 1,4312 (44,89) |
| MSAR | 2,0510 (39,27) | 1,8484 (76,78) | 1,4288 (37,84) |

Ganancia del hibrido frente a modelos de dos componentes (nats/token; valor positivo favorece al hibrido):

| Modelo de dos componentes | Ganancia masked | p masked (ajustada) | Ganancia block | p block (ajustada) |
|---|---|---|---|---|
| Diff + mHC | -0,00393 | 0,061 | -0,00010 | 1,000 |
| Diff + AttnRes | +0,01088 | <0,001 | +0,02176 | <0,001 |
| mHC + AttnRes (AR) | -0,61377 | <0,001 | -0,40117 | <0,001 |

Transferencia a FineWeb-Edu: el hibrido masked supero a mHC con +0,03327 nats/token (2 de 3 seeds); el hibrido block no obtuvo ganancia significativa. Entre seeds, ninguna diferencia fue estadisticamente significativa con 3 seeds emparejados. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por tamano (~6,1-6,55 M de parametros), la inferencia cabe con holgura en cualquier GPU consumer y previsiblemente en CPU.
- GPU recomendadas: no se especifican; para entrenar los modelos completos, la model card indica que los tiempos se midieron en minutos y se centran en experimentos ligeros.
- Cualquier GPU consumer actual deberia ejecutar la inferencia sin problemas.
- Despliegue: inferencia con los scripts propios (uv y Git en Windows x64 para reproducir el primer batch del hibrido masked), y pesos en ONNX y safetensors; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo hay tiempos de entrenamiento por ruta (12-94 minutos segun modelo y objetivo).

## Comparativa con modelos similares

No disponible. El propio repositorio compara cinco variantes internas (Plain, mHC, AttnRes, hibrido, MSAR), pero no se han publicado comparaciones con modelos externos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion sin instruction tuning: puede repetirse o inventar hechos.
- Solo ingles; no hay soporte multilingue.
- La licencia no esta declarada, por lo que no se pueden asumir permisos de uso comercial.
- Base muy pequena (~6 M de parametros) y datos limitados a TinyStories para entrenamiento, con FineWeb-Edu solo para evaluacion.
- Con 3 seeds, las pruebas de significacion tienen p=0,25 incluso con 3 victorias de 3, segun la model card; las diferencias entre seeds no son concluyentes.
- Diferencias pequenas de loss en nats/token: no existen benchmarks estandar para validar utilidad practica mas alla del experimento.
- No hay documentacion de cuantizacion, contexto maximo ni datos de latencia, lo que dificulta planificar despliegues en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm
- Repositorio GitHub: https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm
- Demo de chat: https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html
- Resultados interactivos: https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#scores
- Paper con animaciones: https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/paper.html
- Coleccion en Hugging Face: https://huggingface.co/collections/BurnyCoder/residual-architectures-in-text-diffusion-6b27136da20210a27c83e5b2
- Referencia mHC: https://arxiv.org/abs/2512.24880
- Referencia AttnRes: https://arxiv.org/abs/2603.15031
- Dataset de entrenamiento: https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean
- Dataset de evaluacion: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
