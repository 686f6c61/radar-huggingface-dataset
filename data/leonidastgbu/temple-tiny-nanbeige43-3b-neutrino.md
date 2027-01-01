# LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Neutrino

## Resumen

Temple-Tiny-Nanbeige43-3B-Neutrino (v2) es un ajuste fino cuantizado del modelo base Nanbeige4.3-3B, publicado por el usuario LeonidasTGBU dentro de su coleccion Temple Models. El objetivo es ofrecer una variante muy comprimida —2,879 GB frente a los 8,340 GB del modelo BF16 original, una reduccion de 2,90x— manteniendo un uso practico para generacion de texto y tareas conversacionales, mediante la tecnica propietaria SuperTern-v3.5 en formato vq4d_256 (154 capas lineales, coseno medio 0,94746).

El modelo resuelve un problema concreto: desplegar un LLM de aproximadamente 3B en entornos con VRAM muy limitada, aceptando una perdida considerable de calidad en razonamiento complejo, matematicas y seguimiento de herramientas. Los datos publicados muestran que la variante Neutrino pierde capacidades frente a las versiones BF16 y NVFP4 del mismo ajuste: ARC-Challenge cae del 51,45% al 24,06% y GPQA-Diamond del 46,46% al 23,74%, mientras que BFCL pasa del 97,50% en BF16 y 100% en NVFP4 a 0% en Neutrino.

Es relevante ahora porque el repo se actualizo el 31 de diciembre de 2026 e incorpora varias tecnicas adicionales sobre el modelo base: KL-Anchored Riemann Soup, Engram-v2, DFlash-2, KV-QAT INT4 y un "fail-closed ship gate" que el autor declara en PASS. Su licencia Apache-2.0 facilita la experimentacion, aunque los resultados publicados deben interpretarse con cautela por la perdida de calidad en tareas criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Nanbeige4.3-3B (tags del repo: nanbeige, nanbeige43-3b, custom_code) |
| Parametros totales | 1.832.903.680 (segundo metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el autor menciona evaluacion "16K Long-Horizon Suite v2" pero no especifica la ventana nativa) |
| Tipos de cuantizacion | NVFP4 superficia (A16); Neutrino SuperTern-v3.5 en formato vq4d_256; KV-QAT INT4 para cache KV |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers, codigo personalizado) |

## Arquitectura y entrenamiento

El modelo se apoya en Nanbeige/Nanbeige4.3-3B como base y aplica un ajuste fino ("Temple-Tiny") junto con varias tecnicas acumulativas que el autor documenta como "sequential additive levers". Entre ellas figuran:

- **S1 KL-Anchored Riemann Soup** con alpha=0,5: reduce la NLL en validacion de 1,56845 a 1,52694 (-0,04151), con KL de 0,01424 respecto al modelo de referencia.
- **L2 Engram + Cuckoo Engram-v2**: mecanismo de memoria externa que el autor reporta como activo con 0,57998 de NLL frente a 1,10413 sin el (499 aciertos).
- **DFlash-2 Drafter**: un modelo borrador para decodificacion especulativa, con MSE que pasa de 8,82168 a 0,17812 y coseno de 0,9808.
- **KV-QAT Fixed-Well INT4**: cuantizacion de la cache KV a INT4 en entrenamiento, con NLLINT4 de 1,47132 y KL frente a BF16 de 0,14118.
- **Super NVFP4A16**: compresion de 8,340 GB a 3,813 GB (2,19x) sin deriva en el numero de parametros.
- **Neutrino SuperTern-v3.5 (vq4d_256)**: compresion final de 8,340 GB a 2,879 GB (2,90x) sobre 154 capas lineales, con coseno medio de 0,94746.

No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la arquitecnia interna de Engram-v2 ni de DFlash-2 mas alla de su efecto medido en las metricas del autor.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento de sentido comun evaluado en ARC-Challenge (24,06% en Neutrino, 51,45% en BF16).
- Razonamiento cientifico avanzado evaluado en GPQA-Diamond (23,74% en Neutrino, 46,46% en BF16).
- Generacion de codigo evaluada en HumanEval+ y MBPP+ para las variantes BF16 y NVFP4 (en Neutrino no hay resultados publicados).
- Matematicas evaluadas en GSM8K y MATH-500 (solo BF16 y NVFP4).
- Seguimiento de instrucciones evaluado en IFEval (30,50% BF16, 30,31% NVFP4; sin dato en Neutrino).
- Tool calling / function calling: BFCL con Tool AST Exact del 97,50% en BF16 y 100% en NVFP4, pero 0% en Neutrino.
- Coherency-v2 (64 sondas): 56/64 en BF16 y NVFP4, 1/64 en Neutrino, sin fugas registradas.
- Modo de memoria externa (Engram-v2) y decodificacion especulativa (DFlash-2).
- Idiomas y capacidades multimodales: no disponibles.

## Casos de uso

