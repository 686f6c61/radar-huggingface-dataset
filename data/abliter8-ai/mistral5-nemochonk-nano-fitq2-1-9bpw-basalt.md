# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT

## Resumen

`abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT` es una cuantizacion extrema del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral, empaquetada en el contenedor nativo del motor Basalt. El modelo base es un mixto de expertos (MoE) de 95.200 millones de parametros con unos 6.700 millones activos por token, arquitectura hibrida de 40 bloques que combina Mamba-2, DSA y atencion latente de 512 expertos (10 seleccionados por token mas un experto compartido), y una ventana de contexto de 1.048.576 tokens. Acepta texto e imagen como entrada mediante un codificador Pixtral.

La contribucion de este repositorio es la cuantizacion FITQ 2.0 (Fewest-Instruction Trellis Quantisation) con asignacion mixta de tasas a 1,8907 bits por peso, que reduce el peso total a 28,98 GiB (31,12 GB). Frente al control EXL3 emparejado a 1,94 bpw, el autor reporta una perplejidad de 1,7674 frente a 1,8399, una reduccion del 31,9% en KLD mediana y del 19,6% en KLD media. El paquete incluye ademas una cabeza de prediccion multi-token propia (`s125`, calibrada) y soporte de descarga a CPU AVX2.

Es relevante ahora porque demuestra que un MoE de 95B con vision y contexto de un millon de tokens puede ejecutarse en dos GPU de consumo de 16 GB (el autor cita RTX 5070 Ti + RTX 5060 Ti) a 15,8 / 19,8 tokens por segundo, lo que baja drasticamente el umbral de hardware para modelos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixto de expertos hibrido: 40 bloques Mamba-2 + DSA + Latent MoE; 512 expertos enrutados por capa, 10 seleccionados por token mas 1 compartido; codificador de vision Pixtral; cabeza MTP (`s125`) |
| Parametros totales | 95.200 millones |
| Parametros activos | Aproximadamente 6.700 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FITQ 2.0 (Fewest-Instruction Trellis Quantisation), asignacion mixta a 1,8907 bpw; empaquetado nativo `.basalt` |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (`other`) |
| Formato de pesos | `.basalt` (contenedor nativo del motor Basalt); 28,98 GiB en 8 archivos |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de 40 bloques que alterna Mamba-2 (state space model) con DSA y capas Latent MoE. Cada capa de expertos contiene 512 expertos enrutados, de los que se activan 10 por token mas un experto compartido, lo que da los 6.700 millones de parametros activos sobre un total de 95.200 millones. La entrada es multimodal: texto e imagen, procesada por un codificador de vision Pixtral. El checkpoint de Mistral incorpora su propia cabeza de prediccion multi-token (MTP) que redacta 3 tokens por adelantado.

Sobre ese checkpoint, el autor entrena una cabeza MTP adicional denominada `s125`, que redacta hasta 5 tokens, lo que habilita decodificacion especulativa sin un modelo borrador separado. El proceso de cuantizacion aplica FITQ 2.0 con una asignacion de bits por peso mixta a 1,8907 bpw, optimizada para el motor Basalt; el autor indica que el control EXL3 de 1,94 bpw obtiene perplejidad 1,8399 frente a 1,7674 del paquete FITQ2. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni el volumen de tokens utilizados.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagen y texto (pipeline `image-text-to-text`).
- Contexto muy largo de 1.048.576 tokens, apto para documentos extensos y conversaciones prolongadas.
- Decodificacion especulativa habilitada mediante la cabeza MTP `s125` (hasta 5 tokens por ronda) y la MTP original de Mistral (3 tokens).
- Soporte de tool calling: la bateria de 94 prompts reportada por el autor obtiene 16/16 en pruebas de herramientas.
- Capacidad de seguir instrucciones: 8/10 en el conjunto de 4x10 de Basalt (IFEval 8/10) y 5/6 en la bateria de 94 prompts.
- Razonamiento matematico y generacion de codigo: MATH 9/10, LiveCodeBench 5/10, MMLU 8/10 en el mismo conjunto.
- Capacidad de ejecucion hibrida GPU + CPU con offload AVX2 para pesos MoE.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1.048.576 tokens permite mantener el historial completo de conversaciones multi-turno sin resumir, y el soporte de tool calling encaja con consultas a sistemas internos de pedidos o cuentas.
- Analisis de documentos extensos y multimodal: con contexto de un millon de tokens y codificador Pixtral, puede ingerir informes largos con tablas y figuras y responder preguntas sobre ellos en una sola pasada.
- Generacion y revision de codigo con tool calling: la puntuacion de 5/10 en LiveCodeBench y 16/16 en herramientas sugiere uso en asistentes de codigo con ejecucion de acciones, aunque la tasa de acierto en codigo no es alta para produccion sin revision.
- Asistentes de razonamiento matematico: MATH 9/10 lo hace util para tutorizacion de problemas y verificacion de derivaciones, siempre con supervision humana dada la tendencia a alucinar en cuantizaciones extremas.
- Despliegue en entornos con hardware limitado: el empaquetado de 28,98 GiB y el offload AVX2 permiten ejecutar un MoE de 95B en dos GPU de 16 GB, util para laboratorios de investigacion o prototipos sin presupuesto de GPU empresarial.
- Investigacion sobre cuantizacion extrema y decodificacion especulativa: el repositorio sirve como referencia reproducible de FITQ 2.0 y MTP `s125`, con metricas comparadas frente a EXL3.
- Evaluacion comparada de politicas de cuantizacion mixta: el autor expone perplejidad, KLD mediana y media, lo que permite a investigadores medir el impacto de 1,9 bpw frente a alternativas de mayor tasa.

