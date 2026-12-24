# flintglass/Gemma-4-26B-A4B-PrismCpp

## Resumen

Gemma-4-26B-A4B-PrismCpp es un adaptador LoRA de PEFT publicado por flintglass, derivado del modelo base google/gemma-4-26b-a4b-it, orientado a programacion de sistemas en C++20 moderno. El adaptador se entrena sobre el corpus sintetico flintglass/PrismCpp-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test oculto de alta dificultad) y se verifica cada solucion con GCC g++ en modo C++20 con -Werror, UBSan y _GLIBCXX_DEBUG.

El modelo base es un Mixture-of-Experts de 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, lo que permite ejecutar un modelo de esa escala con un coste computacional por token propio de un modelo de 4B. El adaptador mejora la tasa de aprobacion en tests ocultos de C++20 del 43,20 % al 60,00 % (+16,80 puntos) y reduce la longitud media de salida de 1.648,9 a 1.043,7 tokens (-36,7 %).

Su relevancia radica en dos factores: por un lado, demuestra que un ajuste fino pequeno y verificado por compilador puede elevar de forma sustancial el rendimiento en una tarea muy concreta como es generar codigo C++20 libre de advertencias y de comportamiento indefinido; por otro, el repositorio distribuye solo el adaptador (0,1 GB en PEFT), y publica por separado una version GGUF Q4_K_M de 15,64 GB para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; el repositorio contiene un adaptador LoRA de PEFT |
| Parametros totales | 26.000 millones (modelo base google/gemma-4-26b-a4b-it) |
| Parametros activos | Aproximadamente 4.000 millones (segun la nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M en el repositorio derivado; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, adapter_model.safetensors); GGUF en flintglass/Gemma-4-26B-A4B-PrismCpp-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26b-a4b-it, un modelo MoE de 26B parametros totales y unos 4B activos. El repositorio almacena unicamente los pesos LoRA en formato safetensors de PEFT (0,1 GB), por lo que la inferencia exige cargar primero el modelo base y despues aplicar el adaptador con PeftModel.from_pretrained. Para despliegues autonomos sin gestionar el adaptador por separado existe una version fusionada en GGUF Q4_K_M de 15,64 GB pensada para llama.cpp y Ollama.

El corpus de entrenamiento es flintglass/PrismCpp-Hard-Corpus, generado de forma sintetica con profesores bajo licencia Apache-2.0 y verificado en directo con GCC g++ usando las opciones -std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG, tanto frente a tests visibles como a tests unitarios adversarios ocultos. La seleccion de checkpoint se hizo de forma estricta solo sobre validacion, con best_epoch=1. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo C++20 moderno, con enfasis en soluciones que compilan sin advertencias bajo -Wall -Wextra -Werror.
- Programacion de sistemas con deteccion de comportamiento indefinido: el entrenamiento penaliza implicitamente codigo que no pasa UBSan y _GLIBCXX_DEBUG.
- Generacion de codigo de biblioteca estandar pura (pure-STL), que es el dominio evaluado en el corpus sintetico.
- Reduccion de la verbosidad: la longitud media de salida baja un 36,7 % respecto al modelo base, con soluciones mas concisas.
- Capacidades heredadas del modelo base de chat (instrucciones en conversacion), aunque el adaptador no las documenta de forma especifica.
- Tool calling, function calling, agentes multi-paso, razonamiento extendido, vision o audio: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Generacion asistida de funciones C++20 en editores y autocompletado: el adaptador produce codigo que compila bajo -Werror y UBSan con mayor frecuencia que el modelo base (75,0 % frente a 54,2 % de compilacion sin advertencias), lo que reduce iteraciones de correccion en el IDE.
- Revision de codigo y deteccion de comportamiento indefinido: dado un fragmento C++20, el modelo puede proponer reescrituras que eliminen UB; el entrenamiento con -fsanitize=undefined lo orienta explicitamente hacia ese tipo de errores.
- Pipelines de integracion continua con verificacion por compilador: integrar el modelo como generador de parches candidatos en un paso de CI que compile con g++ y test unitario, y aceptar solo los candidatos que pasen.
- Migracion de codigo C++ heredado a C++20: reescritura de modismos obsoletos hacia funciones de la biblioteca estandar y comprobacion de que la nueva version compila sin advertencias.
- Generacion de tests unitarios y cabeceras de comprobacion: el modelo se ha entrenado en un dominio de cabeceras STL autocontenidas y tests visibles y ocultos, por lo que puede proponer casos de prueba para funciones concretas.
- Despliegue local en estaciones de trabajo: al ir sobre un MoE de 4B activos y existir una version GGUF Q4_K_M de 15,64 GB, es viable ejecutarlo en una maquina con GPU de consumo para asistencia de codigo sin enviar codigo a servicios externos.
- Formacion y evaluacion de tecnicas de post-entrenamiento: como caso reproducible de ajuste LoRA verificado con compilador y corpus publico Apache-2.0, sirve de referencia para experimentos de verificacion automatica durante el entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre hard_test (n=500, mismas condiciones para base y modelo ajustado). No se han publicado resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

