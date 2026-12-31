# kingjones777/Sarvam-30B-ROCmFP4-GGUF

## Resumen

Sarvam-30B-ROCmFP4-GGUF es una colección de cuantizaciones en formato GGUF del modelo sarvamai/sarvam-30b, publicada por el usuario kingjones777 y orientada específicamente a GPUs AMD con arquitectura gfx1151 (Strix Halo, Radeon 8060S integrada en el Ryzen AI Max+ 395). El repositorio ofrece cuatro niveles de cuantización (tres en 4 bits con el formato propietario ROCmFP4 y uno en 8 bits con ROCmFPX) construidos desde la release en fp32 del modelo base.

El modelo original es un transformer de mezcla de expertos (MoE) con 128 expertos, top-6 más un experto compartido, 19 capas, vocabulario de 262 144 tokens y rope_theta de 8e6, con unos 32 152 650 368 parámetros totales según los metadatos del Hub. Destaca por su cobertura de lenguas índicas, su razonamiento nativo y el soporte de tool calling.

La relevancia de esta ficha radica en que las cuantizaciones emplean tipos de tensor ROCmFP4/ROCmFPX (tipos ggml 100-119) que upstream llama.cpp no reconoce, por lo que requieren un build específico (ROCmFPX). Todas las cifras de rendimiento publicadas en la model card fueron medidas sobre estos archivos concretos en hardware Ryzen AI Max+ 395 con ROCm 7.2.4, sin estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (bailingmoe2 en GGUF; modelo base declarado como SarvamMoEForCausalLM / sarvam_moe) |
| Parametros totales | 32 152 650 368 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card usa -c 8192 en las mediciones) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits/peso), ROCmFPX (8,25 bits), Q6_K, Q5_K, Q8_0; routers, norms y scales en FP32 |
| Idiomas soportados | Multilingue con cobertura destacada de lenguas indicas (según tags); lista explicita no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos ggml 100-119 para ROCmFP4/ROCmFPX) |

Detalle de los cuatro archivos publicados:

| Archivo | Tipo ftype | Cuantizacion | Tamano | Decode HIP | Prefill HIP |
|---|---|---|---|---|---|
| Sarvam-30B-Q4_0_ROCMFP4_FAST.gguf | 103 | 4 bits, 4,34 bits/peso | 16,24 GiB (17,42 GB) | 81,6 t/s | 1696 t/s |
| Sarvam-30B-Q4_0_ROCMFP4_STRIX_LEAN.gguf | 106 | 4 bits, 4,38 bits/peso | 16,41 GiB (17,6 GB) | 81,1 t/s | 1654 t/s |
| Sarvam-30B-Q4_0_ROCMFP4_COHERENT.gguf | 102 | 4 bits, 4,65 bits/peso | 17,40 GiB (18,67 GB) | 74,3 t/s | 1497 t/s |
| Sarvam-30B-Q8_0_ROCMFPX_AGENT.gguf | 115 | 8 bits, 8,39 bits/peso | 31,41 GiB (33,71 GB) | 54,4 t/s | 1474 t/s |

## Arquitectura y entrenamiento

El modelo base es un MoE de 128 expertos con enrutado top-6 más un experto compartido, 19 capas, rope_theta de 8e6 y un vocabulario de 262 144 tokens. La model card indica que sarvamai/sarvam-30b declara la clase SarvamMoEForCausalLM y model_type sarvam_moe, que ningún runtime implementa de forma nativa. El cuantizador resuelve esto mapeando el grafo a BailingMoeV2 (general.architecture = bailingmoe2), que comparte estructura salvo dos diferencias: rotary completo (sin partial_rotary_factor) y un sesgo de experto normalizado de media cero. Ambas adaptaciones se escriben dentro del GGUF, de modo que los archivos cargan en cualquier build de ROCmFPX con soporte de bailingmoe2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras. La model card menciona que el modelo es un razonador (reasoner) con modo de pensamiento, pero el texto disponible se corta antes de detallar el mecanismo. Los formatos ROCmFP4 (4,25 bits con una escala por cada 32 pesos; 4,5 bits con dos escalas por cada 32 pesos) y ROCmFPX (8,25 bits) están diseñados para GPUs AMD.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento nativo con modo de pensamiento extendido; la model card advierte de que el modelo no deja de pensar por sí solo.
- Tool calling y function calling nativos según el modelo base.
- Soporte multilingüe con énfasis en lenguas índicas.
- Capacidad de agente y enrutado de llamadas a herramientas (el tier Q8 está etiquetado AGENT).
- Carga compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistentes de razonamiento largo en producción local: con 16-17 GB de pesos en 4 bits y 81,6 t/s de decode, el tier FAST permite generar respuestas razonadas con modo de pensamiento en una GPU integrada Strix Halo, evitando el coste de la nube.
- RAG y preprocesado de documentos extensos: el prefill de 1696 t/s con HIP sobre un prompt de 7800 tokens hace viable re-codificar contextos de varios miles de tokens en cada consulta.
- Agentes con enrutado de herramientas: el tier Q8 (31,41 GiB) mantiene 1474 t/s de prefill y 54,4 t/s de decode con pesos en 8 bits para escenarios de tool calling con miles de llamadas.
- Aplicaciones multilingües indicas: el vocabulario de 262 144 tokens y la cobertura declarada de lenguas índicas lo hacen adecuado para asistentes o traducción en hindi, bengalí, tamil y lenguas relacionadas.
- Despliegue en servidores con memoria unificada AMD: configurando llama-server con -dev ROCm0 -ngl 999 y un solo slot (-np 1), el modelo cabe holgadamente en 128 GB de memoria unificada del Ryzen AI Max+ 395.
- Evaluación comparativa de cuantizaciones: los cuatro tiers permiten medir la pérdida de calidad entre 4 bits y 8 bits en un mismo hardware con controles de coherencia y tool calling documentados.
- Integración backend mediante API OpenAI-compatible: el tag endpoints_compatible permite exponer el modelo a través de llama-server y consumirlo desde clientes existentes.
- Selección de backend según la carga: para tareas agénticas con re-prefill constante se recomienda habitualmente HIP (-dev ROCm0, 42-51% más rápido en prefill que Vulkan), mientras que Vulkan sirve como alternativa portable con el mismo archivo.

