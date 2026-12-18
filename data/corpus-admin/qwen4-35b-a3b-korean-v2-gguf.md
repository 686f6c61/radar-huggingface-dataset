# corpus-admin/Qwen4-35B-A3B-Korean-v2-GGUF

## Resumen

Qwen4-35B-A3B-Korean-v2-GGUF es un ajuste fino (fine-tune) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por corpus-admin (Corpus-Lab) y publicado en formato GGUF cuantizado en Q4_K_M. El modelo esta especializado en tareas de fundamentacion documental en coreano: extraccion de citas literales, respeto de etiquetas de reserva ("확인 불가"), seguimiento de historiales de revision y cumplimiento de restricciones relacionales de alta densidad. Se distribuye como un paquete que incluye no solo los pesos, sino tambien un arnes de ejecucion propio (v4.7): un lanzador de servidor compatible con OpenAI (`qwen4_ko_serve.py`), scripts `run.sh`/`run.bat` y 16 grupos de pruebas de autoverificacion.

El modelo parte de una arquitectura MoE (Mixture of Experts) con 35B parametros totales y 3B activos, segun la nomenclatura A3B del nombre, aunque los metadatos del Hub reportan 55.518.065.792 parametros en los pesos completos. El entrenamiento se realizo en dos etapas: SFT y DPO, con un LoRA de 390 modulos y 46,4 millones de parametros sobre 1.479 pares y 93 pasos. La ventana de contexto operativa indicada en la documentacion es de 64K tokens en modo de slot unico.

Es relevante porque combina un modelo de razonamiento grande con un ajuste muy especifico para flujos RAG y revision de contratos o politicas en coreano, un nicho poco cubierto por los modelos generalistas. La licencia Apache 2.0 y el formato GGUF lo hacen desplegable en hardware de consumo, y el arnes incluido reduce la friccion de puesta en produccion. No obstante, se trata de una version experimental "Pre-Blind": las evaluaciones ciegas no se han realizado y todas las metricas publicadas provienen de conjuntos de desarrollo internos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); detalles de capas no disponibles |
| Parametros totales | 35B (55.518.065.792 segun metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 64K tokens (slot unico, segun documentacion del arnes) |
| Tipos de cuantizacion | Q4_K_M (este repositorio); otras variantes en repositorios hermanos (MXFP8, NVFP4, MLX 8-bit, MLX 4-bit) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) + mmproj (586 MiB) para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B parametros totales y aproximadamente 3B activos por token. El ajuste fino se realizo sobre Qwen/Qwen4-35B-A3B en dos etapas: Stage 1 SFT y Stage 2 DPO, mediante un LoRA denominado `core_plus_router` con 390 modulos, 46,4 millones de parametros, 1.479 pares de entrenamiento y 93 pasos. El objetivo del ajuste es el razonamiento documental en coreano: extraccion con citas literales, gestion de incertidumbre mediante etiquetas de reserva, seguimiento de revisiones y restricciones relacionales.

