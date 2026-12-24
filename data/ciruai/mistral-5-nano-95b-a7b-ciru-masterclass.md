# ciruai/Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS

## Resumen

Ciru MASTERCLASS es una publicacion cuantizada y optimizada del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, distribuida por el usuario `ciruai` bajo la licencia mistral-5-ecosystem-open-weight-license. Se trata de una arquitectura Mixture-of-Experts (MoE) de 95.000 millones de parametros totales y 7.000 millones activos, con capacidades de vision (torre Pixtral) y una ventana de contexto declarada de 1M tokens en el runtime incluido.

El paquete no es una simple conversion a GGUF, sino un stack de inferencia completo orientado a AMD Strix Halo (`gfx1151`, 128 GB de memoria unificada): pesos cuantizados en MXFP4 nativo para los expertos enrutados, matrices densas en codecs G4/G6U con rotacion Walsh-Hadamard `H_256`, torre de vision BF16 sin perdida y rutinas de decodificacion especulativa MTP-2 en un runtime propio denominado Loom / hrx-loom.

Su relevancia actual es doble. Por un lado, proporciona una via de despliegue realista de un modelo MoE de 95B en hardware APU de 128 GB, con metricas verificadas de throughput y KLD. Por otro, demuestra tecnicas de cuantizacion (GPTQ por bloques de 32, descenso coordenado con Hessiano, geometria SoA Wave32) que son directamente trasladables a otros MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con vision encoder Pixtral y decodificacion especulativa MTP; trunk denso de 32 capas y 24 capas MoE |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 1M tokens (segun el runtime Loom); evaluacion verificada de recuperacion NIAH hasta 256K |
| Tipos de cuantizacion | MXFP4 nativo sin recuantizacion para los 512 expertos enrutados; matrices densas en G4 (draft) y G6U (trunk y head); KV cache en F16 exacto; vision en BF16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | other / mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Loom (`hrx-loom`), packing Wave32-SoA nativo para AMD, MXFP4 para expertos; no se declaran safetensors ni GGUF |
| Tamano del repositorio | 57,7 GB — 53,72 GiB efectivos (50,61 GiB LLM + 3,11 GiB vision) |
| Revision base fijada | `mistralai/NemoChonk-Nano-95B-A7B-Preview` @ `9cd610c3f4de49ebdaed5ca745acee74757713d6` |
| Pipeline | image-text-to-text (vision-lenguaje multimodal) |
| Hardware objetivo | AMD Strix Halo, `gfx1151`, 128 GB de memoria unificada |

## Arquitectura y entrenamiento

El modelo base es un MoE con trunk denso de 32 capas y 24 capas de mezcla de expertos que reparten 512 expertos enrutados. La particularidad de esta variante es que esos expertos se repackean de forma literal en MXFP4 nativo (Wave32-SoA), sin recuantizacion, de modo que la perdida introducida por el autor se concentra en las matrices, no en los expertos. Las matrices densas del trunk y del head se calibran con hessianos duales de 80K (mezcla normalizada por traza de `H_tech` y `H_gen`), se rotan con Walsh-Hadamard `H_256`, se cuantizan con Block-32 Col-GPTQ, cuatro barridos de descenso coordenado con hessiano, pulido por niveles de ganancia y reajuste de escalas por fila.

La torre de vision es un ViT Pixtral de 30 capas, `H=2048`, 16 cabezas, patch de 14, RoPE 2D, PatchMerger `2×2` en orden de canal y adaptador GELU-tanh `2048→3072→3072`, mantenido integramente en BF16 (3,11 GiB). Segun el autor, la salida se verifica contra el oraculo de referencia en PyTorch BF16 con 0,999951 de coseno medio por fila y 7,2e-5 de MAE. Adicionalmente se incluye un cabezal de borrador para decodificacion especulativa MTP-2 (`blk.40`, codec G4), con argmax fusionado de 128K shortlist en registros.

