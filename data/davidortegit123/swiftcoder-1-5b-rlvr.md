# DavidOrtegit123/SwiftCoder-1.5B-RLVR

## Resumen

SwiftCoder-1.5B-RLVR es un modelo de generacion de codigo en Swift de 1.543.714.304 parametros (aproximadamente 1,54B), desarrollado por DavidOrtegit123 como un fine-tuning de Qwen/Qwen2.5-Coder-1.5B-Instruct. Su objetivo es especializar un modelo base generalista de codigo en la generacion de codigo Swift verificado por compilador, un nicho con poca cobertura en los modelos open source habituales.

El entrenamiento combina tres etapas: SFT hibrido verificado por compilador (80/20 entre corpus open source y datos generados), GRPO con el compilador Swift 6.4.3 en el bucle (RLVR, aprendizaje por refuerzo con recompensa verificable) y un Model Soup que mezcla los pesos de SFT y GRPO con un peso alfa de 0,30. Forma parte de la familia SwiftCoder-RLVR junto a una variante de 0,5B.

Es relevante porque demuestra que un modelo de 1,5B puede superar en tareas de generacion de Swift a modelos de 3B, 4B e incluso 7B en benchmarks publicos, aunque el propio autor advierte de solapamientos entre los datos de entrenamiento y los benchmarks, por lo que las cifras deben interpretarse como mediciones historicas y no como ganancias en tareas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base Qwen2.5-Coder-1.5B-Instruct admite cuantizacion estandar de la familia Qwen2, pero el autor no publica variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | other / mixed-sources-see-model-card (licencia mixta, ver model card) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de 1,54B parametros. Sobre esa base se aplican tres etapas de entrenamiento. Primero, un SFT hibrido verificado por compilador con 5.367 problemas de entrenamiento, 237 de validacion y 1.184 problemas para RLVR; aproximadamente el 80% del corpus proviene de fuentes open source (OpenCoder-LLM/opc-sft-stage1/2, Magicoder-OSS/Evol-Instruct, Evol-Instruct-Code-80k, mbpp-swift) filtradas para eliminar imports exclusivos de Apple. El 20% restante corresponde a datos generados y verificados con el compilador Swift 6.4.

La segunda etapa es GRPO (Group Relative Policy Optimization) con el compilador Swift 6.4.3 en el bucle, es decir, RLVR con recompensa verificable: 100 pasos y 4.000 rollouts con una particion estratificada 40/60. La tercera etapa es un Model Soup que combina los pesos de SFT y GRPO con la formula 0,70 * SFT + 0,30 * GRPO (alfa = 0,30). El autor realizo un barrido de alfa (0,20, 0,30, 0,35 y 0,50) y selecciono 0,30 por su rendimiento en SwiftEval-25 y HumanEval-Swift, lo que introduce un sesgo optimista en la fila publicada.

## Capacidades

- Generacion de codigo Swift: el modelo esta especializado en escribir codigo Swift compilable, con verificacion mediante compilador durante el entrenamiento.
- Razonamiento y resolucion de problemas de programacion: entrenado con GRPO sobre recompensas verificables de compilacion y paso de tests.
- Generacion de texto conversacional: hereda el formato instruct de Qwen2.5-Coder-1.5B-Instruct.
- Soporte multilingue limitado: solo ingles declarado en la model card.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- No se documenta vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Generacion de codigo Swift en editores y asistentes: el modelo puede completar funciones y resolver problemas de programacion en Swift con un indice de compilacion del 82,3% en HumanEval-Swift, lo que reduce la necesidad de correcciones manuales en el flujo de desarrollo.
- Migracion de codigo a Swift: al estar entrenado con corpus Swift verificados, es adecuado para traducir fragmentos de otros lenguajes o pseudocodigo a Swift compilable en tareas de migracion de proyectos a plataformas Apple.
- Educacion y tutoria de programacion: su tamano de 1,54B permite desplegarlo en hardware modesto para generar ejemplos y ejercicios de Swift en entornos docentes, con la ventaja de que el codigo generado compila en la mayoria de casos.
- Prototipado rapido de utilidades Swift: para scripts y utilidades de linea de comandos o pequenos modulos, el modelo puede generar esqueletos de codigo que compilan, acelerando el arranque de proyectos.
- Evaluacion de pipelines de RLVR: el modelo y su metodologia (SFT + GRPO con compilador en el bucle + Model Soup) sirven como referencia reproducible para investigadores que quieran aplicar aprendizaje por refuerzo con recompensas verificables a dominios de codigo.
- Generacion de tests unitarios en Swift: el modelo puede producir casos de prueba para funciones existentes, aprovechando su entrenamiento con problemas verificados por compilador y ejecucion.
- Despliegue en entornos con recursos limitados: con 1,54B parametros, puede ejecutarse en GPU de consumo para tareas de autocompletado de codigo Swift en local, sin depender de APIs externas.