El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal (imagen y texto), coherente con la presencia del archivo mmproj. La documentacion menciona tambien capacidades de decodificacion especulativa (DFlash 2) y MTP (Multi-Token Prediction) en las variantes Basalt y MLX, aunque no se detalla si estan activas en la cuantizacion Q4_K_M de este repositorio. No se especifican el numero de tokens de entrenamiento del modelo base ni la composicion del dataset de preentrenamiento.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles.
- Fundamentacion documental: extraccion de citas literales con alta fidelidad al texto fuente.
- Gestion de incertidumbre: respeto de etiquetas de reserva designadas ("확인 불가") cuando la informacion no aparece en el documento.
- Seguimiento de historiales de revision y rollback: identificacion de la version mas reciente de una cifra o clausula.
- Cumplimiento de restricciones relacionales de alta densidad y vinculacion de entidades.
- Comprension de imagenes y texto (pipeline image-text-to-text, archivo mmproj incluido).
- Compatibilidad con API OpenAI a traves del arnes incluido (`qwen4_ko_serve.py` v4.7), con autenticacion por `QWEN4_API_KEY`/`LLAMA_API_KEY` y defensa frente a Slowloris.
- Perfiles de ejecucion diferenciados: `document` (temperature=0 por defecto) y `writing` (eliminacion automatica de caracteres hanja entre parentesis mediante Unihan `kHangul`).
- Soporte de conversacion multi-turno (tag `conversational`).
- No se documenta soporte explicito de tool calling ni de razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Revision de contratos y politicas en coreano: el modelo extrae clausulas con citas literales (99,44% de coincidencia verbatim en evaluacion interna) y marca como "확인 불가" los datos ausentes, lo que reduce el riesgo de afirmaciones inventadas en flujos de compliance.
- Pipelines RAG con verificacion de fuentes: su alta fidelidad de cita permite construir sistemas que devuelvan fragmentos exactos del documento recuperado, facilitando la auditoria posterior con un arnes de contraste contra el original.
- Gestion de versiones documentales: con 100% de acierto en seguimiento de revisiones y rollback (40/40 en evaluacion interna), es adecuado para consultar cual es la cifra o clausula vigente cuando conviven versiones antiguas y nuevas.
- Asistencia legal o administrativa: para responder preguntas sobre normativa interna o expedientes donde debe distinguirse entre informacion presente y ausente en el documento.
- Extraccion estructurada JSON: la evaluacion interna reporta 78,33% de aprobacion integral a nivel de documento en extraccion JSON con tres slots obligatorios, util para generar registros estructurados a partir de documentos coreanos.
- Analisis de documentos escaneados o con imagenes: al soportar image-text-to-text con mmproj, puede procesar PDF con imagenes o capturas junto con texto.
- Atencion al cliente en coreano con base documental: conversaciones multi-turno con contexto de 64K tokens para consultar manuales o bases de conocimiento extensas.
- Generacion de texto libre y redaccion: aunque la documentacion recomienda el modelo base Qwen4-35B-A3B para escritura creativa y codigo, el perfil `writing` del arnes permite redaccion con limpieza automatica de hanja.

## Benchmarks y rendimiento

Todas las cifras provienen de conjuntos de evaluacion internos de desarrollo (guard OFF, GGUF puro). Los conjuntos ciegos Blind-v2.0 y Blind-Hard-v2.1 no se han medido.

| Metrica | Qwen4-35B-A3B Q4 (base) | Season 1 (imatrix) | Season 2 (Step D-93) |
|---|---:|---:|---:|
| H1 Verbatim (coincidencia de cita literal) | 95,56% | 96,11% | 99,44% (179/180) |
| H1 Full (extraccion JSON aprobada por documento) | 61,67% | 71,67% | 78,33% (47/60) |
| H5 Revision (seguimiento de revision/rollback) | 92,5% | 95,0% | 100,0% (40/40) |
| H2 strict (etiqueta de reserva "확인 불가") | 17,5% (amplio 85%) | 100,0% | 100,0% (40/40) |
| H3 Restricciones relacionales / vinculacion de entidades | 100,0% / 92,5% | 95,0% / 93,75% | 100,0% / 85,0% |
| KorQuAD (subconjunto 278 preguntas, EM/F1) | 76,26 / 89,39 | 78,78 / 90,78 | 80,94 / 93,23 |
| Belebele coreano (subconjunto 200, libre/forzado) | 87,0% / 77,5% | 87,5% / 86,5% | 89,0% / 87,5% |
| LongSum (36 preguntas, <=5,5K secciones) | 24,07% / 83,33% | 25,00% / 80,56% | 32,41% / 91,67% |

