# aleksickx/Qwen2.5-Coder-7B-Instruct-Triade-RL-v1

## Resumen

`aleksickx/Qwen2.5-Coder-7B-Instruct-Triade-RL-v1` es un adaptador LoRA publicado por el usuario aleksickx que se aplica sobre el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct`. No es un modelo completo, sino un conjunto de pesos PEFT (224 tensores, 10 092 544 parámetros entrenables, un 0,1323 % del total del modelo base) que ajusta el comportamiento del modelo para una tarea muy concreta: la generación de código nativo x86-64, RISC-V y TLS 1.3 en notación de ensamblador dentro del protocolo denominado TRIADE, bajo un esquema de gobernanza de intención firmada.

El adaptador se entrenó con DPO de recompensa tipada (K=4, learning rate 2e-05, beta 0,1) durante 240 pasos sobre un conjunto de 44 pares probados (31 admitidos, 13 en cuarentena por superar los 6 000 tokens), partiendo de la base sin adaptadores previos y con semilla 20261206. Todo el entrenamiento se ejecutó en ventanas de Google Colab con GPU T4 (197 544 segundos de reloj acumulados).

Su relevancia es acotada pero verificable: el autor publica una medición antes/después sobre una parrilla congelada de 18 casos, en la que la base sin adaptador resuelve 0/18 y el adaptador resuelve 16/18, cumpliendo el objetivo pre-registrado de al menos 15/18 con un presupuesto de 4 500 tokens. Es, por tanto, un ejemplo de ajuste fino de bajo coste con trazabilidad de procedencia (DOI de Zenodo, manifiestos de hashes) más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 10 092 544 parámetros entrenables en el adaptador (0,1323 % del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Francés (fr), inglés (en) |
| Licencia | Business Source License 1.1 (busl-1.1) para los artefactos TRIADE; el modelo base es Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors o GGUF según el repositorio de Qwen |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=16, alpha=32 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base, usando PEFT 0.22.0. El resultado son 224 tensores con 10 092 544 parámetros entrenables. El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7 000 millones de parámetros orientado a generación de código e instrucciones, cuyo detalle arquitectónico completo no se reproduce en la información disponible.

El entrenamiento consistió en 240 pasos de DPO con recompensa tipada (K=4, learning rate 2e-05, beta 0,1) sobre 44 pares de preferencia, de los cuales 31 fueron admitidos y 13 quedaron en cuarentena por superar los 6 000 tokens. Se partió de la base sin adaptadores previos (el adaptador v1066 no se montó) con semilla 20261206. El paso 240 registró un r-moy de 4,0, un máximo de 5,0 en una escala de 5 niveles, una RL loss de 8,9418 y un valor DPO de 0,0007. El proceso se ejecutó en aproximadamente 8 ventanas de Colab T4 con 197 544 segundos de reloj acumulados. El autor documenta controles de integridad: juez con huellas re-verificadas tras el entrenamiento, canario intacto, re-tokenización exacta con desviación máxima 0 y N=1 declarado explícitamente.

## Capacidades

- Generación de código en ensamblador nativo para x86-64, RISC-V y TLS 1.3, que es la tarea objetivo del ajuste.
- Generación de texto conversacional e instrucciones heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento de código y completado de funciones, sujeto al rendimiento del modelo base.
- Soporte multilingüe limitado a francés e inglés según la model card.
- Capacidad de seguir un protocolo de gobernanza de intención firmada (TRIADE) en el contexto del run de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Generación de rutinas en ensamblador x86-64: el adaptador está ajustado para producir código nativo en notación de ensamblador dentro del protocolo TRIADE, por lo que es adecuado para experimentos de síntesis de código de bajo nivel con verificación automática.
- Generación de código RISC-V para entornos embebidos: el run incluye RISC-V como uno de los objetivos, lo que permite prototipar fragmentos de ensamblador para plataformas con esa ISA.
- Implementaciones de TLS 1.3 a bajo nivel: el adaptador cubre TLS 1.3 en la tarea de entrenamiento, útil para ejercicios de generación de código criptográfico de bajo nivel con revisión humana posterior.
- Investigación en DPO con recompensa tipada: el repositorio publica la receta completa (K=4, lr, beta, número de pasos, pares admitidos y en cuarentena), lo que lo convierte en material reproducible para estudiar ajuste fino con presupuesto reducido en GPU T4.
- Auditoría de procedencia de modelos: los manifiestos de hashes sha256/md5, los DOI de Zenodo y el plan congelado de evaluación permiten usar este adaptador como caso de estudio de trazabilidad en publicaciones de modelos.
- Evaluación de adaptadores LoRA de bajo rango: con un 0,1323 % de parámetros entrenables y una mejora documentada de 0/18 a 16/18 en la parrilla de 18 casos, sirve como referencia para medir la eficacia de LoRA en tareas de código especializado.
- Integración en pipelines de generación de código con verificación: el adaptador puede montarse sobre Qwen2.5-Coder-7B-Instruct en un pipeline que valide la salida con un juez automático, replicando el esquema de evaluación del autor.

## Benchmarks y rendimiento

El autor publica una medición antes/después sobre una parrilla congelada de 18 casos de factibilidad, evaluada con los mismos jueces:

| Metrica | Antes (base sin adaptador) | Despues (con adaptador) |
|---|---|---|
| Casos factibles resueltos (parrilla de 18) | 0/18 | 16/18 |
| Mediana de tokens validados por completado | No disponible | 31,0 |
| Coste amortizado (incluyendo fallos) | 381,0 | 33,0 |
| Mediana total de tokens validados | No disponible | 4 278,5 |

El objetivo pre-registrado (al menos 15/18 con un presupuesto de 4 500 tokens) se cumple. Los dos casos fallidos (identificados como `loupe-09-ecran` y `loupe-08-ligne`) se publican sin ocultarlos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en disco; el modelo base Qwen2.5-Coder-7B-Instruct requiere el grueso de la memoria.
- VRAM estimada para inferencia del modelo base: aproximadamente 14-16 GB en bfloat16, alrededor de 8-10 GB en cuantización de 8 bits y 5-6 GB en cuantización de 4 bits (estimación orientativa basada en el tamaño de 7B; no figura en la información proporcionada).
- GPU recomendadas: el entrenamiento del adaptador se realizó en Google Colab con GPU T4 (16 GB de VRAM), lo que confirma que el ajuste cabe en una GPU de gama media con 16 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 3090) usando cuantización de 8 o 4 bits para el modelo base.
- Opciones de despliegue: transformers con PEFT (el método documentado en la model card), vLLM y llama.cpp/Ollama para el modelo base cuantizado, aunque el adaptador LoRA debe fusionarse o cargarse con PEFT según el soporte de cada motor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aleksickx/Qwen2.5-Coder-7B-Instruct-Triade-RL-v1 | 10,09 M entrenables sobre 7B | No disponible | 16/18 en parrilla TRIADE | BSL 1.1 (adaptador) / Apache-2.0 (base) | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7 000 M | No disponible en la información | 0/18 en la misma parrilla | Apache-2.0 | Hugging Face, ampliamente disponible |
| Adaptador v1066 (mencionado en la model card) | No disponible | No disponible | No disponible | No disponible | No disponible en la información |

La comparativa directa más relevante es frente al propio modelo base, ya que el adaptador solo tiene sentido sobre Qwen2.5-Coder-7B-Instruct. No se dispone de datos de otros adaptadores LoRA comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado para una tarea muy específica (código en ensamblador x86-64/RISC-V/TLS 1.3 bajo el protocolo TRIADE); fuera de ese dominio su comportamiento no está caracterizado y puede degradar las capacidades generales del modelo base.
- El conjunto de entrenamiento es muy pequeño (44 pares, 31 admitidos) y el número de pasos es bajo (240), lo que limita la generalización.
- La evaluación se realizó con N=1 declarado explícitamente por el autor, sin múltiples semillas ni intervalos de confianza.
- Dos de los 18 casos de la parrilla siguen fallando tras el ajuste.
- La licencia BSL 1.1 restringe el uso comercial de los artefactos TRIADE; el modelo base es Apache-2.0, por lo que la combinación de licencias debe revisarse antes de un despliegue en producción.
- Idiomas soportados limitados a francés e inglés; no se documenta soporte de español.
- Riesgo de alucinación en código de bajo nivel no verificado: el propio autor emplea un juez automático y controles de integridad, lo que sugiere que la salida requiere validación.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción comunitaria ni mantenimiento continuado.
- No se documentan sesgos conocidos en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/aleksickx/Qwen2.5-Coder-7B-Instruct-Triade-RL-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Archivo del run en Zenodo (concepto): https://doi.org/10.5281/zenodo.24495491
- Versión v1.1.0 del archivo en Zenodo: https://doi.org/10.5281/zenodo.24701223
- Corpus v2.1 en Zenodo: https://doi.org/10.5281/zenodo.24479882
- Licencia BSL 1.1: https://spdx.org/licenses/BSL-1.1.html
