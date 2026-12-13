# Elfonie/typepatch-lfm3-1.7b-v2

## Resumen

TypePatch v2.0 es un ajuste fino (fine-tuning) del modelo base LiquidAI/LFM3-1.7B, desarrollado por Elfonie, especializado en ingeniería inversa y recuperación de tipos en binarios descompilados. El modelo resuelve un problema muy concreto: reconstruir estructuras, punteros, tablas virtuales (vtables) y firmas de funciones a partir del pseudocódigo que genera Ghidra 12.2, la suite de descompilación de referencia en el ámbito de la seguridad. Se distribuye exclusivamente en formato GGUF y está pensado para ejecutarse en local mediante llama.cpp, sin dependencia de servicios en la nube.

El modelo parte de la arquitectura LFM3 de LiquidAI (1.990.945.600 parámetros totales según los pesos en safetensors del modelo base) y se ha cuantizado y calibrado específicamente para el flujo de trabajo de Ghidra, con una matriz de importancia (imatrix) derivada de datos de descompilación. La versión v2.0 amplía la cobertura a arquitecturas que la v1.0 no soportaba: MIPS32 en little y big endian, PowerPC32 big endian, RISC-V de 32 y 64 bits, ARM32/Thumb-2, además de x64, x86 y ARM64. También incorpora soporte para binarios compilados en Rust.

La relevancia del modelo radica en su relación rendimiento/tamaño: con solo 1,16 GiB en cuantización Q4_K_M y una velocidad de 0,69 funciones por segundo, iguala o supera en varias métricas a modelos mucho mayores como Qwen4-35B-A3B (32,77 GiB) en la tarea específica de recuperación de tipos, y supera a Mistral Large 4 en la prueba de round-trip sobre TinyXML2 (12,53 s frente a 138,06 s). Es, por tanto, un ejemplo de especialización vertical agresiva sobre un modelo pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.990.945.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (imatrix calibrada para Ghidra), Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (licencia del modelo base LiquidAI) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM3-1.7B de LiquidAI, un transformer de aproximadamente 1,99 mil millones de parámetros. Sobre esa base, Elfonie ha realizado un ajuste fino orientado a la tarea de recuperación de tipos en pseudocódigo de Ghidra, con un pipeline de entrenamiento propio publicado en el repositorio GitHub del proyecto (TypePatchLLM). La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, por lo que esos datos deben considerarse no disponibles.

La innovación técnica principal no está en la arquitectura del modelo sino en el sistema que lo rodea: un emparejamiento con Ghidra 12.2 mediante un servidor MCP local (daemon en 127.0.0.1:8765), un etiquetado de evidencia estática y un proceso de "stitching" interprocedural en dos pasadas (2-Pass). La cuantización Q4_K_M utiliza una imatrix calibrada con datos de descompilación, lo que explica que un modelo de 1,16 GiB alcance precisiones de punteros del 98,0% en el conjunto de prueba C++ -O2. El proyecto incluye también un mecanismo de calibración conformal (typepatch_v1_calibration.json) para estimar la fiabilidad de las predicciones.

## Capacidades

- Recuperación de estructuras (structs) y layouts de campos a partir de pseudocódigo descompilado.
- Inferencia de tipos de punteros y reconstrucción de firmas de funciones.
- Recuperación de tablas virtuales (vtables) en binarios C++.
- Soporte multiarquitectura: x64, x86, ARM64, ARM32/Thumb-2, MIPS32 (LE/BE), PowerPC32 (BE), RISC-V (32/64).
- Análisis de binarios compilados en Rust (con modo `--rust-comment-only`, campos emitidos como comentarios al final de línea).
- Etiquetado de evidencia estática y stitching interprocedural en dos pasadas.
- Integración con Ghidra 12.2 mediante extensión y con agentes mediante servidor MCP.
- Generación de parches aplicables directamente en Ghidra (con deshacer mediante Ctrl+Z).
- Capacidad conversacional y de razonamiento multi-paso dentro del flujo de análisis.
- No se documentan capacidades de visión, audio ni tool calling genérico fuera del ecosistema MCP del proyecto.

## Casos de uso

