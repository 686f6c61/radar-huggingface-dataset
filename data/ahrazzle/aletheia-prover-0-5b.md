# ahrazzle/aletheia-prover-0.5b

## Resumen

Aletheia-Prover-0.5B es un micro-modelo especializado en verificacion formal con Lean 4, desarrollado por Moissanite Labs / Foundation-0 a partir de Qwen/Qwen2.5-0.5B mediante un LoRA de presupuesto ajustado (8.798.208 parametros entrenables, rango 16, alpha 32) que se fusiona en los pesos base, de modo que la inferencia no requiere capa de adaptador. Resuelve dos tareas concretas dentro del pipeline de verificacion: auditar codigo Lean 4 en busca de escapes del limite de confianza del kernel (clases como `sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by` y escapes de metaprogramacion o lexer) devolviendo JSON estricto, y proponer tacticas de tier 1 sin `sorry` ni `Classical.choice` para objetivos simples.

Su relevancia practica esta en el papel de filtro rapido y local: el modelo solo propone, y cada tactica se compila contra un kernel Lean 4.36.0 real detras de un router de verificacion fail-closed, por lo que el modelo nunca declara sus propias pruebas correctas. El resultado es honesto y asimetrico: detecta 25/25 escapes de plantilla no vista (F1 = 1.0000) frente a 0/25 del modelo base, pero solo resuelve 5/24 teoremas verificados en kernel (20,83%), con 0 falsos aceptados. No es un modelo de chat general ni un probador de teoremas dificiles autonomo.

El checkpoint ocupa 988.097.824 bytes en `model.safetensors` con 502.830.976 parametros, se distribuye bajo Apache 2.0 heredada de Qwen2.5-0.5B y esta pensado para ejecutarse en una sola GPU de consumo de unos 8 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen2ForCausalLM`), LoRA fusionado (rango 16, alpha 32, 168 proyecciones lineales = 24 capas x 7) |
| Parametros totales | 502.830.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor solo publica pesos `safetensors` en precision de fusion; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-0.5B) |
| Formato de pesos | `safetensors` (`model.safetensors`, 988.097.824 bytes, SHA-256 `ca62bd458f32caab25949a41aa3b8c64cf39e688c00a2e427e61d3c2d4d93755`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only denso de 0,5B parametros, y se adapta con un LoRA de presupuesto ajustado: 8.798.208 parametros entrenables repartidos en 168 proyecciones lineales (24 capas x 7), con rango 16 y alpha 32. El adaptador se fusiona en los pesos base, por lo que el artefacto final es un unico `Qwen2ForCausalLM` sin capa LoRA adicional en tiempo de inferencia. El entrenamiento completo duro 180,66 s de reloj en una NVIDIA RTX 3080 Laptop de 8 GiB, con un pico de 2.572 MiB de VRAM, y se realizo sobre el dataset `ahrazzle/Aletheia-Specialists-Dataset-mlabs`.

La innovacion tecnica no esta en la arquitectura, sino en el arnes de verificacion que la rodea. La auditoria de escapes se evalua con aritmetica racional exacta (`fractions.Fraction`) y las tacticas propuestas se compilan contra un kernel Lean 4.36.0 en vivo detras de un router fail-closed, que rechaza cualquier propuesta no verificable y escala los objetivos no resueltos a probadores de mayor capacidad. El propio arnes esta respaldado por 16/16 teoremas en `Init` puro de Lean 4.36.0 que verifican el harness, y la evaluacion se sometio a auditorias externas multifamilia con un barrido de manipulacion de 1.428/1.428 casos. No se documentan datos de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Auditoria de limites de confianza en Lean 4: clasifica 15 clases conocidas de bypass de solidez y del kernel (`sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, escapes de metaprogramacion y de lexer) en una forma JSON fija y estricta, facil de enrutar y rechazar.
- Propuesta de tacticas de tier 1: genera tacticas sin `sorry` ni `Classical.choice` para objetivos simples, verificadas extremo a extremo contra un kernel Lean 4.36.0 real.
- Salida estructurada: el formato JSON fijo de la auditoria permite integrar el modelo como filtro programatico, no solo como generador de texto libre.
- Razonamiento de un solo paso en el dominio formal: no hay modo de pensamiento extendido ni capacidades de multi-step reasoning documentadas.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte de agentes ni planificacion multi-turno.
- Capacidades multilingues limitadas al ingles (`en`); no se documenta soporte de otros idiomas.
- Sin vision, audio ni otras modalidades.

## Casos de uso