## Benchmarks y rendimiento

Mediciones historicas del autor sobre Swift 6.4.3, prompting zero-shot, en Google Colab con el runner Linux-local de eval/sandbox.py. Las diferencias entre parentesis son diferencias historicas sobre el conjunto completo respecto al modelo base y no estiman mejora en tareas no vistas. HumanEval-Swift solapa con los datos de entrenamiento v3 (38 de 158 tareas con coincidencia directa, hasta 84 contando variantes modificadas).

| Modelo / Etapa | Parametros | SwiftEval-25 pass@1 | SwiftEval-25 pass@5 | SwiftEval-25 compile | HumanEval-Swift pass@1 | HumanEval-Swift compile |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | 7,2% | — | 7,2% | 40,5% | 69,6% |
| + Full bf16 SFT (5.367 verificados, ep 2) | 1,5B | 17,6% (+10,4) | 28,0% | 28,8% (+21,6) | 48,7% (+8,2) | 82,3% (+12,7) |
| + 40/60 Stratified GRPO (100 pasos, 4.000 rollouts) | 1,5B | 17,6% (+10,4) | 32,0% | 29,6% (+22,4) | 50,0% (+9,5) | 80,4% (+10,8) |
| + Soup(SFT, GRPO, alfa=0,20) | 1,5B | 17,6% (+10,4) | 28,0% | 27,2% (+20,0) | 51,9% (+11,4) | 81,0% (+11,4) |
| + Soup(SFT, GRPO, alfa=0,30) (este repo) | 1,5B | 17,6% (+10,4) | 20,0% | 29,6% (+22,4) | 55,1% (+14,6) | 82,3% (+12,7) |
| + Soup(SFT, GRPO, alfa=0,35) (alternativa balanceada) | 1,5B | 17,6% (+10,4) | 28,0% | 31,2% (+24,0) | 54,4% (+13,9) | 82,9% (+13,3) |
| + Soup(SFT, GRPO, alfa=0,50) | 1,5B | 16,0% (+8,8) | 20,0% | 30,4% (+23,2) | 51,9% (+11,4) | 77,2% (+7,6) |
| SwiftCoder-0.5B-RLVR (hermana) | 0,5B | 15,2% | 32,0% | 31,2% | 41,8% | 75,9% |
| Qwen/Qwen3-1.7B (off) | 1,7B | 11,2% | — | 15,2% | 40,5% | 67,7% |
| codellama/CodeLlama-7b-Instruct-hf | 7B (4,6x) | 17,6% | 24,0% | 24,8% | 25,9% | 60,1% |
| Qwen/Qwen3-4B (off) | 4B (2,6x) | 20,0% | 24,0% | 24,0% | 55,1% | 79,7% |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B (2x) | 22,4% | 32,0% | 27,2% | 62,7% | 81,0% |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B (4,6x) | 35,2% | 52,0% | 40,0% | 74,1% | 93,0% |

