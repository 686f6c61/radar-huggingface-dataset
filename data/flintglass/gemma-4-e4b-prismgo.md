# flintglass/Gemma-4-E4B-PrismGo

## Resumen

Gemma-4-E4B-PrismGo es un adaptador LoRA PEFT sobre el modelo base google/gemma-4-e4b-it, desarrollado por el usuario flintglass, especializado en generacion de codigo Go 1.23 con enfasis en concurrencia, detector de carreras (race detector), genericos y programacion de sistemas. Su objetivo es reducir la tasa de errores de concurrencia en codigo Go generado por LLM, un problema critico en produccion donde las condiciones de carrera son dificiles de detectar.

El adaptador se entrena sobre el corpus sintetico flintglass/PrismGo-Hard-Corpus y se verifica mediante `go vet` y `go test -race` de la cadena de herramientas oficial de Go 1.23.4. Segun la model card, mejora el rendimiento del base de 31,60% a 80,80% en tareas de concurrencia libres de carreras, con una reduccion del 54,7% en tokens generados.

El modelo se publica bajo licencia Apache-2.0 y esta disponible en formato safetensors (adaptador LoRA) y GGUF (repo separado). El idioma soportado es ingles. No se dispone de datos sobre arquitectura detallada, longitud de contexto ni parametros exactos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador PEFT LoRA sobre google/gemma-4-e4b-it) |
| Parametros totales | no disponible (modelo base: 4.5B efectivos segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador safetensors; GGUF disponible en repo separado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); GGUF en flintglass/Gemma-4-E4B-PrismGo-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) de tipo PEFT que se aplica sobre el modelo base google/gemma-4-e4b-it, que segun la model card tiene 4.5B parametros efectivos. No se proporcionan detalles sobre el rango del LoRA, la arquitectura interna del transformer base, ni la composicion exacta del dataset de entrenamiento mas alla de su nombre (flintglass/PrismGo-Hard-Corpus, 100% Apache-2.0).

El entrenamiento se realizo sobre tareas sinteticas de un solo archivo `package solution` en Go 1.23, verificadas mediante `go vet` y `go test -race` con ThreadSanitizer. La seleccion del mejor checkpoint se hizo estrictamente sobre el conjunto de validacion (n=300, epoca 2). No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La model card indica que el rendimiento refleja sintesis de concurrencia, genericos y handlers HTTP en un unico paquete, y no garantiza ganancias equivalentes en microservicios Go multi-repositorio.

## Capacidades

- Generacion de codigo Go 1.23 con enfasis en concurrencia segura (goroutines, channels, mutex, sincronizacion).
- Generacion de codigo verificado libre de carreras segun `go test -race` (89,8% de tasa libre de carreras en el benchmark del autor).
- Uso de genericos en Go.
- Sintesis de handlers HTTP y logica de sistemas en paquetes unicos.
- Capacidad de generacion de codigo verificable mediante `go vet` (90,6% limpio en el benchmark).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no disponible (no se mencionan modo thinking, vision ni audio).

## Casos de uso

- Generacion de codigo concurrente en produccion: el adaptador puede generar funciones Go con goroutines y channels que pasan `go test -race`, reduciendo el riesgo de condiciones de carrera en servicios backend.
- Revision y correccion de codigo Go existente: integrado en pipelines de CI/CD, el modelo puede proponer correcciones a codigo que falla `go vet` o el detector de carreras, aprovechando su entrenamiento en tareas verificadas.
- Sintesis de handlers HTTP en Go: util para generar endpoints de API REST con manejo seguro de concurrencia en paquetes unicos, un caso frecuente en microservicios pequenos.
- Generacion de codigo con genericos: el adaptador esta entrenado en el uso de genericos de Go, adecuado para crear utilidades y estructuras de datos reutilizables.
- Asistencia en entornos de desarrollo local: al ser un adaptador LoRA sobre un modelo de 4.5B efectivos, puede desplegarse en hardware consumer mediante GGUF en Ollama o llama.cpp para autocompletado y generacion de codigo Go sin conexion.
- Evaluacion automatizada de calidad de codigo: el modelo puede usarse como generador de candidatos en un pipeline que ejecute `go vet` y `go test -race` para filtrar automaticamente las soluciones validas.
- Educacion y formacion en concurrencia Go: el modelo puede generar ejemplos de patrones concurrentes seguros y explicar su funcionamiento, aunque limitado al idioma ingles.

## Benchmarks y rendimiento

Los datos provienen del benchmark oficial del autor sobre `hard_test` (n=500), evaluado con `go1.23.4 linux/amd64` mediante `go vet ./...` y `go test -race -v ./...`:

| Modelo | All-Race Pass@1 | `go vet` Clean | Visible Pass | Hidden Pass | Race-Free | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismGo (Ep 2) | 80,80% | 90,6% | 84,2% | 82,8% | 89,8% | 812,1 |
| google/gemma-4-e4b-it (zero-shot) | 31,60% | 44,4% | 35,6% | 33,0% | 48,4% | 1794,1 |
| GPT-OSS-120B (zero-shot) | 80,40% | 90,0% | 84,4% | 81,6% | 87,8% | 1834,8 |
| Gemma-4-31B-IT (zero-shot) | 75,00% | 83,8% | 77,8% | 76,2% | 80,2% | 969,1 |
| DeepSeek-V3.2 (zero-shot) | 67,00% | 82,8% | 73,2% | 69,4% | 79,0% | 801,3 |
| Qwen3.8-27B (zero-shot) | 57,00% | 68,8% | 60,8% | 58,6% | 70,8% | 1179,5 |
| Qwen3.6-35B-A3B (zero-shot) | 52,40% | 67,4% | 56,2% | 55,8% | 64,2% | 1111,0 |

Ganancia neta frente al base identico: +49,20 puntos (31,60% a 80,80%). Eficiencia de tokens frente al base: -54,7% (1794,1 a 812,1 tokens de media). Estos resultados son autoinformados por el autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 4,5B parametros efectivos; en cuantizacion de 4 bits se estima un consumo aproximado de 3-4 GB de VRAM, aunque este dato no figura en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible de forma explicita; el repo GGUF separado sugiere despliegue en hardware consumer mediante llama.cpp, Ollama o LM Studio.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (mencionados en la model card a traves del repo GGUF). vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Race Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismGo | 4,5B efectivos (base) + LoRA | no disponible | 80,80% | apache-2.0 | Hugging Face (safetensors y GGUF) |
| google/gemma-4-e4b-it | 4,5B efectivos | no disponible | 31,60% | no disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 75,00% | no disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 67,00% | no disponible en la informacion | Hugging Face |

La comparativa se limita a los datos del benchmark del autor. No se dispone de informacion sobre contexto, licencias de los modelos comparados ni disponibilidad de adaptadores equivalentes para Go.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre tareas sinteticas de un solo archivo `package solution` en Go 1.23; no garantiza ganancias equivalentes en microservicios Go multi-repositorio.
- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinacion en APIs de Go no cubiertas por el corpus de entrenamiento; el modelo puede generar codigo que compila pero no cumple la semantica deseada.
- Al ser un adaptador LoRA, requiere cargar el modelo base google/gemma-4-e4b-it, lo que anade dependencia y complejidad de despliegue.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-e4b-it puede tener sus propias restricciones no detalladas en la informacion proporcionada.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto maxima ni comportamiento en produccion a gran escala.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Adaptador LoRA: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGo
- Repo GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismGo-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
