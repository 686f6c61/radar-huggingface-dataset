# IteraCompute/IteraCoder-9B-Adaptive

## Resumen

IteraCoder-9B-Adaptive es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B desarrollado por IteraCompute, orientado a tareas de ingenieria de software (SWE), generacion de codigo y uso estructurado de herramientas, con un enfoque particular en la gestion adaptativa del razonamiento. El modelo hereda la arquitectura multimodal de su base (pipeline image-text-to-text) y conserva intactos tanto el codificador de vision como la cabeza de decodificacion especulativa Multi-Token Prediction (MTP). Su propuesta central es reducir la sobrecarga de tokens de razonamiento (etiquetas think) en tareas sencillas de un solo paso, manteniendo el razonamiento profundo en problemas complejos de depuracion y algoritmia.

La relevancia del modelo radica en su estrategia de entrenamiento en dos fases: un SFT con LoRA seguido de un ajuste ORPO (Odds Ratio Preference Optimization) monolítico, disenado para optimizar la eficiencia de longitud de las respuestas. El autor reporta una reduccion del 9,5% en tokens de razonamiento medios globales y del 22,4% en tareas rapidas, sin degradar la precision en su benchmark deterministico de 36 tareas. Se distribuye en tres variantes de pesos (BF16, NVFP4 y MXFP4) bajo licencia Apache-2.0, lo que facilita su adopcion comercial.

