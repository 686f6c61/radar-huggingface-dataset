# IteraCompute/IteraCoder-2B-Adaptive

## Resumen

IteraCoder-2B-Adaptive es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-2B desarrollado por IteraCompute, orientado a tareas de ingenieria de software (SWE), generacion de codigo y uso estructurado de herramientas (tool calling). El modelo parte de la base multimodal Qwen3.5-2B, conserva su codificador de vision y su cabeza de decodificacion especulativa de prediccion multi-token (MTP), y anade un entrenamiento en dos fases (LoRA SFT + ORPO) sobre un dataset propio de ventanas de agente y pares contrastivos.

El objetivo declarado es el de un razonamiento "adaptativo": reducir la verbosidad de las etiquetas think en invocaciones de herramienta simples (tier rapido) manteniendo razonamiento estructurado en problemas de SWE y algoritmicos. Con 2.274.069.824 parametros y un repositorio de 9,1 GB en BF16, es un modelo pequeno pensado para despliegue en hardware modesto y para integrarse en agentes de codigo.

Es relevante ahora por su enfoque en eficiencia de tokens de razonamiento y por preservar de forma exacta las capacidades multimodales y de decodificacion especulativa del modelo base, algo que las exportaciones estandar de transformers suelen perder. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B) con codificador de vision y cabeza MTP de decodificacion especulativa |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (principal), NVFP4 W4A16, OCP MXFP4 4-bit |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (632 tensores, 4,24 GiB en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-2B: un transformer multimodal con un codificador de vision (297 tensores `model.visual.*`) y una cabeza de prediccion multi-token (15 tensores `mtp.*`) que habilita decodificacion especulativa. Sobre esa base se aplica LoRA con rango 16 y alpha 32 exclusivamente sobre las 150 proyecciones del backbone de lenguaje, y los deltas se fusionan directamente sobre los shards de safetensors en lugar de usar `merge_and_unload().save_pretrained()`, lo que preserva bit a bit los tensores de vision y MTP.

El entrenamiento es en dos fases: primero un SFT con LoRA sobre 1199 ventanas del dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, y despues un ORPO monolitico sobre 505 pares contrastivos orientados a eficiencia de longitud. El punto de partida es el commit fijado `15852e8c16360a2fea060d615a32b45270f8a8fc` de Qwen/Qwen3.5-2B. La innovacion destacable es la disciplina adaptativa de las etiquetas think: cierre temprano en acciones rapidas y razonamiento estructurado en tareas profundas, aunque segun la propia evaluacion del autor la reduccion media de tokens think es marginal (-0,1% global, -1,1% en el tier rapido).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) activado por defecto en la plantilla de chat de Qwen3.5.
- Generacion y correccion de codigo, incluyendo tareas de bug-fix tipo SWE.
- Uso estructurado de herramientas mediante esquema OpenAI (tool calling / function calling).
- Soporte de agentes multi-paso y razonamiento encadenado.
- Capacidades multimodales de entrada imagen-texto (codificador de vision preservado).
- Decodificacion especulativa mediante cabeza MTP para acelerar inferencia.
- Capacidades multilingues limitadas a ingles y chino.
- Razonamiento adaptativo: razonamiento breve en tareas simples y extendido en tareas complejas.

## Casos de uso

- Agentes de codigo en pipelines de CI/CD: el modelo puede invocar herramientas estructuradas (ejecutar tests, leer ficheros) mediante tool calling y razonar sobre fallos, integrándose en flujos automatizados de reparacion de codigo.
- Asistente de reparacion de bugs (SWE-agent): con su entrenamiento en tareas de bug-fix y ejecucion de tests, sirve para localizar y proponer parches en repositorios, aunque su tasa de exito medida es modesta (25% Pass@1).
- Automatizacion de atencion al cliente tecnica: gestiona conversaciones multi-turno con invocacion de funciones para consultar estado o abrir tickets; su tamano permite desplegarlo en infraestructura ligera.
- Generacion de codigo asistida en IDE: modelo de 2B que cabe en GPU de consumo, adecuado para autocompletado y sugerencias con contexto de proyecto.
- Procesamiento de capturas o diagramas: gracias al codificador de vision preservado, puede recibir imagenes (por ejemplo, capturas de errores o diagramas) junto con texto para tareas de depuracion.
- Enrutamiento de herramientas en backends de agentes: su precision en tool calling estructurado (91,7% en la evaluacion del autor) lo hace util como componente de seleccion de funciones dentro de un sistema mayor.
- Despliegue en edge o entornos con VRAM limitada: las variantes NVFP4 y MXFP4 permiten ejecutarlo en hardware de consumo o aceleradores Blackwell.

## Benchmarks y rendimiento

Evaluacion deterministica del autor (IteraCoder-36-Deterministic-Eval-v1, 36 tareas, `do_sample=False`, `max_new_tokens=512`, thinking activado):

| Metrica | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-Adaptive | Cambio |
|---|---:|---:|---:|
| Precision global Pass@1 (36 tareas) | 44,4% | 38,9% | -5,5 pp |
| Precision en tool-use estructurado (12 tareas) | 91,7% | 91,7% | +0,0 pp |
| Pass@1 en Python ejecutable y bug-fix SWE (12 tareas) | 41,7% | 25,0% | -16,7 pp |
| Precision en matematicas de sistemas y algoritmicas (12 tareas) | 0,0% | 0,0% | +0,0 pp |
| Media de tokens think (todas las tareas) | 506,6 | 506,9 | -0,1% |
| Media de tokens think (tier rapido) | 401,1 | 396,6 | -1,1% |
| Media de tokens think (tier profundo SWE/algoritmico) | 573,7 | 577,1 | no disponible (cifra truncada en la model card) |

Los resultados muestran que el fine-tune no mejora al modelo base en la evaluacion global y degrada notablemente el rendimiento en tareas de codigo ejecutable y bug-fix (-16,7 pp), manteniendo tool calling y matematicas sin cambios. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,5-5 GB en BF16 (pesos de 4,24 GiB mas overhead de activaciones y KV cache); en torno a 1,5-2,5 GB en cuantizacion de 4 bits (NVFP4/MXFP4).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; A100, H100 o RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 o superiores; las variantes de 4 bits amplian la compatibilidad a GPUs de 4-6 GB.
- Opciones de despliegue: transformers, vLLM, TGI; llama.cpp/Ollama solo si se generan pesos GGUF (no listados en la informacion disponible). Las variantes NVFP4 requieren hardware Blackwell; MXFP4 es compatible con multiples fabricantes.
- Latencia y throughput: no disponibles; la cabeza MTP de decodificacion especulativa puede reducir latencia respecto a decodificacion autoregresiva estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IteraCoder-2B-Adaptive | 2,27B | no disponible | Apache-2.0 | Fine-tune SWE/multimodal de Qwen3.5-2B |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Apache-2.0 | Modelo base; supera al fine-tune en precision global segun el autor |
| Otros fine-tunes de codigo de ~2B | no disponible | no disponible | variable | No hay datos comparativos en la informacion disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor reporta una caida de 5,5 pp en precision global y de 16,7 pp en tareas de codigo ejecutable y bug-fix respecto al modelo base, por lo que el fine-tune puede degradar el rendimiento en codigo frente a Qwen3.5-2B original.
- La reduccion de tokens think es marginal (-0,1% global); el beneficio de eficiencia declarado es muy limitado.
- Precision de 0% en matematicas de sistemas y algoritmicas tanto en base como en fine-tune: no es fiable para tareas cuantitativas complejas.
- Idiomas limitados a ingles y chino; el castellano no esta soportado de forma nativa.
- Riesgo de alucinacion inherente a modelos de 2B, especialmente en razonamiento multi-paso y tool calling complejo.
- Sesgos no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.
- El repositorio tiene muy pocas descargas (52) y ningun like, lo que indica validacion externa escasa.
- La model card presenta una cifra de benchmark truncada (tier profundo), lo que limita la verificacion completa de resultados.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-NVFP4
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Coleccion IteraCoder Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio GitHub (codigo de entrenamiento y evaluacion): https://github.com/IteraCompute/iteracoder-4b-adaptive
- Sitio del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
