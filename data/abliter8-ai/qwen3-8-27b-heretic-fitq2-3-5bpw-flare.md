# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE

## Resumen
`abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE` es un kit de integración de inferencia (Hyperflare / `b12x`) para el modelo Qwen 3.8 27B Heretic cuantizado en formato FITQ 2.0 a 3,5 bits por peso (bpw). El modelo de partida es `Umranz/Qwen3.8-27B-heretic`, una variante de Qwen 3.8 27B (27.360 millones de parámetros, entrada de texto e imagen, ventana de contexto de 262.144 tokens) a la que Umranz aplicó una edición de rechazo ("Heretic", ablación direccional).
El repositorio no contiene pesos en un único archivo autocontenido: empaqueta los shards safetensors de FITQ 2.0 junto con bibliotecas de kernels CUDA (`.so`) y parches de cargador para GPU NVIDIA Blackwell (SM120/SM121a). El total son 6 archivos grandes y 14,15 GiB (15.193.262.725 bytes).
Su relevancia actual es técnica: permite ejecutar un modelo híbrido de 27B en VRAM reducida (perfil de doble GPU de 16 GB y DGX Spark) mediante codificación de trellis por instrucciones mínimas, con métricas de pérdida de cuantización muy cercanas a la referencia BF16 (PPL 5,3442 frente a 5,3747).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + atención (Qwen 3.8) |
| Parametros totales | 27,36 mil millones (7.570.140.160 según metadatos del Hub) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (asignación trellis sobre 400 matrices; códigos dominantes `fitq_q4k6`: 173, `fitq_q2k3p5`: 144, `fitq_q3k4p5`: 134) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FITQ 2.0) + binarios `.so` CUDA y parches de cargador |
| Biblioteca | fitq2 |
| Pipeline | image-text-to-text |
| Tamaño del repo | 15,15 GB (14,15 GiB; 44 archivos, 6 grandes) |
| Modelo base | `abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw` |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de Qwen 3.8 27B, descrita en la model card como híbrida de Gated DeltaNet más atención, con capacidad de entrada multimodal (texto e imagen). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO: no disponible.
La cuantización es la innovación central del repositorio. FITQ (Fewest-Instruction Trellis Quantisation) es un formato abierto de cuantización de pesos creado por Morrowmake (especificación del formato bajo CC BY 4.0, cuantizador bajo Apache-2.0). Frente a los cuantizadores que redondean cada peso de forma independiente, emplea codificación de trellis, lo que produce una asignación por allá de bits sobre 400 matrices. Con 3,5 bpw el resultado medido en el modelo padre es PPL 5,3442 (referencia BF16: 5,3747) y KLD media 0,0280, mediana 0,0128, p90 0,0646.
Sobre el modelo base se aplica la edición "Heretic" de Umranz, una ablación direccional para suprimir el rechazo. Los datos incluidos en el repositorio indican una tasa de 0,0 % de respuestas dañinas y 0,0 % de sobre-rechazo (n=40+40, "effective").

## Capacidades
- Generación de texto y de código.
- Entrada multimodal de imágenes junto con texto (pipeline `image-text-to-text`).
- Razonamiento matemático y de nivel universitario: en la card se reportan MATH 10/10 y MMLU 10/10 sobre una batería de 40 pruebas.
- Instrucciones complejas: IFEval 9/10.
- Capacidades de agente: el repositorio incluye un documento `AGENTS.md` para la configuración previa; la card no detalla más su comportamiento agéntico.
- Generación de código competitiva: LCB 7/10.
- Contexto largo de 262.144 tokens, útil para recuperación y análisis de documentos extensos.
- Ejecución cuantizada de alto rendimiento en NVIDIA Blackwell mediante kernels `b12x` y Hyperflare.
- Multilingüismo: no disponible.
- Modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso
- Atención al cliente con contexto largo: el modelo admite 262.144 tokens de ventana, lo que permite mantener historiales extensos y documentación de producto en el contexto sin particionado agresivo.
- Asistentes técnicos con entrada de imagen: al aceptar imagen y texto, puede explicar capturas de pantalla, diagramas o errores de consola en un flujo de soporte.
- Generación y revisión de código en pipelines de desarrollo: el rendimiento en LCB (7/10) y la naturaleza conversacional lo hacen apto para tareas de generación de funciones y revisión de cambios como parte de un pipeline.
- Análisis de documentos extensos: resúmenes y preguntas sobre contratos, informes o manuales de cientos de miles de tokens aprovechando la ventana de contexto.
- Inferencia local en equipos vídeo consumidor de gama alta: con dos GPU de 16 GB el renderizado reportado es de 39,5 tok/s en prosa y 63,1 tok/s en código, suficiente para aplicaciones interactivas en local.
- Despliegue en clústeres con NVIDIA DGX Spark (GB10): la variante ARM64 (`aarch64_sm121a_opt.so`) se verificó a nivel de kernel, con 29,6/40,2/44,0 tok/s y 74,4 en concurrencia 8, útil para servicios de inferencia a baja escala.
- Investigación sobre cuantización: los pesos FITQ con métricas de PPL y KLD documentadas sirven para evaluar la degradación de calidad de métodos de cuantización frente a BF16.
- Evaluación de ediciones de modelo: la combinación Heretic permite estudiar el efecto de la ablación direccional sobre las tasas de rechazo del modelo.

## Benchmarks y rendimiento

Batería de 40 pruebas reportada para el modelo padre (el repo indica 90,0 %, 36/40; 0,0 % de rechazo):

| Benchmark | Resultado |
|---|---|
| MMLU | 10/10 |
| MATH | 10/10 |
| IFEval | 9/10 |
| LCB (LiveCodeBench) | 7/10 |
| Tasa de rechazo | 0,0 % dañino / 0,0 % sobre-rechazo |
| Bloqueos | 0 |