Nota del autor: la fila alfa=0,30 fue seleccionada por barrido de pesos de mezcla, por lo que es optimista frente a las demas. El checkpoint paso 87 de 158 tareas (55,1%) en HumanEval-Swift; 63 de 120 (52,5%) tras excluir coincidencias directas y 44 de 74 (59,5%) tras excluir tambien variantes modificadas. No hay resultados de MMLU, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general de la familia Qwen2.5-Coder-1.5B, en bf16 los pesos ocupan aproximadamente 3,1 GB (tamano del repo), por lo que la inferencia en bf16 requiere del orden de 4-6 GB de VRAM contando cache KV; en cuantizacion de 4 bits el requisito baja a unos 1-2 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es desplegable en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, y en GPU de datacenter como A100 o H100 sin necesidad de paralelismo.
- Cabe en GPU de consumo: si, por el tamano de 1,54B parametros, aunque el autor no documenta pruebas especificas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y en general cualquier runtime compatible con Qwen2 y safetensors. No se documentan instrucciones para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval-Swift pass@1 | SwiftEval-25 pass@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| SwiftCoder-1.5B-RLVR | 1,54B | No disponible | 55,1% | 17,6% | other (mixta) | Hugging Face |
| SwiftCoder-0.5B-RLVR | 0,5B | No disponible | 41,8% | 15,2% | other (mixta) | Hugging Face |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | No disponible | 62,7% | 22,4% | Apache 2.0 (Qwen) | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | No disponible | 74,1% | 35,2% | Apache 2.0 (Qwen) | Hugging Face |
| Qwen/Qwen3-4B | 4B | No disponible | 55,1% | 20,0% | Apache 2.0 (Qwen) | Hugging Face |
| codellama/CodeLlama-7b-Instruct-hf | 7B | No disponible | 25,9% | 17,6% | Llama 2 (uso comercial con condiciones) | Hugging Face |

El modelo de 1,54B iguala a Qwen3-4B en HumanEval-Swift pass@1 (55,1%) y supera a CodeLlama-7B en ese mismo benchmark, pero queda por debajo de Qwen2.5-Coder-3B (62,7%) y Qwen2.5-Coder-7B (74,1%). En SwiftEval-25, el modelo de 1,54B (17,6%) queda por debajo de Qwen2.5-Coder-3B (22,4%) y 7B (35,2%), aunque supera a Qwen3-1.7B (11,2%) y CodeLlama-7B (17,6%). Las cifras de HumanEval-Swift estan afectadas por solapamiento con datos de entrenamiento, por lo que la comparacion debe tomarse con cautela.

## Limitaciones y advertencias

- Solapamiento con benchmarks: el autor reconoce que el 24% de las tareas de HumanEval-Swift (38 de 158) coinciden directamente con los datos de entrenamiento v3, y hasta el 53% (84 de 158) contando variantes modificadas. Las puntuaciones publicadas no establecen mejora en tareas no vistas.
- Seleccion optimista de hiperparametros: el peso alfa=0,30 del Model Soup se eligio evaluando candidatos sobre SwiftEval y HumanEval pass@1, por lo que la fila publicada es optimista frente a las alternativas.
- Mediciones historicas: las cifras se obtuvieron con un runner Linux-local en Google Colab sin aislamiento de red ni raiz de solo lectura, a diferencia del sandbox Docker completo.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: como todo modelo de codigo, puede generar APIs o funciones inexistentes; el entrenamiento con compilador reduce pero no elimina este riesgo, y el autor no publica tasas de alucinacion.
- Limitacion de idioma: solo ingles declarado; no hay soporte documentado de otros idiomas naturales.
- Restricciones de licencia: licencia "other" con nombre "mixed-sources-see-model-card"; el uso comercial depende de las licencias de las fuentes de datos mezcladas, detalladas en la seccion de fuentes y licencias de la model card. No es una licencia permisiva estandar como Apache 2.0.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar tareas de contexto largo.
- Cobertura de benchmarks limitada: solo se publican resultados en SwiftEval-25 y HumanEval-Swift; no hay datos de MMLU, GSM8K ni otros benchmarks generalistas.
- Modelo pequeno: con 1,54B parametros, el rendimiento en tareas complejas de razonamiento o generacion de codigo extenso queda por debajo de modelos de 3B y 7B, como muestran los propios datos del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidOrtegit123/SwiftCoder-1.5B-RLVR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo hermano SwiftCoder-0.5B-RLVR: https://huggingface.co/DavidOrtegit123/SwiftCoder-0.5B-RLVR
- Seccion de fuentes y licencias de la model card: https://huggingface.co/DavidOrtegit123/SwiftCoder-1.5B-RLVR#data-sources-and-licenses
- Apendice de auditoria de solapamiento con HumanEval-Swift: https://huggingface.co/DavidOrtegit123/SwiftCoder-1.5B-RLVR#appendix-humaneval-swift-overlap-audit
