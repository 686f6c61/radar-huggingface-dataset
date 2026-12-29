# LeonidasTGBU/Temple-Medium-Agent-Venus-35BA3B-Complete

## Resumen

Temple-Medium-Agent-Venus-35BA3B-Complete es un ajuste fino publicado por LeonidasTGBU (bajo el paraguas Runa OS / Temple Models) sobre el modelo base inclusionAI/Agent-Venus-35BA3B, un Mixture-of-Experts de Qwen4 con 55,97B de parametros totales, 40 capas y 256 expertos por capa. El autor aplica un LoRA anclado por divergencia KL (denominado Riemann-8K-SFT) fusionado en FP32 sobre los pesos BF16, con el objetivo de mejorar el razonamiento formal y las materias STEM sin degradar el resto de capacidades.

El paquete se distribuye en formato BF16 completo (113,66 GB) e incluye sidecars adicionales para despliegue: un drafter de decodificacion especulativa, un sidecar de QAT de la cabeza KV, el mecanismo WS-Loop, una cuantizacion NVFP4 de 37,57 GB con coseno medio 0,9958 y una cuantizacion ternaria SuperTern-v3.5 de 17,68 GB (6,43x mas pequena), pensada para caber en una unica RTX 3090.

Su relevancia ahora radica en que ejemplifica la tendencia a publicar modelos MoE grandes con bundles de compresion listos para servir en GPU de consumo, y en que documenta mediciones apples-to-apples antes y despues del ajuste. Hay que tener en cuenta que el repositorio no tiene descargas ni likes, la model card no detalla composicion del dataset de entrenamiento y los parametros citados proceden del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen4-MoE) con Hyper-Connections 4x |
| Parametros totales | 55,97B (cifra declarada por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4, SuperTern-v3.5 (ternario); QAT sidecar para la cabeza KV |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, mas sidecars .pt y .safetensors (dflash_drafter.pt, kv_qat_fhead_sidecar.safetensors) |
| Modelo base | inclusionAI/Agent-Venus-35BA3B |
| Capas y expertos | 40 capas x 256 expertos |
| Tamano del repo | 113,7 GB |
| Revision de la release | v1 - BF16 Complete (alpha=1.0, merge verificado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de inclusionAI/Agent-Venus-35BA3B: un MoE de Qwen4 con 40 capas, 256 expertos por capa y un flujo residual con Hyper-Connections de 4x (8192 dimensiones), donde el autor inyecta un mecanismo de memoria tipo Engram v2 sobre el slice primario de 2048 dimensiones. En la capa de adaptacion, el autor fusiona un LoRA de SFT denominado Riemann-8K-SFT en FP32, con mascara de perdida solo sobre tokens de asistente, beta de anclaje KL de 0,50 y una divergencia KL de test escalar reportada de 0,08533.

El nuevo ajuste se anuncia con una reduccion de la NLL en validacion de pruebas de -0,05725 (de 1,58502 a 1,52777), y el paquete incluye los sidecars de los "Levers 2-4". No hay informacion disponible sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO en el modelo base. Tampoco se describe de forma verificable el mecanismo WS-Loop (solo se reporta que K=1 frente a K=3 da una KL de 0,00089), ni por que la cuantizacion ternaria se denomina SuperTern-v3.5.

## Capacidades

- Generacion de texto y razonamiento formal, con una mejora declarada de +1,43 puntos porcentuales en MMLU-STEM (de 56,19% a 57,62% en el subconjunto college math/physics/CS).
- Habilidades agenticas y de razonamiento multi-paso, por herencia del modelo base Agent-Venus orientado a agentes.
- Escritura de codigo: la ficha del autor reporta una mejora de NLL en codigo de 0,16784 frente a 0,40600 con Engram desactivado (812 aciertos), si bien no se acompana de benchmark estandar como HumanEval o MBPP.
- Razonamiento matematico y STEM, con la mencionada ganancia en el subconjunto de MMLU-STEM.
- Decodificacion especulativa acelerada mediante el drafter incluido (dflash_drafter.pt), con MSE de salida de 0,00005 frente a 6,64717 antes de la fusion.
- Generacion con bucle WS-Loop configurable entre K=1 y K=3 con deriva KL minima (0,00089).
- Soporte de cuantizacion NVFP4 y de cuantizacion ternaria SuperTern-v3.5 para despliegue con reduccion de memoria.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion suministrada.
- Capacidades multilingues: no disponibles en la informacion suministrada.
- Modalidades adicionales (vision, audio): no disponibles en la informacion suministrada.

## Casos de uso

- Razonamiento STEM asistido: el ajuste aumenta la precision en matematicas, fisica e informatica universitaria un 1,43 pp respecto al modelo base, por lo que resulta adecuado para tutoria tecnica y resolucion paso a paso de problemas formales.
- Agentes autonomos multi-paso: al partir de un modelo orientado a agentes y venir acompanado de un drafter de especulacion, permite servir agentes con llamadas a herramientas en entornos de laboratorio o produccion con la latencia reducida.
- Generacion de codigo en pipelines de CI/CD: el aumento de la NLL en codigo apunta a una mayor consistencia en la predicacion de tokens de codigo; puede integrarse como generador de parches o de pruebas unitarias en verificaciones automaticas.
- Despliegue en estacion de trabajo con GPU de consumo: la variante SuperTern-v3.5 de 17,68 GB cabe en una RTX 3090, lo que habilita experimentacion local con un MoE de 55,97B sin clúster.
- Investigacion sobre cuantizacion de MoE: al publicarse BF16 completo, NVFP4 y ternario con cosenos medios reportados (0,9958 y 0,9470), sirve como banco de pruebas para medir degradacion de cuantizacion extremo a extremo.
- Aceleracion de inferencia con decodificacion especulativa: el drafter ya entrenado sobre la fusion permite evaluar ganancias de throughput en entornos vLLM o TGI sin entrenar un drafter propio.
- Evaluacion reproducible de fine-tuning: al incluir los recibos JSON y tablas apples-to-apples antes/despues, puede usarse como referencia metodologica para medir el efecto de LoRA anclado por KL en modelos MoE.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (antes frente a despues del ajuste):

| Benchmark / Metrica | Base | v1 | Delta |
|---|---:|---:|---|
| MMLU-STEM (210 items) | 56,19% | 57,62% | +1,43 pp |
| WinoGrande (200 items) | 63,50% | 63,50% | 0,00 pp |
| ARC-Challenge (200 items) | 59,00% | 58,00% | -1,00 pp |
| Macro de 3 benchmarks | 59,56% | 59,71% | +0,15 pp |
| NLL held-out Riemann-8K-SFT | 1,58502 | 1,52777 | -0,05725 |
| KL de test verdadera | no disponible | 0,08533 | - |
| Engram L2 Visit-0 (on vs off) | 0,40600 | 0,16784 | mejora estricta (812 aciertos) |
| dflash_drafter.pt (MSE oculta) | 6,64717 | 0,00005 | convergencia |
| WS-Loop K=1 vs K=3 (KL) | 0,00000 | 0,00089 | estable |
| NVFP4 (tamano / coseno medio) | 113,66 GB | 37,57 GB / 0,9958 | 3,03x |
| SuperTern-v3.5 (tamano / coseno medio) | 113,66 GB | 17,68 GB / 0,9470 | 6,43x |

Advertencia: no se presentan resultados de HumanEval, GSM8K, MMLU completo, GPQA ni MT-Bench en la informacion disponible. Tampoco hay comparacion contra modelos de terceros; todas las cifras son autoinformadas por el autor del repositorio.

## Requisitos de hardware

- VRAM estimada para BF16 completo: 113,66 GB de pesos, por lo que hace falta un nodo con al menos 2x H100 80 GB, 1x H200 141 GB o 2x A100 80 GB con sharding.
- VRAM estimada para NVFP4: 37,57 GB de pesos, aproximadamente 40-45 GB con margen para KV cache; encaja en 1x H100 80 GB, 1x H200 o 2x A6000 48 GB.
- VRAM estimada para SuperTern-v3.5: 17,68 GB de pesos, aproximadamente 20-24 GB con KV cache; cabe en una RTX 3090 (24 GB) de forma declarada por el autor, y en RTX 4090 y RTX A6000.
- GPU recomendadas por variante: BF16 en H100/H200/A100 80 GB; NVFP4 en H100, H200 o L40S; SuperTern-v3.5 en RTX 3090, RTX 4090 o A10G.
- Opciones de despliegue: no disponibles en la informacion suministrada; el paquete trae sidecars compatibles con inferencia acelerada y un drafter de decodificacion especulativa, pero la model card no enumera motores de servido (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | Temple-Medium-Agent-Venus-35BA3B-Complete | inclusionAI/Agent-Venus-35BA3B (base) | Otros MoE de escala similar |
|---|---|---|---|
| Parametros totales | 55,97B | 55,97B | no disponible |
| Parametros activos | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| MMLU-STEM (210 items) | 57,62% | 56,19% | no disponible |
| WinoGrande (200 items) | 63,50% | 63,50% | no disponible |
| ARC-Challenge (200 items) | 58,00% | 59,00% | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (herencia declarada) | no disponible |
| Formatos publicados | BF16, NVFP4, SuperTern-v3.5, sidecars de especulacion | BF16 (presumible) | no disponible |
| Descargas / likes | 0 / 0 | no disponible | no disponible |

No hay informacion verificable en la busqueda suministrada sobre otros modelos comparables de la misma escala o de la misma tarea, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El repositorio es de creacion reciente (28 de diciembre de 2026) con 0 descargas y 0 likes, y sin evaluacion independiente: las cifras de mejora son autoinformadas.
- Los benchmarks empleados son de muestra reducida (210 items en MMLU-STEM, 200 en WinoGrande y ARC-Challenge), lo que produce intervalos de confianza amplios; la caida de -1,00 pp en ARC-Challenge no se discute en la model card.
- No hay datos de composicion del dataset ni de numero de tokens de entrenamiento, por lo que no puede descartarse sobreajuste en dominios concretos.
- Riesgo de sobreconfianza en el discurso del autor: la model card incluye terminos propietarios (Riemann-8K-SFT, Engram v2, WS-Loop, SuperTern-v3.5, Lever 2-4, Runa OS) sin documentacion tecnica detallada en el repositorio.
- La variante ternaria SuperTern-v3.5 conserva un coseno medio de 0,9470, con degradacion esperable frente a BF16; no se aportan resultados de benchmark de la variante cuantizada.
- La variante NVFP4 reduce un 3,03x el tamano y mantiene coseno 0,9958, pero tampoco presenta resultados de benchmark posteriores a la cuantizacion.
- Idiomas soportados y longitud de contexto no declarados: no es posible evaluar el comportamiento multilingue ni la gestion de contextos largos sin pruebas adicionales.
- Licencia Apache 2.0 declarada, sin restricciones comerciales explicitas, pero alguno de los sidecars o mecanismos incluidos podria tener condiciones distintas no documentadas.
- Sin informacion sobre politicas de seguridad, filtros de contenido, sesgos sociales o conducta en dominios sensibles.
- El pipeline declarado en Hugging Face aparece como no disponible, lo que indica que el repositorio no esta integrado en la inferencia gestionada de la plataforma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Agent-Venus-35BA3B-Complete
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Recibos de validacion citados en la model card (sin URL directa, alojados en el propio repositorio): s1_receipt.json, levers234_receipt.json, h2h_bench_receipt.json, lever5_receipt.json
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion suministrada.
