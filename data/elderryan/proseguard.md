# ElderRyan/proseguard

## Resumen

ProseGuard es un sistema de deteccion de texto generado por IA desarrollado por ElderRyan, disenado para funcionar tanto en navegador como en servidor. Se construye sobre los modelos jhu-clsp/mmBERT-small y jhu-clsp/mmBERT-base (familia ModernBERT multilingue) y se distribuye como un paquete con cuatro niveles de despliegue: un clasificador ligero basado en LightGBM y TreeSHAP de 679 KiB en WASM, y tres niveles neuronales con cuantizacion Q4 e INT8 que van de 51,8 MB a 296 MB.

El modelo resuelve la clasificacion de texto en tres categorias (humano, asistido por IA y nativo de IA), junto con una puntuacion continua de intensidad de edicion y una ventana deslizante de 64 tokens para localizar fragmentos generados por IA dentro de textos largos escritos por humanos. Su relevancia actual radica en que ofrece deteccion local sin enviar manuscritos a servicios externos, con soporte para ingles, chino simplificado y tradicional, y japones, y con pesos bajo licencia MIT.

La longitud de contexto declarada es de 8.192 tokens, con evaluaciones realizadas a max_length=1024. El entrenamiento neuronal excluyo corpus con licencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT) con destilacion de conocimiento; nivel ML adicional basado en LightGBM con TreeSHAP |
| Parametros totales | No disponible (el repo ocupa 2,4 GB en total; los pesos individuales no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (evaluado a 1.024) |
| Tipos de cuantizacion | Q4 (web, 51,8 MB), INT8 (ONNX, 136 MB y 296 MB) |
| Idiomas soportados | Ingles, chino simplificado y tradicional, japones, multilingue |
| Licencia | MIT |
| Formato de pesos | ONNX, safetensors, WASM |

## Arquitectura y entrenamiento

ProseGuard se apoya en la familia mmBERT de JHU CLSP, un encoder transformer multilingue de tipo ModernBERT. El sistema combina dos tamanos de backbone (mmBERT-small y mmBERT-base) con destilacion de conocimiento, y anade un nivel puramente estadistico basado en LightGBM que expone explicaciones exactas mediante TreeSHAP. Los niveles neuronales producen probabilidades para tres clases (Human, AI-Assisted, AI-Native), una tasa de edicion continua y un pico de ventana deslizante de 64 tokens que permite senalar tramos concretos dentro de un documento largo.

El entrenamiento neuronal excluyo explicitamente corpus con licencia no comercial. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un clasificador encoder). La calibracion de las salidas se realiza mediante un fichero calibration.json con temperatura y un parametro window_blend que mezcla la prediccion global con el maximo de la ventana deslizante.

## Capacidades

- Clasificacion de texto en tres clases: Human, AI-Assisted y AI-Native, con probabilidades calibradas.
- Puntuacion continua de intensidad de edicion para medir cuanto se ha modificado un texto.
- Localizacion de fragmentos generados por IA dentro de textos largos mediante ventana deslizante de 64 tokens.
- Deteccion multilingue en ingles, chino simplificado, chino tradicional y japones.
- Ejecucion completamente local: en navegador via WebGPU/WASM (nivel ML y nivel Small Q4) y en servidor via ONNX Runtime.
- Explicabilidad exacta en el nivel ML mediante TreeSHAP.
- Inferencia por lotes y por pasaje con truncado configurable (hasta 1.024 tokens en evaluacion, 8.192 de contexto maximo).
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo exclusivamente discriminativo.

## Casos de uso

