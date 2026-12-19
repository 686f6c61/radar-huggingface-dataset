# flintglass/PrismPytest-4B-GGUF

## Resumen

PrismPytest-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo ajustado PrismPytest-4B, desarrollado por el usuario flintglass. Se trata de un modelo derivado de Qwen/Qwen3.5-4B (4B parametros densos) especializado en la generacion de tests unitarios de Python con pytest, con un enfoque explicito en verificacion por ejecucion real y en la capacidad de detectar mutantes (codigo con bugs introducidos).

El modelo resuelve un problema concreto: los LLM generalistas producen tests de pytest que a menudo no pasan contra la implementacion de referencia o que no detectan errores introducidos deliberadamente. PrismPytest-4B se entrena sobre el corpus sintetico flintglass/PrismPytest-Hard-Corpus y se evalua ejecutando cada test generado con pytest real contra una solucion correcta y tres mutantes con bugs ocultos.

Es relevante porque demuestra que un modelo de 4B parametros, cuantizado a Q4_K_M (2,55 GB), puede superar a modelos frontera de 27B-120B en esta tarea especifica: alcanza un 24,20% de All-Pass@1 frente al 19,80% de DeepSeek-V3.2 o el 27,00% de GPT-OSS-120B, con una tasa de generacion de pytest valido del 94,40% frente al 5,00% del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, una arquitectura transformer densa de aproximadamente 4,2B parametros. La distribucion publicada es un build GGUF Q4_K_M standalone, fusionado (merged), con un tamano de 2,55 GB, pensado para ejecucion local con llama.cpp y Ollama.

