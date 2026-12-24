# flintglass/PrismSystems-v2-4B-GGUF

## Resumen

PrismSystems-v2-4B-GGUF es la version cuantizada en formato GGUF (Q4_K_M) de PrismSystems-v2-4B, un ajuste fino del modelo base Qwen/Qwen3.5-4B desarrollado por flintglass. El modelo se presenta como un especialista en generacion de codigo de sistemas y backend para cinco lenguajes de produccion (C++20, Go, Rust, TypeScript y Python con FastAPI), entrenado sobre 10.000 tareas verificadas por compiladores y sanitizadores en vivo.

La propuesta diferencial es el entrenamiento con verificacion real de compilacion: cada ejemplo fue validado con `g++ -Werror -fsanitize=undefined`, `go vet` + `go test -race`, `rustc -D warnings`, `tsc --strict` y `TestClient` de FastAPI, respectivamente. El resultado reportado por el autor es un aumento del Pass@1 macro de cinco lenguajes del 7,20 % al 48,20 % respecto al modelo base, con una reduccion del 21,7 % en tokens generados.

Con 4.205.751.296 parametros en pesos completos y un repositorio de 2,7 GB, el objetivo practico es ofrecer un modelo compacto y de licencia Apache-2.0 que pueda ejecutarse en GPU de consumo con llama.cpp u Ollama, cubriendo tareas de codigo verificable sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ajuste fino PEFT LoRA sobre Qwen/Qwen3.5-4B; arquitectura interna del base no detallada en la informacion disponible) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el repo: 2,55 GB) |
| Idiomas soportados | No disponibles (los tags del Hub no especifican idiomas; el entrenamiento se centra en lenguajes de programacion, no en idiomas naturales) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (quantizado, compatible con llama.cpp y Ollama); el adaptador PEFT LoRA original esta en flintglass/PrismSystems-v2-4B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante un adaptador PEFT LoRA que despues se cuantiza a GGUF Q4_K_M para su distribucion. El entrenamiento se realizo sobre 10.000 tareas de codigo verificadas en vivo por compiladores y herramientas de analisis estatico oficiales de cada lenguaje: GCC 11.4.0 con C++20 (`-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`), Go 1.23.4 (`go vet` y `go test -race`), Rust 1.84.0 (`rustc --edition 2021 -D warnings --test` con `#![forbid(unsafe_code)]`), TypeScript 5.7.2 (`tsc --strict --noUncheckedIndexedAccess --noImplicitOverride` y Node.js v22.12.0 `--test`) y Python FastAPI con `TestClient(create_app())`, Pydantic v2 y tests HTTP visibles y ocultos.

