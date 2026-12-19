# flintglass/Gemma-4-E4B-PrismOPA

## Resumen

Gemma-4-E4B-PrismOPA es un ajuste fino mediante LoRA (PEFT) del modelo base `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass, especializado en la generacion de politicas Rego v1 para Open Policy Agent (OPA). El modelo resuelve el problema de producir politicas de seguridad y control de acceso sintacticamente validas y semanticamente correctas: el modelo base apenas supera el 0,8 % de exito en ejecucion real, mientras que este especialista alcanza el 84,20 % en la evaluacion publicada por el autor.

La relevancia del modelo radica en que demuestra que un ajuste fino compacto (el autor indica 4,5B parametros efectivos en formato denso) puede superar en una tarea vertical a modelos frontera de decenas de miles de millones de parametros, como Gemma-4-31B-IT o DeepSeek-V3.2, que en modo zero-shot se quedan en el 50,6 % y el 34,6 % respectivamente. Todo el entrenamiento se realizo con datos de procedencia Apache-2.0 y el resultado se distribuye como adaptador LoRA sobre el modelo base, con una variante GGUF publicada aparte para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre `google/gemma-4-e4b-it` |
| Parametros totales | 4,5B efectivos en formato denso (segun el autor); parametros del adaptador LoRA no disponibles |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4,94 GB) en la variante publicada aparte; el adaptador LoRA se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio `flintglass/Gemma-4-E4B-PrismOPA-GGUF` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `google/gemma-4-e4b-it`, un modelo de la familia Gemma 4 de Google. La arquitectura subyacente es un transformer; el autor no detalla en la informacion disponible el numero de capas, dimensiones ocultas ni la configuracion exacta del adaptador (rango, alpha, modulos objetivo). El repositorio pesa 0,3 GB, coherente con un adaptador LoRA de rango moderado sobre un modelo base de 4,5B parametros efectivos.

El entrenamiento se realizo exclusivamente sobre el dataset `flintglass/PrismOPA-Hard-Corpus`, con profesores 100 % Apache-2.0. El autor declara que el checkpoint se selecciono unicamente con el conjunto de validacion y que el conjunto de test `hard_test` contiene dominios empresariales de seguridad no vistos durante el entrenamiento, con 500 politicas y 6.000 evaluaciones JSON en vivo. No se indica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el paradigma de "execution-verified": cada prediccion se valida con `opa check --strict` y se ejecuta con `opa eval` contra 12 cargas JSON (4 visibles y 8 casos limite ocultos) a temperatura 0,0.

## Capacidades

- Generacion de politicas Rego v1 para Open Policy Agent (OPA) conformes a CNCF OPA v1.0.1.
- Validacion sintactica estricta mediante `opa check --strict`, con una tasa de exito del 96,80 % en el benchmark publicado.
- Razonamiento sobre control de acceso, autorizacion y policy-as-code en dominios de seguridad empresarial.
- Evaluacion contra cargas JSON: el modelo genera politicas que se ejecutan correctamente contra 12 payloads de prueba (4 visibles y 8 casos limite adversariales ocultos).
- Reduccion de la verbosidad: el modelo genera una media de 253,9 tokens frente a los 561,0 del modelo base (-54,7 %).
- Capacidad multilingue limitada al ingles; no se declaran capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Generacion de politicas de autorizacion en pipelines de CI/CD: el modelo puede producir ficheros `.rego` v1 que pasan `opa check --strict` en el 96,8 % de los casos, lo que permite integrarlo como generador de politicas con validacion automatica antes de fusionar un pull request.
- Revision y correccion de politicas existentes: dado un bundle OPA con errores sintacticos o semanticos, el especialista puede reescribir la politica para que supere la validacion estricta y las pruebas de ejecucion contra cargas JSON.
- Control de acceso en microservicios: generacion de reglas de admision, autorizacion de API y segmentacion de red expresadas en Rego, con ejecucion verificada contra payloads representativos del trafico real.
- Cumplimiento normativo automatizado: traduccion de requisitos de seguridad (por ejemplo, politicas de minimo privilegio o restricciones de despliegue en Kubernetes) a politicas Rego ejecutables.
- Asistente local para equipos de seguridad: despliegue en estaciones de trabajo con la variante GGUF Q4_K_M (4,94 GB) para generar y validar politicas sin enviar codigo sensible a servicios en la nube.
- Generacion de pruebas para politicas OPA: el modelo produce politicas acompanadas de los casos de prueba que el autor evalua contra 12 cargas JSON, lo que facilita construir suites de regresion para bundles existentes.
- Prototipado rapido de policy-as-code en entornos de desarrollo: su tamano compacto y su licencia Apache-2.0 permiten incluirlo en imagenes de contenedor o entornos de desarrollo sin coste de licencia.

## Benchmarks y rendimiento

El autor publica resultados sobre el benchmark propio "Official CNCF OPA v1.0.1 Held-Out Benchmark" (`hard_test`, 500 politicas, 6.000 evaluaciones JSON en vivo, temperatura 0,0, 1-shot sin retroalimentacion):

| Modelo | All-12 Pass@1 | Strict Rego v1 | Visible 4/4 | Hidden 8/8 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismOPA (4,5B efectivos, Q4_K_M 4,94 GB) | 84,20 % | 96,80 % | 95,00 % | 84,60 % | 253,9 |
| Base `google/gemma-4-e4b-it` | 0,80 % | 1,60 % | 1,00 % | 0,80 % | 561,0 |
| Gemma-4-31B-IT (zero-shot) | 50,60 % | 58,80 % | 56,80 % | 50,80 % | 388,2 |
| DeepSeek-V3.2 (zero-shot) | 34,60 % | 47,20 % | 41,60 % | 35,80 % | 240,4 |
| Qwen3.8-27B (zero-shot) | 15,20 % | 18,80 % | 16,20 % | 15,20 % | 253,1 |
| Qwen3.6-35B-A3B (zero-shot) | 14,40 % | 35,80 % | 20,60 % | 14,80 % | 380,1 |
| GPT-OSS-120B (zero-shot) | 1,40 % | 2,80 % | 1,80 % | 1,60 % | 438,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante GGUF Q4_K_M ocupa 4,94 GB en disco; con overhead de contexto y runtime se estima un uso de VRAM de entre 6 y 8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para la variante cuantizada; para el adaptador LoRA en precision completa sobre el modelo base se requiere mas VRAM (no se especifica la cifra exacta).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores con 8 GB o mas de VRAM usando la variante Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante la variante GGUF `flintglass/Gemma-4-E4B-PrismOPA-GGUF`; vLLM o TGI para servir el adaptador PEFT sobre el modelo base (no se documenta compatibilidad explicita).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismOPA | 4,5B efectivos | No disponible | 84,20 % | Apache-2.0 | HF (LoRA + GGUF) |
| `google/gemma-4-e4b-it` (base) | 4,5B efectivos | No disponible | 0,80 % | No disponible en la ficha | HF |
| Gemma-4-31B-IT | 31B | No disponible | 50,60 % | No disponible en la ficha | HF |
| DeepSeek-V3.2 | No disponible | No disponible | 34,60 % | No disponible en la ficha | No disponible en la ficha |

La comparativa se limita a los datos del benchmark del autor; no se dispone de informacion sobre otros especialistas en Rego comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo solo se ha evaluado en dominios de seguridad empresarial del corpus sintetico del autor.
- Riesgo de alucinacion: aunque la validacion por ejecucion reduce las politicas invalidas, el 3,2 % de fallos en `opa check --strict` y el 15,8 % de fallos en ejecucion implican que toda politica generada debe validarse antes de desplegarse.
- Limitacion de distribucion sintetica: el autor advierte que, aunque `hard_test` usa dominios no vistos y payloads adversariales ocultos, las tareas comparten el formato de prompt de `PrismOPA-Hard-Corpus`; es necesario validar sobre bundles OPA propios antes de produccion.
- Limitacion de idioma: solo ingles; no se garantiza el comportamiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-e4b-it` tiene su propia licencia que debe verificarse por separado.
- Caveat de despliegue: el adaptador LoRA requiere cargar el modelo base; la variante GGUF publicada aparte es la opcion practica para Ollama, llama.cpp y LM Studio.
- Contexto: no se documenta la longitud de contexto soportada, lo que impide garantizar el manejo de bundles OPA extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismOPA
- Variante GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismOPA-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
