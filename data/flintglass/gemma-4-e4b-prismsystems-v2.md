# flintglass/Gemma-4-E4B-PrismSystems-v2

## Resumen

Gemma-4-E4B-PrismSystems-v2 es un adaptador LoRA de PEFT publicado por el usuario flintglass (Wave 52) sobre el modelo base google/gemma-4-e4b-it. Su proposito es especializar el modelo base en generacion de codigo de sistemas y backend en cinco lenguajes de produccion (C++20, Go, Rust, TypeScript y Python FastAPI), con tareas verificadas automaticamente por sus compiladores y sanitizers oficiales.

El adaptador se entrena sobre 10.000 tareas de los corpus sinteticos PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus, todos bajo licencia Apache-2.0. Segun la model card, la tasa de exito Pass@1 en la evaluacion held-out (n=1000, 200 tareas por lenguaje) sube del 19,40% al 55,60% respecto al modelo base, con una reduccion del 46,2% en tokens generados.

Es relevante porque ofrece un ajuste ligero (0,6 GB en el repositorio PEFT) que mejora de forma sustancial la correccion sintactica y de compilacion en lenguajes con verificacion estricta, manteniendo la licencia Apache-2.0 tanto del adaptador como de los datos de entrenamiento. El repositorio incluye una variante GGUF Q4_K_M independiente de 4,94 GB para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer google/gemma-4-e4b-it |
| Parametros totales | No disponible (adaptador LoRA de 0,6 GB; parametros del base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M en el repositorio derivado; cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponibles (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors); GGUF Q4_K_M en el repositorio GGUF derivado |
| Libreria | peft |
| Modelo base | google/gemma-4-e4b-it |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con PEFT sobre google/gemma-4-e4b-it, un transformer del que la informacion disponible no detalla dimensiones, numero de capas ni ventana de contexto. El adaptador se distribuye como adapter_model.safetensors y se carga con PeftModel.from_pretrained sobre el modelo base.

El entrenamiento emplea 10.000 tareas de codigo verificadas por compilador, repartidas en cinco corpus sinteticos Apache-2.0 (PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus), sintetizados con profesores tambien Apache-2.0: google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. Cada tarea se valida con su oraculo real: g++ 11.4.0 con -std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG; Go 1.23.4 con go vet y go test -race; Rust 1.84.0 con rustc --edition 2021 -D warnings --test y #![forbid(unsafe_code)]; TypeScript 5.7.2 con tsc --strict --noUncheckedIndexedAccess --noImplicitOverride y Node v22.12.0 --test; y FastAPI con TestClient(create_app()) y Pydantic v2. La seleccion de checkpoint se hizo exclusivamente sobre validacion (best_epoch=1) y la model card afirma ausencia de regresiones en los cinco compiladores.

## Capacidades

- Generacion de codigo en C++20, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2 y Python con FastAPI, orientada a compilar y pasar tests en un solo intento.
- Codigo conforme a compilacion estricta: -Werror en C++ y Rust, --strict en TypeScript, go vet en Go.
- Rust sin codigo inseguro (forbid(unsafe_code)).
- Go concurrente verificado con el detector de carreras (go test -race).
- Endpoints FastAPI con modelos Pydantic v2 probados con TestClient.
- Reduccion de longitud de salida: 928,6 tokens de media frente a 1725,5 del base (-46,2%).
- Capacidades generales heredadas del modelo base: no detalladas en la informacion disponible.
- Soporte de tool calling, function calling y agentes: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de utilidades C++20 de bajo nivel: el modelo produce codigo que compila con -Werror y pasa UBSan y _GLIBCXX_DEBUG, adecuado para snippets de librerias internas donde los errores de compilacion bloquean la integracion.
- Servicios HTTP en Go con concurrencia: el entrenamiento incluye go test -race, por lo que es util para generar handlers y workers que eviten condiciones de carrera en revisiones previas al merge.
- Componentes Rust sin unsafe: la restriccion forbid(unsafe_code) del entrenamiento lo hace apto para modulos nuevos en proyectos que prohiben unsafe por politica.
- APIs tipadas en TypeScript: con tsc --strict y --noUncheckedIndexedAccess en el entrenamiento, el modelo sirve para generar funciones y tipos que pasan la comprobacion estricta en proyectos Node 22.
- Esqueletos de microservicios FastAPI: el modelo genera rutas, validacion con Pydantic v2 y tests con TestClient, util para arrancar prototipos backend con tests basicos ya escritos.
- Asistente de refactorizacion y correccion en CI: al ser un adaptador LoRA de 0,6 GB sobre el base, puede cargarse en pipelines que revisan diffs y sugieren parches verificados por los mismos compiladores usados en el entrenamiento.
- Evaluacion de modelos de codigo: sirve como referencia experimental para comparar mejoras verificadas por compilador frente al base google/gemma-4-e4b-it.

## Benchmarks y rendimiento

Evaluacion held-out n=1000 (200 tareas por lenguaje), comparando el modelo base y el adaptador:

| Lenguaje / oraculo | n | Base Pass@1 | PrismSystems-v2 Pass@1 | Delta | Tokens medios |
|---|---:|---:|---:|---:|---:|
| C++20 (g++ -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG) | 200 | 13,00% | 48,50% | +35,50 pts | 1727,8 -> 1043,4 |
| Go 1.23.4 (go vet + go test -race) | 200 | 35,50% | 74,50% | +39,00 pts | 1791,5 -> 790,5 |
| Rust 1.84.0 (rustc -D warnings + forbid(unsafe_code)) | 200 | 7,50% | 33,50% | +26,00 pts | 1720,2 -> 880,7 |
| TypeScript 5.7.2 (tsc --strict + Node 22 --test) | 200 | 4,00% | 48,50% | +44,50 pts | 1731,6 -> 1014,3 |
| Python FastAPI (TestClient + Pydantic v2) | 200 | 37,00% | 73,00% | +36,00 pts | 1656,4 -> 914,2 |
| Macro 5 lenguajes | 1000 | 19,40% | 55,60% | +36,20 pts | 1725,5 -> 928,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB y requiere cargar el modelo base google/gemma-4-e4b-it; su huella de VRAM no se detalla en la informacion disponible.
- La model card recomienda GGUF Q4_K_M independiente de 4,94 GB para llama.cpp y Ollama.
- GPUs concretas recomendadas (A100, H100, RTX 4090 u otras): no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: PEFT con transformers y PyTorch para el adaptador; llama.cpp y Ollama para la variante GGUF Q4_K_M.
- vLLM, TGI, latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismSystems-v2 | Adaptador LoRA sobre Gemma-4-E4B (0,6 GB) | No disponible | Pass@1 macro 55,60% en cinco lenguajes (compilador) | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| google/gemma-4-e4b-it | No disponible | No disponible | Pass@1 macro 19,40% en la misma evaluacion | No disponible en la informacion | Hugging Face |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La evaluacion cubre solo tareas autocontenidas de un unico modulo por lenguaje; sistemas de build multi-crate o multi-unidad de traduccion y servicios de red externos quedan fuera del alcance declarado.
- Los datos de entrenamiento son sinteticos, generados por profesores Apache-2.0; puede haber distribucion sesgada hacia los patrones de esos corpora.
- El adaptador es especifico de google/gemma-4-e4b-it: no puede usarse sin ese modelo base.
- Los campos idiomas, contexto, parametros del base y soporte de herramientas no estan disponibles en la informacion, por lo que no pueden darse por supuestos.
- El tamano del base (E4B) limita la profundidad de razonamiento frente a modelos de mayor capacidad.
- Aunque la licencia declarada es Apache-2.0, conviene verificar la licencia del modelo base google/gemma-4-e4b-it antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes, y la pipeline no esta declarada; se trata de una publicacion reciente sin validacion externa independiente.
- Riesgo de alucinacion en APIs o funciones inexistentes: no medido en la informacion disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSystems-v2
- Variante GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSystems-v2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus C++: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
