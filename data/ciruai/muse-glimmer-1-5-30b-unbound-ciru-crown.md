# ciruai/Muse-Glimmer-1.5-30B-Unbound-Ciru-CROWN

## Resumen

Muse Glimmer 1.5 30B Unbound · Ciru CROWN es una cuantizacion de alta fidelidad del modelo multimodal (texto + vision) `nokeepai/Muse-Glimmer-1.5-30B-Unbound`, una variante sin capas de rechazo ("Unbound") derivada de la serie Muse Glimmer 1.5 de 30B parametros. La ficha la publica el usuario `ciruai` y esta optimizada especificamente para el APU AMD Strix Halo (Ryzen AI Max+ 395 / Radeon 8060S, arquitectura `gfx1151`), utilizada con el motor propio `muse15-halo` v2.3 escrito en C++20/HIP.

La propuesta principal es ofrecer una cuantizacion de 7,25 bits por peso (esquema `G7U_Fscale` con rotacion Hadamard `H_256` y formato SoA Wave32) sobre las 52 capas densas y el `lm_head`, calibrada con hessianas de Col-GPTQ/LDLQ sobre 183K tokens en BF16 limpio, mientras se mantienen en BF16 exacto los embeddings y el codificador de vision ViT-G/14 de 50 capas (3,58 GiB, 809/809 tensores verificados bit a bit). El resultado declarado es 0,006565 de KL media y 98,85 % de Top-1 frente al oraculo BF16, con una ventana de contexto nativa de 1M tokens y decodificacion especulativa DFlash-2 de Meta con verificacion Coupled Gumbel-Max.

