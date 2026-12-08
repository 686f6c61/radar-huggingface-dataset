# hstolte/LFM3-1.7B-HTR-SO4

## Resumen

LFM3-1.7B-HTR-SO4 es una cuantizacion especializada del modelo LiquidAI/LFM3-1.7B, desarrollada por el usuario hstolte, orientada a inferencia sin GPU sobre las NPU AMD XDNA2 presentes en los procesadores Strix Halo. El modelo emplea un formato propietario denominado HTR-XDNA-SO4, un esquema de cuantizacion en rejilla (trellis) calibrado que reduce el peso del checkpoint desde el BF16 original hasta 1,61 GB (variante K5) o 1,18 GB (variante K3), manteniendo una fidelidad alta respecto al modelo de referencia.

El repositorio publica dos variantes calibradas accesibles mediante ramas git: la principal (main) con formato SO4-5.00 a 5.000 bits por peso, y la rama k3 con SO4-3.00 a 3.000 bits por peso. Ambas se sirven mediante el runtime htr-xdna-server, que expone una API compatible con OpenAI. El modelo base LFM3-1.7B pertenece a la familia Liquid Foundation Models de Liquid AI, con arquitectura propia de tipo liquid neural network y 1.700 millones de parametros.

La relevancia de esta ficha radica en que demuestra un flujo completo de cuantizacion extrema para hardware NPU de AMD, con metricas de fidelidad medibles (KL divergence, Top-1 agreement, perplejidad) frente al BF16 de referencia, y con un drafter especulativo empaquetado que acelera la decodificacion en el mismo hardware. Es un ejemplo practico de despliegue en el borde sin dependencia de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM3) del modelo base; cuantizacion trellis HTR-XDNA-SO4 |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | SO4-5.00 (5.000 BPW, V=2) y SO4-3.00 (3.000 BPW, V=4) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th |
| Licencia | lfm1.0 (other) |
| Formato de pesos | HTR-XDNA-SO4 (checkpoint propio; runtime htr-xdna-server) |

## Arquitectura y entrenamiento

El modelo base es LFM3-1.7B de Liquid AI, una arquitectura de red neuronal liquida (liquid neural network) de la familia LFM3. La cuantizacion se realiza con el codec HTR-XDNA-SO4, que aplica una rejilla trellis con doble flujo BF16 mas cuantizacion GPTAQ (beta=0.5, damp=0.01), RHT-128 bilateral, Block-LDLQ de 16 columnas, CurveTQ y una costura QTIP tail-biting con L=11 y LUT vldb.4x32 de 16 KiB. El refit de escalas por fila es greedy y ponderado por Hessiano en FP32, con allow_tf32=False y guardia PSD mediante cholesky_ex/eigh en FP64, mas verificacion de dequantizacion por slab en GPU con max_abs_err inferior a 1e-4.

El corpus de calibracion v2 consta de 4.016.128 tokens unicos bajo MaCa 2K/4K/8K (proporciones 0.50/0.28/0.22), combinando siete dominios reales off-policy: trazas agenticas multi-turno, codigo fuente poliglota con parches git diff reales, FineWeb-Edu>=4 mas 1.500 articulos de Wikipedia, matematicas de OpenR1, function calling de Hermes, documentos largos multi-doc de 4K/8K y multilingue en ocho idiomas. Un 19,99% del corpus es on-policy, generado por el propio LFM3-1.7B en BF16 con guardas estrictas de EOS y bucle de 8-gramas, y el texto factual es 100% ground truth real. El renderizado usa la plantilla ChatML con etiquetas think nativa de LFM3.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en 12 idiomas.
- Razonamiento multi-paso con modo thinking nativo (etiquetas think en la plantilla ChatML).
- Generacion de codigo y comprension de parches tipo git diff.
- Razonamiento matematico (el corpus de calibracion incluye OpenR1 math).
- Function calling y tool calling (corpus de calibracion Hermes).
- Capacidades agenticas multi-turno (trazas agenticas en el corpus).
- Procesamiento de documentos largos hasta 8K en la calibracion.
- Decodificacion especulativa integrada mediante el drafter DSpark empaquetado.
- Inferencia 100% sin GPU sobre NPU XDNA2 (Strix Halo).

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el modelo se ejecuta integramente en la NPU XDNA2 sin GPU dedicada, lo que permite desplegar un chatbot multilingue en portatiles o mini-PC con bajo consumo energetico.
- Generacion de codigo en entornos de desarrollo integrados: el modelo maneja parches git diff y codigo poliglota, y puede integrarse en pipelines de revision o autocompletado con el runtime htr-xdna-server expuesto como API OpenAI.
- Automatizacion de tool calling en agentes: al estar calibrado sobre function calling de Hermes, es adecuado para orquestar llamadas a APIs y herramientas en flujos agenticos multi-paso.
- Procesamiento de documentos largos en el borde: con calibracion hasta 8K y evaluacion en long_doc_8k, sirve para resumir o extraer informacion de contratos y articulos sin enviar datos a la nube.
- Razonamiento matematico asistido: el corpus incluye OpenR1 math y la variante K5 alcanza un Top-1 del 97,69% en el dominio reasoning_2k, util para tutoria o verificacion de calculos.
- Despliegue multilingue en atencion al cliente: soporta 12 idiomas con una fidelidad Top-1 del 89,21% en K5 sobre el dominio multilingue, adecuado para respuestas automatizadas en varios mercados.
- Prototipado de decodificacion especulativa: el drafter DSpark empaquetado permite medir aceleraciones de 1,55x a 2,26x sobre decodificacion plana, util para investigacion en optimizacion de inferencia en NPU.

## Benchmarks y rendimiento