El runtime declara ademas kernels propios para `gfx1151`: decodificacion `dec`/`dec16` sin derrames de registros, WMMA denso `K=32` con doble buffer, epilogos fusionados (`GDP Conv1d + SiLU + QK-L2-Norm`, MoE-down + `combine_norm_h256`) y `DSA Top-2048` en F16. No se publican datos sobre el corpus original de entrenamiento del modelo base, numero de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto autoregresiva multilingue en diez idiomas (ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino).
- Razonamiento y modo thinking mediante `enable_thinking` y `reasoning_effort`, con etiquetas think nativas del chat template de Mistral v15.
- Comprension de imagenes: entrada de una o varias imagenes hasta 1540×1540, con un maximo declarado de 3079 tokens de imagen.
- Tool calling y function calling en formato nativo Mistral (`[INST]` / `[TOOL_CALLS]`) con guardrails de JSON estricto en los argumentos.
- Multi-turno multimodal: el formateo de turnos de texto e imagen se resuelve en el mismo controlador de chat, permitiendo conversaciones mixtas.
- Decodificacion especulativa MTP-2 con verificacion bit-exacta (0 ULP) de la shortlist de 128K.
- Atencion dispersa DSA Top-2048 con WMMA en F16, pensada para contextos largos (hasta 1M declarado).
- Capacidad de vision en modo lossless BF16, con intercalado exacto de `[IMG_BREAK]` y `[IMG_END]`.

## Casos de uso

- Atencion al cliente multimodal: el modelo gestiona conversaciones multi-turno que combinan texto e imagenes (capturas de error, fotos de producto) con una ventana de 1M tokens, suficiente para arrastrar historial y documentos extensos sin truncar.
- Extraccion de informacion estrututurada de documentos escaneados: dado que el adaptador de vision opera en BF16 sin perdida y la salida puede forzarse a JSON via function calling, es adecuado para pipelines de facturas, formularios y tickets.
- Generacion de codigo asistida por capturas de pantalla: el modelo acepta imagen (mockups, diagramas, trazas de error) junto a instrucciones textuales, y el soporte de tool calling permite conectar herramientas de ejecucion dentro de un bucle de agente.
- Despliegue en workstations AMD con memoria unificada: es una de las pocas vias documentadas para servir un MoE de 95B/A7B en un Strix Halo de 128 GB sin GPU discreta, con prefill declarado de hasta 2163 t/s y decodificacion de 53 a 81 t/s.
- Analisis de contexto muy largo: la evaluacion NIAH declarada de 4K a 256K con 5/5 aciertos y el prefill de 1823 t/s a 128K lo hacen utilizable para resumen y QA sobre repositorios o expedientes muy grandes.
- Razonamiento con presupuesto ajustable: la combinacion de `reasoning_effort` y modo thinking permite usar el modelo en tareas de matematicas o planificacion en las que se controla el coste de tokens de cadena de pensamiento.
- Agentes multi-paso: el soporte de tool calling verificado en multi-turno y la decodificacion especulativa con verificacion exacta permiten iteraciones rapidas en bucles de agente con pocas llamadas por turno.

## Benchmarks y rendimiento

Los datos siguientes son metricas de cuantizacion y despliegue publicadas por el autor, no benchmarks academicos estandarizados (no hay MMLU, HumanEval ni GSM8K).

| Metrica | Ciru MASTERCLASS |
|---|---|
| WT2 4K KLD (frente a oraculo BF16) | 0,00955 |
| OOD 8K KLD (frente a oraculo BF16) | 0,01487 (Top-5 99,95 %) |
| Solapamiento de router (frente a BF16) | 95,69 % |
| Decodificacion AR C1 (`d=0`) | 53,12 t/s (pico 53,45 t/s) |
| Decodificacion MTP-2 (`d=2`) | 69,8–81,0 t/s (codigo 81,0; matematicas 71,1; prosa 70,8) |
| Concurrencia C4 / C8 | 124,2 / 153,3 t/s agregados |
| Prefill sin cache | 2163 t/s (4K: 2051; 8K: 2163; 16K: 2162; 65K: 2040; 128K: 1823) |
| Recuperacion NIAH | 5/5 aciertos del 4K al 256K |
| Ancho de banda DRAM en expertos MXFP4 | 227–236 GB/s en frio |

Referencia del autor: MXFP8 de Hugging Face frente a BF16 mide WT2 4K KLD de 0,00351 y OOD 8K KLD de 0,01313 en el mismo corpus de evaluacion.

## Requisitos de hardware

