# hsilvosa/feishengmt-v2-1.2B

## Resumen

feishengmt-v2-1.2B (etiquetado internamente como v2.5) es un modelo de traducción multilingüe de 1,18B de parámetros desarrollado por el usuario hsilvosa, especializado en narrativa web china de género wuxia y xianxia. Deriva de tencent/Hy-MT2-1.8B mediante poda estructurada equilibrada en 12 idiomas, destilación de logits sobre vocabulario completo y DPO con triple profesor, reduciendo el tamaño un 34,2% respecto al modelo base de 1,8B.

El modelo emplea la arquitectura densa HunYuanDenseV1 con 24 capas y `intermediate_size=4608`, manteniendo el vocabulario original de 120.818 tokens. Su relevancia radica en ofrecer traducción de alta calidad en un paquete compacto (4,7 GB en safetensors, 643-765 MB en GGUF) apto para GPU de consumo y CPU, con una adherencia al idioma destino del 99,7% en 11 idiomas secundarios, corrigiendo el colapso multilingüe de la versión anterior v2.0-1.2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1 (transformer denso, 24 capas, intermediate_size=4608) |
| Parametros totales | 1.178.677.248 (1,18B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en safetensors; GGUF (643-765 MB); ONNX q4f16 (614,61 MB) |
| Idiomas soportados | zh, en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi (13 en la model card; 12 idiomas de traduccion) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo parte de tencent/Hy-MT2-1.8B (arquitectura HunYuanDenseV1, 32 capas, intermediate_size=6144) y aplica un proceso de compresión en cuatro fases. Primero, poda greedy de capas de 32 a 24 calibrada con `cal_88` (32 muestras EN, 12 de chino clásico y 4 por cada uno de los 11 idiomas). Segundo, poda de canales SwiGLU de 6144 a 4608 calibrada con `cal_176` (64 EN, 24 clásico, 8 por idioma), resultando en 266 tensores estándar y 1.178,7M de parámetros con el mismo vocabulario de 120.818 tokens.

Tercero, destilación de logits sobre vocabulario completo durante 1.826 pasos con temperatura 1,5 (`USE_CONTEXT_KD=0`), usando como profesor el modelo v2.5-1.8B sobre datos EN gold, chino clásico, terminología/presets y datos oráculo equilibrados 1,5× en 11 idiomas (loss final 0,636). Cuarto, DPO con triple profesor sobre 10.167 pares y 635 pasos, con rollouts on-policy 4×, el modelo v2.5-1.8B y un super-profesor oráculo de fase 1, puntuados con MetricX-24-XL y wmt22-comet-da.

## Capacidades

- Traducción multilingüe entre chino, inglés y 11 idiomas adicionales (es, fr, pt, id, ja, ko, de, ru, th, ar, vi).
- Traducción especializada en narrativa web china: terminología de cultivación, wuxia y xianxia.
- Manejo de tratamientos honoríficos y terminología culta con métricas específicas (Honorifics 96,3%, TermEval v2 Cultivation 95,0%).
- Overrides dinámicos de terminología (95,7% de precisión).
- Preservación de estructura de párrafos y comillas (93,9-96,2% según versión).
- Generación de texto con cero caracteres CJK filtrados en traducciones ZH→EN (0 fugas).
- No se menciona soporte de tool calling, agentes, visión ni modo de razonamiento en la información disponible.

## Casos de uso

- Traducción de novelas web chinas a inglés: el modelo mantiene 0 caracteres CJK filtrados y un 100% de preservación de párrafos y comillas en holdout, con COMET de 77,97 en ZH→EN, lo que lo hace adecuado para pipelines editoriales de traducción literaria.
- Localización de contenido wuxia/xianxia a 11 idiomas: con 99,7% de adherencia al idioma destino, permite traducir capítulos a japonés, coreano, español, francés, portugués, indonesio, alemán, ruso, tailandés, árabe y vietnamita desde un único modelo.
- Traducción en dispositivos de bajos recursos: la versión GGUF (643-765 MB) y ONNX q4f16 (614,61 MB) permiten desplegar traducción en CPU o GPU de consumo, ideal para aplicaciones de escritorio o móviles.
- Procesamiento por lotes de alto rendimiento: al ser un modelo de 1,18B con 24 capas, ofrece mayor throughput que el modelo base de 1,8B para traducciones ZH→EN masivas donde la calidad non-EN no es crítica.
- Traducción de documentación técnica con terminología controlada: los overrides dinámicos (95,7%) y el soporte de presets permiten fijar glosarios específicos por dominio.
- Servicio de traducción multilingüe en producción: la licencia Apache-2.0 y el formato transformers estándar facilitan la integración en endpoints compatibles y despliegues con vLLM o TGI.
- Traducción de chino clásico a inglés: el modelo fue calibrado con muestras de chino clásico y mantiene métricas OOD específicas para este dominio.

## Benchmarks y rendimiento

Resultados en bf16, ejecución greedy única:

### Inglés, clásico OOD y estabilidad

| Sistema | Params | Unseen (n=120) chrF / BLEU / COMET | External BWB (n=263) COMET | In-Domain (n=180) COMET | OOD Classical QE | Runaway % (H/B/O) | CJK chars |
|---|---:|---|---:|---:|---:|---|---:|
| feishengmt v2.5 (1.2B) | 1,18B | 47,88 / 16,42 / 77,97 | 81,09 | 77,39 | -37,62 | 0,0 / 0,76 / 0,56 | 0 |
| feishengmt v2.0 (1.2B) | 1,18B | 47,53 / 17,73 / 78,19 | 81,03 | 77,31 | -35,90 | 0,83 / 0,38 / 0,56 | 2 |
| feishengmt v2.5 (1.8B) | 1,79B | 48,08 / 17,12 / 78,61 | 81,62 | 77,80 | -32,55 | 0,0 / 0,38 / 0,0 | 0 |

### Multilang Eval v2 (1.100 elementos no vistos × 11 idiomas)

| Sistema | MX24 ↓ Global | MX24 ↓ orig6 | MX24 ↓ new5 | COMET-QE20 ↑ | lang_ok | paras_ok | CJK leaks |
|---|---:|---:|---:|---:|---:|---:|---:|
| feishengmt v2.0 (1.2B) | 9,417 | 8,121 | 10,972 | -37,21 | 62,8% | 96,2% | 0 |
| feishengmt v2.5 (1.2B) | 8,919 | 8,204 | 9,776 | -23,34 | 99,7% | 93,9% | 3 |
| feishengmt v2.5 (1.8B) | 6,334 | 6,069 | 6,651 | -10,02 | 99,9% | 94,4% | 0 |

MetricX-24 por idioma para v2.5-1.2B (% lang_ok): ja 6,45 (100%), de 7,47 (100%), vi 7,61 (99%), id 8,00 (100%), pt 8,59 (100%), es 8,62 (100%), ko 8,71 (100%), fr 8,85 (100%), th 9,71 (100%), ar 11,70 (100%), ru 12,39 (98%).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 2,4 GB de pesos más overhead de activaciones; el repo completo ocupa 4,7 GB.
- VRAM estimada en GGUF: 643-765 MB según cuantización, apto para CPU y GPU integradas.
- VRAM estimada en ONNX q4f16: 614,61 MB, orientado a WebGPU.
- GPU recomendadas: cualquier GPU con 4 GB o más en bf16 (RTX 3050, RTX 4060, RTX 4090, A100, H100); en cuantización GGUF cabe en GPU de consumo de gama baja y en CPU.
- Cabe en GPU de consumo: sí, en todas las RTX modernas con 4 GB o más en bf16 y en cualquier GPU con 1 GB en GGUF/ONNX.
- Opciones de despliegue: transformers, llama.cpp (vía GGUF), ONNX Runtime WebGPU, endpoints compatibles; no se menciona vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento (COMET ZH→EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feishengmt-v2-1.2B | 1,18B | no disponible | 77,97 (holdout) | Apache-2.0 | HF (safetensors, GGUF, ONNX) |
| feishengmt v2.5 (1.8B) | 1,79B | no disponible | 78,61 (holdout) | Apache-2.0 | HF |
| tencent/Hy-MT2-1.8B | 1,8B | no disponible | no disponible | Apache-2.0 | HF |
| feishengmt v2.0 (1.2B) | 1,18B | no disponible | 78,19 (holdout) | Apache-2.0 | HF |

## Limitaciones y advertencias

- En idiomas no ingleses, especialmente ruso (MX24 12,39) y árabe (11,70), existe una brecha notable frente al modelo v2.5-1.8B (7,01 y 8,22 respectivamente); se recomienda el 1.8B cuando el VRAM lo permita.
- El modelo v2.5-1.2B registra 3 fugas de caracteres CJK en la evaluación multilingüe, frente a 0 en el 1.8B.
- La preservación de párrafos baja del 96,2% (v2.0) al 93,9% (v2.5-1.2B).
- El modelo es una versión modificada de Hy-MT2 de Tencent y no está respaldado por Tencent; consultar el archivo NOTICE para atribución.
- Aunque la licencia es Apache-2.0, la naturaleza derivada del modelo base implica revisar las condiciones de atribución.
- La longitud de contexto no está documentada, lo que limita la planificación de traducciones de documentos largos.
- Especializado en narrativa web china (wuxia/xianxia); su rendimiento fuera de ese dominio no está validado.
- Riesgo de alucinación en terminología especializada fuera de los dominios calibrados; los overrides dinámicos mitigan parcialmente este riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B
- GGUF: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF
- ONNX: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-ONNX
- Modelo flagship 1.8B: https://huggingface.co/hsilvosa/feishengmt
- GGUF del 1.8B: https://huggingface.co/hsilvosa/feishengmt-GGUF
- ONNX del 1.8B: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
