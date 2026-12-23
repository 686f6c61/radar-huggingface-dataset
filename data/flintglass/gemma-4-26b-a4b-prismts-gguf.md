# flintglass/Gemma-4-26B-A4B-PrismTS-GGUF

## Resumen

Gemma-4-26B-A4B-PrismTS-GGUF es un ajuste fino (fine-tuning) del modelo base google/gemma-4-26b-a4b-it, especializado en generacion de codigo TypeScript 5.7 estricto y Node.js 22. Lo publica el usuario flintglass y se distribuye en formato GGUF cuantizado Q4_K_M, listo para su uso con llama.cpp y Ollama. El modelo conserva la arquitectura MoE del base, con 25.233.142.046 parametros totales y 4.000 millones de parametros activos por token (configuracion 26B-A4B).

El ajuste se ha realizado sobre el corpus sintetico flintglass/PrismTS-Hard-Corpus, con tareas de modulo unico verificadas mediante tsc --strict --noUncheckedIndexedAccess y node --test. Segun la model card, el ajuste mejora el rendimiento del base en un 18,40% absoluto en la tarea All-StrictTS Pass@1 (de 42,40% a 60,80%) y reduce el consumo medio de tokens en un 40,8%, lo que lo hace relevante para pipelines de generacion de codigo TypeScript en entornos de produccion con requisitos estrictos de tipado.

La licencia es Apache-2.0 y el modelo esta orientado exclusivamente al idioma ingles. El repositorio ocupa 16,8 GB e incluye unicamente la variante Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base google/gemma-4-26b-a4b-it |
| Parametros totales | 25.233.142.046 |
| Parametros activos | 4.000 millones (configuracion 26B-A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26b-a4b-it, un transformer de tipo mezcla de expertos (MoE) con 25.233 millones de parametros totales y 4.000 millones activos por token. El ajuste fino se ha realizado sobre el dataset flintglass/PrismTS-Hard-Corpus, compuesto por tareas sinteticas de TypeScript 5.7 estricto de modulo unico, verificadas automaticamente con tsc 5.7.2 (flags strict, noUncheckedIndexedAccess, noImplicitOverride, sin any ni @ts-ignore) y con node v22.12.0 --test. La model card indica que el checkpoint se selecciono estrictamente sobre validacion (n=300, epoca 1) y que la evaluacion se realizo con n=500 tareas, con tests unitarios visibles y ocultos adversariales.

La model card advierte explicitamente que el entrenamiento y la evaluacion se basan en distribuciones sinteticas de modulo unico, y que las aplicaciones web de produccion reales pueden incluir frameworks externos, APIs del DOM y monorepos multi-paquete, por lo que la transferencia a esos escenarios no esta garantizada. No se detalla el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo TypeScript 5.7 estricto con verificacion de tipos (tsc --strict, noUncheckedIndexedAccess, noImplicitOverride).
- Generacion de codigo Node.js 22 con tests unitarios ejecutables via node --test.
- Razonamiento sobre tareas de programacion de modulo unico con verificacion de ejecucion.
- Capacidad conversacional (etiqueta conversational en los metadatos del Hub).
- Soporte multilingue limitado al ingles.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de codigo TypeScript en produccion: el modelo puede integrarse en pipelines de CI/CD para generar modulos con tipado estricto que pasen tsc --strict, reduciendo el consumo de tokens en un 40,8% respecto al base y evitando revisiones manuales de tipos.
- Generacion automatica de tests unitarios Node.js: el modelo produce pruebas ejecutables con node --test, util para cubrir modulos existentes con tests visibles y adversariales.
- Refactorizacion de codigo JavaScript a TypeScript estricto: dado un modulo con tipos implicitos o any, el modelo puede reescribirlo eliminando any y @ts-ignore, cumpliendo con noUncheckedIndexedAccess.
- Asistente de codigo en IDE con Ollama: mediante ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismTS-GGUF:Q4_K_M el modelo puede servir como asistente local de autocompletado y correccion de tipos sin depender de APIs externas.
- Revision de codigo en pull requests: el modelo puede generar parches que corrijan errores de tipado detectados por tsc en pipelines de integracion continua.
- Prototipado rapido de modulos Node.js: para equipos que trabajan con TypeScript estricto, el modelo permite generar esqueletos de modulos con firmas de tipos correctas antes de implementar la logica de negocio.
- Migracion de librerias en monorepos pequenos: aunque la model card advierte sobre limitaciones en monorepos, el modelo puede asistir en la actualizacion de firmas de tipos en paquetes individuales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark oficial hard_test (n=500), evaluado con tsc 5.7.2 --strict y node v22.12.0 --test:

| Modelo | All-StrictTS Pass@1 | tsc --strict | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismTS (Trained, Ep 1) | 60,80% | 75,0% | 72,6% | 61,8% | 967,1 |
| google/gemma-4-26b-a4b-it (Zero-Shot Base) | 42,40% | 51,0% | 49,6% | 43,6% | 1634,9 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 59,20% | 70,6% | 69,2% | 61,4% | 1231,1 |
| GPT-OSS-120B (Frontier Zero-Shot) | 53,60% | 65,2% | 63,8% | 55,2% | 2431,1 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 46,80% | 64,0% | 58,4% | 49,0% | 1129,4 |
| Qwen3.8-27B (Frontier Zero-Shot) | 43,80% | 55,4% | 51,0% | 45,2% | 1372,5 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 24,80% | 43,0% | 37,4% | 31,6% | 1559,1 |

Ganancia neta frente al base identico: 42,40% a 60,80% (+18,40 puntos). Eficiencia de tokens frente al base: 1634,9 a 967,1 (-40,8%).

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 14-16 GB, segun el tamano del repo (16,8 GB) y los 25.233 millones de parametros totales.
- GPU recomendadas: A100 40GB o H100 para despliegue en servidor con mayor throughput; RTX 4090 (24 GB) para inferencia local en Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (RTX 4090, RTX 4080 Super, RTX 3090). En tarjetas de 12 GB seria necesario cuantizaciones mas agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp, Ollama (ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismTS-GGUF:Q4_K_M), vLLM y TGI si soportan GGUF, aunque la model card solo documenta llama.cpp y Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-StrictTS Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismTS-GGUF | 25.233 M totales / 4.000 M activos | no disponible | 60,80% | Apache-2.0 | Hugging Face (GGUF Q4_K_M) |
| google/gemma-4-26b-a4b-it | 25.233 M totales / 4.000 M activos | no disponible | 42,40% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | no disponible | no disponible | 59,20% | Apache-2.0 | Hugging Face |
| GPT-OSS-120B | 120.000 M (aprox.) | no disponible | 53,60% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 46,80% | no disponible | no disponible |

La comparativa se limita al benchmark publicado en la model card; no se dispone de datos de contexto, licencia ni disponibilidad para todos los modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo en ingles y sobre codigo sintetico, puede presentar sesgos hacia patrones de TypeScript especificos del corpus.
- Riesgo de alucinacion: el modelo puede generar codigo que no compile o que pase tsc pero falle en tests ocultos; la evaluacion muestra un 61,8% de Hidden Pass, por lo que aproximadamente 4 de cada 10 tareas fallan en tests adversariales.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada. El entrenamiento se limita a modulos de TypeScript de modulo unico, sin frameworks externos, APIs del DOM ni monorepos multi-paquete.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-26b-a4b-it tiene su propia licencia (no verificada en esta ficha) que puede imponer condiciones adicionales.
- Caveats para produccion: la model card advierte que la evaluacion es sintetica y que aplicaciones web reales pueden no estar cubiertas; el repo solo publica Q4_K_M, lo que limita la precision en escenarios que requieran mayor fidelidad numerica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTS-GGUF
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-4-26b-a4b-it
- Modelo sin cuantizar (referenciado): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTS
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