## Benchmarks y rendimiento

Rendimiento medido en Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, 128 GB unificados, ROCm 7.2.4), mediana de 3 generaciones, temperature 0, -c 8192, un slot, prefill con prompt de ~7800 tokens y caché desactivada.

| Tier | ftype | Decode HIP | Decode Vulkan | Prefill HIP | Prefill Vulkan |
|---|---|---|---|---|---|
| FAST | 103 | 81,6 t/s | 79,6 t/s | 1696 t/s | 1167 t/s |
| STRIX_LEAN | 106 | 81,1 t/s | 78,2 t/s | 1654 t/s | 1155 t/s |
| COHERENT | 102 | 74,3 t/s | 76,4 t/s | 1497 t/s | 1162 t/s |
| Q8_AGENT | 115 | 54,4 t/s | 52,1 t/s | 1474 t/s | 976 t/s |

Pruebas de capacidad asociadas:
- Gate de truncación silenciosa: 32 generaciones, 0 truncadas (0/4 en las 8 celdas tier × backend).
- Hechos y tool calling: superados en las 8 celdas.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los archivos FAST y STRIX_LEAN ocupan 16,24 y 16,41 GiB; COHERENT, 17,40 GiB; Q8_AGENT, 31,41 GiB. Al cargar con -ngl 999 y sin mmap, se necesita memoria suficiente para el fichero completo más la caché KV.
- Hardware de referencia: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada bajo ROCm 7.2.4.
- GPUs AMD: arquitectura gfx1151 es el objetivo declarado; no se documentan resultados en A100, H100 ni RTX 4090, y los tipos de tensor ROCmFP4/ROCmFPX están orientados a AMD.
- Despliegue: llama-server de un build ROCmFPX (repositorio github.com/ROCmFPX/ROCmFPX) con -DGGML_HIP=ON -DGGML_VULKAN=ON -DAMDGPU_TARGETS=gfx1151. Upstream llama.cpp no carga estos tipos. Vulkan funciona con el mismo archivo cambiando solo -dev.
- Línea de comandos documentada: -dev ROCm0 -fa on -ngl 999 --no-mmap -fit off -np 1 -b 2048 -ub 1024 -t 16 --poll 100 -c 8192 --jinja.
- Latencia y throughput: decode 81,6 t/s y prefill 1696 t/s en el mejor tier (FAST, HIP); el tier Q8 reduce el decode un 33% respecto a FAST sin ganancia de capacidad medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sarvam-30B-ROCmFP4-GGUF (esta ficha) | 32,15 B totales | no disponible | Apache-2.0 | GGUF con tipos ggml 100-119 | Repositorio HF, 799 descargas |
| sarvamai/sarvam-30b (modelo base) | 32,15 B totales | no disponible | Apache-2.0 | fp32 (release original) | Modelo base en HF |
| Otros modelos de 30 B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No compatible con llama.cpp estándar: requiere compilar ROCmFPX desde el repositorio oficial. Los tipos ggml 100-119 no existen en upstream.
- Etiquetado de HF poco fiable: el Hub no reconoce los tipos de tensor ROCmFP4/ROCmFPX, por lo que su etiqueta de precisión puede mostrar cifras distintas a las reales (4,34 a 8,39 bits/peso según archivo).
- El modelo no deja de pensar por sí solo; según la model card, es un reasoner cuya generación de razonamiento no se detiene automáticamente, lo que exige controlar los límites de tokens o el bucle de pensamiento.
- Riesgo de alucinación: no se documentan evaluaciones académicas de fidelidad; las pruebas publicadas solo cubren hechos y tool calling en 4 generaciones por celda.
- La cuantización a 4 bits puede reducir calidad en tareas no evaluadas; el propio autor afirma que los cuatro tiers puntúan igual en las comprobaciones de capacidad, pero no hay benchmarks de razonamiento comparativos entre ellos.
- Rendimiento no extrapolable: la model card advierte de que el ranking de backends (HIP vs Vulkan) varía entre modelos; las cifras son para esta GPU y este modelo concretos.
- Sesgos e idiomas: no se publican listas explícitas de idiomas ni análisis de sesgo; la cobertura indic consta solo como tag.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y cumplimiento de la licencia, pero debe verificarse la licencia del modelo base sarvamai/sarvam-30b.
- Contexto: no se confirma en la documentación la ventana máxima de contexto; las mediciones se hicieron con -c 8192 y rope_theta 8e6 implica posible extensión, pero no está cuantificada.
- El tamaño total del repositorio (87,5 GB) condiciona el espacio de disco antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Sarvam-30B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/sarvamai/sarvam-30b
- Repositorio ROCmFPX: https://github.com/ROCmFPX/ROCmFPX
