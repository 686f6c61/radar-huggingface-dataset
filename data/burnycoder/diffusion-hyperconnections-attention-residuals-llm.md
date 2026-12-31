# BurnyCoder/diffusion-hyperconnections-attention-residuals-llm

## Resumen
BurnyCoder/diffusion-hyperconnections-attention-residuals-llm es una coleccion de checkpoints de investigacion de 6,10 a 6,55 millones de parametros que estudia arquitecturas residuales en modelos de difusion para texto. El autor es Libor "Burny" Burian (Hypercurious Lab) y el objetivo es responder a una pregunta tecnica concreta: si dos mecanismos de transporte de informacion entre capas, las manifold-constrained hyper-connections (mHC) y las Block Attention Residuals (AttnRes), pueden mejorar la misma prediccion de forma aditiva cuando se combinan en una arquitectura hibrida.

El modelo se entrena desde cero con datos en ingles de TinyStories (karpathy/tinystories-gpt4-clean) y se evalua tambien en FineWeb-Edu (HuggingFaceFW/fineweb-edu), que no se usa en entrenamiento. La relevancia actual es metodologica mas que de producto: los resultados se publican con pruebas estadisticas corregidas por comparaciones multiples (Holm), intervalos de confianza, preregistro y tres semillas, algo poco habitual en modelos de este tamano y util como referencia reproducible para quienes investigan difusion de texto, residual streams y arquitecturas hibridas.

