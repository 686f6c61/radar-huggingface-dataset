# jayyun98/Nemotron-Labs-Dory2.0-4B-SelfDraft

## Resumen

Nemotron-Labs-Dory2.0-4B-SelfDraft es un borrador (draft) cuantizado en Q4_K_M derivado de NVIDIA Nemotron-Labs-Dory2.0-4B, publicado por el usuario jayyun98 en diciembre de 2026. Su funcion no es inferida de forma autonoma, sino servir como modelo proponente en un esquema de decodificacion especulativa con autocorreccion (self-speculative decoding) sobre Apple silicon: el modelo original BF16 de dos bucles actua como verificador y aporta las correcciones.

El modelo emplea una arquitectura recurrente en profundidad (recurrent-depth) con soporte de multiples bucles, en la que el borrador reducido a un solo bucle propone bloques de tokens que el modelo objetivo de dos bucles valida en una sola pasada. El repositorio incluye un driver en llama.cpp, un calibrador de 45 parametros para decidir cuando detener el borrador y 153 proyecciones de condicion precomputadas, elementos todos necesarios para obtener la aceleracion.

Es relevante porque demuestra un caso practico de decodificacion especulativa en hardware de consumo de Apple: se reportan 14,47 tok/s agrupados frente a 10,43 tok/s del modelo original, con un 80,49 % de aceptacion y coincidencia exacta de los 2 048 IDs de token generados. El proyecto se etiqueta explicitamente como experimental, con 0 descargas y 0 likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (recurrent-depth), dos bucles en el modelo objetivo y un bucle en el borrador |
| Parametros totales | 4.116.202.816 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (k1-q4km.gguf); el repositorio incluye un cuantizador propio |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW 1.1 (campo license: other, license_name: openmdw-1.1) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs-Dory2.0-4B en formato GGUF, con una arquitectura de profundidad recurrente: el modelo original ejecuta dos bucles completos y mantiene el vocabulario completo durante la evaluacion. El repositorio SelfDraft reduce el proponente a un unico bucle cuantizado en Q4_K_M, conservando los metadatos de bucle originales de NVIDIA. El driver fija los recuentos de bucles en tiempo de carga.

El funcionamiento es el siguiente: el borrador propone tokens uno a uno; el verificador de dos bucles valida el bloque en una pasada, acepta los tokens correctos y sustituye el primero rechazado. El repositorio incluye 153 proyecciones de condicion fijas precomputadas en tiempo de carga (precompute.inc) y un clasificador de 45 parametros (calibrator.json) que determina cuando detener el borrado. Una decision cercana al empate en el verificador puede disparar una recomp Sub-proceso de verificacion secuencial desde el prompt, con un coste potencialmente superior al ahorro obtenido.

La model card lista tres datasets asociados (openai/gsm8k, sahil2801/CodeAlpaca-20k y tatsu-lab/alpaca), aunque no se detalla el proceso de entrenamiento ni el numero de tokens consumidos. El repositorio incluye una curva de entrenamiento en results/training.json. No se documenta el uso de RLHF, DPO ni otros metodos de alineacion en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas de codigo (el autor prueba con prompts de Python y Rust).
- Modo de pensamiento activado por defecto ("thinking"), de modo que la salida puede consistir mayoritariamente en planificacion.
- Actua como proponente en decodificacion especulativa; no se documenta su uso como modelo autonomo.
- Soporte de function calling y tool calling: no disponible en la informacion proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision o audio: no disponible.

## Casos de uso

- Aceleracion local de inferencia en Apple silicon: usar el borrador Q4_K_M junto al modelo BF16 de dos bucles para obtener mayores tasas de decodificacion con equivalente exacto de tokens, como muestran los 14,47 tok/s agrupados frente a 10,43 tok/s del modelo base.
- Generacion de codigo asistida en equipos Mac: con dos prompts de codigo (Python y Rust) el autor mide coincidencia exacta de salidas (2/2) y ratios de 3,36x y 0,70x respectivamente, util para prototipos donde el coste por token sea critico.
- Experimentacion en investigacion de decodificacion especulativa: el repositorio aporta scripts reproducibles (prepare_code.py, long_summary.py, results/coding.jsonl) con tiempos, IDs de token y tasas de aceptacion para validar hipotesis de borradores autoregresivos.
- Evaluacion de cuantizacion Q4_K_M frente a BF16 en tareas de codigo: los resultados muestran que la perdida de precision no altera los IDs de token en las pruebas realizadas, lo que permite comparar coste de memoria y latencia en flujos de desarrollo.
- Integracion en aplicaciones de chat en ingles con carga en memoria compartida: el driver mantiene ambos contextos en memoria (unos 12 GB libres recomendados), lo que encaja en estaciones de trabajo Mac con RAM media alta.
- Base para experimentos de self-speculative decoding en otros modelos recurrentes: el calibrador de 45 parametros y las 153 proyecciones fijas son reutilizables como referencia para ajustar clasificadores de parada en arquitecturas similares.