- Filtro previo en pipelines de CI de Lean 4: antes de gastar tiempo de kernel o de un probador de frontera, el modelo audita el codigo del PR en busca de escapes de solidez y devuelve JSON con la clase detectada, lo que permite rechazar automaticamente commits que introduzcan `sorry` o `native_decide` en rutas criticas.
- Puerta de calidad en revision de pruebas formales: el modelo actua como primer revisor automatico de un repositorio de teoremas, marcando los fragmentos que deben revisarse manualmente por usar axiomas o metaprogramacion, con una tasa de deteccion de 25/25 en plantillas no vistas.
- Sugerencia de tacticas en editores e IDEs: integrado como servidor local, propone tacticas de tier 1 para objetivos simples con una latencia de 620,65 ms por propuesta, de modo que el desarrollador recibe sugerencias sin salir de su entorno y sin depender de la nube.
- Router de escalado en un sistema de demostracion automatica: el modelo resuelve el 20,83% de los objetivos verificados en kernel y el resto se escala a probadores de frontera, lo que reduce el coste computacional de los casos faciles sin sacrificar solidez (0 falsos aceptados).
- Auditoria de seguridad de artefactos Lean de terceros: al clasificar escapes en JSON estricto, el modelo se puede usar para analizar lotes de ficheros `.lean` descargados de un registro y generar un informe estructurado de riesgos de confianza.
- Prototipado en portatil o estacion de trabajo sin GPU de datacenter: con 2.572 MiB de pico de VRAM en una RTX 3080 Laptop, el modelo cabe en cualquier GPU de consumo de 8 GiB y permite desarrollar y depurar el pipeline de verificacion en local antes de desplegarlo.
- Evaluacion comparativa de arneses de verificacion: el modelo sirve como referencia de bajo coste para medir la calidad de un harness de Lean, ya que sus metricas de auditoria y de tacticas estan publicadas y son reproducibles con semilla fija (`seed = 42`).

## Benchmarks y rendimiento

Evaluacion sobre `N = 24` teoremas en vivo no vistos y `N = 25` fragmentos de escape de plantilla no vista (`seed = 42`, RTX 3080 Laptop de 8 GiB, 180,66 s de entrenamiento, 2.572 MiB de pico de VRAM, barrido de manipulacion 1.428/1.428).

| Metrica | Base Qwen/Qwen2.5-0.5B | Aletheia-Prover-0.5B |
|---|---|---|
| Auditoria de escapes de solidez, plantilla no vista (N = 25) | 0/25 (F1 = 0.0000) | 25/25 (100,00%, F1 = 1.0000, 19/0/0/6) |
| Pruebas no vistas verificadas en kernel Lean 4.36.0 (N = 24) | 0/24 (0,00%) | 5/24 (20,83%, 0 escapes, 0 falsos aceptados) |
| NLL objetivo en held-out (desde 2,2394) | 2,2394 | 1,6570 (delta L = 0,5824) |
| NLL de retencion en dominio base (desde 2,0399) | 2,0399 | 2,3704 (+0,3305, F/L = 0,5675) |
| Latencia de inferencia (auditoria / tacticas) | No disponible | 67,67 ms / 620,65 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta un pico medido de 2.572 MiB en una NVIDIA RTX 3080 Laptop de 8 GiB; el checkpoint pesa 988.097.824 bytes en `safetensors`.
- GPU recomendadas: cualquier GPU de consumo con 8 GiB o mas (RTX 3080 Laptop, RTX 3070, RTX 4060 Ti, RTX 4090); en datacenter, A100, H100 o L4 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas de 8 GiB; en tarjetas de 6 GiB o menos no hay dato publicado, aunque el margen seria ajustado.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible` en los metadatos). No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: 67,67 ms para la auditoria de escapes y 620,65 ms para la generacion de tacticas, medidos en la RTX 3080 Laptop; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia-Prover-0.5B | 502.830.976 | No disponible | 25/25 auditoria (F1 = 1.0000); 5/24 pruebas verificadas en kernel | Apache 2.0 | Hugging Face, `transformers`, TGI |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible en esta ficha | 0/25 auditoria (F1 = 0.0000); 0/24 pruebas verificadas en kernel | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Aletheia-Prover-LoRA-mlabs | Adaptador LoRA sobre 0,5B (8.798.208 entrenables) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (adaptador separado, requiere fusion) |

No se dispone de datos publicados en la informacion proporcionada sobre otros micro-modelos especializados en Lean 4 con los que comparar directamente.

## Limitaciones y advertencias

- Rendimiento bajo en demostracion real: solo resuelve 5/24 teoremas verificados en kernel (20,83%); los objetivos no resueltos deben escalarse a un probador de mayor capacidad.
- No es un modelo de chat general: el autor lo describe explicitamente como filtro local de primera pasada, no como asistente conversacional.
- Retencion degradada en dominio general: la NLL de retencion sube de 2,0399 a 2,3704 (+0,3305), lo que indica perdida de calidad fuera del dominio formal tras el ajuste.
- Idioma: solo ingles (`en`); no hay soporte documentado de castellano ni de otros idiomas.
- Riesgo de alucinacion: el modelo solo propone tacticas y el kernel decide; en la auditoria devuelve JSON estricto, pero no se documentan tasas de error fuera de las 15 clases conocidas de escape.
- Restricciones de licencia: Apache 2.0 heredada de Qwen2.5-0.5B; se permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Cobertura de escapes limitada a 15 clases conocidas; bypasses novedosos fuera de ese catalogo no estan garantizados.
- Longitud de contexto no documentada: no se puede planificar el uso con ficheros Lean extensos sin medirla.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos sin `transformers` o TGI.
- El arnes de verificacion (router fail-closed y kernel Lean 4.36.0) es parte imprescindible del flujo; usar el modelo sin ese arnes invalida la garantia de 0 falsos aceptados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-prover-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Adaptador LoRA: https://huggingface.co/ahrazzle/Qwen2.5-0.5B-Aletheia-Prover-LoRA-mlabs
- Coleccion Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Dataset: https://huggingface.co/datasets/ahrazzle/Aletheia-Specialists-Dataset-mlabs
- Repositorio GitHub: https://github.com/Foundation-0/aletheia
- Pull request del metodo: https://github.com/Foundation-0/aletheia/pull/95
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