Resultados de fidelidad frente a BF16 gold sobre packs held-out disjuntos (196.540 tokens en 6 dominios mas WikiText-2):

| Dominio | Tokens | BF16 PPL | v2 K3 KL | v2 K5 KL | v2 K3 PPL | v2 K5 PPL | v2 K3 Top-1 | v2 K5 Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| reasoning_2k | 32.752 | 2,0480 | 0,07210 | 0,00501 | 2,1523 | 2,0508 | 91,54% | 97,69% |
| code_4k | 32.760 | 4,8759 | 0,15548 | 0,02286 | 5,0726 | 4,8922 | 87,35% | 95,67% |
| long_doc_8k | 32.764 | 8,2388 | 0,14897 | 0,01512 | 8,4349 | 8,2616 | 84,38% | 94,83% |
| factual_2k | 32.752 | 15,5454 | 0,14163 | 0,01158 | 17,0198 | 15,5019 | 80,57% | 93,78% |
| multilingual_2k | 32.752 | 54,2871 | 0,32573 | 0,03492 | 61,1780 | 54,7181 | 68,32% | 89,21% |
| agentic_4k | 32.760 | 35,2207 | 0,53161 | 0,11395 | 32,8058 | 35,5211 | 74,20% | 88,41% |
| 6DOM_OVERALL | 196.540 | 11,6069 | 0,22926 | 0,03391 | 12,1045 | 11,6479 | 81,06% | 93,27% |
| wikitext2_16x2048 | 32.752 | 19,5010 | 0,19841 | 0,01679 | 21,9060 | 19,6468 | 77,98% | 93,19% |
| wikitext2_64x4096 | 262.080 | 20,1908 | 0,22754 | 0,02205 | 23,5510 | 20,4950 | 77,07% | 92,47% |

Rendimiento del drafter DSpark empaquetado (Strix Halo, temp=0.1, top_k=50, rep_penalty=1.1, 0% GPU):

| Tarea | Throughput | EAL | Aceleracion vs M=1 |
|---|---:|---:|---:|
| Math | 67,8 tok/s | 3,82-4,08 | 2,26x |
| Tool calling | 52,3 tok/s | 3,11 | 1,74x |
| Code | 46,4 tok/s | 2,60 | 1,55x |

Fidelidad del drafter frente a BF16: KL 0,003152, Top-1 96,71%, coseno de hidden L3 0,999134, EAL 1,794 frente a 1,789 BF16 (100,3%). Latencia media de draft de 4,85 ms por bloque de 7 tokens y carga de 142 ms.

## Requisitos de hardware

- Inferencia exclusivamente sobre NPU AMD XDNA2 (Strix Halo); 0% GPU.
- Checkpoint K5: 1,61 GB totales (backbone 1,08 GB). Checkpoint K3: 1,18 GB (backbone 648 MB).
- Drafter DSpark empaquetado: 244,1 MiB adicionales.
- No requiere VRAM de GPU dedicada; el requisito es una APU Strix Halo con NPU XDNA2.
- Despliegue mediante htr-xdna-server (runtime propio con API compatible OpenAI); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en decodificacion especulativa: 46,4 a 67,8 tok/s segun tarea.
- No se proporcionan datos de latencia para decodificacion plana sin drafter mas alla de las ratios de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| LFM3-1.7B-HTR-SO4 (este) | 1,7B | no disponible | SO4-5.00 / SO4-3.00 | lfm1.0 | NPU XDNA2 Strix Halo |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | BF16 | lfm1.0 | GPU/CPU |
| hstolte/LFM3-Omni-2B-HTR-SO4 | 2B (Omni) | no disponible | SO4 | lfm1.0 | NPU XDNA2 Strix Halo |
| hstolte/d1-Omni-2B-HTR-SO4 | 2B (Omni) | no disponible | SO4 | no disponible | NPU XDNA2 Strix Halo |

La comparativa se limita a los modelos de la misma familia y autor presentes en la informacion; no se dispone de datos de benchmarks cruzados con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: la variante K3 baja a un Top-1 del 81,06% global frente al 93,27% de K5, y el dominio multilingue es el mas afectado (68,32% en K3).
- El modelo solo se ejecuta con el runtime htr-xdna-server sobre NPU XDNA2; no es portable a GPU o CPU con los formatos estandar (safetensors, GGUF).
- El formato de pesos es propietario (HTR-XDNA-SO4) y depende del codec HTR y de sus kernels especificos.
- La licencia lfm1.0 (other) impone condiciones que deben revisarse antes de uso comercial; no se detallan en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base de 1,7B, agravado en la variante K3 por la mayor divergencia KL.
- La longitud de contexto no se especifica en la informacion proporcionada; la calibracion llega a 8K pero no confirma el maximo soportado.
- El corpus de calibracion incluye un 19,99% de generacion on-policy, lo que puede introducir sesgos del propio modelo en la distribucion calibrada.
- No se han publicado evaluaciones de sesgo, toxicidad o seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/LFM3-1.7B-HTR-SO4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Runtime y servidor OpenAI: https://github.com/HawgAuto/htr-xdna-server
- Cuantizador y especificacion del codec: https://github.com/HawgAuto/HTR
- Documentacion del codec SO4: https://github.com/HawgAuto/HTR/blob/main/docs/XDNA_SO4.md
- Drafter original: https://huggingface.co/rasyosef/LFM3-1.7B-DSpark
- Checkpoint hermano Omni 2B: https://huggingface.co/hstolte/LFM3-Omni-2B-HTR-SO4
- Checkpoint hermano d1 Omni 2B: https://huggingface.co/hstolte/d1-Omni-2B-HTR-SO4
- Checkpoint hermano Qwen4-35B-A3B: https://huggingface.co/hstolte/Qwen4-35B-A3B-HTR-SO4
