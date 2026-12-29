# FlagRelease/MiniCPM5-15B-A2.5B-BF16-hygon-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura MoE dispersa (mixture of experts) desarrollado por ModelBest para despliegue en dispositivos edge como smartphones y ordenadores personales. Cuenta con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, lo que lo posiciona como una opcion de alta capacidad con coste de inferencia reducido. La variante documentada aqui, FlagRelease/MiniCPM5-15B-A2.5B-BF16-hygon-FlagOS, es una adaptacion del modelo original al stack FlagOS para aceleradores Hygon BW1000.

La relevancia de esta publicacion radica en su caracter de adaptacion "Day 0" a 10 plataformas de chips distintas (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1) mediante la capa de software unificada FlagOS, lo que facilita la portabilidad entre hardware de centro de datos y hardware ARM de borde. El modelo declara capacidades de agente nativo, tool calling e integracion con frameworks como Codex y Claude Code, con una ventana de contexto de 131.072 tokens segun la configuracion de servidor publicada.

Esta ficha se centra en el repositorio Hygon, que ofrece pesos en BF16 (aproximadamente 28 GiB de disco) y un contenedor vLLM preconfigurado con soporte para el acelerador Hygon BW1000 de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (custom_code, clase minicpm5_moe) |
| Parametros totales | 15.000 millones |
| Parametros activos | 2.500 millones |
| Longitud de contexto | 131.072 tokens (segun la configuracion de vLLM del ejemplo) |
| Tipos de cuantizacion | BF16 (variante publicada; el ecosistema FlagRelease tambien ofrece W4A8 para Mac M5 y CIX P1, aunque no en este repo) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con capas MoE dispersas: 15.000 millones de parametros en total, de los que solo 2.500 millones se activan por token durante la inferencia. Esta relacion de activacion (aproximadamente 1:6) reduce el coste computacional y de memoria respecto a un modelo denso equivalente, algo especialmente relevante en despliegue edge. La implementacion requiere `trust-remote-code` y define un tipo de modelo propio denominado `minicpm5_moe`.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre sistemas de decodificacion especulativa o atencion lineal. El material indica que el modelo se evaluo con una estrategia de escalado en tiempo de prueba "generate-verify-refine", que es un procedimiento de inferencia, no una caracteristica de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento general en chino e ingles.
- Capacidades matematicas avanzadas: segun ModelBest, con "generate-verify-refine" obtuvo 123 de 126 puntos en la final del CMO 2026 (reconocimiento de medalla de oro) y 32 puntos en autoevaluacion para IMO 2026.
- Soporte de tool calling y function calling orientado a agentes.
- Capacidad de ejecutar tareas multi-paso como desarrollo de codigo y analisis de documentos.
- Integracion con frameworks de agentes como Codex y Claude Code.
- Arquitectura MoE optimizada para inferencia local en dispositivos edge (smartphones, PC).
- Capacidad multilingue limitada a chino e ingles; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio ni modalidad multiple en la informacion disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse con Codex o Claude Code para completar codigo, refactorizar y resolver errores en un entorno de desarrollo en PC, evitando enviar codigo a servicios en la nube gracias a la inferencia local con 2,5B parametros activos.
- Analisis de documentos extensos: con 131.072 tokens de contexto puede procesar informes, contratos o repositorios completos en una sola pasada, adecuado para revision documental automatizada.
- Agente de automatizacion en escritorio: mediante tool calling puede encadenar acciones como consultar APIs, ejecutar scripts y generar resumenes en tareas multi-paso.
- Inferencia en centro de datos sobre Hygon: el contenedor vLLM publicado permite desplegar un endpoint compatible con la API de OpenAI sobre una unica BW1000 de 64 GB, util para entornos con requisitos de soberania o proveedor no NVIDIA.
- Tutoria matematica: los resultados declarados en competiciones de olimpiadas lo hacen adecuado para resolver y explicar problemas de nivel avanzado en lengua china o inglesa.
- Despliegue edge en hardware alternativo: al existir variantes FlagOS para Mac M5 y CIX P1 (W4A8), el modelo se presta a ejecucion en portatiles y placas ARM con memoria limitada.
- Atencion al cliente bilingue zh/en: puede gestionar conversaciones multi-turno gracias a la ventana de contexto y usarse como backend en entornos donde no se puede usar un servicio extranjero.

