# EspenJD/Hy4-flash-EXL3-5.66bpw

## Resumen

Hy4-flash EXL3 5.66bpw es una cuantizacion de alta precision del modelo `tencent/Hy4-flash`, un transformer de tipo Mixture-of-Experts (MoE) con 61.059.521.446 parametros totales segun los pesos safetensors publicados. La ficha corresponde al repositorio de EspenJD, que distribuye los pesos cuantizados en formato EXL3 (ExLlamaV3) junto con un sidecar de vision y un drafter especulativo DFly2 integrado. El modelo base incorpora tablas de memoria Engram y una torre de vision BF16 sin perdida.

El problema que resuelve esta variante es practico: hacer ejecutable un modelo de gran tamano en dos GPU de 96 GiB cada una (192 GiB de VRAM total), manteniendo una fidelidad cercana al BF16 de referencia. La receta mezcla precisiones por capa (K5/K6/K7) con `lm_head` sin cuantizar, tablas Engram en FP8 y un pool KV de hasta 1.085.440 tokens con vision activada. El checkpoint ocupa aproximadamente 174,3 GiB (173,4 GiB de pesos de texto mas 0,87 GiB de vision).

Es relevante ahora porque demuestra un flujo de cuantizacion con verificacion formal frente a logits BF16 (gates KLD, equivalencia TP2, pruebas de contexto largo y de serving) y porque el autor publica ademas un runtime precompilado (HyperFlare) para GPUs Blackwell SM120, lo que reduce la barrera de despliegue. La licencia es `tencent-hy-license`, no estandar, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tablas de memoria Engram y torre de vision ViT; base `tencent/Hy4-flash` |
| Parametros totales | 61.059.521.446 (segun safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k configurado en serving; pool KV de 1.085.440 tokens con vision y 1.236.992 tokens solo texto |
| Tipos de cuantizacion | EXL3 mixta 5.66 bpw efectiva (K5/K6/K7 por sensibilidad de capa), `lm_head` sin cuantizar, Engram en FP8, drafter DFly2 en BF16, vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | `tencent-hy-license` (licencia `other`, no estandar) |
| Formato de pesos | safetensors (EXL3), libreria `exllamav3`; sidecar `vision.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con tablas de memoria Engram distribuidas en cuatro capas (L1, L11, L21 en VRAM y L31 fijada en RAM de host via UVA/mlock, 15,06 GiB). Incorpora un drafter especulativo DFly2 integrado en BF16 (87 tensores `model.dfly_layers.*` dentro del shard 19) y una torre de vision de 27 capas BF16 con RoPE 3D multimodal (M-RoPE), empaquetada como sidecar de 933 MB con 441 tensores `vit.*`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La cuantizacion se calibro con un corpus multidominio `cal_v2` de 378 secuencias de 2048 tokens (chat, tool-calling, codigo y razonamiento). La innovacion tecnica destacable es la verificacion por gates: KLD frente a BF16 (mediana 0,00072 en el gate Wave 10), equivalencia bit-exacta TP2 (260/260 comprobaciones), pruebas de aguja en contexto largo (131.066 tokens concurrentes) y validacion de un pool KV Q8-H32/INT8 con SNR de 45,5 dB en `ckv` y 44,6-45,6 dB en `kpe`.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Tool calling y function calling con parsers estrictos de herramientas y JSON.
- Razonamiento especulativo durante peticiones con gramatica estricta de herramientas.
- Vision nativa: torre ViT BF16 con RoPE 3D, preprocesado 2x2 y OCR verificado en las pruebas del autor.
- Decodificacion especulativa integrada mediante drafter DFly2.
- Memoria Engram para recuperacion de contexto extendido.
- Soporte de contexto largo (hasta 128k configurado, con pool KV de mas de un millon de tokens).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo gracias a su ventana de 128k y al pool KV de mas de un millon de tokens, lo que permite mantener historiales extensos y cache de prefijos (97,9% de acierto de prefijo en las pruebas del autor).
- Agentes multi-paso con herramientas: el soporte de tool calling estricto y de razonamiento especulativo bajo gramaticas JSON lo hace apto para orquestacion de agentes que encadenan llamadas a APIs.
- Generacion de codigo en produccion: los parsers de codigo y tool-calling verificados permiten integrarlo en pipelines que necesitan salidas estructuradas y validacion de esquema.
- Analisis de documentos con vision: la torre ViT y el OCR verificado permiten extraer texto e informacion de imagenes y documentos escaneados dentro de un mismo flujo de texto.
- Procesamiento de contexto muy largo: resumen y recuperacion sobre documentos de decenas de miles de tokens, con pruebas de aguja superadas en 60k-80,6k tokens en vivo.
- Serving de alta concurrencia: con `--scheduler-policy srpt`, 99 grafos CUDA y decodificacion especulativa, es adecuado para despliegues con multiples peticiones simultaneas (C=8 en las pruebas).
- Investigacion en cuantizacion: el repositorio sirve como referencia para estudiar recetas EXL3 mixtas con verificacion KLD frente a BF16.

## Benchmarks y rendimiento

Los datos disponibles son gates de calidad de la cuantizacion, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K no estan publicados en la informacion disponible).

| Gate | Ambito | Resultado |
|---|---|---|
| G9 v2 KLD (FUSED=2, KV FP16) | 128 filas retenidas (262.144 tok) + 64 docs `format_v2` + 256 filas NLL | PASS; `D_w = 2.599e-3` (SE 2.33e-4) |
| FUSED=2 vs FUSED=1 (G9 P128) | Mismas filas de gate | Sin diferencia probada (`d = +1.91e-4`, SE 1.63e-4) |
| Equivalencia TP2-B (Wave 1) | 260/260 comprobaciones, 1,16M tok NLL | 260/260 PASS (`T=0 R = 0.9914`, `T=0.9 R = 1.0024`) |
| Contexto largo y serving (S5-S7) | Parsers, aguja de 131.066 tok, 348 peticiones de agente | 100% PASS, 0 errores |
| Pool KV Q8-H32/INT8 | 12 capas indexadas, KLD simulado y agujas en vivo | PASS; KLD 32k `0.0294`, top-1 `96.88%` |
| Wave 10 SM120 KLD BF16 | n=30 posiciones + 3 filas de chat/codigo/tool | PASS; mediana `0.00072`, p95 `0.12237`, top-1 `28/30` |

## Requisitos de hardware

- VRAM: 2 GPU de 96 GiB (192 GiB totales); probado en 2x NVIDIA RTX PRO 6000 Blackwell.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120) en configuracion de dos unidades con P2P PCIe (`iommu=off`, Resizable BAR); A100 y H100 no estan verificadas en la informacion disponible.
- Consumer GPU: no cabe en ninguna GPU de consumo individual; requiere el par de 96 GiB.
- RAM de host: minimo 48 GiB, con al menos 32 GiB disponibles para la capa Engram L31 fijada (15,06 GiB) y sobrecarga del runtime.
- Despliegue: runtime HyperFlare v0.5.0 (pure-Rust) con kernels SM120; el repositorio contiene pesos EXL3 para exportaciones personalizadas con `exllamav3`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Docker: `--ipc=private --shm-size=16g --ulimit memlock=-1`.
- Rendimiento: el autor reporta que los kernels MoE alcanzan el 92-96% del suelo fisico de HBM; no se publican cifras de latencia ni throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash EXL3 5.66bpw (esta ficha) | 61,06B totales | 128k configurado; pool KV >1M tok | EXL3 safetensors | `tencent-hy-license` | Hugging Face (479 descargas) |
| `tencent/Hy4-flash` (base) | no disponible en la informacion | no disponible | BF16 | `tencent-hy-license` | Hugging Face |
| Variante FLARE (`EspenJD/Hy4-flash-EXL3-5.66bpw-FLARE`) | misma base | misma base | runtime precompilado | `tencent-hy-license` | Hugging Face (revision `gb202-tp2`) |

No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `tencent-hy-license` no estandar: es necesario revisar el texto de la licencia antes de cualquier uso comercial; no se garantiza permiso de uso comercial en la informacion disponible.
- Requiere hardware muy especifico (2 GPU de 96 GiB SM120) y un runtime propietario (HyperFlare); no es desplegable en configuraciones convencionales.
- El checkpoint pesa aproximadamente 174,3 GiB, lo que complica almacenamiento y transferencia.
- La cuantizacion introduce desviacion frente a BF16 (KLD mediana 0,00072, p95 0,12237, maximo 1,04898 en el gate Wave 10); en tareas sensibles puede haber degradacion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Las pruebas de calidad son internas del autor (gates propios), no evaluaciones academicas independientes.
- La capa Engram L31 depende de RAM de host fijada; fallos de memoria del host pueden degradar el serving.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EspenJD/Hy4-flash-EXL3-5.66bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Runtime precompilado FLARE: https://huggingface.co/EspenJD/Hy4-flash-EXL3-5.66bpw-FLARE
- Licencia: `LICENSE` incluido en el repositorio (enlace relativo a la model card)
- Papers, blogs y demos adicionales: no disponible en la informacion proporcionada