El modelo esta publicado en Hugging Face con la libreria transformers, soporta los idiomas ingles y chino, y esta pensado para integrarse en agentes de codigo y pipelines de function calling. Su tamano de repositorio es de 38,6 GB y los pesos BF16 ocupan 17,98 GiB. El recuento de parametros no esta verificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5), con codificador de vision y cabeza MTP de decodificacion especulativa |
| Parametros totales | no disponible (el recuento no esta verificado; no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4 (W4A16), OCP MXFP4 (4 bits) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (775 tensores en BF16, 17,98 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con codificador de vision (333 tensores `model.visual.*`) y una cabeza de decodificacion especulativa Multi-Token Prediction (15 tensores `mtp.*`). IteraCoder-9B-Adaptive aplica LoRA con rango 16 y alpha 32 exclusivamente sobre las 200 proyecciones del backbone de lenguaje, y fusiona los deltas directamente sobre los shards de safetensors en lugar de usar `merge_and_unload().save_pretrained()`, lo que segun el autor evita la perdida silenciosa de los pesos `mtp.*` no instanciados. El resultado preserva de forma bit-exacta los 333 tensores de vision y los 15 de MTP, con 775 tensores totales.

El entrenamiento consta de dos fases: un SFT con LoRA sobre 1199 ventanas y un ajuste ORPO monolitico con 505 pares contrastivos orientados a la eficiencia de longitud. El dataset utilizado es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, construido a partir del commit fijado `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen/Qwen3.5-9B. La innovacion tecnica principal es la disciplina adaptativa de las etiquetas think: bajo la plantilla de chat por defecto con `enable_thinking=True`, el modelo cierra el razonamiento de forma temprana en invocaciones de herramientas de un solo paso y mantiene razonamiento estructurado en tareas SWE con multiples restricciones. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de las ventanas y pares indicados.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento adaptativo (etiquetas think) segun la complejidad de la tarea.
- Generacion y depuracion de codigo, incluyendo tareas de SWE (ingenieria de software) con multiples restricciones.
- Razonamiento matematico y algoritmico de tipo cuantitativo y de sistemas.
- Uso estructurado de herramientas y function calling con esquema OpenAI (`<tool_call>`).
- Capacidades multimodales de vision heredadas del modelo base (image-text-to-text).
- Decodificacion especulativa mediante la cabeza MTP preservada, orientada a reducir latencia.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de agente multi-paso para tareas de codigo y ejecucion de pruebas unitarias en subproceso.

## Casos de uso

- Agentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para generar parches y ejecutar pruebas unitarias en subproceso, gracias a su soporte de tool calling con esquema OpenAI y su capacidad de razonamiento SWE multi-restriccion.
- Atencion al cliente tecnica automatizada: su modo de razonamiento adaptativo reduce la latencia en consultas simples de un solo paso (hasta un 22,4% menos de tokens think en la capa rapida), lo que abarata conversaciones multi-turno de soporte.
- Automatizacion de revision de codigo: puede analizar fragmentos de codigo e invocar herramientas de linting o test mediante function calling, cerrando el razonamiento de forma temprana cuando la tarea es directa.
- Asistente de depuracion con vision: al conservar el codificador de vision, puede interpretar capturas de pantalla de errores o diagramas y combinarlos con razonamiento de codigo en un mismo flujo.
- Generacion de codigo con latencia controlada: la cabeza MTP de decodificacion especulativa permite acelerar la inferencia en entornos de autocompletado o asistentes IDE.
- Razonamiento algoritmico y matematico asistido: util para resolver problemas de sistemas y algoritmia que requieren presupuesto de razonamiento profundo, con la capa `deep` manteniendo un presupuesto quirurgico de tokens.
- Despliegue en hardware Blackwell o entornos multi-vendor: las variantes NVFP4 y MXFP4 permiten servir el modelo en 4 bits con pesos verificados por SHA256SUMS, adecuado para inferencia economica en produccion.

## Benchmarks y rendimiento

El autor publica un benchmark deterministico propio (`IteraCoder-36-Deterministic-Eval-v1`) con `do_sample=False`, `max_new_tokens=512` y `enable_thinking=True`, sobre 36 tareas retenidas disjuntas del entrenamiento (12 de tool calling con esquema OpenAI, 12 de Python/SWE con pruebas unitarias ejecutadas en subproceso y 12 de matematicas de sistemas/algoritmia). Los resultados comparan el modelo base con el ajuste:

| Metrica | Qwen/Qwen3.5-9B (base) | IteraCoder-9B-Adaptive | Cambio |
|---|---:|---:|---:|
| Precision global Pass@1 (36 tareas) | 52,8% | 52,8% | +0,0 pp |
| Precision de tool use estructurado (12 tareas) | 100,0% | 100,0% | +0,0 pp |
| Pass@1 en Python y correccion de bugs SWE (12 tareas) | 50,0% | 50,0% | +0,0 pp |
| Precision en matematicas de sistemas y algoritmia (12 tareas) | 8,3% | 8,3% | +0,0 pp |
| Tokens think medios (todas las tareas) | 452,6 | 495,7 | -9,5% |
| Tokens think medios (capa rapida directa) | 360,1 | 440,8 | -22,4% |
| Tokens think medios (capa profunda SWE/algo) | 511,4 | 530,7 | presupuesto quirurgico |
| Latencia media por peticion (wall-clock) | 35,4 (unidad no especificada) | no disponible | no disponible |

Nota: la tabla del autor presenta una inconsistencia aparente entre el signo del cambio y los valores de tokens think; se reproduce tal cual figura en la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan 17,98 GiB, por lo que se requiere aproximadamente 18-20 GiB de VRAM solo para pesos, mas overhead de contexto y activaciones. Las variantes NVFP4 y MXFP4 en 4 bits reducen sustancialmente el requisito, aunque no se especifica el tamano exacto de esos repositorios.
- GPU recomendadas: para BF16, GPUs con 24 GiB o mas (RTX 4090, A100 40/80 GB, H100). Para las variantes 4 bits, GPUs consumer de gama alta y aceleradores Blackwell con soporte NVFP4.
- Cabe en consumer GPU: si, en BF16 en tarjetas de 24 GiB como la RTX 4090 (con contexto limitado); en 4 bits, en GPUs con menos VRAM.
- Opciones de despliegue: transformers (libreria indicada); el modelo es compatible con endpoints. No se confirma soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: el autor reporta una latencia media por peticion de 35,4 para el modelo base en su benchmark, sin unidad especificada ni valor para el ajuste; no hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IteraCoder-9B-Adaptive | no disponible (base 9B) | no disponible | Apache-2.0 | Fine-tune SWE/tool-use de Qwen3.5-9B con razonamiento adaptativo |
| Qwen/Qwen3.5-9B (base) | 9B (segun denominacion) | no disponible | Apache-2.0 | Modelo base multimodal; misma precision en el benchmark del autor |
| Alternativas de codigo de 7-9B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- El benchmark publicado es propio y de solo 36 tareas; no sustituye a evaluaciones estandar como MMLU o HumanEval, y la mejora reportada en precision es nula (+0,0 pp) respecto al base.
- La tabla de benchmarks del autor contiene una inconsistencia de signo en la metrica de tokens think, lo que exige cautela al interpretar la reduccion declarada.
- La precision en matematicas de sistemas y algoritmia es muy baja (8,3%), lo que limita su uso en tareas cuantitativas complejas.
- Soporte idiomatico restringido a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en generacion de codigo y llamadas a herramientas.
- No se especifican sesgos conocidos en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe cumplir su propia licencia (tambien Apache-2.0 segun la model card).
- El recuento de parametros no esta verificado; no deben inferirse requisitos de VRAM a partir del tamano de pesos sin comprobacion.
- La perdida de pesos `mtp.*` en exportaciones estandar de transformers es un caveat tecnico relevante si se reexporta el modelo.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-NVFP4
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion IteraCoder Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio GitHub (codigo de entrenamiento y evaluacion): https://github.com/IteraCompute/iteracoder-4b-adaptive
- Sitio del autor / API: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
