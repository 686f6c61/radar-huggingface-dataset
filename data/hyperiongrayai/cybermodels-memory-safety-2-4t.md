# HyperionGrayAI/cybermodels-memory-safety-2.4t

## Resumen
HyperionGrayAI/cybermodels-memory-safety-2.4t (v0.4) es un adaptador LoRA de PEFT especializado en seguridad defensiva y programacion de sistemas en C, C++ y Rust con foco en seguridad de memoria. Lo desarrolla el equipo Hyperion Gray y se publica bajo licencia Apache 2.0 con soporte exclusivo para ingles. El adaptador se monta sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, que da nombre al identificador ("2.4t"), aunque la model card no detalla la arquitectura ni el numero de parametros del modelo base.

El modelo resuelve un problema muy concreto: disponer de un especialista ligero que detecte vulnerabilidades de memoria, recomiende idiomas seguros, explique sanitizers (ASan, UBSan, Miri) y aplique estrategias de endurecimiento de compilador sin salirse del ambito defensivo. Es relevante ahora porque el entrenamiento se ha realizado con una tecnica denominada "GPUless native averaged MeZO + pTPU VNNI" con adaptacion rank-8 sobre `lm_head`, lo que permite afinar modelos grandes sin GPU dedicada y con un consumo de recursos minimo. El repositorio ocupa 0.0 GB y solo contiene el adaptador y artefactos de evaluacion, no pesos completos.