Notas: las cifras de KorQuAD y Belebele corresponden a subconjuntos internos y no son directamente comparables con los benchmarks completos. En H1 se reportan 0 citas fabricadas y 1 variacion sobre 180 slots. En H3 la vinculacion de entidades empeora respecto a temporadas anteriores (-8,75 puntos).

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 30,64 GiB (32,90 GB) de pesos, mas 586 MiB del mmproj, lo que exige del orden de 34-36 GB de VRAM para inferencia comoda con contexto amplio.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, DGX Spark, PRO 6000) para las variantes NVFP4/MXFP8; Apple Silicon con 48-64 GB o mas (Mac Studio, M4 Max) para las variantes MLX.
- GPU de consumo: la cuantizacion Q4_K_M no cabe en GPUs consumer de 24 GB (RTX 4090, RTX 3090) en su totalidad; requeriria offload parcial a CPU o cuantizaciones mas agresivas no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp (b12977 o superior), llama-server a traves del arnes incluido (`run.sh`/`run.bat`), y servidor compatible con OpenAI en `http://127.0.0.1:18480/v1` para conectarse con Open WebUI, Cursor o SDK de OpenAI.
- Throughput reportado en variantes hermanas: 263,6 tok/s en RTX 5090 (NVFP4, pico 896,4), 67,0/57,0 tok/s en DGX Spark, 89,71 tok/s en M4 Max con MLX 8-bit y 122,81 tok/s con MLX 4-bit. No se reporta throughput especifico para Q4_K_M en llama.cpp.
- Verificacion de integridad: el repositorio incluye SHA256SUMS.txt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-v2-GGUF (este) | 35B totales / 3B activos | 64K (slot unico) | Apache 2.0 | GGUF Q4_K_M; variantes NVFP4, MXFP8, MLX 8-bit y 4-bit |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en la informacion | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen4-35B-A3B-Korean-v2-Basalt | 35B totales / 3B activos | 64K | Apache 2.0 | NVFP4 / MXFP8 para NVIDIA Blackwell |
| Qwen4-35B-A3B-Korean-v2-Splash (MLX 8-bit y 4-bit) | 35B totales / 3B activos | 64K | Apache 2.0 | MLX para Apple Silicon |

El modelo base Qwen4-35B-A3B mantiene ventaja en escritura creativa y codigo segun la propia documentacion; este ajuste supera al base en tareas de fundamentacion documental coreana (H1 Full +16,66 puntos, H2 strict +82,5 puntos, H5 +7,5 puntos). No se dispone de comparativa con modelos de otros proveedores (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental Pre-Blind: las evaluaciones ciegas (Blind-v2.0, Blind-Hard-v2.1) no se han realizado; todas las metricas son internas y pueden sobreestimar el rendimiento real.
- Aprobacion integral baja en extraccion JSON: 78,33% a nivel de documento, aunque la coincidencia de cita literal sea 99,44%. Se recomienda validacion posterior contra el texto original.
- Regresion en vinculacion de entidades (H3): cae de 92,5% en el base a 85,0% en esta version; el cumplimiento estricto agregado es del 70% y el de politicas subordinadas del 40%.
- Recuperacion de hechos en resumenes largos (LongSum): solo 32,41%, insuficiente para resumenes con alta exigencia factual.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: reducido en citas literales (0 fabricaciones en 180 slots), pero presente en tareas fuera del dominio de fundamentacion documental.
- Cobertura de idiomas limitada a coreano e ingles; el rendimiento en otros idiomas no esta evaluado.
- Recomendacion del autor: usar el modelo base Qwen4-35B-A3B para codigo y escritura creativa; este ajuste esta optimizado para document grounding.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y las dependencias del arnes deben verificarse por separado.
- Despliegue: el arnes incluido es un script Python propio; conviene revisar su superficie de seguridad (autenticacion, Slowloris) antes de exponerlo fuera de localhost.
- Requiere llama.cpp b12977 o superior y Python 3.9+.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/corpus-admin/Qwen4-35B-A3B-Korean-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Basalt MXFP8 + NVFP4: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Variante Splash MLX 8-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Variante Splash MLX 4-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