Los corpus de entrenamiento son cinco datasets Propios de flintglass bajo licencia Apache-2.0 (PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus), sintetizados con profesores tambien Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). La seleccion de checkpoint se hizo exclusivamente con el conjunto de validacion (`best_epoch=1`) y el autor declara cero regresiones en los cinco compiladores en vivo. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de codigo en C++20, Go, Rust, TypeScript/Node 22 y Python con FastAPI, orientada a que compile sin warnings y pase sanitizadores.
- Conformidad estricta de compilacion: codigo C++20 sin warnings bajo `-Werror` y con comportamiento definido (`-fsanitize=undefined`), Rust sin `unsafe`, TypeScript con `--strict` y comprobaciones adicionales de indices y overrides.
- Concurrencia segura en Go: el modelo ha sido entrenado con verificacion `go test -race`.
- Generacion de APIs REST en Python: implementaciones FastAPI con Pydantic v2 verificadas mediante `TestClient`.
- Reduccion de verbosidad: segun el autor, 837,6 tokens medios de salida frente a 1070,0 del base (-21,7 %).
- Conversacional (tag `conversational` en el Hub).
- Compatible con endpoints del Hub (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponibles de forma explicita.
- Capacidades multilingues (idiomas naturales): no disponibles; los tags no declaran idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de codigo C++20 en produccion: el modelo produce codigo pensado para compilar con `-Werror` y pasar UBSan y `_GLIBCXX_DEBUG`, lo que reduce el ruido de revision manual en proyectos con estandares estrictos de calidad.
- Refactorizacion de codigo Rust seguro: gracias al entrenamiento con `rustc -D warnings` y `#![forbid(unsafe_code)]`, es adecuado para generar y corregir modulos Rust que deban evitar `unsafe` y compilar sin advertencias.
- Creacion de microservicios FastAPI: el modelo ha sido ajustado para producir endpoints FastAPI con modelos Pydantic v2 que pasen tests de `TestClient`, util para prototipado rapido de APIs internas.
- Implementacion de algoritmos concurrentes en Go: la verificacion con `go test -race` durante el entrenamiento lo hace apropiado para tareas donde los data races son un riesgo real (pools de goroutines, canales, sincronizacion).
- Generacion de utilidades tipadas en TypeScript: con `--strict`, `--noUncheckedIndexedAccess` y `--noImplicitOverride`, encaja en bases de codigo TypeScript con configuracion estricta y tests con `node --test`.
- Asistencia de codigo offline en entornos sin red: al ser un GGUF Q4_K_M de 2,55 GB, puede desplegarse en estaciones de trabajo con GPU de consumo mediante llama.cpp u Ollama, sin exponer codigo propietario a APIs externas.
- Evaluacion comparativa de modelos de codigo en investigacion: el modelo y sus cinco datasets publicados bajo Apache-2.0 permiten reproducir experimentos de ajuste fino con verificacion por compilador.

## Benchmarks y rendimiento

Resultados de evaluacion en retencion publicados por el autor (`n=1000`, comparacion entre el modelo base Qwen/Qwen3.5-4B y PrismSystems-v2-4B con identico protocolo):

| Metrica | Base | PrismSystems-v2-4B | Delta |
|---|---:|---:|---:|
| Pass@1 macro 5 lenguajes | 7,20 % | 48,20 % | +41,00 pts |
| Tokens medios de salida | 1070,0 | 837,6 | -21,7 % |

Desglose por lenguaje (n=200 por lenguaje):

| Lenguaje / oraculo en vivo | Base Pass@1 | PrismSystems-v2-4B Pass@1 | Delta | Tokens medios |
|---|---:|---:|---:|---:|
| C++20 (`g++ -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`) | 1,00 % | 44,50 % | +43,50 pts | 901,0 → 899,1 |
| Go 1.23.4 (`go vet` + `go test -race`) | 15,50 % | 65,50 % | +50,00 pts | 928,3 → 751,1 |
| Rust 1.84.0 (`rustc -D warnings` + `forbid(unsafe_code)`) | 1,50 % | 14,00 % | +12,50 pts | 1245,9 → 788,0 |
| TypeScript 5.7.2 (`tsc --strict` + Node 22 `--test`) | 0,50 % | 45,50 % | +45,00 pts | 1258,9 → 943,9 |
| Python FastAPI (`TestClient` + Pydantic v2) | 17,50 % | 71,50 % | +54,00 pts | 1015,8 → 806,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores proceden exclusivamente de la evaluacion propia del autor sobre sus corpora de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,55 GB solo de pesos; en la practica, contar con 3,5-4,5 GB de VRAM para cubrir pesos, contexto y overhead de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100, H100). El modelo cabe sobradamente en las de mayor tamano.
- GPU de consumo: si, cabe en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 y superiores; tambien en configuracion full-offload o parcial sobre memoria de sistema.
- Opciones de despliegue: llama.cpp (`llama-cli -hf flintglass/PrismSystems-v2-4B-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/flintglass/PrismSystems-v2-4B-GGUF:Q4_K_M`) y cualquier runtime compatible con GGUF Q4_K_M. Compatible con endpoints del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Cuantizacion: solo se publica Q4_K_M; no se ofrecen variantes Q2, Q3, Q5, Q8 ni ficheros FP16 del modelo ajustado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSystems-v2-4B-GGUF | 4.205.751.296 | No disponible | Pass@1 macro 5 lenguajes 48,20 % (eval. propia del autor) | Apache-2.0 | GGUF Q4_K_M en Hugging Face (2,55 GB) |
| Qwen/Qwen3.5-4B (base) | Mismo orden (~4B) | No disponible | Pass@1 macro 5 lenguajes 7,20 % en el mismo protocolo | No disponible en esta ficha | Peso base referenciado como origen; cuantizaciones del base no verificadas aqui |
| Otros GGUF de codigo 3-4B (p. ej. ajustes derivados de Qwen) | Variable | No disponible | No disponible | Variable | No disponible en la informacion proporcionada |

La comparativa mas directa es contra el modelo base Qwen/Qwen3.5-4B, ya que los resultados de retencion se publican en identico protocolo. Para el resto de alternativas del mismo rango de tamano no hay datos comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma documentada; sin embargo, los corpora son sinteticos y generados por profesores LLM, lo que puede introducir sesgos propios de los modelos generadores y de los patrones de prueba de los compiladores.
- Riesgo de alucinacion: como todo LLM de 4B, puede generar APIs, firmas de librerias o fragmentos de configuracion inexistentes; el propio diseno del ajuste espera verificacion automatica con compiladores, pero no la garantiza en tiempo de inferencia.
- Alcance del entrenamiento: el autor indica explicitamente que la evaluacion cubre tareas autocontenidas de un solo modulo; sistemas de build multi-crate o multi-TU y servicios de red externos quedan fuera del alcance y su rendimiento real alli no esta demostrado.
- Rendimiento desigual por lenguaje: Rust muestra el delta mas bajo (+12,50 pts, Pass@1 14,00 %) frente a FastAPI (71,50 %) o Go (65,50 %); no conviene asumir calidad comparable entre los cinco lenguajes.
- Distribucion sintetica: los datos son 100 % sinteticos, lo que puede reducir la diversidad de estilos de codigo y hacer que el modelo sobreajuste a los patrones de los tests empleados.
- Idioma natural: no se declaran idiomas soportados; la utilidad fuera de instrucciones en ingles no esta documentada.
- Contexto: no se especifica la longitud de contexto; no debe asumirse la del modelo base sin verificacion adicional.
- Licencia: Apache-2.0 permite uso comercial, con la obligacion habitual de conservar el aviso de licencia y atribuciones del base Qwen y del modelo derivado.
- Adopcion: el repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa comunitaria de los resultados publicados.
- Formato: solo existe Q4_K_M; no hay versiones FP16/BF16 del modelo ajustado para evaluar el impacto de la cuantizacion en la calidad.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismSystems-v2-4B-GGUF
- Adaptador PEFT LoRA original: https://huggingface.co/flintglass/PrismSystems-v2-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset C++20: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Dataset Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Dataset Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Dataset TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Dataset FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