## Benchmarks y rendimiento

| Metrica | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-Hygon-FlagOS |
|---|---:|---:|
| Math_500 | 97,2 | 97,8 |
| MMLU | 90,77 | 90,56 |
| GPQA_Diamond | no disponible | 86,36 |

Segun la model card, el modelo obtuvo 11 puntos en el Artificial Analysis Intelligence Index (AA-Index), declarado primero entre modelos de menos de 20.000 millones de parametros. Con la estrategia "generate-verify-refine" alcanzo 123/126 en la final del CMO 2026 y 32 puntos en autoevaluacion para IMO 2026 (corte de oro declarado: 29). Todas estas cifras proceden de la documentacion del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan aproximadamente 28 GiB en disco; con margen para KV-cache y sobrecarga del runtime, el despliegue publicado usa una Hygon BW1000 de 64 GB con `--gpu-memory-utilization 0.9`.
- En cuantizacion BF16 no cabe en GPU de consumo con 24 GB (RTX 4090, 3090); requeriria cuantizacion adicional no distribuida en este repositorio.
- GPU recomendadas segun la documentacion: Hygon BW1000 (64 GB, configuracion base). La familia FlagRelease cubre ademas T-Head, NVIDIA, Huawei Ascend, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1.
- Opciones de despliegue: vLLM con plugin FlagOS (`vllm-plugin-fl`, plugin Hygon) y FlagTree/FlagGems. No se documentan llama.cpp, Ollama ni TGI para esta variante.
- Contenedor: `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:minicpm5-15b-a2.5b-hygon-20261125`, con dependencias DTK 2604, Python 3.10, FlagTree 0.7.0+hcu3.6, FlagGems 5.4.0 y plugin-FL adapt/hygon-vllm-0.32.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (total / activo) | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (Hygon FlagOS) | 15B / 2,5B | 131.072 tokens | MMLU 90,56; Math_500 97,8; GPQA-D 86,36 | Apache 2.0 | HF, ModelScope, contenedor Docker Hygon |
| MiniCPM5-15B-A2.5B (Nvidia Origin) | 15B / 2,5B | no disponible | MMLU 90,77; Math_500 97,2 | Apache 2.0 | FlagEval / ModelBest |
| Alternativas MoE edge de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de especificaciones verificadas de modelos competidores directos de la misma categoria (MoE edge de 10-20B parametros), por lo que la comparativa se limita a las dos variantes publicadas del propio modelo.

## Limitaciones y advertencias

- Cobertura linguistica limitada a chino e ingles; no se declaran resultados en castellano ni en otros idiomas.
- Riesgo de alucinacion estandar en modelos de lenguaje; los benchmarks publicados no sustituyen evaluacion en el dominio de uso.
- Los resultados del CMO e IMO procedural (con "generate-verify-refine") no representan necesariamente el rendimiento en una inferencia simple sin verificador externo.
- Las cifras de benchmarks proceden de la documentacion del autor; no se han reproducido de forma independiente, y la comparacion Nvidia/Hygon muestra pequeñas diferencias (±0,1-0,2 puntos en MMLU y Math_500) que indican ruido de evaluacion.
- Licencia Apache 2.0 permite uso comercial con atribucion y cumplimiento de los terminos, pero el modelo requiere `trust-remote-code` con codigo personalizado del autor, lo que introduce riesgo de ejecucion de codigo arbitrario en entornos no auditados.
- El despliegue documentado tiene el alcance este repositorio se circunscribe a Hygon BW1000 y su contenedor especifico; el rendimiento en otras GPUs no esta cuantificado.
- El alcance de los parametros (15B / 2,5B) procede de la model card y no ha sido verificado contra el tamaño real de los pesos.
- Repositorio reciente (creado 2026-11-26, 31 descargas) y sin validacion de comunidad; usar con cautela en produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-hygon-FlagOS
- FlagEval (baseline NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3887
- ModelScope (referenciado en la model card, ruta `FlagRelease/MiniCPM5-15B-A2.5B-BF16-hygon-FlagOS`)
- AnythingLLM: https://anythingllm.com/
- Contenedor Docker Hygon: `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:minicpm5-15b-a2.5b-hygon-20261125`
