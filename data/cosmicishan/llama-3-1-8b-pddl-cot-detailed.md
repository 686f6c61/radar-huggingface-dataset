# cosmicishan/Llama-3.1-8B-PDDL-CoT-Detailed

## Resumen

Llama-3.1-8B-PDDL-CoT-Detailed es un ajuste fino (fine-tuning) del modelo cosmicishan/Llama-3.1-8B-PDDL-CoT-SFT, que a su vez deriva de la familia Llama 3.1 de Meta. Lo desarrolla el usuario cosmicishan y esta especializado en la generacion de PDDL (Planning Domain Definition Language) mediante razonamiento en cadena de pensamiento (chain-of-thought, CoT). El objetivo es que el modelo traduzca descripciones en lenguaje natural a dominios y problemas PDDL correctos, mostrando el razonamiento intermedio antes de emitir la solucion final.

El modelo hereda la arquitectura transformer densa de Llama 3.1 8B, con 8.030.261.248 parametros y una ventana de contexto nativa de 128.000 tokens (segun las especificaciones publicadas de Llama 3.1 8B). El repositorio ocupa 16,1 GB en formato safetensors y se distribuye bajo licencia Llama 3.1, con acceso restringido que exige aceptar las condiciones en Hugging Face.

Es relevante para investigadores y desarrolladores que trabajan en planificacion automatica, ya que aborda una tarea muy especifica (generacion de PDDL) donde los modelos generalistas suelen fallar por errores de sintaxis o de semantica. El ajuste incorpora el estilo "detailed", orientado a producir cadenas de razonamiento mas extensas antes de la salida PDDL. El modelo tiene un uso muy reducido (2 descargas, 0 likes) y no dispone de model card publica con detalles de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1 8B; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU. Sobre esta base se ha aplicado un ajuste fino supervisado (SFT) en dos etapas segun la cadena de modelos base declarada: primero cosmicishan/Llama-3.1-8B-PDDL-CoT-SFT y despues esta variante "Detailed". El sufijo CoT indica que el entrenamiento incluye ejemplos con cadenas de razonamiento previas a la salida PDDL, y "Detailed" sugiere cadenas de razonamiento mas largas o explicadas.

No se dispone de informacion publica sobre el dataset de entrenamiento (numero de tokens, composicion, proporciones de dominios frente a problemas PDDL), ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion posteriores al SFT. Tampoco hay datos sobre innovaciones tecnicas adicionales mas alla del ajuste de instrucciones con CoT. Toda esta informacion debe considerarse "no disponible".

## Capacidades

- Generacion de texto y razonamiento paso a paso mediante etiquetas think (chain-of-thought) antes de la respuesta final.
- Generacion de PDDL: definicion de dominios (predicados, acciones, precondiciones, efectos) y de problemas (objetos, estado inicial, objetivo).
- Traduccion de descripciones en lenguaje natural a representaciones formales de planificacion.
- Razonamiento multi-paso orientado a tareas de planificacion clasica.
- Generacion de texto general heredada del modelo base Llama 3.1 8B.
- Soporte de tool calling y function calling: no confirmado especificamente en este ajuste, aunque el modelo base lo soporta.
- Capacidades multilingues: no disponibles; el ajuste probablemente este centrado en ingles, pero no se confirma.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de dominios PDDL a partir de especificaciones en lenguaje natural: el modelo recibe una descripcion textual del entorno y produce el fichero de dominio con predicados y acciones, util para prototipar rapidamente modelos de planificacion.
- Generacion de problemas PDDL para benchmarking: permite crear instancias de prueba a partir de descripciones de escenarios, acelerando la construccion de conjuntos de evaluacion para planificadores.
- Ensenanza de planificacion automatica: las cadenas de razonamiento detalladas sirven como material didactico para explicar como se estructura un dominio y un problema PDDL.
- Integracion en pipelines de investigacion en IA simbolica: el modelo puede actuar como traductor lenguaje natural a PDDL dentro de un sistema mayor que invoque un planificador externo (por ejemplo, Fast Downward) y valide la salida.
- Asistencia a desarrolladores de sistemas de planificacion: genera borradores de dominios que el ingeniero revisa y corrige, reduciendo el tiempo de escritura manual de PDDL.
- Generacion de datos sinteticos para entrenar otros modelos: las salidas CoT + PDDL pueden emplearse como corpus de entrenamiento o de evaluacion en tareas de traduccion a lenguajes formales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 20-24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB de pesos; en 4 bits, en torno a 4,5-5 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues concurrentes con contexto largo; RTX 4090 (24 GB) para FP16 en un solo usuario.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM; llama.cpp u Ollama requeririan conversion a GGUF, no publicada en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cosmicishan/Llama-3.1-8B-PDDL-CoT-Detailed | 8,03 B | 128.000 (heredado) | PDDL + CoT | Llama 3.1 | Gated en HF |
| cosmicishan/Llama-3.1-8B-PDDL-CoT-SFT | 8,03 B | 128.000 (heredado) | PDDL + CoT | Llama 3.1 | HF |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Proposito general | Llama 3.1 | HF |
| Mistral-7B-Instruct | 7,24 B | 32.000 | Proposito general | Apache 2.0 | HF |

La comparativa se limita a datos estructurales; no hay benchmarks publicados para este ajuste que permitan comparar calidad en generacion de PDDL frente a los modelos anteriores.

## Limitaciones y advertencias

- Riesgo de alucinacion: puede generar PDDL sintacticamente plausible pero semanticamente incorrecto (predicados no declarados, precondiciones imposibles); se recomienda validacion con un parser o planificador.
- Sesgos: al derivar de Llama 3.1, hereda los sesgos del modelo base; no hay evaluacion especifica publicada.
- Limitaciones de idioma: no se confirma el soporte multilingue del ajuste; probablemente este entrenado principalmente en ingles.
- Licencia Llama 3.1: el uso comercial esta sujeto a la politica de uso aceptable de Meta y a requisitos de atribucion; conviene revisar las condiciones antes de desplegar.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de descargas en CI/CD.
- Madurez: con 2 descargas y sin model card detallada, no hay evidencia de validacion externa; no se recomienda para produccion sin evaluacion propia.
- Contexto: aunque el modelo base soporta 128.000 tokens, no se confirma que el ajuste mantenga ese rendimiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/Llama-3.1-8B-PDDL-CoT-Detailed
- Modelo base del ajuste: https://huggingface.co/cosmicishan/Llama-3.1-8B-PDDL-CoT-SFT
- Modelo original Llama 3.1 8B: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
