# KrynexAI/KrynexAI-1.6-350M-Instruct-Mobile-ONNX

## Resumen

KrynexAI 1.6-350M-Instruct-Mobile-ONNX es la exportacion a formato ONNX del modelo de lenguaje KrynexAI 1.6 Instruct, un transformer decodificador causal de 350 millones de parametros desarrollado por KrynexAI y optimizado para ejecucion en dispositivos (on-device) y entornos edge. El modelo parte de un preentrenamiento de 4 billones de tokens sobre un corpus que combina FineWeb-Edu, DCLM y The Stack, seguido de ajuste supervisado (SFT) y optimizacion de preferencias directa (DPO) con UltraFeedback.

La relevancia de esta variante concreta radica en su formato: al distribuirse como ONNX junto con weights en safetensors, permite inferencia optimizada en multiples runtimes (incluido transformers.js para JavaScript) con una huella de memoria muy reducida, lo que lo hace adecuado para aplicaciones locales, navegador o hardware modesto. El repositorio ocupa 3,9 GB, coherente con la inclusion de multiples artefactos y precisiones.

El modelo esta orientado a generacion de texto conversacional, seguimiento de instrucciones, reescritura, resumen y function calling, con soporte declarado para ingles, frances y chino en los metadatos de la model card, aunque la ficha interna del autor describe el entrenamiento principalmente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (familia Llama) |
| Parametros totales | 350M (etiquetado tambien como 360M en los tags) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX (precisiones concretas no detalladas), GGUF mencionado en tags, bfloat16 en el modelo base |
| Idiomas soportados | en, fr, zh (segun metadatos); ingles segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, transformers.js; se menciona GGUF en tags |

## Arquitectura y entrenamiento

El modelo es un transformer decodificador causal de 350M de parametros, con arquitectura de la familia Llama y pesos en bfloat16 en su version base. El preentrenamiento consumio 4 billones de tokens procedentes de una combinacion diversa de datasets: FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propios del autor. El entrenamiento se realizo sobre 64 GPU H100 utilizando el framework nanotron.

La fase de post-entrenamiento incluyo ajuste supervisado (SFT) con datasets publicos y propios, seguido de DPO con UltraFeedback. Ademas, se incorporaron datasets de Argilla como Synth-APIGen-v0.1 para habilitar capacidades de function calling y reescritura de texto. Esta variante ONNX se obtiene a partir del modelo base KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile y anade artefactos optimizados para inferencia en runtimes ONNX y en entornos JavaScript mediante transformers.js. No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto coherente en ingles para temas generales.
- Seguimiento de instrucciones y conversacion multi-turno.
- Conocimiento general y razonamiento de varios pasos (con rendimiento limitado por el tamano).
- Reescritura de texto y resumen, habilitados en la version instruct.
- Function calling / tool calling, entrenado con Synth-APIGen-v0.1.
- Ejecucion on-device: disenado para correr localmente en hardware modesto.
- Exportacion a ONNX y transformers.js para inferencia en JavaScript y navegador.
- Capacidades multilingues declaradas en metadatos (en, fr, zh), aunque el entrenamiento documentado es principalmente en ingles.
- Formato conversacional con plantilla de chat (`apply_chat_template`).
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente conversacional local en aplicaciones de escritorio o moviles: al pesar 350M de parametros y estar exportado a ONNX, puede integrarse en apps nativas sin depender de la nube, manteniendo la privacidad del usuario y reduciendo costes de inferencia.
- Chat embebido en navegador con transformers.js: la variante ONNX permite ejecutar el modelo directamente en JavaScript, ideal para demos, asistentes de soporte en paginas web o entornos sin backend.
- Generacion y reescritura de texto en herramientas de productividad: el modelo puede reformular parrafos, resumir correos o documentos breves gracias al entrenamiento en reescritura y resumen con SFT.
- Automatizacion con function calling en agentes ligeros: la inclusion de Synth-APIGen-v0.1 permite invocar APIs simples y estructurar llamadas a funciones en flujos automatizados de bajo coste.
- Filtrado y clasificacion de texto en pipelines edge: su bajo consumo de recursos permite clasificar, resumir o etiquetar contenido localmente en dispositivos IoT o gateways.
- Prototipado rapido de aplicaciones de IA generativa: util para desarrolladores que quieren probar pipelines de chat o RAG ligero en local antes de escalar a modelos mayores.
- Educacion y experimentacion: al ser Apache 2.0 y de tamano reducido, es adecuado para ensenar conceptos de inferencia on-device, cuantizacion y despliegue ONNX.

## Benchmarks y rendimiento

Resultados del modelo base preentrenado (zero-shot salvo indicacion):

| Metrica | KrynexAI 1.6 |
|---|---|
| HellaSwag | 54.5 |
| ARC (Average) | 53.0 |
| PIQA | 71.7 |
| MMLU (cloze) | 35.8 |
| CommonsenseQA | 38.0 |
| TriviaQA | 16.9 |
| Winogrande | 52.5 |
| OpenBookQA | 37.4 |
| GSM8K (5-shot) | 3.2 |

Resultados del modelo instruct:

| Metrica | KrynexAI 1.6 |
|---|---|
| IFEval (Average prompt/inst) | 41.0 |
| MT-Bench | 3.66 |
| HellaSwag | 52.1 |
| ARC (Average) | 43.7 |
| PIQA | 70.8 |
| MMLU (cloze) | 32.8 |
| BBH (3-shot) | 27.3 |
| GSM8K (5-shot) | 7.43 |

No se han publicado comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, aproximadamente 0,7-0,8 GB para los pesos de 350M; en cuantizaciones de 8 bits alrededor de 0,4 GB; en 4 bits en torno a 0,2-0,3 GB (estimacion teorica, no publicada).
- GPU recomendadas: al ser un modelo de 350M, funciona en cualquier GPU consumer reciente; se menciona entrenamiento con 64 H100, pero la inferencia es viable en RTX 3060, RTX 4090, Apple Silicon, CPUs modernas e incluso moviles.
- Cabe sobradamente en GPU consumer (GTX 1060 6GB o superiores, iGPU modernas, Apple M-series).
- Opciones de despliegue: ONNX Runtime, transformers.js, Transformers con PyTorch, TRL CLI para chat; los tags mencionan GGUF (compatible con llama.cpp/Ollama, aunque no se detalla el artefacto).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KrynexAI 1.6-350M-Instruct-Mobile-ONNX | 350M | No disponible | Apache 2.0 | Variante ONNX, orientada a on-device |
| SmolLM-360M (referencia de familia) | 360M | No disponible | Apache 2.0 | Los tags del modelo lo asocian a la familia SmolLM |
| Qwen2.5-0.5B-Instruct | ~500M | No disponible | Apache 2.0 | Alternativa similar de tamano con soporte multilingue amplio |

No se dispone de datos de rendimiento comparativos publicados para esta ficha.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion: modelos de 350M tienden a inventar hechos, especialmente fuera del ingles.
- Rendimiento bajo en tareas de razonamiento y matematicas: GSM8K 7.43 y BBH 27.3 en instruct indican capacidades limitadas.
- Multilingue inconsistente: los metadatos declaran en, fr, zh, pero la model card describe entrenamiento principalmente en ingles.
- Sesgos: no se documentan analisis de sesgos; hereda sesgos de FineWeb-Edu, DCLM y The Stack.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que limita el diseno de aplicaciones con ventanas largas.
- Licencia Apache 2.0 permite uso comercial con atribucion; no obstante, el autor no ofrece garantias ni soporte.
- En produccion, no usar para decisiones criticas sin validacion humana y pruebas de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.6-350M-Instruct-Mobile-ONNX
- Modelo base: KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile (no disponible enlace directo en la informacion)
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