- Moderacion de contenido en plataformas editoriales: el nivel Base INT8 (296 MB) permite clasificar articulos o manuscritos en servidor con ~430 ms de latencia en CPU, discriminando entre texto humano, asistido y nativo de IA antes de publicacion.
- Revision academica y editorial: la ventana deslizante de 64 tokens localiza pasajes sospechosos dentro de documentos largos, lo que permite a editores revisar solo los tramos marcados en lugar del texto completo.
- Filtrado en navegador para plataformas de escritura: el nivel ML (679 KiB WASM, 2,3 ms en M1 Max) ofrece cribado instantaneo en el cliente sin enviar el borrador a ningun servidor, util para herramientas de escritura que quieren avisar al usuario en tiempo real.
- Deteccion en entornos con requisitos de privacidad: el nivel Small Q4 (51,8 MB) se ejecuta integramente en el navegador con WebGPU/WASM, adecuado para instituciones que no pueden exportar manuscritos a APIs externas.
- Analisis de corpus multilingues: el soporte de chino simplificado, tradicional y japones permite aplicar el mismo pipeline a contenidos asiaticos, con el nivel Base INT8 optimizado para maximo recall en chino.
- Integracion en pipelines de revision de contenidos generados por LLM: la salida de tres clases y la tasa de edicion permiten enrutar automaticamente documentos a revision humana cuando la probabilidad de AI-Native supera un umbral configurable.
- Investigacion sobre deteccion de IA: el paquete incluye scripts de evaluacion (src/eval_ood_ci.py) y resultados precalculados (eval_results/ood2026_modern_scores.json) que facilitan la reproduccion y comparacion con otros detectores.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| TextSight OOD-2026 (TPR@1%FPR) | mmBERT-base: 96,4 % (IC 46-100 %); mmBERT-small INT8: estable, IC 86-100 % | 338 pasajes humanos modernos vs 56 pasajes de IA de 2026 (12 de Claude Opus 5); muestra pequena |
| TextSight OOD-2026 frente a Oxidane/TMR | ProseGuard supera a Oxidane/TMR (50,0 %) y e5-small-lora (25,0 %) | Mismo split |
| Falsos positivos en textos de no nativos (PubMed, umbral 0,5) | mmBERT-small INT8: 13,7 %; ProseGuard-ML: 3,8 %; mmBERT-base: 4,4 % | Articulos publicados y corregidos, no ensayos crudos |
| RAID+MAGE (parafraseo adversarial en ingles) | 51-54 % TPR@1%FPR | GPTZero reporta 92,9 % y Desklib v1.01 76,5 % en el leaderboard de RAID (split distinto) |
| Latencia (M1 Max) | ML: 2,3 ms; Small Q4 web: ~320 ms (CPU 1 hilo); Small INT8: ~200 ms; Base INT8: ~430 ms | Segun tabla de tiers del autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible, dado que el modelo es un clasificador y no un generador.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los niveles cuantizados (Q4 de 51,8 MB e INT8 de 136-296 MB) caben holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el nivel web usa WebGPU o WASM en el navegador, y los niveles ONNX se ejecutan con CPUExecutionProvider por defecto.
- Cabe en GPU consumer: si, con margen amplio (pesos por debajo de 300 MB).
- Opciones de despliegue: ONNX Runtime (CPU), WebGPU, WebAssembly, y carga de pesos con transformers/Hugging Face Hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador encoder de este tamano).
- Latencia y throughput: ~2,3 ms (ML, M1 Max), ~200 ms (Small INT8, CPU), ~320 ms (Small Q4 web, CPU 1 hilo), ~430 ms (Base INT8, CPU). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (OOD-2026, TPR@1%FPR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProseGuard (mmBERT-base INT8) | Clasificador encoder | 8.192 | 96,4 % (IC 46-100 %) | MIT | Hugging Face, WASM/ONNX |
| Oxidane/TMR | Detector de IA | No disponible | 50,0 % | No disponible | Hugging Face |
| e5-small-lora | Detector de IA | No disponible | 25,0 % | No disponible | Hugging Face |
| GPTZero | API comercial | No disponible | 92,9 % en RAID (split distinto) | Propietaria | API |
| Desklib v1.01 | Detector de IA | No disponible | 76,5 % en RAID (split distinto) | No disponible | Leaderboard RAID |

## Limitaciones y advertencias

- La muestra de evaluacion OOD-2026 es muy pequena (56 pasajes de IA, 12 de Claude Opus 5); los intervalos de confianza son amplios (46-100 % para mmBERT-base).
- Los falsos positivos en textos de no nativos son dependientes del nivel: mmBERT-small INT8 marca el 13,7 % de articulos de PubMed a umbral 0,5, similar a Oxidane/TMR.
- En parafraseo adversarial en ingles (RAID+MAGE) el rendimiento cae al 51-54 % TPR@1%FPR, muy por debajo de GPTZero (92,9 %) y Desklib v1.01 (76,5 %).
- No se ha comparado con APIs comerciales (GPTZero, Originality.ai, Pangram, ZeroGPT) en el split OOD-2026; el autor no emite afirmaciones al respecto.
- Riesgo de sesgo linguistico: el soporte se limita a ingles, chino y japones; otros idiomas no estan cubiertos.
- Los resultados de los niveles neuronales se calibraron excluyendo corpus no comerciales, lo que puede afectar la generalizacion a dominios con licencias restrictivas.
- Es un modelo exclusivamente de clasificacion: no genera texto ni ofrece explicaciones en lenguaje natural (salvo TreeSHAP en el nivel ML).
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre la precision en dominios no evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/ElderRyan/proseguard
- Demo en vivo: https://aidetect.rist.edu.rs
- Aplicacion de produccion: https://prosegrain.com
- Paper: https://rist.edu.rs/papers/aidetect/
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de evaluacion: https://huggingface.co/datasets/textsightai/ai-text-detection-benchmark-2026
- DOI: https://doi.org/10.57967/hf/12143
- arXiv: 2509.06888