- Memoria: el repositorio ocupa 57,7 GB y el peso efectivo declarado es de 53,72 GiB (50,61 GiB de LLM + 3,11 GiB de vision). Con KV F16 y buffers del runtime, el despliegue objetivo asume 128 GB de memoria unificada.
- Hardware de referencia: APU AMD Strix Halo con 128 GB de memoria unificada y arquitectura `gfx1151`. Las rutinas estan escritas para Wave32 y no son portables directamente a NVIDIA sin recompilacion.
- GPU consumer: la permutacion MXFP4 mas packing SoA no esta contemplada para targetas discretas de 24 GB; en 128 GB unificados el modelo cabe completo, incluida la torre de vision BF16.
- Opciones de despliegue: el paquete usa la libreria `hrx-loom` y su runtime `program/control.loom`. No hay conversion publicada a GGUF, safetensors, vLLM, TGI ni Ollama.
- Prefill y decodificacion: hasta 2163 t/s en prefill (8K), 53,12 t/s en decodificacion autoregresiva y 69,8–81,0 t/s con MTP-2; concurrencia de 124,2 t/s con 4 y 153,3 t/s con 8.
- Huella de registros: los kernels `dec` y `dec16` declarados trabajan con 83–88 VGPR y 0 derrames, manteniendo ocupacion del 100 %; esto no implica nada sobre memoria, pero explica el rendimiento mantenido en concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ciru MASTERCLASS (esta ficha) | 95B / 7B activos | 1M declarado, 256K verificado | MXFP4 experts + G4/G6U densos, formatos Loom | mistral-5-ecosystem-open-weight-license | Prioriza velocidad; OOD 8K KLD 0,01487; 53,12 t/s AR |
| Ciru CROWN | 95B / 7B activos | 1M declarado | G7U en todas las matrices densas, 55,13 GiB | mistral-5-ecosystem-open-weight-license | Prioriza fidelidad; WT2 4K KLD 0,00129; 41,13 t/s AR |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B activos | no disponible | no disponible | no disponible | Modelo original del que derivan ambas variantes |
| MXFP8 de Hugging Face (referencia del autor) | 95B / 7B activos | no disponible | MXFP8 | no disponible | WT2 4K KLD 0,00351; 96,56 % Top-1 |

## Limitaciones y advertencias

- Los datos de rendimiento y KLD son autocertificados por el autor y no cuentan con replicacion independiente; proceden de un corpus de evaluacion privado.
- La licencia `mistral-5-ecosystem-open-weight-license` es una licencia propia de la familia Mistral, con restricciones adicionales a las de un modelo plenamente abierto; debe revisarse el `LICENSE.md` antes de cualquier uso comercial.
- El paquete solo distribuye el runtime `hrx-loom` para AMD `gfx1151`; en NVIDIA, Apple Silicon u otras generaciones de AMD no hay kernel valido publicado. La cuantizacion es especifica del hardware y no hay GGUF ni safetensors convertibles de forma directa.
- La ventana de 1M tokens es una declaracion del runtime; la recuperacion verificada documentada solo llega a 256K, y el prefill cae de 2163 t/s a 1823 t/s entre 8K y 128K.
- Al ser un modelo cuantizado, el KLD frente a BF16 no es cero (0,00955 en la metrica WT2 4K y 0,01487 en OOD 8K); tareas sensibles a la precision, como generacion repetitiva de codigo o matematica simbolica, pueden degradarse en mayor medida que las metricas agregadas sugieren.
- El modelo base es un preview de una familia MoE de Mistral; no se publica el corpus de entrenamiento ni si existio alineacion por RLHF/DPO, por lo que persisten los riesgos habituales de sesgo y alucinacion.
- El filtrado de seguridad y los guardrails se apoyan en el formato de chat Mistral v15 y en el controller propio; un uso fuera de ese runtime invalida las garantias de formato y tool calling descritas.
- El repositorio es una cuantizacion no oficial (autor `ciruai`), no una publicacion de Mistral AI; la responsabilidad de validacion en produccion recae en quien despliega.
- Aunque se listan diez idiomas, no se publica evaluacion por idioma; el espanol no tiene metrica especifica.
- El tamano del repositorio (57,7 GB) y las dependencias de kernels custom implican un coste de puesta en marcha alto frente a variantes de menor cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante de alta fidelidad Ciru CROWN: https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-CROWN
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS/blob/main/LICENSE.md
- Articulo tecnico, blog o paper adicionales: no disponible en la informacion proporcionada.