- **Despliegue en dispositivos con VRAM muy limitada**: la variante Neutrino ocupa 2,879 GB, por lo que cabe en GPU de consumo de 4-6 GB (por ejemplo, GTX 1660 Super de 6 GB, RTX 3050 de 6 GB o RTX 4060 de 8 GB) y en portatiles con 8 GB unificados, dejando margen para la cache KV.
- **Prototipado rapido de chatbots conversacionales**: para pruebas internas de flujos conversacionales con respuestas de baja exigencia semantica donde no sea critica la exactitud factual.
- **Investigacion sobre tecnicas de cuantizacion**: el repo documenta NWFP4, SuperTern-v3.5, KV-QAT INT4 y DFlash-2, por lo que sirve como referencia reproducible para estudiar compensaciones entre tamano y calidad.
- **Evaluacion comparativa de metodologias**: util para investigadores que quieran reproducir la "Suite de benchmarks" completa del autor y contrastar BF16, NVFP4 y Neutrino sobre el mismo ajuste.
- **Generacion de texto asistida en entornos air-gapped**: al ser pesos abiertos con licencia Apache-2.0 y formato safetensors, se puede desplegar en servidores sin exposicion a la red.
- **Prototipo de memoria externa**: para desarrollar y probar aplicaciones que se beneficien de Engram-v2 como mecanismo de recuperacion de informacion.

No se recomienda su uso en casos de uso en produccion que dependan de tool calling, matematicas o razonamiento verificado, dado que los resultados publicados para Neutrino caen a 0% en BFCL y ~24% en ARC-Challenge y GPQA-Diamond.

## Benchmarks y rendimiento

| Benchmark | v2 BF16 (-Complete) | v2 NVFP4 (-NVFP4) | v2 Neutrino (-Neutrino) |
|---|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 51,45% | 50,09% | 24,06% |
| GPQA-Diamond (198, zeroshot) | 46,46% | 45,45% | 23,74% |
| GSM8K (1319, flexible-extract) | 78,17% | 70,43% | no disponible |
| MATH-500 (500) | 52,20% | 41,60% | no disponible |
| IFEval (541, prompt_strict) | 30,50% | 30,31% | no disponible |
| HumanEval+ (164, pass@1) | 72,56% | 68,90% | no disponible |
| MBPP+ (378, pass@1) | 63,49% | 63,49% | no disponible |
| BFCL (40, Tool AST Exact) | 97,50% | 100,00% | 0,00% |
| Coherency-v2 (64 sondas) | 56/64 (0 fugas) | 56/64 (0 fugas) | 1/64 (0 fugas) |
| 16K Long-Horizon Suite v2 | 0/6 (0,00%) | 0/6 (0,00%) | no disponible |

## Requisitos de hardware

- **VRAM estimada**: los pesos en Neutrino ocupan 2,879 GB, mas la cache KV cuantizada a INT4 (la variante Neutrino incluye KV-QAT INT4). Con contexto moderado cabe holgadamente en 4-6 GB.
- **GPU recomendadas**: para la variante Neutrino, RTX 3050 (6 GB), GTX 1660 Super (6 GB), RTX 4060 (8 GB) o superiores; para la NVFP4 (3,813 GB de pesos) se requiere hardware con soporte NVFP4, tipicamente generaciones Blackwell o superiores; para la BF16 (8,340 GB) se recomienda al menos 12 GB (RTX 3060 12 GB, RTX 4070, L4, A10).
- **Consumer GPU**: si, las variantes Neutrino y NVFP4 caben en consumer.
- **Opciones de despliegue**: la libreria es transformers con codigo personalizado (custom_code), por lo que requiere confiar en codigo remoto. No se indica disponibilidad de GGUF, Ollama, vLLM ni TGI en la informacion proporcionada.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Nanbeige43-3B-Neutrino (v2) | 1.832.903.680 (pesos) | no disponible | ARC-C 24,06%; BFCL 0% | Apache-2.0 | Hugging Face, transformers |
| Temple-Tiny-Nanbeige43-3B-NVFP4 (v2) | no disponible (8,340 -> 3,813 GB) | no disponible | ARC-C 50,09%; BFCL 100% | Apache-2.0 (misma licencia) | Hugging Face, transformers |
| Temple-Tiny-Nanbeige43-3B-Complete (v2 BF16) | no disponible (8,340 GB) | no disponible | ARC-C 51,45%; BFCL 97,50% | Apache-2.0 | Hugging Face, transformers |
| Nanbeige4.3-3B (modelo base) | ~3B (nominal) | no disponible | no disponible | no disponible | Hugging Face |

Nota: las tres variantes Temple-Tiny comparten base y ajuste, por lo que la comparativa relevante se refiere al compromiso entre compresion y calidad; no se dispone de datos para comparar con modelos de terceros de tamaño similar.

## Limitaciones y advertencias

- **Perdida acusada de calidad**: la variante Neutrino cae mas de 27 puntos en ARC-Challenge y mas de 22 puntos en GPQA-Diamond respecto a BF16; BFCL pasa a 0%.
- **Coherencia muy degradada**: Coherency-v2 da 1/64 aciertos, frente a 56/64 en BF16 y NVFP4.
- **Tool calling no fiable**: 0% en BFCL, por lo que no debe usarse en agentes herramientas en produccion.
- **Tareas largas fracasan**: 0/6 en el 16K Long-Horizon Suite v2 en BF16 y NVFP4, sin dato para Neutrino.
- **Idiomas no especificados**: la ficha no detalla cobertura idiomatica.
- **Codigo personalizado**: requiere ejecutar codigo remoto con `trust_remote_code=True` al cargar en transformers.
- **Sesgos y alucinacion**: no disponibles en la informacion proporcionada; el riesgo de alucinacion es relevante por el bajo rendimiento en IFEval (30,50% en BF16).
- **Licencia**: Apache-2.0, lo que permite uso comercial, pero el autor no aclara restricciones adicionales derivadas del modelo base Nanbeige4.3-3B.
- **Metricas autoinformadas**: los benchmarks los declara el autor en la model card; no hay evidencia de evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Neutrino
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