- Reconstrucción de tipos en ingeniería inversa de malware: el analista carga un binario ofuscado o stripped en Ghidra 12.2, lanza el daemon de TypePatch y obtiene propuestas de structs y firmas de funciones que reducen drásticamente el trabajo manual de renombrar y tipar variables.
- Análisis de firmware embebido: gracias al soporte de MIPS32 (LE/BE), PowerPC32 y RISC-V, el modelo es adecuado para auditar firmware de routers, dispositivos IoT y sistemas empotrados donde estas arquitecturas son dominantes.
- Auditoría de seguridad de binarios C++: la recuperación de vtables (98,6% en el conjunto C++ -O2) permite reconstruir jerarquías de clases y localizar funciones virtuales, algo crítico para analizar superficies de ataque en aplicaciones compiladas.
- Análisis de binarios Rust: con el modo `--rust-comment-only`, el modelo anota los campos inferidos como comentarios, facilitando la revisión de código generado por el compilador de Rust sin alterar el pseudocódigo original.
- Flujos de trabajo asistidos por agentes: el servidor MCP expuesto en 127.0.0.1:8765 permite que un agente LLM orqueste el análisis, solicite predicciones y aplique parches de forma automatizada dentro de un pipeline de triaje.
- Análisis forense de incidentes: en un entorno aislado y sin conexión (el modelo se descarga con `typepatch download` para uso offline), el analista puede procesar muestras sospechosas sin enviar binarios a servicios en la nube, cumpliendo requisitos de confidencialidad.
- Docencia e investigación en reversing: al ejecutarse en hardware de consumo (probado en una Intel Arc B580) y ser gratuito, sirve para prácticas y experimentos académicos sobre recuperación de tipos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 967 funciones no vistas, en modo 2-Pass, ejecutados en local sobre Intel Arc B580 con Q4_K_M y `-np 4`:

| Suite | Funciones | Clean Apply (v1 -> v2) | Ptr Prec (v1 -> v2) | Ptr Rec (v1 -> v2) | Ptr F1 (v1 -> v2) | Vtbl Rec (v1 -> v2) | CC Acc (v1 -> v2) |
|---|---:|---:|---:|---:|---:|---:|---:|
| C++ -O2 held-out | 200 | 100,0% -> 100,0% | 92,8% -> 98,0% | 49,5% -> 69,6% | 64,5% -> 81,4% | 71,8% -> 98,6% | 100,0% -> 100,0% |
| 11-split multi-arq + Rust | 433 | 100,0% -> 100,0% | 82,3% -> 89,4% | 45,0% -> 54,5% | 58,2% -> 67,8% | 56,8% -> 97,3% | 99,5% -> 99,1% |
| MIPS32 LE/BE | 150 | 100,0% -> 100,0% | 74,0% -> 89,3% | 34,9% -> 57,5% | 47,4% -> 70,0% | 41,1% -> 75,0% | 0,0% -> 100,0% |
| Embedded (PPC32, RISC-V, Thumb) | 184 | 99,5% -> 99,5% | 80,6% -> 87,1% | 40,5% -> 51,5% | 53,9% -> 64,7% | 35,4% -> 54,2% | 34,2% -> 100,0% |

Comparativa frente al modelo base y Qwen4-35B-A3B (conjunto `heldout_o2_cpp_200`, 2-Pass):

| Modelo | Tamano en disco | Throughput | Clean Apply | Field Kind (All) | Ptr Prec | Ptr F1 | Vtbl Rec | Scalar C-Type |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base LFM3-1.7B | 1,02 GiB | 0,39 fn/s | 98,5% | 73,5% | 50,2% | 59,3% | 23,9% | 45,9% |
| TypePatch v1.0 | 1,16 GiB | 0,70 fn/s | 100,0% | 85,4% | 90,5% | 64,2% | 70,4% | 64,1% |
| Qwen4-35B-A3B (`off`) | 32,77 GiB | 0,18 fn/s | 97,5% | 89,0% | 86,4% | 75,2% | 85,9% | 52,4% |
| Qwen4-35B-A3B (`high`, n=140) | 32,77 GiB | 0,06 fn/s | 98,6% | 92,8% | 97,5% | 81,7% | 97,1% | 56,0% |
| TypePatch v2.0 (1.7B) | 1,16 GiB | 0,69 fn/s | 100,0% | 92,1% | 98,0% | 81,4% | 98,6% | 66,8% |

