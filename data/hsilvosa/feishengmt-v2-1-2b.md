# hsilvosa/feishengmt-v2-1.2B

## Resumen

feishengmt-v2-1.2B (version v2.6) es un modelo de traduccion automatica neuronal multilingue especializado en novelas web de genero wuxia y xianxia, desarrollado por el usuario de Hugging Face hsilvosa. Deriva del modelo tencent/Hy-MT2-1.8B (Apache-2.0) mediante poda estructural y destilacion de conocimiento, reduciendo el numero de parametros un 34,2% hasta 1.178.677.248 parametros y manteniendo intacta la arquitectura HunYuanDenseV1, el vocabulario de 120.818 tokens y la compatibilidad con los mismos pipelines en Python, llama.cpp y WebGPU.

El modelo resuelve el problema de traducir ficcion china serializada (zh hacia en y diez idiomas secundarios) con fidelidad de parrafo, coherencia de glosario y sin fugas del contexto previo, en un tamano que puede ejecutarse en dispositivos de baja VRAM. Es relevante porque demuestra que la destilacion por logits de vocabulario completo combinada con DPO con cota KL permite acercar un modelo de 1.18B a un modelo insignia de 1.79B en calidad de traduccion, mientras que todos los idiomas secundarios mejoran respecto a la version anterior.

La version v2.6 se entrenó con 1.579 pasos de destilacion y 320 pasos de DPO, y publica artefactos derivados (GGUF y ONNX WebGPU) para despliegue local y en navegador. La ficha se basa unicamente en la informacion disponible en el repositorio y la model card; los campos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1 (transformer denso, 24 capas, intermediate_size=4608) |
| Parametros totales | 1.178.677.248 (1,18B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la model card menciona una cola de prev_context de 360 caracteres) |
| Tipos de cuantizacion | bf16 (repositorio principal); GGUF de 643 a 765 MB; ONNX q4f16 de 614,61 MB |
| Idiomas soportados | zh, en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi (13 idiomas declarados en la model card; 8 en metadatos del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura HunYuanDenseV1 del modelo base tencent/Hy-MT2-1.8B, con 24 capas de transformer denso y dimension intermedia de 4608. Sobre esa estructura se aplico una poda que reduce los 32 niveles y la dimension intermedia de 6144 originales hasta el tamano actual, con calibracion equilibrada en los 12 idiomas objetivo. El vocabulario de 120.818 tokens se mantiene identico al del modelo original, lo que permite reutilizar tokenizadores, plantillas y herramientas de inferencia existentes.

El entrenamiento se realizo en tres fases: calentamiento desde el checkpoint equilibrado v2.5-1.2B; destilacion por logits de vocabulario completo (temperatura T=1.5, 1.579 pasos) desde feishengmt v2.6-1.8B sobre aproximadamente 115.000 ventanas sin fugas de contexto, combinando texto gold en ingles, 22.000 ventanas con prev_context, 8.000 con context-dropout, 2x 30B/27B filas de oraculo de modos de fallo, presets de Glossary v3, chino clasico y 33.000 ventanas de oraculo en 11 idiomas; y una fase final de DPO con cota KL (320 pasos, lr=2e-6, beta=0.25, nll_w=0.25, r=16) con pares de preferencia protegidos por ratio de longitud y negativos duros anti-fuga.

## Capacidades

- Traduccion automatica zh->en y en->10 idiomas secundarios (es, fr, pt, id, ja, ko, de, ru, th, ar, vi).
- Traduccion de novelas web de genero wuxia y xianxia con terminologia especializada (unidades de tiempo, titulos, tecnicas marciales).
- Gestion de glosarios por novela: la model card reporta un 91,4% de acierto de glosario en Multilang Eval v2.
- Control de fugas de contexto: el modelo reporta 0,0% de fuga en Suite 7 con prev_context, frente al 14,63% de v2.5.
- Salida estructurada por parrafos con una paridad de parrafo del 96,34%.
- Generacion de texto con etiquetas de control de contexto para la cola prev_context de 360 caracteres.
- No se documentan capacidades de razonamiento general, codigo, tool calling, agentes, vision ni audio.

## Casos de uso

- Traduccion de novelas web chinas al ingles: el modelo esta especializado en ZH->EN y obtiene 78,13 COMET en Holdout; se usaria traduciendo capitulo a capitulo con la cola prev_context de 360 caracteres para mantener coherencia entre parrafos.
- Traduccion de wuxia y xianxia a idiomas europeos: cubre es, fr, pt, de y ru con MetricX-24 entre 7,42 y 10,60; adecuado para editoriales digitales que publiquen capitulos serializados en varios idiomas.
- Traduccion a idiomas asiaticos: ja, ko, th, vi e id se traducen con MetricX-24 entre 6,23 y 8,68 y una adherencia de idioma del 99-100%, util para plataformas regionales.
- Localizacion de dialogos y nombres propios: con Glossary v3 y los presets documentados se pueden fijar nombres de personajes y terminos marciales para evitar deriva entre ventanas.
- Despliegue en navegador o dispositivos de baja VRAM: los artefactos ONNX q4f16 (614,61 MB) y GGUF (643-765 MB) permiten ejecutar la traduccion en WebGPU o en equipos sin GPU dedicada, dentro de una extension de lectura o un visor de novelas.
- Traduccion en lote para analisis editorial: 1.579 pasos de destilacion y el empaquetado bf16 de 1,18B permiten procesar corpus completos en GPU consumer con vLLM o llama.cpp.
- Control de calidad automatico de traducciones: el modelo puede usarse como traductor de referencia en pipelines de evaluacion COMET o MetricX-24 para comparar versiones de motores de traduccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (bf16, harness unificado de 8 suites greedy):

| Sistema | Parametros | Holdout / BWB / Own COMET ↑ | Classical QE ↑ | Runaway % (H/B/O) ↓ | ML2 MX24 ↓ (QE20) | Suite 7 prev_ctx leak ↓ / paras ↑ | Suite 8 Probe v3 ↑ |
|---|---:|---|---:|---|---|---|---:|
| feishengmt v2.6 (1.2B) | 1,18B | 78,13 / 80,94 / 77,52 | -38,78 | 0,0 / 0,38 / 0,0 | 7,898 (-18,73) | 0,0% / 96,34% | 74,87% |
| feishengmt v2.5 (1.2B) | 1,18B | 77,50 / 81,04 / 77,55 | -37,92 | 0,0 / 0,38 / 0,0 | 8,863 (-23,18) | 14,63% / 86,59% | 68,45% |
| feishengmt v2.6 (1.8B) | 1,79B | 78,33 / 81,49 / 77,82 | -34,81 | 0,0 / 0,38 / 0,0 | 6,133 (-8,68) | 0,0% / 95,12% | 74,33% |

Desglose por idioma en Multilang Eval v2 (MetricX-24 ↓; porcentaje de adherencia de idioma): ja 6,23 (100%), de 6,33 (100%), vi 6,42 (99%), id 7,28 (100%), es 7,42 (100%), pt 7,77 (100%), fr 7,97 (100%), ko 8,26 (100%), th 8,68 (100%), ar 9,93 (100%), ru 10,60 (99%). Metricas globales: adherencia 99,8%, paridad de parrafo 96,6%, acierto de glosario 91,4% y 2 fugas CJK.

Mejoras adicionales respecto a v2.5: TermEval v2 en unidades de tiempo sube +20,8 pp (75,0% a 95,8%) y Suite 8 Probe v3 sube +6,42 pp (68,45% a 74,87%), con los niveles de potencia pasando del 55% al 80%.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,4 GB de pesos, mas overhead de activaciones; no se publica una cifra oficial.
- GGUF de 643 a 765 MB para llama.cpp: cabe en GPUs consumer de 4-8 GB de VRAM y en CPU.
- ONNX q4f16 de 614,61 MB para WebGPU: ejecutable en navegador sobre GPU integradas o dedicadas de gama media.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier RTX 3060 o superior puede ejecutar bf16, y GPUs de 4 GB o superiores son suficientes en cuantizaciones GGUF.
- Opciones de despliegue: transformers (repo principal), llama.cpp (GGUF) y WebGPU (ONNX); vLLM, TGI y Ollama no se mencionan explicitamente en la model card, aunque el repo principal reclama compatibilidad con los pipelines de Python habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ML2 MX24 ↓) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| feishengmt v2.6 (1.2B) | 1,18B | no disponible | 7,898 | Apache-2.0 | HF (safetensors, GGUF, ONNX) |
| feishengmt v2.6 (1.8B) | 1,79B | no disponible | 6,133 | Apache-2.0 | HF (safetensors, GGUF, ONNX) |
| feishengmt v2.5 (1.2B) | 1,18B | no disponible | 8,863 | Apache-2.0 | HF (etiqueta Git v2.5) |
| tencent/Hy-MT2-1.8B | 1,79B | no disponible | no disponible | Apache-2.0 | HF (modelo base) |