| Modelo | All-Cpp20 Pass@1 | Compilacion sin advertencias | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 61,40 % | 73,8 % | 73,6 % | 61,4 % | 1323,0 |
| flintglass/Gemma-4-26B-A4B-PrismCpp (26B MoE / 4B activos) | 60,00 % | 75,0 % | 74,0 % | 60,0 % | 1043,7 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 57,60 % | 79,4 % | 76,8 % | 57,6 % | 2090,0 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 45,80 % | 73,4 % | 66,2 % | 45,8 % | 1200,9 |
| Modelo base identico (google/gemma-4-26b-a4b-it) | 43,20 % | 54,2 % | 52,8 % | 43,2 % | 1648,9 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 29,40 % | 50,6 % | 46,4 % | 29,4 % | 1621,9 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 25,20 % | 49,6 % | 42,8 % | 25,2 % | 1432,6 |

Mejora del adaptador frente al modelo base identico: +16,80 puntos en Pass@1, +20,8 puntos en compilacion sin advertencias y -36,7 % en tokens de salida. La seleccion de checkpoint se realizo solo con validacion (best_epoch=1).

## Requisitos de hardware

- Repositorio del adaptador: 0,1 GB en safetensors; no es autosuficiente, requiere el modelo base google/gemma-4-26b-a4b-it completo en memoria.
- Version GGUF Q4_K_M: 15,64 GB de pesos; requiere al menos esa cantidad de VRAM (o de RAM en ejecucion CPU) mas margen para la cache KV.
- Con el modelo base en precision completa, el requisito ronda las decenas de GB de VRAM; no se especifica en la informacion disponible la precision exacta de publicacion del base.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del MoE activo (unos 4B parametros activos), la ejecucion con cuantizacion Q4_K_M es viable en GPU de consumo con 24 GB o mas, aunque el autor no publica datos de latencia ni de throughput.
- Opciones de despliegue: llama.cpp y Ollama mediante el repositorio GGUF derivado; Hugging Face transformers con PEFT para la version de adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 C++20 (hard_test) | Compilacion sin advertencias | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flintglass/Gemma-4-26B-A4B-PrismCpp | 26B MoE / 4B activos | no disponible | 60,00 % | 75,0 % | Apache-2.0 | Adaptador PEFT y GGUF Q4_K_M |
| Gemma-4-31B-IT | 31B | no disponible | 61,40 % | 73,8 % | no disponible | Modelo base cerrado de referencia en la tabla del autor |
| GPT-OSS-120B | 120B | no disponible | 57,60 % | 79,4 % | no disponible | Referencia en la tabla del autor; mucho mayor coste por token |
| Modelo base google/gemma-4-26b-a4b-it | 26B MoE / 4B activos | no disponible | 43,20 % | 54,2 % | no disponible | Punto de partida del ajuste |
| Qwen3.6-35B-A3B | 35B MoE / 3B activos | no disponible | 25,20 % | 49,6 % | no disponible | Referencia en la tabla del autor |

La comparativa procede integramente de la tabla publicada por el autor sobre su propio hard_test de C++20; no es un benchmark independiente y conviene interpretarla como una evaluacion de dominio especifico.

## Limitaciones y advertencias

- La evaluacion es sobre un corpus sintetico de cabeceras STL puras; proyectos C++ con multiples unidades de traduccion, CMake y bibliotecas de terceros quedan fuera de la distribucion evaluada, por lo que el rendimiento en codigo de produccion realista puede ser inferior.
- No hay resultados en benchmarks generales (razonamiento, matematicas, conocimiento, otros lenguajes de programacion) en la informacion disponible.
- El repositorio no contiene pesos completos: un uso incorrecto del adaptador sin cargar el modelo base produce un fallo de carga.
- Los benchmarks han sido generados por el propio autor, con 500 ejemplos de test, y no se han replicado de forma independiente.
- Los datos de entrenamiento son sinteticos y generados por profesores bajo licencia Apache-2.0, con el riesgo de sesgo de dominio y de sobreajuste al esquema de verificacion basado en GCC que arrastra ese tipo de corpus.
- Riesgo de alucinacion en APIs, cabeceras y estandares: no se ha medido la tasa de alucinacion fuera del dominio de tests unitarios.
- Idiomas soportados no especificados; no hay garantia documentada de soporte multilingue mas alla del modelo base.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deben asumirse para integraciones con funciones externas.
- Licencia Apache-2.0 declarada por el autor para el adaptador; la licencia del modelo base debe verificarse por separado antes de uso comercial en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCpp
- Repositorio GGUF para llama.cpp y Ollama: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCpp-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Paper, blog, demo o repositorio adicionales: no disponible