## Benchmarks y rendimiento

El autor reporta mediciones locales en un Apple M5 Pro, con pensamiento activado y hasta 1 024 tokens generados por peticion:

| Prompt | Original 2 bucles (tok/s) | SelfDraft (tok/s) | Ratio | Aceptados / ronda | Aceptacion | Salidas exactas |
|---|---:|---:|---:|---:|---:|---:|
| Python | 8,32 | 27,93 | 3,36x | 3,06 | 80,08 % | 1/1 |
| Rust | 13,97 | 9,76 | 0,70x | 2,74 | 80,91 % | 1/1 |
| **Agrupado** | 10,43 | 14,47 | 1,39x | 2,89 | 80,49 % | 2/2 |

El verificador acepto 1 522 de 1 891 propuestas en 526 rondas (excluyendo el token verificador). Los 2 048 IDs de token generados coincidieron con el modelo original. La ejecucion en Rust disparo 1 recomp Sub-proceso por decision cercana y reejecuto 398 tokens de historial, coste incluido en la tabla.

No se han publicado resultados de benchmarks en la informacion disponible. El autor advierte que las velocidades variaron durante la prueba y que los modos se ejecutaron secuencialmente, por lo que los ratios pueden reflejar carga del sistema; ninguno de los prompts es un benchmark held-out.

## Requisitos de hardware

- Memoria libre recomendada por el autor: unos 12 GB para los dos archivos GGUF (borrador Q4_K_M de 2,69 GB y objetivo BF16) y el build.
- Plataforma objetivo declarada: Apple silicon, con Python 3.11+, Xcode Command Line Tools, CMake y curl.
- GPU recomendadas: no disponibles; el proyecto esta orientado a Mac y no documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si en Apple silicon integrados, segun las instrucciones del quickstart; no se detalla comportamiento en GPU Nvidia.
- Opciones de despliegue: llama.cpp con driver incluido (long.cpp), quantizador propio (quant.cpp), scripts de build y preparacion (build.sh, prepare_code.py) y repo cuantizado en GGUF. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: 27,93 tok/s en Python y 9,76 tok/s en Rust en Apple M5 Pro con SelfDraft; 8,32 y 13,97 tok/s con el original. No se documenta latencia al primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Dory2.0-4B-SelfDraft (este) | 4 116 202 816 | no disponible | 14,47 tok/s agrupados en Apple M5 Pro (local) | OpenMDW 1.1 | Repo GGUF publicado, 0 descargas |
| NVIDIA Nemotron-Labs-Dory2.0-4B-GGUF (objetivo) | 4 116 202 816 | no disponible | 10,43 tok/s agrupados en Apple M5 Pro | Licencia de NVIDIA (consulta enlace) | Disponible en Hugging Face |
| Otros borradores Q4_K_M para Dory2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al par borrador/objetivo del propio proyecto; no se identifican en la informacion proporcionada alternativas equivalentes de self-speculative decoding para esta familia.

## Limitaciones y advertencias

- Proyecto marcado como experimental, con 0 descargas y 0 likes; no hay validacion comunitaria.
- El GGUF por si solo no habilita la decodificacion especulativa: requiere el driver long.cpp, precompute.inc y calibrator.json.
- El borrador es Q4_K_M, por lo que la fidelidad respecto al BF16 depende de la cuantizacion; el autor solo verifica coincidencia exacta en 2 prompts.
- Las decisiones de verificador proximas al empate pueden activar una recomp Sub-proceso secuencial que reduce o anula el beneficio (caso Rust: ratio 0,70x con 398 tokens reejecutados).
- Solo ingles; las capacidades multilingues no estan disponibles.
- Con pensamiento activado, la salida puede ser mayoritariamente planificacion, lo que puede no encajar en productos con restricciones de longitud.
- El autor declara que las mediciones son locales y no garantizan velocidad ni calidad de codigo; los ratios pueden verse afectados por carga del sistema.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; el campo del Hub es license: other y la model card enlaza los terminos de NVIDIA para el modelo base.
- No se documentan sesgos conocidos ni riesgo de alucinacion en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-SelfDraft
- GGUF Q4_K_M directo: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-SelfDraft/resolve/main/k1-q4km.gguf
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Revision BF16 del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/a08b6fd522cfca5b2a5d63cb075073da944125c9
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Terminos del modelo NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF#licenseterms-of-use
- Repositorio con driver y scripts (referenciados en la model card): long.cpp, precompute.inc, calibrator.json, quant.cpp, build.sh, prepare_code.py, long_summary.py, METHOD.md y resultados en results/coding.jsonl y results/coding.json