No se han documentado en la informacion proporcionada comparativas con otros modelos de traduccion de tamano similar (por ejemplo, NLLB o M2M-100).

## Limitaciones y advertencias

- El ruso (10,60 MX24) y el arabe (9,93 MX24) rinden peor que en el modelo insignia de 1,79B (7,10 y 7,75); para fluidez no inglesa o chino clasico se recomienda la version 1,8B.
- En chino clasico fuera de dominio (QE clasico, n=22) obtiene -38,78 frente a -34,81 del 1.8B.
- Sin glosario manual por novela, los nombres de personajes que reaparecen a mas de una ventana de distancia (fuera de la cola prev_context de 360 caracteres) pueden derivar.
- Riesgo de alucinacion no evaluado de forma explicita; no se documentan sesgos conocidos.
- Licencia Apache-2.0, compatible con uso comercial, con atribucion a Tencent (Hy-MT2) segun el archivo NOTICE; el modelo no cuenta con el respaldo de Tencent.
- El modelo esta orientado a traduccion de ficcion y generacion de texto dentro de ese dominio; no se recomienda para tareas generales de razonamiento, codigo o agentes.
- Los metadatos del Hub listan 8 idiomas (zh, en, ja, ko, fr, pt, es, id) mientras la model card declara 13 (incluyendo de, ru, th, ar, vi); conviene verificar la cobertura real al integrarlo.
- La longitud de contexto no esta documentada, por lo que los pipelines que dependan de ventanas largas deben validarse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B
- GGUF: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF
- ONNX WebGPU: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-ONNX
- Version insignia 1.8B: https://huggingface.co/hsilvosa/feishengmt
- GGUF de la version 1.8B: https://huggingface.co/hsilvosa/feishengmt-GGUF
- ONNX de la version 1.8B: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Notas del proyecto: https://hsilvosa.com/projects/feishengmt/