La evaluacion publicada muestra mejoras modestas pero consistentes frente al modelo base tanto sin recuperacion (Top-1 de 49.80% frente a 48.21%) como con recuperacion FTS5 (78.05% frente a 77.28%), con descenso de la NLL en ambos casos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) rank-8 sobre `lm_head` del modelo base `hyperiongray/qwennifer-flash-2.4t`; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador de tamano muy reducido; repo 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`), `adapter_config.json` |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA de rango 8 aplicado unicamente a la capa `lm_head` del modelo base `hyperiongray/qwennifer-flash-2.4t`. La model card indica que el entrenamiento se realizo con "GPUless native averaged MeZO + pTPU VNNI". MeZO es un optimizador zero-order que estima gradientes mediante perturbaciones, por lo que reduce drasticamente los requisitos de memoria; la nomenclatura pTPU VNNI sugiere ejecucion sobre aceleradores con instrucciones VNNI, aunque el detalle tecnico no esta documentado en la card. La adaptacion se restringe a una unica capa, lo que explica la ausencia de cambios en la arquitectura base y el tamano minusculo del repositorio.

El dominio de entrenamiento es estrictamente defensivo: seguridad de memoria en C, C++ y Rust. La card enfatiza que no hay fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion ("zero train/test passage leakage"), lo cual es una salvaguarda metodologica destacable frente a benchmarks contaminados. Ademas del adaptador se publica un indice offline en SQLite con FTS5 (`references.sqlite`) que permite recuperacion local sobre el catalogo de referencias, y un archivo `release.json` con trazabilidad.

## Capacidades
- Generacion de texto centrada en conocimiento tecnico de seguridad defensiva.
- Deteccion y explicacion de vulnerabilidades de memoria en C, C++ y Rust (buffer overflows, use-after-free, dobles liberaciones, datos no inicializados, aliasing).
- Recomendacion de idiomas y patrones seguros (ownership de Rust, `std::span`, smart pointers, contenedores seguros).
- Explicacion y uso de sanitizers (AddressSanitizer, UndefinedBehaviorSanitizer, MemorySanitizer, Miri) y de flags de endurecimiento del compilador.
- Integracion con un indice SQLite FTS5 offline para recuperacion de referencias (RAG local sin llamadas de red).
- El pipeline es text-generation, con soporte de solo ingles.
- No se menciona soporte de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso
- Revision de codigo en CI/CD: ejecutar el modelo como parte de un pipeline de analisis estatico asistido que enumera riesgos de memoria en fragmentos de C/C++/Rust y propone parches, apoyandose en `references.sqlite` para citar reglas concretas.
- Deteccion de vulnerabilidades en auditorias: analizar funciones sospechosas (copias sin comprobar longitud, manejo manual de punteros) y generar explicaciones tecnicas trazables utiles para informes.
- Migracion asistida de C/C++ a Rust: explicar equivalencias de ownership, prestamos y lifetimes y sugerir reescrituras seguras de funciones concretas.
- Formacion de desarrolladores: generar material didactico sobre sanitizers, flags de compilador y patrones seguros de programacion, siempre en el dominio defensivo y en ingles.
- Endurecimiento de builds: revisar Makefile/CMakeLists y proponer flags de hardening y comprobaciones de sanitizers para detectar fallos antes de produccion.
- Analisis de informes de crash: dado un stack trace e informacion de un fallo de memoria, identificar la clase de error y proponer mitigaciones (guardas, validaciones de longitud, isolacion de memoria).
- Asistente offline en entornos sin GPU: al estar entrenado con MeZO y publicarse como LoRA, puede montarse sobre el modelo base en un entorno controlado, con recuperacion FTS5 local como complemento.

## Benchmarks y rendimiento
La unica evaluacion publicada es la del autor, con cero fuga de pasajes entre splits:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 251 | 48.21% | 49.80% | 3.258 | 3.066 |
| Con recuperacion FTS5 (`test-rag`) | 647 | 77.28% | 78.05% | 1.374 | 1.301 |

El dataset es pequeno (251 tokens en cerrado y 647 en RAG), por lo que la ganancia debe interpretarse con cautela. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de seguridad de memoria (por ejemplo, Cybench o CVE-Bench) en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible en la model card; depende del modelo base `qwennifer-flash-2.4t`, cuyo tamano no esta documentado en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no confirmado; el adaptador LoRA por si mismo es de muy baja huella, pero la inferencia exige cargar el modelo base.
- Opciones de despliegue: PEFT + `transformers` es la ruta directa por el tag `peft`. No se documentan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- El entrenamiento se hizo sin GPU dedicada ("GPUless native averaged MeZO + pTPU VNNI"), lo que sugiere que el afinado es viable en entornos modestos, pero no implica que la inferencia lo sea.

## Comparativa con modelos similares
No hay comparables directos identificables con informacion verificable en la card. Como referencia estructural (adaptadores LoRA de dominio, no de seguridad), el propio proyecto declara un catalogo con `HyperionGrayAI/cybermodels-team` y `HyperionGrayAI/cybermodels-v0.4`; no se dispone de cifras comparativas de otros afines.

| Modelo | Base | Contexto | Licencia | Dominio | Benchmark publicado |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-memory-safety-2.4t | `qwennifer-flash-2.4t` | no disponible | Apache 2.0 | Seguridad de memoria C/C++/Rust | Eval propio (Top-1 49.80% cerrado / 78.05% RAG) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Ambito deliberadamente restringido a "seguridad defensiva y ingenieria de sistemas"; el modelo probablemente rechace o degrade en tareas fuera de este dominio.
- Solo ingles; no hay cobertura de castellano ni de otros idiomas.
- Dataset de evaluacion muy pequeno (251 y 647 tokens), por lo que las mejoras reportadas tienen alta varianza.
- El adaptador afecta unicamente a `lm_head` (rank-8), lo que puede limitar cambios profundos de razonamiento; conviene validar en datos propios antes de usarlo en produccion.
- Riesgo de alucinacion en referencias, CVE, flags de compilador y APIs concretas: la card recomienda el uso de `references.sqlite` mediante RAG para mitigar este riesgo.
- Requiere emparejarse con el modelo base `hyperiongray/qwennifer-flash-2.4t`, cuyas condiciones de uso y tamano no estan detallados en esta ficha.
- Sin informes independientes de seguridad ni revision externa del propio modelo; el autor es el unico evaluador publicado.
- Licencia Apache 2.0 permite uso comercial, pero al no especificarse restricciones adicionales en la card, se recomienda revisar `release.json` y la licencia del modelo base antes de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-memory-safety-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