El entrenamiento se realizo estrictamente sobre el dataset flintglass/PrismPytest-Hard-Corpus, con dominios disjuntos no vistos en el conjunto de evaluacion hard_test y seleccion de checkpoint basada unicamente en validacion. La innovacion tecnica principal no esta en la arquitectura, sino en la metodologia de evaluacion y verificacion: cada test generado (test_solution.py) se ejecuta cuatro veces con pytest real (una contra la solucion verdadera y tres contra mutantes con bugs ocultos), a temperatura 0.0 y en modo 1-shot sin feedback. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de tests unitarios de Python con pytest.
- Generacion de codigo Python en general, heredada del modelo base Qwen3.5-4B.
- Razonamiento sobre especificaciones de funciones para disenar casos de prueba.
- Deteccion implicita de bugs: los tests generados matan mutantes con una tasa del 30,93%.
- Produccion de pytest sintacticamente valido en el 94,40% de los casos.
- Modo conversacional (tag conversational en el Hub).
- Compatible con endpoints (endpoints_compatible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (tag language: en).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion automatica de tests en pipelines de CI/CD: el modelo produce archivos test_solution.py que se ejecutan directamente con pytest, con un 94,40% de validez sintactica, lo que permite integrarlo como paso previo a la ejecucion real de la suite.
- Refuerzo de cobertura en repositorios legados: dado un modulo Python sin tests, el modelo genera casos que pasan contra la implementacion de referencia (34,80% de tasa) y que matan mutantes (30,93%), util para identificar zonas fragiles del codigo.
- Mutation testing asistido: el modelo puede generar tests disenados para detectar mutaciones concretas, lo que lo hace adecuado como generador de candidatos en herramientas de mutation testing como mutmut o cosmic-ray.
- Ejecucion local en portatiles o estaciones de trabajo sin GPU dedicada: con 2,55 GB en Q4_K_M y soporte Ollama, se puede desplegar en CPU para tareas de generacion de tests en entornos de desarrollo individual.
- Asistente de TDD en el IDE: integrado via Ollama o llama.cpp, el modelo sugiere tests a partir de la firma de la funcion y su docstring, con un coste de generacion reducido (766,5 tokens de media frente a 1393,7 del modelo base).
- Evaluacion comparativa de modelos para tareas de testing: sirve como referencia open source y Apache-2.0 para equipos que necesitan un baseline reproducible en generacion de tests verificados por ejecucion.
- Generacion de casos de prueba para funciones de dominio acotado: aunque el corpus de entrenamiento es sintetico, el modelo generaliza a dominios no vistos en hard_test, por lo que es aplicable a modulos nuevos siempre que se validen los tests generados contra la implementacion real.

## Benchmarks y rendimiento

Resultados del benchmark live pytest + 3-mutant-killing (hard_test, n = 500 modulos, 2.000 ejecuciones reales de pytest, temperatura 0.0, 1-shot):

| Modelo | All-Pass@1 (Ref + 3/3 mutantes) | Pasa referencia | Tasa de mutantes matados | pytest valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismPytest-4B (Q4_K_M) | 24,20% | 34,80% | 30,93% | 94,40% | 766,5 |
| Qwen/Qwen3.5-4B (base) | 0,60% | 0,80% | 0,73% | 5,00% | 1393,7 |
| Gemma-4-31B-IT (zero-shot) | 67,20% | 72,60% | 70,80% | 97,40% | 1335,3 |
| Qwen3.8-27B (zero-shot) | 43,80% | 47,60% | 46,33% | 92,40% | 2711,6 |
| Qwen3.6-35B-A3B (zero-shot) | 29,80% | 32,20% | 31,33% | 82,40% | 3121,3 |
| GPT-OSS-120B (zero-shot) | 27,00% | 32,40% | 30,60% | 94,60% | 1129,8 |
| DeepSeek-V3.2 (zero-shot) | 19,80% | 21,40% | 20,87% | 97,20% | 2177,8 |

Mejora del ajuste respecto al modelo base Qwen3.5-4B: +23,60 puntos en All-Pass@1 (0,60% a 24,20%), +34,00 puntos en tasa de paso de la referencia (0,80% a 34,80%), +30,20 puntos en tasa de mutantes matados (0,73% a 30,93%), y una reduccion del 45,0% en tokens generados (1393,7 a 766,5).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB solo para los pesos en Q4_K_M; con overhead de contexto y KV cache, entre 3 y 4 GB para ventanas de contexto moderadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3050, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque el modelo esta dimensionado para hardware de gama baja.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas (GTX 1650 4GB, RTX 3050, RTX 4060, etc.).
- Cabe en CPU: si, con llama.cpp u Ollama; el modelo es lo bastante pequeno para inferencia en CPU con latencia aceptable.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/flintglass/PrismPytest-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. vLLM y TGI no estan confirmados en la informacion disponible para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El dato de 766,5 tokens medios de salida por generacion sirve como referencia de coste por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 | Licencia | Formato |
|---|---|---|---|---|---|
| PrismPytest-4B-GGUF | 4,2B denso | no disponible | 24,20% | Apache-2.0 | GGUF Q4_K_M |
| Qwen/Qwen3.5-4B (base) | 4,2B denso | no disponible | 0,60% | no disponible | safetensors |
| Qwen3.8-27B | 27B | no disponible | 43,80% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 67,20% | no disponible | no disponible |
| GPT-OSS-120B | 120B (MoE) | no disponible | 27,00% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 19,80% | no disponible | no disponible |

PrismPytest-4B-GGUF supera a modelos frontera de 27B-120B en All-Pass@1 (24,20% frente a 19,80%-27,00%) salvo a Gemma-4-31B-IT (67,20%) y Qwen3.8-27B (43,80%), que siguen siendo superiores en la tarea. La ventaja del modelo es el ratio rendimiento/tamano: con 4,2B parametros y 2,55 GB en disco iguala o supera a modelos 30 veces mayores en esta tarea concreta.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: no hay soporte declarado para castellano ni otros idiomas.
- Corpus de entrenamiento sintetico: aunque hard_test cubre dominios no vistos y mutantes ocultos, el autor recomienda validar en repositorios multi-archivo y pipelines de CI propios antes de usar en produccion.
- Tasa de exito absoluta moderada: el 24,20% de All-Pass@1 implica que aproximadamente 3 de cada 4 tests generados no pasan todas las comprobaciones (referencia + 3 mutantes), por lo que el modelo no sustituye a un ingeniero de pruebas.
- Riesgo de alucinacion en APIs y firmas: al ser un modelo de 4B, puede inventar imports, fixtures o aserciones incorrectas; la validacion por ejecucion real es imprescindible.
- Longitud de contexto no documentada: no se puede garantizar el manejo de modulos Python extensos o repositorios completos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen/Qwen3.5-4B, no disponible en la informacion proporcionada.
- Sin datos de benchmarks generales (MMLU, HumanEval, GSM8K): el unico benchmark publicado es el especifico de generacion de tests pytest.
- Modelo recien publicado (0 descargas, 0 likes en el momento de la consulta): no hay evidencia de comunidad ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismPytest-4B-GGUF
- Modelo base sin cuantizar: https://huggingface.co/flintglass/PrismPytest-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPytest-Hard-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