Es relevante ahora porque los modelos multimodales de 30B rara vez caben en memoria unificada de un APU sin degradar notablemente la calidad; este repositorio documenta un camino de cuantizacion extremadamente agresivo en fidelidad y orientado a "sin censura", con mediciones de rendimiento detalladas sobre hardware Strix Halo (25,9 tok/s con decodificacion especulativa, 548,9 tok/s en prefill de 4K y 136,6 tok/s agregados con batch 16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision); 52 capas densas + `lm_head`, sin componentes MoE |
| Parametros totales | ~30B (nombre del modelo; no se desglosa el conteo exacto en la informacion disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (ventana nativa de 1M; verificada con needles de paskeys hasta 131K) |
| Tipos de cuantizacion | `G7U_Fscale` de 7,25 bpw con rotacion Hadamard `H_256` y SoA Wave32 (capas densas y `lm_head`); embeddings en BF16 exacto; ViT-G/14 en BF16; cabezal borrador DFlash-2 empaquetado en `IU4` de 4 bits; KV cache en F16 paginado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cuantizados propios para el motor `muse15-halo` v2.3 (C++20/HIP); no se indica disponibilidad de GGUF ni safetensors estandar. Tamano del repo: 33,0 GB |

## Arquitectura y entrenamiento

El modelo base es `nokeepai/Muse-Glimmer-1.5-30B-Unbound`, una variante "abliterated" de `meta-models/Muse-Glimmer-1.5-30B-assistant` que elimina el entrenamiento de rechazo original. Conserva el codificador de vision ViT-G/14 de 50 capas en BF16 (3,58 GiB, 809/809 tensores verificados bit-exactos) y una torre de texto de 52 capas densas. Esta version CROWN recuantiza todas las capas densas y el `lm_head` desde los pesos BF16 de Unbound mediante Col-GPTQ/LDLQ con hessianas de rango completo calculadas sobre 183K tokens de BF16 limpio, aplicando una rotacion Hadamard `H_256` y almacenamiento Wave32-SoA en 7,25 bpw.

La innovacion tecnica principal es la decodificacion especulativa DFlash-2 acoplada: reutiliza el drafter de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant` @ `f8417c12`) con verificacion sin perdida mediante Coupled Gumbel-Max y un `lm_head` borrador de vocabulario completo (202.048) empaquetado en `IU4` y repackeado en GPU. Todo el bucle de decodificacion (borrador + verificacion) se captura en `hipGraph` para reducir overhead de lanzamiento. El KV cache es F16 paginado. No se documenta en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni las fases de RLHF/DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento de dominio general, con un modo de pensamiento extenso que produce cadenas de razonamiento largas (evidenciado por ratios altos de aceptacion especulativa en matematicas: hasta 9,41 tokens por ronda).
- Generacion de codigo y planes de uso de herramientas (categorias de carga `code` y `tool_plan` en los benchmarks internos).
- Comprension de imagenes y texto (pipeline `image-text-to-text`); la torre ViT-G/14 funciona como codificador visual de 50 capas.
- Ventana de contexto nativa de 1M tokens con cache KV paginado en F16; paridad de chunking verificada (KL 0,00000 entre chunk de 2048, 1024 y 512 tokens a 8K).
- Capacidad multilingue: no documentada en la informacion disponible.
- Modo "Unbound" sin capas de rechazo: la propia model card advierte que responde solicitudes sensibles sin filtros de seguridad; gate de rechazo medido en 0/6.
- Compatibilidad con agentes multi-paso, dado el soporte de `tool_plan` y el contexto largo.
- Decodificacion especulativa integrada (DFlash-2 con verificacion Coupled Gumbel-Max) como capacidad de rendimiento nativa del motor `muse15-halo`.

## Casos de uso

- Asistente multimodal en local sobre hardware Strix Halo: el modelo cabe en los 128 GB de memoria unificada del Ryzen AI Max+ 395 (27,16 GiB de pesos de texto + 3,58 GiB de torre de vision), permitiendo un asistente con vision y contexto muy largo sin GPU dedicada.
- Analisis de documentos largos y codigo base completo: con 1M tokens de contexto y needles verificados hasta 131K con 9/9 aciertos, es adecuado para preguntas sobre repositorios completos o transcripciones extensas.
- Generacion de codigo asistida en IDE o pipeline de CI: la categoria `code` alcanza 23,8 tok/s greedy y 26,0 tok/s con muestreo, y el modelo puede emitir planes de herramientas (`tool_plan`) que un orquestador traduce a llamadas.
- Razonamiento matematico paso a paso: es la carga con mayor rendimiento (72,8 tok/s greedy, 9,41 tokens por ronda especulativa), util en cuadernos de analisis simbolico o generacion de cadenas de demostracion.
- Despliegue en servidor con batching: con 136,6 tok/s agregados a B=16 y prefill de 548,9 tok/s a 4096 tokens, soporta varios usuarios concurrentes en un unico nodo APU.
- Investigacion sobre cuantizacion extrema y fidelidad: el repositorio publica recibos de benchmark (KL por dominio, paridad de chunking, needles) que sirven como caso de estudio reproducible para evaluar esquemas G7U frente a BF16.
- Prototipado desinhibido en entornos controlados: el modo Unbound elimina rechazos previos, lo que permite estudiar el comportamiento del modelo ante contenidos sensibles siempre que se anadan salvaguardas externas.

## Benchmarks y rendimiento

Los datos proceden de las mediciones internas del autor sobre Ciru (AMD Strix Halo 128 GB, `muse15-halo` v2.3), frente al oraculo BF16/FP32 de Unbound y frente a la variante 4 bits MASTERCLASS del mismo autor.

| Metrica | Unbound CROWN (7,25 bpw) | Unbound MASTERCLASS (4,06 bpw) |
|---|---|---|
| KL media 8 dominios | 0,006565 | 0,043987 (W4A8) / 0,129986 (W4A4) |
| KL mediana 8 dominios | 0,000098 | 0,007614 (W4A8) |
| Top-1 match 8 dominios | 98,85 % | 92,68 % (W4A8) / 84,95 % (W4A4) |
| Decode B=1 (`hipGraph`) | 9,02 tok/s (110,8 ms/step) | 13,49 tok/s (74,1 ms/step) |
| Decode B=16 | 136,6 tok/s agregados | 199,2 tok/s agregados |
| DFlash-2 pooled T=0 | 25,9 tok/s (3,35 tok/rd) | 35,7 tok/s (3,18 tok/rd) |
| DFlash-2 pooled T=1,0 | 25,1 tok/s (3,28 tok/rd) | 33,3 tok/s (3,02 tok/rd) |
| Prefill PP4096 | 548,9 tok/s (7,46 s) | 554,1 tok/s exacto / 806,6 tok/s con `--prefill-w4a4` |
| Passkey 8K / 32K / 131K | 9/9 (100 %) | 9/9 (100 %) |

Rendimiento por dominio con DFlash-2 (160 tokens/prompt):

| Carga | T=0 greedy (tok/rd · tok/s) | T=1,0 top_p 0,95, top_k 64 (tok/rd · tok/s) |
|---|---|---|
| `code` | 3,08 · 23,8 | 3,40 · 26,0 |
| `math` | 9,41 · 72,8 | 6,67 · 51,0 |
| `tool_plan` | 2,91 · 22,5 | 2,13 · 16,3 |
| `prose` | 2,39 · 18,5 | 3,27 · 25,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; todas las cifras anteriores son medidas internas del autor.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,16 GiB de pesos de texto en 7,25 bpw (27,80 GiB residentes con cabezal borrador IU4), mas 3,58 GiB de torre de vision en BF16 (carga diferida) y KV cache F16 paginado que crece con el contexto. El repo ocupa 33,0 GB.
- Hardware principal: APU AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 / Radeon 8060S) con 128 GB de memoria unificada, que es la plataforma medida.
- GPU dedicadas: no se documenta el soporte ni el rendimiento en A100, H100 o RTX 4090; el motor `muse15-halo` es una implementacion en C++20/HIP orientada a ROCm y gfx1151.
- Inferencia en consumer GPU: la variante MASTERCLASS ocupa 17,87 GiB y es la opcion declarada para hardware mas ajustado; CROWN esta pensado para memoria unificada de 128 GB.
- Despliegue: motor propietario `muse15-halo` v2.3 con `hipGraph`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento medido: 9,02 tok/s en decodificacion simple B=1; 25,9 tok/s greedy con decodificacion especulativa (hasta 72,8 tok/s en matematicas); 136,6 tok/s agregados a B=16; prefill de 548,9 tok/s a 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / licencia | Rendimiento clave (medidas del autor) |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B Unbound · Ciru CROWN (este) | ~30B denso | 1M | 7,25 bpw G7U / Apache 2.0 | KL 0,006565 · Top-1 98,85 % · 25,9 tok/s especulativo |
| Muse Glimmer 1.5 30B Unbound · Ciru MASTERCLASS | ~30B denso | 1M | 4,06 bpw IU4 / Apache 2.0 | KL 0,043987 (W4A8) · Top-1 92,68 % · 35,7 tok/s especulativo · 17,87 GiB |
| `nokeepai/Muse-Glimmer-1.5-30B-Unbound` (base) | ~30B denso | No disponible | BF16 / licencia no disponible en la informacion | Oracual BF16 de referencia; sin cuantizar requiere entorno de memoria mayor |
| `meta-models/Muse-Glimmer-1.5-30B-assistant` (base original) | ~30B denso | No disponible | Con capas de rechazo / licencia no disponible | Version oficial con entrenamiento de rechazo; tambien usada como drafter DFlash-2 |

No se dispone de datos sobre otros modelos externos comparables (por ejemplo Llama o Qwen de 30-32B) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "Unbound": se han eliminado las capas de rechazo del modelo original y responde directamente a solicitudes sensibles o potencialmente daninas. No debe exponerse a usuarios finales sin salvaguardas propias.
- La licencia Apache 2.0 se aplica al artefacto de cuantizacion publicado, pero el modelo base y su ascendencia deberian revisarse en sus repositorios originales antes de uso comercial.
- Las metricas de fidelidad (KL 0,006565, Top-1 98,85 %) son medidas internas del autor sobre su propio oraculo BF16 y su motor; son comparables de forma fiable dentro de su propio banco.
- La ventana de 1M es nativa en configuracion, pero las pruebas publicadas de recuperacion de aguja solo llegan a 131K tokens (9/9); el comportamiento entre 131K y 1M no esta validado en la informacion disponible.
- El soporte multilingue no esta documentado; no hay lista de idiomas verificada.
- En decodificacion simple (B=1) el modelo rinde 9,02 tok/s, por debajo de la variante MASTERCLASS (13,49 tok/s) y del modelo de mayor calidad de cuantizacion: el compromiso es fidelidad frente a velocidad.
- Requiere el motor propietario `muse15-halo` v2.3 y hardware AMD Strix Halo (`gfx1151`); el formato de pesos no es portable a otras pilas de inferencia sin conversion.
- Riesgo de alucinacion en tareas de codigo y planes de herramientas por la cuantizacion de `lm_head` y capas densas, aunque el KL declarado es muy bajo; en produccion conviene validar resultados con un verificador externo.
- No hay informacion sobre sesgos especificos ni sobre el conjunto de datos de entrenamiento del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Unbound-Ciru-CROWN
- Modelo base Unbound: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo base assistant (y drafter DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante 4 bits MASTERCLASS: https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Unbound-Ciru-MASTERCLASS
- Variante sin eliminar rechazo (Stock CROWN): https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Ciru-CROWN
- Guia del motor y CLI: `engine/README.md` dentro del repositorio
- Recibos de benchmarks: `benchmarks/` dentro del repositorio (`benchmarks/live_bench_crown_v23_ciru.json`, `benchmarks/live_kl_crown.json`, `benchmarks/live_needle_crown.json`, `benchmarks/coupled_crown.txt`, `benchmarks/chunk_crown.txt`, `benchmarks/live_server_smoke_crown.json`, `benchmarks/gate3c_vision_refusal_crown.json`)
- Checksums SHA-256: `SHA256SUMS`
- Creditos y licencias: `NOTICE.md`
- Web de nokeep: https://nokeep.ai
