# BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw

## Resumen

GLM-5.4-FITQ2-2.0bpw-dense3bpw es una cuantizacion FITQ 2.0 de terceros del modelo multimodal zai-org/GLM-5.4-BF16, publicada por el usuario BobClawblaw. Se trata de una mezcla de expertos (MoE) de 51.092.245.062 parametros totales segun los metadatos del Hub, con atencion de tipo MLA y una torre de vision ViT de 24 capas, orientada a tareas de imagen-texto a texto y conversacionales. El checkpoint aplica 2,00 bits por peso (bpw) a los expertos enrutados y 3,00 bpw a las capas densas, con `lm_head` en 6,00 bpw y el resto (normas, embeddings, router, MLA `kv_a`/`kv_b`, indexador y vision) en BF16 sin perdida.

El objetivo declarado del autor es servir el modelo en un unico nodo Apple M5 Ultra con 512 GB de memoria unificada mediante el motor TensorFold (Metal 4 NAX) y decodificacion especulativa con Inferact/GLM-5.4-DFlash2. No es un lanzamiento oficial de Z.ai: es una receta de cuantizacion reproducible (repositorio de recetas y dossier de cualificacion publicados) con pesos fijados por revision y SHA-256, lo que la hace auditable.

Su relevancia practica radica en que comprime un checkpoint BF16 de un modelo muy grande hasta un footprint conectado de 184,63 GiB a 131K de contexto, manteniendo una puntuacion de acierto identica a la linea base MXFP8 oficial en varias pruebas del autor (MMLU-57 50/57, GSM8K-50 49/50, puerta logica 10/10). El coste de la licencia es una licencia propia denominada `glm-5.4` marcada como `other`, por lo que conviene revisar sus terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, capa MTP (78) y torre de vision ViT de 24 capas |
| Parametros totales | 51.092.245.062 (metadatos del Hub) |
| Parametros activos | no disponible (75 capas x 256 expertos enrutados en el layout de cuantizacion) |
| Longitud de contexto | 131K (cualificada a 131K en el dossier del autor; 65K en la linea base oficial) |
| Tipos de cuantizacion | FITQ 2.0 `fq2` (2,00 bpw), `fq3` (3,00 bpw), `fq6` (6,00 bpw); BF16 literal para capas criticas; MXFP8 opcional en `kv_b` al cargar |
| Idiomas soportados | no disponible |
| Licencia | `other` / nombre `glm-5.4` (licencia propia del modelo base) |
| Formato de pesos | safetensors (157 shards, 60.485 registros de manifiesto, 184,04 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 75 capas y 256 expertos enrutados por capa, mecanismo de attention linear MLA (proyecciones `q_a`, `q_b`, `o_proj`, `kv_a`, `kv_b`) y un indexador propio (`wq_b`, `wk`). Incluye expertos compartidos, layer densas MLP en las capas 0 a 2, una capa MTP adicional (la 78) y una torre de vision ViT de 24 capas integrada en el checkpoint. La cuantizacion se genero directamente desde los pesos oficiales BF16 (revision `a546af7b525aac32187222e5fcff6a67ed960a08`) con FITQ 2.0 ponderado por Hessian y los ajustes `--keep 128 --dense-keep 512 --keep-mla-bf16`.

El reparto de precision es asimetrico: los 38.912 tensores de expertos enrutados van en `fq2` (2,00 bpw con `gu_sign_in` compartido por capa), el MLP denso de las capas 0-2, las proyecciones MLA y los expertos compartidos en `fq3` (3,00 bpw), y `lm_head` en `fq6` (6,00 bpw). La fidelidad medida en calibracion es de 16,07 dB de H-SNR medio en `gu` y 15,29 dB en `dn` para los expertos, 15,82 dB de SNR medio en las 79 capas densas (rango 14,92 a 16,18 dB) y 43,46 dB de H-SNR en `lm_head`. La capa MTP 78 conserva 11,12 dB de SNR bruto. `kv_a`, `kv_b`, indexador, vision, router, normas y embeddings se mantienen en BF16 literal; `kv_b` se convierte en OCP MXFP8 (1,11 GiB) al cargar con TensorFold. No se documentan datos de entrenamiento (tokens, composicion del dataset ni etapas de RLHF/DPO) para este checkpoint cuantizado.

En inferencia se emplea decodificacion especulativa con Inferact/GLM-5.4-DFlash2 en Q8 (`TF_GLM_LOOP_DFLASH2_QUANT=q8`, `block_ms=3.96 ms`), un modo opcional de razonamiento con etiquetas think y el motor TensorFold con Metal 4 NAX. El autor documenta ademas una revision de pesos fijada (256 caracteres SHA-256 `9f0a3509b220b1084e59a1eacde6fcff7410e5ccf6e4defe36fe2ac7dba37e1b`) y un commit exacto del motor (`5b5e1d1763`).

## Capacidades

- Generacion de texto y conversacion multi-turno con hasta 131K tokens de contexto en la configuracion cualificada.
- Razonamiento en dos modos, con modo de pensamiento activado y desactivado (etiquetas think), sin fugas reportadas en el dossier de cualificacion.
- Vision integrada de imagen a texto: torre ViT de 24 capas con 6/6 aciertos en la prueba interna de vision del autor.
- Codigo, matematicas y razonamiento estructurado: 49/50 en GSM8K-50 y 58,4 tok/s en dominio code durante la evaluacion especulativa.
- Tool calling y funcionamiento agentico multi-paso: 5/5 en herramientas, 18/18 en estructurado (con paridad 12/12 entre decodificacion especulativa y simple) y PASS en el flujo Hermes multi-turno agentico.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Salida estructurada (listas, JSON) con buen rendimiento en dominios `structured` (70,1 tok/s) y `list` (58,5 tok/s).
- Decodificacion especulativa nativa con DFlash2, con 69% de tasa de aceptacion y 3,67 tokens por ronda.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo de 131K, ejecutadas en local sobre Apple Silicon con 184,63 GiB de memoria conectada y sin coste de API en la nube.
- Despliegue de IA en escritorio o estudio con privacidad estricta: el modelo cabe en un solo nodo Apple M5 Ultra de 512 GB, de modo que los datos de cliente no salen del dispositivo.
- Desarrollo sobre Metal y Apple Silicon: investigacion en cuantizacion de MoE, decodificacion especulativa y optimizacion de kernels (NAX) partiendo de una receta reproducible con pesos y SHA-256 fijados.
- Agentes de codigo y automatizacion: el flujo Hermes multi-turno (4/4 modulos, 0 repeticiones, 300,6 s) y el 58,4 tok/s en codigo lo hacen apto para tareas de edicion de codigo encadenadas con tool calling.
- Procesamiento de documentos con imagen y texto: la torre ViT permite OCR y descripcion de paginas escaneadas en pipelines offline de investigacion.
- Evaluacion de calidad de cuantizaciones: la SNR de calibracion por componente (16,07 dB en MoE, 43,46 dB en `lm_head`) y las diferencias de acierto frente a la linea base oficial MXFP8 y a la alternativa EXL3 sirven como caso de estudio de trade-offs bits/rendimiento.
- Razonamiento matematico y pruebas de logica con salida estructurada: 10/10 en la puerta logica con pensamiento activado y 49/50 en GSM8K-50, util para validadores internos y generacion de respuestas en JSON.

## Benchmarks y rendimiento

Resultados medidos por el autor en `recipe-harness` (run `20261231-073830-logic`), con TensorFold `5b5e1d1763` y 131K de contexto:

| Metrica | FITQ 2.0 (1x M5 Ultra) | EXL3 2,0/3,0 bpw (1x M5 Ultra) | MXFP8 + DFlash2 (2x M5 Ultra RDMA) |
|---|---|---|---|
| Footprint conectado / carga | 184,63 GiB / 8,2 s | 188,0 GiB / 7,4 s | ~730 GiB (65K ctx) |
| Decodificacion especulativa media | 57,2 vs 24,8 tok/s (2,31x) | 51,2 vs 23,9 tok/s (2,14x) | 16,7 vs 7,1 tok/s (2,35x) |
| Puerta logica (pensamiento off) | 10/10 (100,0%) @ 52,3 tok/s | 9/10 @ 51,7 tok/s | 10/10 @ 15,0 tok/s |
| Puerta logica (pensamiento on) | 10/10 (100,0%) @ 58,2 tok/s | 10/10 @ 58,2 tok/s | 10/10 @ 16,6 tok/s |
| MMLU-57 (off) | 50/57 (87,7%) @ 41,4 tok/s | 50/57 (87,7%) @ 35,2 tok/s | 50/57 (87,7%) @ 10,4 tok/s |
| GSM8K-50 (off) | 49/50 (98,0%) @ 54,7 tok/s | 49/50 (98,0%) @ 53,1 tok/s | 50/50 (100,0%) @ 16,0 tok/s |
| Prefill frio (4,4K / 17,5K / 35K) | 394,9 / 340,9 / 297,7 tok/s | 379,9 / 329,2 / 284,0 tok/s | 43,6 / 41,8 / 40,7 tok/s |
| Hermes multi-turno agentico | PASS (300,6 s) | PASS (320,9 s) | PASS (2.513,3 s) |
| Vision integrada (24L ViT) | 6/6 (100,0%) | 6/6 (100,0%) | 6/6 (100,0%) |
| Estructurado / herramientas | 18/18 / 5/5 | 18/18 / 5/5 | 18/18 / 5/5 |

Rendimiento especulativo por dominio (FITQ 2.0, 1x M5 Ultra): `structured` 70,1 tok/s, `list` 58,5 tok/s, `code` 58,4 tok/s, `prose` 41,7 tok/s. Tasa de aceptacion 69%, 3,67 tokens por ronda, 4/4 coincidencias EXACT. No hay cifras de benchmarks oficiales del modelo base GLM-5.4-BF16 en la informacion disponible; las anteriores son internas del autor y medidas en hardware concreto.

## Requisitos de hardware

- VRAM / memoria unificada: 184,63 GiB conectados a 131K de contexto; el repo en disco ocupa 197,7 GB (184,04 GiB segun el manifiesto). No existe un checkpoint alternativo en la misma cuenta para bajar de ese footprint.
- GPU objetivo: Apple M5 Ultra con 512 GB de memoria unificada, un solo nodo. La linea base oficial MXFP8 equivalente requiere dos nodos M5 Ultra con 512 GB y RDMA por Thunderbolt 5 (~730 GiB).
- Cabe en consumer GPU (RTX 4090, 24 GB) o en MacBook? No con este checkpoint: el tamano de 184 GiB lo impide en cualquier GPU de 24-80 GB. En Apple Silicon requiere un equipo con al menos 192 GB; el autor lo cualifica en 512 GB.
- Opciones de despliegue: TensorFold nativo con Metal 4 NAX (rama `feat/glm54-fitq2-dflash2-fast`, commit `5b5e1d1763`, compilado con `zig build native -Doptimize=ReleaseFast`) y decodificacion especulativa DFlash2. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para este formato `fq2`/`fq3`.
- Latencia y throughput: 8,2 s de carga en caliente; prefill frio de 394,9 tok/s a 4,4K y 297,7 tok/s a 35K; 57,2 tok/s medios con especulacion y picos de 70,8 tok/s con pensamiento activado; prueba de vision en 10,1 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU-57 / GSM8K-50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-FITQ2-2.0bpw-dense3bpw (esta) | 51,09 B en metadatos del Hub | 131K cualificado | 50/57 / 49/50 a 41,4 y 54,7 tok/s (1x M5 Ultra) | `other` (glm-5.4) | Hugging Face, TensorFold |
| GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg (BobClawblaw) | mismo modelo base | 131K cualificado | 50/57 / 49/50 a 35,2 y 53,1 tok/s | `other` (glm-5.4) | Hugging Face, TensorFold |
| zai-org/GLM-5.4-BF16 (linea base, MXFP8 oficial 2x M5 Ultra) | modelo base sin cuantizar | 65K en la prueba | 50/57 / 50/50 a 10,4 y 16,0 tok/s | `other` (glm-5.4) | Hugging Face |
| zai-org/GLM-5.4-BF16 (pesos originales) | 51,09 B | no disponible | no aplica como linea base de tokens/s | `other` (glm-5.4) | Hugging Face |

Las tres variantes proceden del mismo modelo base; no hay en la informacion disponible modelos de otro fabricante con los que comparar de forma fiable.

## Limitaciones y advertencias

- No es un checkpoint oficial de Z.ai: es una cuantizacion de terceros con repositorio personal (0 descargas, 0 likes en el momento de la consulta), sin validacion externa independiente de los resultados.
- Las cifras de rendimiento y acierto son del propio autor, medidas en un hardware muy concreto (1x Apple M5 Ultra 512 GB, TensorFold + DFlash2 Q8) y en pruebas reducidas (50-57 preguntas), no en suites completas.
- Viñetas de riesgo de alucinacion: al ser una cuantizacion a 2,00 bpw en los expertos enrutados, con 15-16 dB de SNR de calibracion, la fidelidad no es identica a BF16 aunque el autor reporte misma tasa de acierto en MMLU-57 y GSM8K-50.
- Restricciones de licencia: la licencia es `other` con nombre `glm-5.4` y enlace a `LICENSE`; no se detallan en la informacion disponible las condiciones para uso comercial. Debe consultarse el archivo de licencia del modelo base antes de produccion.
- Despliegue muy restringido: solo esta documentado con TensorFold sobre Metal 4 NAX en un commit concreto; no hay soporte de vLLM, llama.cpp, Ollama ni TGI, y funciona con `hf download` de revision fijada.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue certificada.
- Dependencia de versiones exactas: revision de pesos `c01575de...`, SHA-256 de pesos y commit del motor `5b5e1d1763`; desviaciones pueden invalidar la validacion publicada.
- En hardware sin Apple Silicon el repository no es utilizable de forma directa: 184 GiB de footprint y un formato de cuantizacion propietario (`fq2`/`fq3`).
- Las cifras de contextos y latencias a 131K asumen memoria unificada de 512 GB; con menos capacidad el modelo no carga completo.

## Enlaces

- [Hugging Face: BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw](https://huggingface.co/BobClawblaw/GLM-5.4-FITQ2-2.0bpw-dense3bpw)
- [Modelo base: zai-org/GLM-5.4-BF16](https://huggingface.co/zai-org/GLM-5.4-BF16)
- [Decodificador especulativo: Inferact/GLM-5.4-DFlash2](https://huggingface.co/Inferact/GLM-5.4-DFlash2)
- [Compannero EXL3: BobClawblaw/GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg](https://huggingface.co/BobClawblaw/GLM-5.4-EXL3-2.0bpw-dense3bpw-mcg)
- [Motor TensorFold (rama feat/glm54-fitq2-dflash2-fast)](https://github.com/cantkow/TensorFold/tree/feat/glm54-fitq2-dflash2-fast)
- [Repositorio de la receta: cantkow/glm54-fitq2-2p0bpw-m5-ultra](https://github.com/cantkow/glm54-fitq2-2p0bpw-m5-ultra)
- [Dossier de cualificacion: run 20261231-073830-logic](https://recipes.c21r.com/target/glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra/20261231-073830-logic/)
- [Historial del objetivo (1x M5 Ultra)](https://recipes.c21r.com/target/glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra/)
- [Puerta logica de 10 preguntas](https://recipes.c21r.com/logic/glm54-fitq2-2p0bpw-dense3bpw-dflash2-m5-ultra/)
- [Baseline oficial MXFP8: 2x M5 Ultra RDMA](https://recipes.c21r.com/target/glm54-mxfp8-2x-m5-ultra-rdma/)
- [Baseline oficial MXFP8 + DFlash2](https://recipes.c21r.com/target/glm54-mxfp8-dflash2-2x-m5-ultra-rdma/)
- [Run de la variante EXL3: 20261231-001707-logic](https://recipes.c21r.com/target/glm54-exl3-2p0bpw-dense3bpw-dflash2-m5-ultra/20261231-001707-logic/)
