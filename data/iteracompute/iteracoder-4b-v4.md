# IteraCompute/IteraCoder-4B-v4

## Resumen

IteraCoder-4B-v4 es un ajuste fino orientado a razonamiento adaptativo, SWE (ingenieria de software), generacion de codigo y uso estructurado de herramientas, desarrollado por IteraCompute sobre el modelo base Qwen/Qwen3.5-4B. Mantiene intactas las capacidades multimodales (codificador de vision) y la cabeza de decodificacion especulativa Multi-Token Prediction (MTP) del modelo original, algo que se pierde en exportaciones estandar de `transformers`.

El modelo emplea un entrenamiento en dos fases: SFT con LoRA y una fase posterior de ORPO (Odd's-Ratio Preference Optimization) con pares contrastivos de eficiencia de longitud. El objetivo principal es reducir el sobrecoste de tokens de razonamiento interno (etiquetas think) en tareas sencillas, sin sacrificar el rendimiento en tareas complejas de SWE y matematicas algoritmicas.

Su relevancia actual radica en que demuestra que un ajuste fino de bajo rango, bien integrado, puede mejorar la eficiencia de latencia en agentes de codigo y mantener todas las capacidades multimodales y de decodificacion especulativa heredadas del modelo base. El repositorio ocupa 9,3 GB y los pesos BF16 se distribuyen en 738 tensores (8,68 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de `Qwen/Qwen3.5-4B` (familia qwen3_5), con codificador de vision (`model.visual.*`, 297 tensores) y cabeza MTP (`mtp.*`, 15 tensores) |
| Parametros totales | Nominal 4B segun el nombre del modelo; el recuento de parametros no viene verificado en la metadata. No disponible el desglose |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (repo principal); NVFP4 4-bit W4A16 (variante `-FP8`); OCP MXFP4 4-bit (variante GGUF) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (738 tensores, 8,68 GiB); GGUF en la variante MXFP4 |
| Modificacion del fine-tune | LoRA con `r=16, alpha=16` sobre 200 proyecciones del backbone, fusionada sobre los shards safetensors |
| Dataset de entrenamiento | `IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO` (1445 ventanas SFT + 505 pares ORPO) |
| Revision del modelo base | Commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5-4B: un transformer multimodal con codificador de vision y una cabeza de Multi-Token Prediction (MTP) que permite decodificacion especulativa, reduciendo la latencia de generacion. El ajuste fino se aplica mediante LoRA (rango 16, alpha 16) sobre 200 proyecciones del backbone de lenguaje. Los deltas LoRA se fusionan (merge) directamente sobre los tensores safetensors crudos en lugar de exportar con `merge_and_unload().save_pretrained()`, que descartaria los pesos `mtp.*` no instanciados. El resultado preserva bit a bit los 297 tensores `model.visual.*` y los 15 tensores `mtp.*`.

El post-entrenamiento se estructura en dos fases sobre el dataset `IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO`: una primera fase de SFT con 1445 ventanas de conversacion y una segunda fase de ORPO con 505 pares contrastivos centrados en eficiencia de longitud. El ORPO penaliza respuestas mas largas (mayor numero de tokens dentro de las etiquetas think) cuando la respuesta breve es igual de correcta, reforzando que las invocaciones a herramientas se cierren rapidamente mientras se mantiene razonamiento estructurado en problemas complejos. La innovacion destacable es esta disciplina adaptativa de razonamiento: en el benchmark, los tokens think en tareas rapidas caen un 40,2 % sin perder precision en tool-use.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento adaptativo: presupuesto variable de tokens de razonamiento segun la complejidad de la tarea (modo rapido para invocaciones directas, modo profundo para SWE y algoritmia).
- Generacion, depuracion y reparacion de codigo Python (tareas tipo SWE bug-fix).
- Soporte de tool calling y function calling con esquema OpenAI (invocaciones estructuradas tipo `<tool_call>`).
- Comportamiento de agente y razonamiento multi-paso.
- Capacidades multimodales de vision (image-text-to-text) heredadas del modelo base.
- Decodificacion especulativa mediante la cabeza MTP conservada, para acelerar la inferencia.
- Matematicas de sistemas y problemas algoritmicos cuantitativos.
- Soporte de `enable_thinking` en la plantilla de chat (activado por defecto).

## Casos de uso

- Agentes de codigo en pipelines de CI/CD: el modelo emite invocaciones de herramienta en esquema OpenAI con 100 % de precision en tareas estructuradas y pasa pruebas unitarias Python/SWE, por lo que puede integrarse en un bucle de agente que ejecute tests y aplique parches automaticos.
- Asistente de revisión de código: genera explicaciones y propone correcciones sobre fragmentos de codigo; su reduccion del 40 % en tokens de razonamiento en tareas directas disminuye el coste y la latencia en revisiones frecuentes de cambios pequenos.
- Depuracion automatizada de fallos en produccion: con modo de razonamiento profundo, puede analizar trazas y contexto de repositorio para aislar la causa de un bug y proponer el parche, sin el sobrecoste de razonamiento engañoso en pasos simples.
- Analisis multimodal de capturas y diagramas: al conservar el codificador de vision intacto, puede interpretar capturas de pantalla de errores o diagramas de arquitectura y combinarlos con el codigo fuente para tareas de diagnostico.
- Automatizacion de tareas de orquestacion de herramientas: en entornos donde se necesita encadenar APIs mediante function calling, la precision del 100 % en tool-use lo hace adecuado para flujos deterministas.
- Servicio de asistencia tecnica para desarrolladores: soporta conversaciones multi-turno en ingles y chino, adecuado para entornos de documentacion o soporte bilingue de codigo.
- Inferencia de baja latencia en entornos con GPU limitada: las variantes NVFP4 y MXFP4 permiten desplegar en GPUs consumer o servidores de 4 bits, y la cabeza MTP acelera la generacion sin cambiar la arquitectura.

## Benchmarks y rendimiento

Evaluacion determinista `IteraCoder-36-Deterministic-Eval-v1` (`do_sample=False`, `max_new_tokens=512`, `enable_thinking=True`) sobre 36 tareas celebres fuera del entrenamiento: 12 tareas de tool calling con esquema OpenAI, 12 tareas de pruebas unitarias Python/SWE ejecutadas en subproceso y 12 tareas de matematicas algoritmica y de sistemas.

| Metrica | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v4 | Cambio |
|---|---:|---:|---:|
| Pass@1 / exactitud global (36 tareas) | 41,7 % | 63,9 % | +22,2 pp |
| Exactitud tool-use estructurado (12) | 100,0 % | 100,0 % | +0,0 pp |
| Pass@1 Python y SWE bug-fix (12) | 8,3 % | 25,0 % | +16,7 pp |
| Exactitud matematicas algoritmicas (12) | 16,7 % | 66,7 % | +50,0 pp |
| Media de tokens think (todas) | 347,5 | 284,0 | -18,3 % |
| Media de tokens think (fast) | 262,5 | 157,1 | -40,2 % |
| Media de tokens think (deep SWE/algo) | 401,6 | 364,7 | presupuesto quirurgico |
| Latencia media por peticion | 26,37 s | 21,64 s | 1,22x mas rapido |

No se han publicado resultados de benchmarks publicos comparables (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos BF16: 8,68 GiB en 738 tensores. Para inferencia en BF16 con margen para KV cache y activaciones se recomienda GPU con al menos 24 GB de VRAM.
- Variante NVFP4 W4A16 (`-FP8`): pensada para GPU NVIDIA Blackwell; la reduccion a 4 bits baja el requisito de VRAM aproximadamente a 3-4 GB, no confirmado.
- Variante OCP MXFP4 GGUF: orientada a despliegue universal, incluido `llama.cpp` / Ollama; apta para GPUs consumer con 8-12 GB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 en servidor; RTX 4090 puede ejecutar BF16 si se gestiona el KV cache; RTX 4080/4070 Ti o similares con 12-16 GB para variantes 4 bits.
- Opciones de despliegue: `transformers`, `vLLM`, `llama.cpp`, `Ollama` (variante GGUF) y TGI.
- Latencia observada: 21,64 s de media por peticion en el benchmark determinista; 1,22x mas rapido que el base. El throughput no esta disponible.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v4 | 4B (nominal) | No disponible | 63,9 % Pass@1 global en 36 tareas | Apache-2.0 | HF: BF16, NVFP4, GGUF |
| Qwen/Qwen3.5-4B (base) | 4B (nominal) | No disponible | 41,7 % Pass@1 global en 36 tareas | Apache-2.0 | HF |
| Alternativas de 4B coding | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable directo en la informacion proporcionada es el modelo base Qwen/Qwen3.5-4B, sobre el que se mide la mejora. No se dispone de datos de otros modelos de codigo de tamano similar.

## Limitaciones y advertencias

- La credibilidad de los benchmarks depende de un conjunto propio de 36 tareas disenado por el autor; no se han publicado resultados en benchmarks publicos (HumanEval, MMLU, GSM8K).
- El modelo solo declara soporte para ingles y chino; la calidad en castellano no esta garantizada.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de codigo no verificadas contra ejecucion real y en matematicas.
- El fine-tune no ha superado el 25 % Pass@1 en Python/SWE bug-fix: sigue siendo insuficiente para reparacion automatica sin supervision humana.
- Aunque la licencia es Apache-2.0, las declinaciones de responsabilidad sobre el dataset de entrenamiento y sobre los pesos derivados de Qwen3.5 no se detallan en la informacion disponible.
- La preservacion bit-exacta de `model.visual.*` y `mtp.*` es una afirmacion del autor; conviene verificarla con los `SHA256SUMS` publicados antes de uso en produccion.
- La longitud de contexto no se especifica; no extrapolar del modelo base sin confirmacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face (pesos BF16): https://huggingface.co/IteraCompute/IteraCoder-4B-v4
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-4B-v4-FP8
- Variante OCP MXFP4 GGUF: https://huggingface.co/IteraCompute/IteraCoder-4B-v4-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Web del autor: https://iteracompute.com/models/
- Harness desktop: https://iteracompute.com/harness/
