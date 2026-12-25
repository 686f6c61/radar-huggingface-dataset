# Davinmk/qwen25-coder-3b-cad-grpo

## Resumen

Davinmk/qwen25-coder-3b-cad-grpo es un adaptador LoRA de 4 bits sobre Qwen2.5-Coder-3B-Instruct-bnb-4bit, desarrollado por el usuario Davinmk (repo del proyecto: Davinmk1/brepbench). Está especializado en generación de código CAD en build123d (API en Python sobre OpenCASCADE) para la construcción de piezas y ensamblajes mecánicos parametrizados.

El adaptador se entrenó con un protocolo de aprendizaje por refuerzo con recompensa verificable (RLVR) mediante GRPO en línea: un verificador B-Rep en vivo de OpenCASCADE evalúa cada muestra generada, comprobando validez topológica, holguras booleanas y criterios de fabricabilidad (DFM). El entrenamiento completo se ejecutó en una sola RTX 5070 Ti con un pico de 8,133 GB de VRAM.

Es relevante porque demuestra que un modelo de 3.000 millones de parámetros, cuantizado a 4 bits y con un adaptador r=16, puede mejorar de forma medible en una tarea de dominio muy restringida (geometría B-Rep) usando verificación automática como señal de recompensa. El material del autor incluye resultados de evaluación fuera de distribución sobre 20 ensamblajes mecánicos de los niveles 1 a 4 y 20 piezas paramétricas retenidas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Qwen2.5-Coder-3B-Instruct) con adaptador LoRA PEFT (r=16, 4-bit BF16) |
| Parametros totales | No disponible en detalle; el adaptador LoRA no reporta recuento propio y el modelo base Qwen2.5-Coder-3B cuenta con 3.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base cuantizada a 4 bits (bnb-4bit); adaptador LoRA en BF16 de 4 bits; no se listan formatos GGUF ni AWQ |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio PEFT; tamano del repo 0,1 GB) |

## Arquitectura y entrenamiento

El objeto publicado es un adaptador LoRA PEFT (rango r=16) que debe cargarse sobre el modelo base unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit. El modelo base es un transformer causal de la familia Qwen2.5-Coder, del que no se detallan en la información disponible datos sobre capas, cabezas de atención ni composición del dataset de preentrenamiento.

El entrenamiento consta de dos fases: un warmstart SFT breve de 15 pasos sobre 40 piezas paramétricas disjuntas (37,53 s) para fijar la sintaxis de build123d, y una fase de GRPO en línea con 50 pasos y 4 rollouts por prompt (200 completions verificadas en vivo con OpenCASCADE, 607,78 s) sobre 160 prompts paramétricos no vistos. Las muestras con fallos topológicos o de validez reciben recompensa B-Rep cero; el verificador bloqueó 76 violaciones de restricciones geométricas o intentos de atajo durante la exploración. La evaluación se hizo estrictamente fuera de distribución sobre brepbench.tasks.TASKS (20 ensamblajes mecánicos de niveles 1 a 4) y sobre 20 piezas paramétricas retenidas con parámetros ocultos, sin filtración entre entrenamiento y prueba.

## Capacidades

- Generación de código Python para modelado CAD con build123d y OpenCASCADE (geometrías paramétricas, operaciones booleanas, ensamblajes mecánicos).
- Razonamiento iterativo auto-corregido en espacio de programa: el bucle GRPO se aplicó sobre completions individuales sin multi-turno en inferencia, pero el adaptador está optimizado para cumplir restricciones geométricas verificables.
- Ajuste a un verificador B-Rep en vivo: el adaptador aprende a evitar violaciones de validez topológica, solapes booleanos y reglas de fabricabilidad (DFM).
- Base multilingüe y de generación de código general heredada de Qwen2.5-Coder-3B-Instruct (capacidades concretas no verificadas en esta ficha).
- No se documentan en la información disponible capacidades de visión, audio, tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Generación de código CAD parametrizado para ingeniería mecánica: el adaptador produce scripts de build123d a partir de especificaciones textuales y se beneficia de la recompensa del verificador B-Rep durante el entrenamiento.
- Prototipado rápido de piezas en un pipeline de diseño generativo: se integra como etapa de síntesis de geometría antes de evaluar con OpenCASCADE y filtrar por DFM.
- Automatización de variantes paramétricas: dado un ensamblaje base, el adaptador reescribe parámetros del script para producir nuevas variantes verificables.
- Docencia e investigación en RLVR aplicada a dominios con verificador: sirve como caso reproducible de GRPO en línea con presupuesto de 8 GB de VRAM.
- Benchmarking de agentes de diseño generativo: las tareas brepbench.tasks.TASKS de niveles 1 a 4 permiten medir tasa de validez B-Rep y Pass@1 frente a un modelo base.
- Sustitución de plantillas manuales en herramientas internas de modelado: permite que un asistente de código proponga funciones de sketch, extrusión y operaciones booleanas siguiendo convenciones build123d.
- Filtrado de alucinaciones geométricas en producción: el adaptador reduce la tasa de scripts que fallan en OpenCASCADE (35,0 % → 60,0 % de validez en OOD Tier 1-4 según el autor).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, evaluados fuera de distribución:

| Checkpoint | OOD Tier 1-4 Validez (%) | OOD Tier 1-4 Pass@1 (%) | OOD Mean Reward | Held-Out Param Validez (%) | Held-Out Param Pass@1 (%) |
|---|---:|---:|---:|---:|---:|
| Base (Qwen2.5-Coder-3B 4-bit) | 35,0 | 0,0 | 0,193 | 30,0 | 0,0 |
| Tras SFT warmstart (15 pasos) | 45,0 | 0,0 | 0,244 | 65,0 | 15,0 |
| Tras GRPO en línea (200 rollouts) | 60,0 | 5,0 | 0,333 | 75,0 | 0,0 |

## Requisitos de hardware

- VRAM de inferencia: no se reporta en la información disponible; el entrenamiento completo consumió un pico de 8,133 GB en una RTX 5070 Ti.
- GPU recomendadas: cualquier GPU con al menos ~8 GB de VRAM para cargar el modelo base en 4 bits y ejecutar inferencia; RTX 5070 Ti, RTX 4060 Ti 16 GB o superiores como referencias prácticas.
- Cabe en GPU de consumo: sí, con el modelo base en 4 bits y adaptador LoRA BF16 (r=16); no se han publicado requisitos de VRAM para variantes GGUF.
- Opciones de despliegue: PEFT sobre transformers; el autor no documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Davinmk/qwen25-coder-3b-cad-grpo | Base 3B + LoRA r=16 | No disponible | CAD con build123d, RLVR con verificador B-Rep | apache-2.0 | Hugging Face (PEFT) |
| Qwen2.5-Coder-3B-Instruct | 3B | No disponible aquí | Código generalista | Apache 2.0 (base) | Hugging Face |
| Modelos CAD generales (p. ej. DeepCAD, Text2CAD) | No disponible | No disponible | Generación de CAD en otros formatos | No disponible | No disponible en la búsqueda |
| Code Llama 7B Instruct | 7B | No disponible aquí | Código generalista | No comercial / comunidad según versión | Hugging Face |

El adaptador no dispone de comparativa oficial frente a los modelos anteriores; la única referencia cuantitativa del autor es el propio modelo base Qwen2.5-Coder-3B-Instruct 4-bit, incluido en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo no ha sido validado más allá de las métricas del autor: 5,0 % de Pass@1 en OOD Tier 1-4 y 0,0 % en piezas retenidas sugiere que las tasas absolutas de éxito en generación correcta siguen siendo bajas y dependen fuertemente del verificador en tiempo de inferencia.
- El adaptador está especializado en build123d y OpenCASCADE; las competencias generales de código o lenguaje pueden degradarse tras el ajuste.
- La licencia apache-2.0 del adaptador debe combinarse con la licencia del modelo base; conviene verificar compatibilidad antes de uso comercial.
- No se publican datos sobre sesgos, idiomas cubiertos, longitud de contexto soportada ni comportamiento fuera del dominio CAD.
- El tamaño del repositorio (0,1 GB) y la etiqueta bnb-4bit indican que no se publican pesos completos en otros formatos: no hay GGUF ni versión fusionada para vLLM.
- Existe riesgo de alucinación de código CAD plausible pero inválido topológicamente; la métrica Pass@1 del autor confirma este riesgo.
- Entrenado con 200 rollouts GRPO y 15 pasos SFT: el margen sobre el modelo base es modesto y puede no generalizar a ensamblajes de mayor complejidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davinmk/qwen25-coder-3b-cad-grpo
- Repositorio del proyecto brepbench: https://github.com/Davinmk1/brepbench
- Visor 3D interactivo: https://davinmk1.github.io/brepbench/
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit
