# Kalarislabs/Shani

## Resumen
Shani es un ajuste fino completo (full fine-tune) publicado por Kalaris Labs sobre el modelo base Qwen/Qwen4-35B-A3B. Se distribuye bajo licencia Apache 2.0 y forma parte de una cadena de publicacion de tres artefactos: el checkpoint completo fusionado, un adaptador LoRA y una version cuantizada en GGUF. El modelo esta orientado a tareas de codigo y uso agentico, segun los conjuntos de evaluacion declarados por el autor (Terminal Bench, SWE-bench, APEX Agents, entre otros).

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con aproximadamente 57B parametros totales y unos 3B activos por token. La arquitectura combina 35B de parametros "core" mas 20.5B de PLE (parameter-level experts) y 2B de MTP (multi-token prediction), con 256 expertos de los que 8 son enrutados y 1 compartido. La longitud de contexto nativa es de 1.048.576 tokens.

La relevancia de Shani radica en su pipeline de post-entrenamiento declarado: SFT, RL online con GRPO/RLVR y un ajuste fino final, con una bateria de evaluacion centrada en agentes y reparacion de software. No obstante, en el momento de redactar esta ficha el repositorio no presenta descargas ni likes, y el autor no publica resultados numericos de benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Qwen4-35B-A3B): 256 expertos, 8 enrutados + 1 compartido |
| Parametros totales | ~57B (35B core + 20.5B PLE + 2B MTP) |
| Parametros activos | ~3B |
| Longitud de contexto | 1.048.576 tokens (nativo, segun model card) |
| Tipos de cuantizacion | GGUF dinamico Unsloth v3.x: UD-Q4_K_XL, UD-IQ4_XS, UD-Q8_K_XL (en repo Shani-GGUF); LoRA en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo y LoRA bf16); GGUF (repo cuantizado) |

## Arquitectura y entrenamiento
Shani hereda la arquitectura del modelo base Qwen4-35B-A3B: un transformer de mezcla de expertos con 256 expertos (8 enrutados y 1 compartido), diseno multimodal y un cabezal de prediccion multi-token (MTP) que actua como drafter integrado para decodificacion especulativa, con una mejora declarada de velocidad de decodificacion de entre 1,2x y 1,4x. El modelo base incorpora modos de razonamiento controlables mediante el parametro reasoning_effort (xhigh, high, low, off).

El pipeline de entrenamiento descrito consta de tres fases: (1) SFT con Unsloth FastLanguageModel o TRL SFTTrainer en bf16, con gradient checkpointing, perdida restringida a tokens del asistente (assistant-only/completion-only loss) y packing; (2) RL online con GRPO/RLVR (denominado "Halo") usando una recompensa verificable de codigo mas una puntuacion de politica ("White Circle"), apoyado en un sustrato de aprendizaje continuo llamado "Trajectory AI"; y (3) un ajuste fino completo final para la release. El adaptador LoRA asociado usa r=64, alpha=128 y cobertura all-linear sobre atencion y las proyecciones gate/up/down de los expertos MoE. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades
- Generacion de texto y razonamiento con modos de esfuerzo configurables (xhigh, high, low, off) heredados del modelo base.
- Capacidades multimodales (el modelo base es multimodal; la model card no detalla modalidades concretas).
- Generacion y reparacion de codigo, con enfasis en tareas de ingenieria de software (SWE-bench, Terminal Bench, DeepSWE, FrontierCode-AA, NL2Repo).
- Razonamiento matematico y conocimiento general (GSM8K, MATH-500, MMLU-Pro como evaluaciones secundarias declaradas).
- Tool calling / function calling (evaluado con BFCL v3).
- Uso agentico y razonamiento multi-paso (APEX Agents, tareas de terminal).
- Manejo de contexto largo (evaluado con RULER; ventana nativa de 1.048.576 tokens).
- Decodificacion especulativa integrada mediante MTP.
- Capacidades multilingues: no disponible.

## Casos de uso
- Reparacion automatica de bugs en repositorios: el modelo puede recibir un issue y el arbol del proyecto y proponer parches, apoyandose en su contexto de 1M tokens para cargar multiples ficheros y en el entrenamiento orientado a SWE-bench Verified/Pro.
- Agentes de terminal y automatizacion de shell: con el entrenamiento declarado en Terminal Bench 4.1, encaja en flujos donde un agente ejecuta comandos, interpreta salidas y corrige errores de forma iterativa.
- Asistente de programacion en IDE o CI/CD: su soporte de tool calling (BFCL v3) permite integrarlo en pipelines que invocan linters, compiladores o APIs de repositorio como herramientas.
- Generacion de codigo a partir de lenguaje natural para crear repositorios (NL2Repo): util para prototipado rapido de proyectos completos desde una especificacion.
- Analisis de bases de codigo extensas: gracias a la ventana de 1M tokens puede procesar monorepos o documentacion tecnica completa en una sola pasada, evaluada con RULER.
- Razonamiento matematico asistido: para resolucion de problemas paso a paso (GSM8K, MATH-500) en entornos educativos o de validacion, ajustando reasoning_effort segun la dificultad.
- Despliegue en hardware modesto: al tener solo ~3B parametros activos y versiones GGUF (UD-Q4_K_XL), puede ejecutarse en GPUs de consumo para tareas de codigo locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente enumera los conjuntos de evaluacion utilizados como puerta de release (Terminal Bench 4.1, SWE-bench Verified, SWE-bench Pro, DeepSWE, FrontierCode-AA, NL2Repo, APEX Agents, BFCL v3, RULER, GSM8K, MATH-500, MMLU-Pro) sin aportar cifras.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano, el checkpoint completo en bf16 (~57B parametros) requeriria del orden de 110-120 GB; las versiones GGUF cuantizadas (UD-Q4_K_XL, UD-IQ4_XS) reducen sustancialmente este requisito, aunque el autor no publica cifras exactas.
- GPUs recomendadas: para el checkpoint completo, GPUs de datacenter tipo A100 80GB (multi-GPU) o H100; para GGUF cuantizado, GPUs de consumo como RTX 4090 o superiores.
- Cabe en GPU de consumo: probablemente si, usando las variantes GGUF cuantizadas; no confirmado con cifras por el autor.
- Opciones de despliegue: llama.cpp/Ollama para GGUF, vLLM o TGI para el checkpoint completo, y carga del adaptador LoRA sobre el modelo base con PEFT/Unsloth.
- Latencia y throughput: no disponibles; el modelo base declara una mejora de 1,2x-1,4x en decodificacion gracias al drafter MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Shani (Kalarislabs) | ~57B totales / ~3B activos | 1.048.576 | Apache 2.0 | Fine-tune de Qwen4-35B-A3B orientado a codigo y agentes; sin benchmarks publicados |
| Qwen/Qwen4-35B-A3B (base) | ~57B totales / ~3B activos | 1.048.576 | Apache 2.0 | Modelo base multimodal con MTP y reasoning_effort; disponible en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- No se han publicado resultados numericos de benchmarks; el rendimiento real frente al modelo base no esta cuantificado.
- El repositorio no registra descargas ni likes en el momento de la ficha, por lo que no hay validacion de la comunidad.
- No se detalla la composicion del dataset de entrenamiento ni el volumen de tokens, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de codigo donde puede generar APIs o funciones inexistentes.
- Idiomas soportados no especificados; el comportamiento multilingue no esta garantizado mas alla del modelo base.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de las herramientas del pipeline (Unsloth, TRL).
- Las cifras de VRAM y despliegue son estimaciones por tamano, no datos oficiales del autor.
- El modelo base emplea etiquetas think para modos de razonamiento; en produccion debe gestionarse su parseo y posible filtrado.

## Enlaces
- Repositorio principal (checkpoint completo): https://huggingface.co/Kalarislabs/Shani
- Adaptador LoRA: https://huggingface.co/Kalarislabs/Shani-LoRA
- Version cuantizada GGUF: https://huggingface.co/Kalarislabs/Shani-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