## Benchmarks y rendimiento

Datos reportados en la model card para el paquete FITQ2 1,9 bpw:

| Metrica | FITQ2 1,90 bpw | Control EXL3 1,94 bpw |
|---|---|---|
| Perplejidad | 1,7674 | 1,8399 |
| KLD mediana | 0,02572 | aproximadamente 0,0378 (reduccion del 31,9%) |
| KLD media | 0,13307 | 0,16549 (reduccion del 19,6%) |

Resultados de evaluacion de la bateria 4x10 de Basalt (40 prompts, sin bucles):

| Conjunto | Resultado |
|---|---|
| LiveCodeBench | 5/10 |
| MATH | 9/10 |
| MMLU | 8/10 |
| IFEval | 8/10 |
| Uniform 4K (30/40) | 75,0% |

Bateria de 94 prompts: codigo 8/10, herramientas 16/16, IFEval 5/6, paradas limpias 10/10. MTP-2: 54,40% de aceptacion, 2,09 tokens por ronda. Rendimiento en hardware: 15,8 / 19,8 tok/s con `spec=6` (y 16,8 / 18,3 tok/s con `s3`) sobre RTX 5070 Ti 16 GB + RTX 5060 Ti 16 GB. No se han publicado resultados comparativos con modelos de referencia externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 28,98 GiB de pesos totales, insuficientes para una sola GPU de 16 GB; el autor demuestra la ejecucion en dos GPU de 16 GB con reparto por PCIe y offload de expertos MoE en RAM host con AVX2.
- GPU recomendadas segun la informacion disponible: NVIDIA GeForce RTX 5070 Ti 16 GB + RTX 5060 Ti 16 GB; no se indican recomendaciones para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: si, repartido entre dos GPU de 16 GB; en una sola consumer GPU de 16 GB no sin offload sustancial a RAM.
- Opciones de despliegue: motor Basalt (proyecto `abliter8-ai/basalt`, version `basalt-fitq2-29120ad`) con soporte AVX2; para memoria unificada en AMD Strix Halo el autor recomienda los formatos `.faf` o `-STRATA`.
- Latencia y throughput medidos: 15,8 / 19,8 tok/s con `spec=6`, frente a 5,8 / 6,7 tok/s de linea base (mejora de 2,7 a 3,0 veces); cero paradas en la ejecucion registrada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (FITQ2 1,9 bpw) | 95,2B / 6,7B | 1.048.576 | texto + imagen | Mistral 5 Ecosystem Open Weight License | Hugging Face, `.basalt` |
| `abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA` | 95,2B / 6,7B | 1.048.576 | texto + imagen | Mistral 5 Ecosystem Open Weight License | Hugging Face, `.faf`/STRATA |
| `abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw` | 95,2B / 6,7B | no disponible | no disponible | no disponible | Hugging Face, EXL3 8 bpw |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95,2B / 6,7B | 1.048.576 | texto + imagen | Mistral 5 Ecosystem Open Weight License | Hugging Face, punto de partida |

Las tres primeras comparten arquitectura y base; difieren en formato, tasa de bits y motor objetivo. No se dispone de resultados de benchmarks de modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,8907 bpw es extrema (sub-2 bits) y, aunque el autor reporta KLD mediana de 0,02572 y media de 0,13307, introduce degradacion frente al modelo base; conviene validar el modelo en la tarea concreta antes de produccion.
- Los resultados de evaluacion son puntuaciones de baterias internas (4x10 y 94 prompts) y no benchmark completo tipo MMLU completo, HumanEval o GSM8K; la puntuacion de codigo (LiveCodeBench 5/10) es baja y exige revision humana.
- No hay informacion sobre sesgos conocidos, composicion de datos de entrenamiento ni idiomas soportados; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion del paquete; en cuantizaciones de muy baja precision esta aumentado.
- Licencia propietaria "Mistral 5 Ecosystem Open Weight License": las condiciones de uso comercial, derivadas y redistribucion no estan resumidas en la informacion disponible y deben consultarse en el enlace oficial del modelo base.
- Dependencia del motor Basalt y de NVIDIA: el paquete `.basalt` es un contenedor nativo, por lo que no es directamente utilizable con vLLM, llama.cpp, Ollama o TGI; para AMD o memoria unificada hay que usar variantes especificas.
- Solo hay una ejecucion registrada en una configuracion de hardware concreta; el rendimiento de 15,8 / 19,8 tok/s no esta verificado en otros entornos.
- El modelo incluye una cabeza MTP `s125` propia del autor, no separada del archivo de pesos; su compatibilidad depende de la version del motor (`basalt-fitq2-29120ad`).

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Parametros del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Coleccion FITQ2 Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
- Variante STRATA: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8 bpw de DFlash2: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Script de entrenamiento MTP `s125`: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Archivo principal: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT/blob/0acdc38bfcdc4555934452b60761f53caa2b54d7/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-vision.basalt

## Ultima actualizacion

Ficha redactada a partir de la informacion disponible a 2026-12-28. Revision del repositorio: `0ae8c38`, actualizado el 2026-12-27.
