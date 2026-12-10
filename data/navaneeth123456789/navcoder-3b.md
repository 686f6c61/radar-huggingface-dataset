# Navaneeth123456789/NavCoder-3B

## Resumen

NavCoder-3B es un ajuste fino del modelo Qwen2.5-Coder-3B-Instruct orientado a la generacion de codigo, publicado por el usuario Navaneeth123456789 en Hugging Face. Se trata de un modelo de 3.085.938.688 parametros (aproximadamente 3,09 mil millones) que parte de los pesos base en FP16 originales de Qwen y aplica un adaptador rsLoRA de rango 16 sobre todas las capas lineales, fusionado de forma lossless en un checkpoint FP16 independiente de unos 6,2 GB.

El problema que aborda es la mejora del rendimiento en tareas de programacion de dificultad media y alta mediante un ajuste fino supervisado sobre problemas verificados con pytest. Segun la model card, el modelo supera a su base en HumanEval greedy con un incremento de +3,05 puntos porcentuales (8 victorias frente a 3 regresiones en 164 tareas) y alcanza un 85,4% de Pass@1 en HumanEval y un 81,1% en HumanEval+.

Es relevante para desarrolladores que necesitan un modelo compacto de codigo que quepa en GPU de consumo, con licencia de investigacion Qwen y compatible con el ecosistema transformers y text-generation-inference. Al estar construido sobre Qwen2.5-Coder, hereda su tokenizador, su plantilla de chat y su soporte de tool calling, aunque no se documentan capacidades adicionales especificas del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | no se publican GGUF ni cuantizaciones oficiales; el repo contiene pesos FP16 |
| Idiomas soportados | no disponibles |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 3,09 mil millones de parametros, inicializado desde Qwen2.5-Coder-3B-Instruct. El ajuste se realizo con rsLoRA de rango 16, alpha 32 y modulos objetivo "all-linear", sobre los pesos base en FP16 nativo y con pesos maestros del adaptador en FP32, sin cuantizacion de 4 bits durante el entrenamiento. Posteriormente el adaptador se fusiono de forma lossless en un checkpoint FP16 independiente de aproximadamente 6,2 GB.

El dataset de entrenamiento consta de 2.500 ejemplos de dificultad media y alta verificados con pytest, curados a partir de KodCode/KodCode-V1-SFT-4o con filtrado de stubs. Se aplico enmascaramiento de perdida solo en la completacion (completion-only loss), optimizador con programacion coseno y tasa de aprendizaje 2e-5. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis en problemas de dificultad media y alta verificados mediante tests.
- Razonamiento sobre enunciados de programacion y produccion de soluciones completas a partir de una especificacion.
- Conversacion multi-turno mediante la plantilla de chat heredada de Qwen2.5-Coder-Instruct.
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-Coder-3B-Instruct (no se detalla en la model card del ajuste).
- Capacidades multilingues: no documentadas en la informacion disponible.
- Modo thinking, vision o audio: no disponibles.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del repo.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar funciones y generar implementaciones a partir de descripciones en lenguaje natural, aprovechando su entrenamiento sobre problemas verificados con pytest para reducir errores sintacticos y logicos en el codigo generado.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede producir casos de prueba en el estilo de pytest, alineado con el formato del dataset de entrenamiento (problemas verificados con pytest).
- Resolucion de ejercicios de algoritmia: adecuado para plataformas de practica y formacion tecnica, donde su rendimiento en HumanEval (85,4%) y MBPP (80,2%) lo hace competitivo en tareas de dificultad media.
- Automatizacion de pipelines de CI/CD: integrable via text-generation-inference o transformers para generar parches y snippets que luego se validan con la suite de tests del proyecto.
- Prototipado rapido en entornos con recursos limitados: al ocupar unos 6,2 GB en FP16, puede desplegarse en GPU de consumo para generar codigo en local sin depender de APIs externas.
- Educacion y tutoria de programacion: puede explicar y generar soluciones paso a paso en conversaciones multi-turno gracias a la plantilla de chat heredada del modelo base.
- Generacion de codigo en C++ moderno y otros lenguajes: la model card incluye un ejemplo de implementacion de una cache LRU en C++20, lo que sugiere cobertura de lenguajes mas alla de Python.

## Benchmarks y rendimiento

Resultados publicados en la model card (EvalPlus v0.2.0, greedy, Pass@1):

| Benchmark | NavCoder-3B v1 |
|---|---|
| HumanEval | 85,4% |
| HumanEval+ | 81,1% |
| MBPP | 80,2% |
| MBPP+ | 68,3% |

Comparacion directa en HumanEval greedy (164 tareas) frente a Qwen2.5-Coder-3B-Instruct Base: +3,05% de mejora, con 8 victorias y 3 regresiones. No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 6,5-7 GB considerando pesos (6,2 GB) y overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB (no se publican pesos cuantizados oficiales, requeriria conversion propia).
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2-2,5 GB (conversion propia, no oficial).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti para inferencia en FP16 en local.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF propios (no se ofrecen en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NavCoder-3B v1 | 3,09B | no disponible | 85,4% | qwen-research | Hugging Face |
| Qwen2.5-Coder-3B-Instruct (base) | 3,09B | no disponible | ~82,3% (inferido del +3,05% declarado) | qwen-research | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 128K (segun documentacion de Qwen) | no disponible en esta ficha | Apache 2.0 (segun Qwen) | Hugging Face |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16K (segun documentacion de DeepSeek) | no disponible en esta ficha | DeepSeek License | Hugging Face |

Los datos de contexto y licencia de los modelos comparables provienen de su documentacion publica y no de la informacion proporcionada en esta busqueda; conviene verificarlos en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial segun los terminos de Qwen2.5-Coder-3B-Instruct; es necesario revisar el archivo LICENSE enlazado antes de cualquier despliegue en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base, puede reproducir sesgos presentes en los datos de Qwen y en KodCode.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes, imports erroneos o soluciones que compilan pero no pasan los tests; se recomienda validacion automatica.
- Limitaciones de contexto e idioma: no se documentan en la model card; el rendimiento fuera de Python y de los lenguajes cubiertos por el dataset de ajuste puede degradarse.
- El ajuste se realizo sobre solo 2.500 ejemplos, lo que limita la generalizacion a dominios muy alejados de los problemas de KodCode.
- No se ofrecen pesos cuantizados oficiales (GGUF, AWQ, GPTQ); cualquier cuantizacion debe generarse y validarse por el usuario.
- Modelo con muy baja adopcion (96 descargas, 1 like en el momento de la consulta) y sin publicacion externa ni revision por pares; tratar los benchmarks como resultados autoinformados por el autor.
- No se documenta el comportamiento en tool calling ni en agentes multi-paso especifico para este ajuste; conviene validarlo antes de usarlo en pipelines agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navaneeth123456789/NavCoder-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Dataset de origen (KodCode): https://huggingface.co/datasets/KodCode/KodCode-V1-SFT-4o
- Herramienta de evaluacion EvalPlus: https://github.com/evalplus/evalplus