Prueba de round-trip en vivo sobre TinyXML2 con Ghidra 12.2 (15 funciones):

| Runner | Tiempo total | Clean Apply | Desreferencias eliminadas (87 antes) | Coste API |
|---|---:|---:|---:|---:|
| TypePatch v1.0 (local B580) | 13,09 s | 100,0% | 87 -> 13 (85,1%) | 0,00 $ |
| Mistral Large 4 (nube) | 138,06 s | 100,0% | 87 -> 0 (100,0%) | 0,1364 $ |
| TypePatch v2.0 (local B580) | 12,53 s | 100,0% | 87 -> 0 (100,0%) | 0,00 $ |

## Requisitos de hardware

- VRAM estimada: el Q4_K_M ocupa 1,16 GiB en disco y requiere aproximadamente 1,5-2 GiB de memoria al cargarse en llama.cpp; el Q8_0 ocupa 1,98 GiB y requiere en torno a 2,5-3 GiB.
- GPU recomendadas: los benchmarks se ejecutaron en una Intel Arc B580. Cualquier GPU con al menos 4 GiB de VRAM es suficiente; también funciona en CPU mediante llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GiB o más (RTX 3050, RTX 4060, Arc A380/B580, entre otras).
- Opciones de despliegue: llama.cpp (`llama-server`), a través del CLI `typepatch serve` que orquesta el daemon y el servidor MCP. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: 0,69 funciones/s en Intel Arc B580 con `-np 4`; 12,53 s para procesar 15 funciones en la prueba de TinyXML2.
- Requisitos de software: Python 3.12+, `llama-server` de llama.cpp y Ghidra 12.2 (JDK 25) para usar el plugin.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TypePatch v2.0 | 1,99 B | no disponible | Reversing especializado (Ghidra) | lfm1.0 | GGUF en HF + GitHub |
| LiquidAI/LFM3-1.7B (base) | 1,99 B | no disponible | Modelo generalista | lfm1.0 | HF |
| Qwen4-35B-A3B | 35 B (MoE, activos no disponible) | no disponible | Generalista con modo thinking | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | Generalista en nube | propietaria | API de pago |

En la tarea específica de recuperación de tipos, TypePatch v2.0 supera al modelo base en todas las métricas relevantes (Ptr F1 81,4% frente a 59,3%, Vtbl Rec 98,6% frente a 23,9%) y alcanza a Qwen4-35B-A3B en modo `high` con un 3,5% del tamano en disco y mas de diez veces el throughput. Frente a Mistral Large 4, iguala el resultado de la prueba TinyXML2 en una decima parte del tiempo y sin coste por API.

## Limitaciones y advertencias

- Los layouts de structs y las fusiones interprocedurales predichas deben verificarse manualmente en Ghidra; el modelo puede producir parches incorrectos (aunque Ctrl+Z los deshace).
- El stitcher de binario completo tiene un F1 de fusión que parte de un 15,2% en el conjunto `heldout_o2_cpp_200`, por lo que la calidad del stitching global es limitada.
- Los objetivos Rust se emiten por defecto en modo `--rust-comment-only`; los binarios Go son ignorados por el CLI.
- El modelo solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Licencia lfm1.0: es una licencia "other" del modelo base LiquidAI, con posibles restricciones para uso comercial que deben consultarse en el enlace de licencia antes de desplegarlo en producción.
- Riesgo de alucinación en tipos y firmas: el modelo puede inventar campos o tipos plausibles pero incorrectos, especialmente en funciones con optimizaciones agresivas o código ofuscado.
- El modelo está diseñado para el ecosistema Ghidra 12.2; su uso fuera de ese entorno (por ejemplo, con otros descompiladores) no está validado.
- La precisión de recuperación de punteros cae en arquitecturas embebidas (Ptr Rec 51,5% en el conjunto embedded) y en MIPS32 (57,5%), por lo que en esos casos la revisión manual es imprescindible.
- No se dispone de información sobre sesgos del modelo base ni sobre el contexto máximo soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v2
- Versión anterior v1.0: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1
- Repositorio GitHub (código MIT, pipeline, benchmarks, servidor MCP, plugin Ghidra): https://github.com/Elfonie/TypePatchLLM
- Release v2.0.0: https://github.com/Elfonie/TypePatchLLM/releases/tag/v2.0.0
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