Métricas de cuantización frente a BF16:

| Métrica | FITQ 2.0 3,5 bpw | Referencia BF16 |
|---|---|---|
| PPL | 5,3442 | 5,3747 |
| KLD media | 0,0280 | — |
| KLD mediana | 0,0128 | — |
| KLD p90 | 0,0646 | — |

Rendimiento de inferencia medido en el modelo padre (no re-medido en este repo):

| Plataforma | Tokens por segundo | Notas |
|---|---|---|
| Doble GPU de 16 GB | 39,45 en prosa / 63,13 en código | Flujos `s4` y `s8` |
| DGX Spark GB10 (`s16`) | 29,6 / 40,2 / 44,0 | Concurrencia 8: 74,4; 933 pp/s |
| RTX 5070 Ti | 1.283,0 GB/s | Ancho de banda opt2 |
| RTX 5060 Ti | 696,9 GB/s | Ancho de banda opt2 |
| GB10 `sm_121a` | 495,9 GB/s | Kernel verificado, 0 spills |
| RTX 3090 (`sm_86`) | 678,1 GB/s | Kernel `universal_opt2.so`, 0 spills |

## Requisitos de hardware
- Descarga: 14,15 GiB en 6 archivos grandes (15,15 GB totales en 44 archivos). Es tamaño de descarga, no de memoria: la caché de contexto y los buffers del motor se suman aparte.
- VRAM: no se especifica cifra exacta. Indicio: funciona en reparto entre dos GPU de 16 GB y ejecuta en DGX Spark GB10, lo que sitúa la huella efectiva en ese orden de magnitud.
- GPU objetivo: NVIDIA Blackwell SM120/SM121a (RTX 5070 Ti, RTX 5060 Ti, DGX Spark GB10). También hay kernel universal verificado para RTX 3090 (SM86).
- En GPU consumo: cabe en RTX 5070 Ti y RTX 5060 Ti con los kernels opt2, y de forma dual en dos GPU de 16 GB. No hay dato para modelos inferiores.
- AMD Strix Halo: este repo no es la vía; la card remite a los packs `.faf` / `-STRATA`.
- Despliegue: motor Hyperflare / `b12x` con los `.so` incluidos y los parches de cargador del repositorio. Para servicio en un solo comando el autor remite al pack `-BASALT` correspondiente. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Este repositorio no tiene ejecuciones registradas en el registro del autor; las cifras anteriores proceden de una revisión anterior, según la propia card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Rendimiento / notas | Disponibilidad |
|---|---|---|---|---|---|---|
| `abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE` (este) | 27,36B | 262.144 | FITQ 2.0 3,5 bpw | Apache-2.0 | 39,5/63,1 tok/s en doble 16 GB; PPL 5,3442 | Hugging Face, repo de 15,2 GB |
| `abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw` | 27,36B | 262.144 | FITQ 2.0 3,5 bpw | Apache-2.0 | Mismo modelo padre sin kernels ni parches; misma PPL | Hugging Face |
| `Umranz/Qwen3.8-27B-heretic` | 27,36B | 262.144 | BF16 (no cuantizado) | no disponible en la información proporcionada | Referencia de precisión original; PPL de referencia 5,3747 | Hugging Face |
| Pack `-BASALT` (mismo modelo, otro empaquetado) | 27,36B | 262.144 | FITQ 2.0 3,5 bpw | Apache-2.0 | Servicio en un solo comando; requiere GPU compatible | Hugging Face |

En esta familia el autor publica un repositorio por motor: FLARE para Hyperflare / `b12x`. Un mayor número de bits por peso implica más memoria a cambio de mayor fidelidad respecto al modelo original.

## Limitaciones y advertencias
- Sesgos: no hay información sobre sesgos del modelo de partida ni de la edición de rechazo aplicada.
- Alucinación: el modelo es un LLM de 27B cuantizado a 3,5 bpw; partiendo de una cuantización agresiva la pérdida de fidelidad (KLD media 0,0280, p90 0,0646) crece en las colas, por lo que no se debe asumir equivalencia exacta con BF16 en tareas de alta precisión.
- Edición de rechazo: al tratarse de una ablación direccional ("Heretic"), el modelo puede no aplicar salvaguardas habituales, lo que debe tenerse en cuenta en despliegues con usuarios finales.
- Idioma: sin listado de idiomas soportados en los metadatos.
- Uso comercial: licencia Apache-2.0, que permite uso comercial con deber de atribución y conservación del aviso; conviene revisar la licencia del modelo de partida, no disponible en el repositorio.
- Restricción de hardware: el kit depende de kernels CUDA SM120/SM121a; en otras arquitecturas solo se documenta el kernel universal verificado en SM86. No hay soporte de cuantización en GPU AMD.
- No hay ejecuciones registradas en el registro del autor para este repositorio: las prestaciones citadas proceden de una revisión anterior y deben validarse en el equipo destino.
- Este repositorio no es un `.flare` autocontenido: necesitaría el motor Hyperflare o el pack `-BASALT` para servicio directo.
- El tamaño es de descarga, no de memoria; la caché de contexto de 262.144 tokens requiere VRAM adicional no cuantificada en la información proporcionada.
- 205 descargas y 0 me gusta en el momento de la consulta: ecosistema de uso reducido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE
- Archivos del repositorio: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE/tree/f5d3eb87f740ebb382c24b8dd4b3e303a8d10d41
- Modelo base cuantizado: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw
- Modelo original con edición Heretic: https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Colección FITQ2 (Qwen 3.8 e Inkling 2): https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Proyecto FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- `AGENTS.md` del repositorio: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE/blob/main/AGENTS.md