No es un modelo instructivo ni listo para produccion: es un artefacto de investigacion, sin ajuste por instrucciones, con capacidad limitada al ingles y con un unico proposito claro, la continuacion de pasajes narrativos cortos. Se distribuye con pesos safetensors y ONNX, y su repo ocupa 1,7 GB por incluir multiples variantes (Plain, mHC, AttnRes, Hybrid y MSAR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mecanismos residuales alternativos (residuales estandar, mHC, AttnRes, hibrido mHC+AttnRes y Multi-Stream Attention Residuals); objetivos de difusion enmascarada y por bloques, ademas de autoregresivo de comparacion |
| Parametros totales | 6,10-6,55 M por checkpoint (rango declarado en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors y ONNX; no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors y ONNX |
| Tamano del repositorio | 1,7 GB |
| Pipeline | text-generation |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
La familia compara cinco variantes sobre una base transformer comun de ~6 millones de parametros: Plain (residuales estandar), mHC (manifold-constrained hyper-connections, que mantienen varios estados entre capas), AttnRes (Block Attention Residuals, que leen capas anteriores), Hybrid (suma de ambas senales) y MSAR (Multi-Stream Attention Residuals). Cada variante se entrena con dos objetivos de difusion, mascara y por bloques, y se compara contra pares y contra una version autoregresiva de referencia. La innovacion tecnica esta en el diseno experimental: se registra a priori la hipotesis principal y se aplican tests apareados post hoc sobre 2.048 historias con correccion de Holm sobre 12 comparaciones entre historia y web.

El entrenamiento se hace desde cero sobre TinyStories para las historias y se evalua transferencia en FineWeb-Edu sin entrenamiento previo en ese corpus. No hay datos de RLHF, DPO ni ajuste por instrucciones. Los resultados de la model card indican que, en difusion enmascarada, el hibrido obtiene 2,0449 nats por token frente a 2,0410 de mHC y 2,0558 de AttnRes; en difusion por bloques, 1,8323 frente a 1,8322 de mHC y 1,8541 de AttnRes. El par autoregresivo mHC+AttnRes obtiene la mejor perdida global (1,4288 con MSAR en autoregresivo). mHC solo es la variante mas rapida de entrenar entre las mejoradas en perdida, mientras que Plain es la mas rapida en todos los objetivos.

## Capacidades
- Generacion y continuacion de texto en ingles sobre pasajes narrativos cortos del dominio de TinyStories.
- Generacion no autoregresiva mediante difusion (objetivo enmascarado y por bloques), ademas de la variante autoregresiva incluida como comparacion.
- Exploracion experimental de mecanismos de conexiones residuales: mHC, AttnRes, hibrido y MSAR.
- Evaluacion controlada de transferencia a FineWeb-Edu y de perdida de prediccion de finales de pasaje.
- No dispone de soporte de tool calling ni function calling documentado.
- No dispone de modo de razonamiento (thinking) ni de vision, audio u otras modalidades.
- No cuenta con ajuste por instrucciones ni con capacidad conversacional entrenada.
- Multilingue: no; solo ingles.

## Casos de uso
- Investigacion reproducible sobre residual streams: el repositorio sirve para replicar comparaciones entre mHC, AttnRes y su combinacion con un protocolo preregistrado y tests con correccion de Holm, algo directamente reutilizable en laboratorios que estudian arquitecturas transformer alternativas.
- Estudio de difusion de texto a pequena escala: los checkpoints permiten analizar la brecha entre difusion enmascarada, difusion por bloques y autoregresion en un rango de 6 millones de parametros, util para prototipar antes de escalar.
- Evaluacion de tecnicas de atencion a capas anteriores: AttnRes y MSAR pueden probarse como bloque de investigacion en nuevos experimentos con conjuntos de datos narrativos, comparando perdida y tiempo de entrenamiento por semilla.
- Docencia e ilustracion de resultados experimentales: la paginas interactivas del autor (graficas por semilla, tabla de puntuaciones) permiten explicar diferencias de perdida en nats por token y la importancia de la correccion por comparaciones multiples.
- Pruebas de transferencia de dominio: el uso de FineWeb-Edu solo en evaluacion ofrece un escenario de test para medir si una mejora arquitectonica localizada en TinyStories generaliza a texto web educativo.
- Generacion de continuaciones de historias cortas en entornos de demostracion: con el checkpoint cargado en local, se pueden completar pasajes de juguete para probar la fluidez del modelo, asumiendo repeticiones y posibles hechos inventados.

## Benchmarks y rendimiento
La model card publica la perdida media (nats por token) y el tiempo medio de entrenamiento en minutos entre semillas para la prediccion de finales de pasaje:

| Ruta | Perdida enmascarada (min) | Perdida por bloques (min) | Perdida autoregresiva (min) |
|---|---|---|---|
| Plain | 2,0816 (12,89) | 1,8711 (21,47) | 1,4564 (12,32) |
| mHC | **2,0410** (32,07) | **1,8322** (66,15) | 1,4363 (31,19) |
| AttnRes | 2,0558 (24,46) | 1,8541 (48,31) | 1,4454 (23,57) |
| Hybrid | 2,0449 (46,16) | 1,8323 (94,48) | 1,4312 (44,89) |
| MSAR | 2,0510 (39,27) | 1,8484 (76,78) | **1,4288** (37,84) |

Ganancia del modelo de tres componentes frente a pares (perdida del par menos perdida del hibrido; positivo favorece al hibrido):

| Modelo de dos componentes | Ganancia enmascarada | p ajustada | Ganancia por bloques | p ajustada |
|---|---|---|---|---|
| Diffusion + mHC | -0,00393 | 0,061 | -0,00010 | 1,000 |
| Diffusion + AttnRes | +0,01088 | <0,001 | +0,02176 | <0,001 |
| mHC + AttnRes (AR) | -0,61377 | <0,001 | -0,40117 | <0,001 |

Otros datos publicados: en FineWeb-Edu, el hibrido enmascarado supera a ambos pares de difusion, con una ganancia de +0,03327 sobre mHC en 2 de 3 semillas, mientras que el hibrido por bloques no mejora de forma significativa. Frente a la linea base de residuales estandar, la difusion enmascarada mejora +0,01148 nats por token mas que la autoregresion. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 12-14 MB en fp16 (6,10-6,55 M de parametros), mas el estado de multiples semillas/checkpoints si se cargan varias variantes a la vez; el repo completo ocupa 1,7 GB en disco.
- GPU recomendadas: cualquier GPU moderna; el modelo cabe sobradamente en RTX 4090, RTX 3060 o incluso en CPU para inferencia en lotes pequenos.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 1 GB de VRAM libre; incluso en CPU es viable por su tamano.
- Opciones de despliegue: safetensors con PyTorch, ONNX Runtime para los pesos en ONNX y checkpoints ligeros de tipo llama.cpp/Ollama si se construye un GGUF a partir de la arquitectura; vLLM y TGI no estan documentados para esta arquitectura experimental.
- Latencia y throughput: no disponibles; la model card solo informa de tiempos de entrenamiento (12-95 minutos por variante y objetivo), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo / paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder diffusion-hyperconnections-attention-residuals | 6,10-6,55 M | No disponible | Difusion y autoregresion sobre TinyStories, investigacion de residuales | No disponible | Hugging Face, ONNX y safetensors |
| TinyStories GPT (Karpathy) | Similar en rango (millones) | No disponible | Autoregresivo, continuacion de historias | No disponible | Dataset y modelos de la comunidad |
| mHC (referencia arXiv 2512.24880) | No comparable en la informacion | No disponible | Metodo de hyper-conexiones con restriccion de variedad | No disponible | Paper |
| Block Attention Residuals (referencia arXiv 2603.15031) | No comparable en la informacion | No disponible | Atencion a capas anteriores en residuales | No disponible | Paper |

No se dispone de comparativas de benchmarks estandar frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgo y sesgo de dominio: entrenado solo con cuentos sinteticos de TinyStories, por lo que el vocabulario y las estructuras narrativas son infantiles y muy restringidas.
- Riesgo de alucinacion y repeticion: la model card advierte explicitamente de que el modelo puede repetirse o inventar hechos.
- Sin ajuste por instrucciones: no responde a ordenes ni sigue formatos; solo continua pasajes.
- Idioma: exclusivamente ingles; sin capacidad multilingue documentada.
- Contexto: longitud de contexto no disponible, lo que impide garantizar ventanas largas o conversaciones multiturno.
- Licencia no disponible: no puede asumirse uso comercial ni redistribucion sin confirmacion del autor.
- Resultados estadisticos: las ganancias del hibrido sobre mHC no son significativas tras correccion de Holm, y con solo 3 semillas no puede establecerse equivalencia; las diferencias de perdida son del orden de milesimas de nat por token en difusion.
- Advertencias de produccion: no usar como modelo de producto, de atencion al cliente ni como generador factual; su valor es experimental y metodologico.
- Los tags arxiv del repositorio incluyen referencias (2512.24880, 2603.15031, 2406.07524, 2503.09573, 2409.02908, 2610.18407, 2601.05732) que conviene consultar antes de citar resultados.

## Enlaces
- Hugging Face: https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm
- Demo de chat: https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html
- Resultados interactivos: https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#scores
- Paper con animaciones: https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/paper.html
- PDF del paper: reports/paper.pdf (referenciado en la model card)
- Coleccion de modelos: https://huggingface.co/collections/BurnyCoder/residual-architectures-in-text-diffusion-6b27136da20210a27c83e5b2
- Repositorio GitHub: https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm
- Resultados pareados: reports/pairwise.md (referenciado en la model card)
- Preregistro: reports/preregistration.md (referenciado en la model card)
- Guia para cargar checkpoints: docs/guide.md (referenciado en la model card)
- Dataset TinyStories: https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper mHC: https://arxiv.org/abs/2512.24880
- Paper Block Attention Residuals: https://arxiv.org/abs/2603.15031
- Otras referencias arXiv citadas: 2406.07524, 2503.09573, 2409.02908, 2610.18407, 2601.05732
