# loom-draft/ConceptCountry-qwen-concept-27b-loom

## Resumen

ConceptCountry-qwen-concept-27b-loom es un paquete Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `ConceptCountry/qwen-concept-27b`, concretamente la cuantizacion `qwen-concept-27b-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), orientada al ecosistema Loom y a hardware AMD Strix Halo.

El paquete no es un modelo nuevo: es una distribucion de pesos Q4_K_M empaquetada para el runtime `hrx-loom` y `loom-serve`, con soporte de API compatible con OpenAI (`/v1/chat/completions`). Su relevancia actual es acotada: se trata de un runtime en borrador (commit `c78994a957` de `loom-port` sobre `ROCm/hrx-system` `4804a0259e`) que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servir sin compilar `loom-serve` desde ese commit.

La informacion disponible sobre el modelo subyacente (arquitectura, parametros exactos, datos de entrenamiento) es muy limitada: la model card solo documenta el empaquetado, el rendimiento del runtime en Strix Halo y algunas capacidades del servidor. Todo lo relativo al modelo base se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: ConceptCountry/qwen-concept-27b) |
| Parametros totales | no disponible (el nombre sugiere ~27B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base `ConceptCountry/qwen-concept-27b` en la documentacion disponible: ni tipo de transformer, ni numero de capas, ni composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. El nombre sugiere una base de la familia Qwen con unos 27.000 millones de parametros, pero no hay confirmacion en la model card.

Lo unico documentado es el empaquetado: el checkpoint GGUF `qwen-concept-27b-Q4_K_M.gguf` se convierte en programas `.loom` mediante `loom-port` (commit `c78994a957`), compilado contra `ROCm/hrx-system` `4804a0259e` con backports de runtime. El paquete se sirve con `loom-serve` sobre AMD Strix Halo (`--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida limitada a 4.096 tokens por defecto (preset `max_tokens`).
- Concurrencia de una sola peticion.
- Tool calling: no determinado en la documentacion.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no determinado.
- Decodificacion especulativa: no aplicable (sin drafter ni cabeza MTP).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta segun la model card.
- Entrada/salida de audio: no aplica.
- Muestreo: no determinado.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` en runners Strix Halo; es el escenario para el que se han medido los benchmarks (13,4 tok/s de decodificacion en prompt corto, 474,8 tok/s de prefill con documento de 1k).
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 373,6 tok/s con 32k de documento, puede usarse para resumir o extraer informacion de documentos extensos en una sola peticion.
- Integracion en aplicaciones con cliente OpenAI: al exponer `/v1/chat/completions`, encaja en clientes y SDK existentes sin cambios de codigo, sustituyendo la URL base por `http://127.0.0.1:8080`.
- Evaluacion de runtime Loom frente a llama.cpp: el paquete incluye mediciones comparativas (prefill entre +21 % y +45 % frente a llama.cpp ROCm, decodificacion entre -5 % y +2 %) que lo hacen util como referencia para validar el runtime en hardware AMD.
- Prototipado de chat local en un solo hilo: con concurrencia de 1 peticion y 4.096 tokens de salida maxima, es adecuado para asistentes personales o pruebas de concepto sin requisitos de paralelismo.
- Pruebas de cuantizacion Q4_K_M en Strix Halo: permite medir el equilibrio calidad/velocidad de la cuantizacion Q4_K_M en GPU integrada AMD, aunque las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como sin evidencia.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF, en AMD DevLab Dispatch Strix Halo a 85 W (medicion del 17-12-2026, runner X2-LA03-S04-D05):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,1 | +1 % |
| Decode tok/s, contexto 32k | 10,9 | -5 % |
| Prefill tok/s, documento 1k | 474,8 | +44 % |
| Prefill tok/s, documento 2k | 494,3 | +45 % |
| Prefill tok/s, documento 8k | 499,2 | +45 % |
| Prefill tok/s, documento 16k | 441,8 | +33 % |
| Prefill tok/s, documento 32k | 373,6 | +21 % |
| Decode agregado, 4 streams | no medido | no medido |
| Tokens especulativos aceptados | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para decode_2k y 1 para el resto), sin ajuste de parametros en ninguno de los dos motores. llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion. Con cuantizacion Q4_K_M y un modelo de ~27B, la estimacion habitual rondaria 15-17 GB de pesos mas overhead de contexto, pero no esta confirmado por el autor.
- GPU objetivo: AMD Strix Halo (GPU integrada con memoria unificada), segun los runners DevLab usados en las mediciones.
- GPU recomendadas: no disponible; el paquete esta orientado a AMD Strix Halo y no se documenta soporte en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no confirmado; el runtime `hrx-loom` usa backend ROCm/amdgpu y no se menciona soporte CUDA.
- Despliegue: `loom-serve` (compilado desde el commit de `loom-port` `c78994a957`) o Lemonade (`lemonade pull loom-draft/ConceptCountry-qwen-concept-27b-loom`), aunque las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir todavia estos programas.
- Latencia y throughput: 13,4 tok/s de decodificacion en prompt corto y 474,8 tok/s de prefill con 1k de documento en Strix Halo a 85 W; decodificacion baja a 10,9 tok/s con 32k de contexto.

## Comparativa con modelos similares

No hay datos suficientes para comparar con modelos de la misma categoria: la model card no documenta arquitectura, parametros ni benchmarks de calidad del modelo base. La unica comparacion disponible es de motor de inferencia (Loom frente a llama.cpp ROCm sobre el mismo GGUF), recogida en la seccion de benchmarks.

| Criterio | Este paquete | llama.cpp ROCm b1410 (mismo GGUF) |
|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF directo |
| Hardware | AMD Strix Halo (ROCm) | AMD Strix Halo (ROCm) |
| Decode, prompt corto | 13,4 tok/s | ~13,1 tok/s (margen +2 %) |
| Prefill, 1k | 474,8 tok/s | ~330 tok/s (margen +44 %) |
| Contexto por peticion | 40.960 tokens | 65.536 (`-c 65536`) |
| Concurrencia | 1 | 1 (`-np 1`) |
| Madurez | Runtime en borrador | Version estable publicada |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `c78994a957` y las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia de que la salida coincida con la implementacion de referencia de llama.cpp.
- Concurrencia limitada a una peticion concurrente, lo que descarta cargas con paralelismo real.
- Contexto efectivo de 40.960 tokens por peticion, inferior al `-c 65536` usado en la comparacion con llama.cpp.
- Entrada de imagen no soportada por Loom, aunque el modelo original si la soporta.
- Tool calling, modo thinking y esfuerzo de razonamiento sin determinar: no se puede asumir su funcionamiento en produccion.
- Sin drafter ni cabeza MTP: la decodificacion especulativa no esta disponible.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia MIT en el paquete, pero no se documentan los terminos de la licencia del modelo base `ConceptCountry/qwen-concept-27b` ni restricciones de uso comercial derivadas de ella.
- Repositorio con 57 descargas y 0 likes; tamano de repo informado como 0.0 GB, lo que sugiere metadatos incompletos en Hugging Face.
- Los resultados de rendimiento se midieron en runners DevLab concretos, que varian entre sesiones, y sin barrido de ajuste en ninguno de los dos motores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/ConceptCountry-qwen-concept-27b-loom
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Repositorio Loom: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50052110041
