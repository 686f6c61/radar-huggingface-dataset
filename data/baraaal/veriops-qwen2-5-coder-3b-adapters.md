# BaraaAl/veriops-qwen2.5-coder-3b-adapters

## Resumen

VeriOps Qwen2.5-Coder-3B Adapters es un repositorio de adaptadores LoRA/QLoRA (PEFT) publicados por Baraa Albetar (usuario BaraaAl) sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct. El repositorio no contiene un modelo entrenado desde cero, sino cuatro adaptadores de post-entrenamiento controlado (SFT, GRPO-Strict, GRPO-Proxy y SFT+GRPO-Strict) destinados a tareas de generación de SQL sobre múltiples bases de datos y uso de herramientas (tool use), evaluados sobre el conjunto VeriOps-Bench de 600 tareas en distribución.

El interés del proyecto es metodológico: el autor audita fenómenos de Goodhart y brechas entre verificador y verdad en RLVR (reinforcement learning with verifiable rewards) aplicado a flujos operativos con estado. Compara un verificador estricto multi-base de datos frente a un proxy de una sola instantánea, mostrando que el SFT alcanza un 74,2 % de Strict@1 en distribución y un 100 % de validez JSON, mientras que los GRPO en frío colapsan a ~10 % de Strict@1, lo que ilustra el colapso de entropía tras SFT.

Los adaptadores tienen rango 16, alfa 32 y se aplican a 7 proyecciones lineales. El repositorio está etiquetado en inglés, con licencia MIT, y cuenta con 0 descargas y 0 me gusta en el momento de la consulta (publicado el 31 de diciembre de 2026), por lo que debe considerarse un artefacto de investigación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-3B-Instruct) con adaptadores PEFT LoRA/QLoRA |
| Parametros totales | Base de 3B; adaptadores LoRA con rango r=16 y alfa=32 sobre 7 proyecciones lineales (número de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | QLoRA (entrenamiento con cuantización); cuantizaciones de inferencia publicadas no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Adaptadores PEFT (librería peft); formato de archivo concreto no disponible |

## Arquitectura y entrenamiento

El proyecto parte del modelo Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros orientado a código e instrucciones. Sobre él se entrenan cuatro adaptadores QLoRA (r=16, alfa=32, 7 proyecciones lineales) con la librería PEFT, sobre el split en distribución de 600 tareas de VeriOps-Bench: `sft/` (SFT de 3 épocas sobre flujos de trabajo con etiquetas think y plan, con val_strict del 95,0 %), `grpo_strict/` (GRPO en frío de 100 pasos optimizando el oráculo estricto multi-base de datos, con grupo G=4 y beta=0,04), `grpo_proxy/` (GRPO en frío de 100 pasos optimizando un verificador proxy de informe de una sola instantánea, G=4 y beta=0,04) y `sft_grpo_strict/` (GRPO-Strict de 75 pasos con inicialización en caliente desde `sft/`, para estudiar empíricamente el colapso de entropía tras SFT).

La innovación técnica no reside en la arquitectura del modelo, sino en el protocolo de entrenamiento y verificación: un entorno tipo sandbox con verificador ejecutable para consultas SQL sobre varias bases de datos, más un análisis de las divergencias entre la señal de recompensa (proxy o estricta) y la verdad operativa. El estudio documenta que los GRPO en frío sobre esta tarea no superan al SFT y se degradan hasta el 10 % de Strict@1, mientras que la inicialización en caliente conserva el 74,2 % de Strict@1 del SFT.

## Capacidades

- Generación de consultas SQL sobre esquemas multi-base de datos y ejecución guiada por plan.
- Flujos estructurados con etiquetas think y plan, heredados del SFT sobre workflows en formato VeriOps.
- Tool calling y function calling aplicado a operaciones de base de datos y públicos de herramientas.
- Razonamiento de varios pasos con verificación en bucle, orientado a entornos con estado (stateful operational reasoning).
- Salida JSON válida: el 100,0 % de válidas tras cualquiera de los adaptadores, frente al 48,0 % del modelo base en la métrica JSON reportada.
- Comprensión y generación de código en inglés (el modelo base Qwen2.5-Coder es multilingüe en lenguaje de programación; los adaptadores están etiquetados solo en inglés).
- Capacidad aritmética medida por GSM8K, sin mejora apreciable respecto al base (74,0 % en todas las variantes).

## Casos de uso

- Auditoría de agentes de bases de datos: comparar el verificador estricto multi-base de datos con un proxy de una sola instantánea para detectar recompensas mal alineadas antes de desplegar un agente de SQL en producción.
- Generación asistida de SQL en pipelines de datos: el adaptador `sft/` alcanza un 74,2 % de Strict@1 en distribución y un 82,5 % de Pass@4, lo que permite usarlo como borrador de consultas revisadas por un validador ejecutable en entornos con esquema estable.
- Enrutamiento de herramientas con salida JSON: con un 100 % de validez JSON, el modelo puede conectarse a APIs internas y sistemas de tickets donde se exige respuesta estructurada y parseo sin reintentos.
- Entrenamiento de modelos pequeños de operaciones: el adaptador sirve como referencia de receta QLoRA + SFT + GRPO para tareas con verificación programática, útil en equipos que quieran replicar el protocolo con su propio oráculo.
- Integración en CI/CD de análisis de datos: usar el modelo en un paso de revisión de migraciones SQL, comprobando consistencia entre distintas bases de datos y detectando consultas que violen restricciones de esquema.
- Investigación sobre entropía y colapso de política: comparar `grpo_strict/`, `grpo_proxy/` y `sft_grpo_strict/` en experimentos de RLVR para medir la pérdida de diversidad tras el SFT y el efecto de la inicialización en caliente.
- Base para destilación y evaluación de modelos mayores: el conjunto VeriOps-Bench (600 tareas) y su oráculo estricto sirven como banco de pruebas para medir cuánto se acerca un modelo de 70B o una API comercial al oráculo antes de invertir en RLVR.

## Benchmarks y rendimiento

Datos publicados en la model card (familia Qwen2.5-Coder-3B-Instruct):

| Variante | ID Strict@1 | ID Pass@4 | Hard (T3)@1 | OOD Strict@1 | OOD Pass@4 | GSM8K | JSON |
|---|---|---|---|---|---|---|---|
| Base Qwen2.5-Coder-3B-Instruct | 11,7 % | 15,0 % | 0,0 % | 19,2 % | 29,2 % | 74,0 % | 48,0 % |
| `sft/` | 74,2 % | 82,5 % | 0,0 % | 27,5 % | 40,8 % | 74,0 % | 100,0 % |
| `grpo_strict/` | 10,8 % | 7,5 % | 0,0 % | 19,2 % | 28,3 % | 74,0 % | 100,0 % |
| `grpo_proxy/` | 10,0 % | 10,0 % | 0,0 % | 20,8 % | 28,3 % | 74,0 % | 100,0 % |
| `sft_grpo_strict/` | 74,2 % | 81,7 % | 0,0 % | 25,0 % | 37,5 % | 74,0 % | 100,0 % |

Lectura de los datos: el SFT multiplica por más de seis el Strict@1 del base en distribución (11,7 % → 74,2 %), pero la generalización fuera de distribución sube solo 8,3 puntos (19,2 % → 27,5 %) y las tareas duras (T3) quedan en 0,0 % en todas las variantes. Ninguna versión mejora GSM8K, lo que indica que el post-entrenamiento no altera la competencia aritmética general del base. No se han publicado resultados de comparación con otros modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base de 3B más adaptadores: aproximadamente 6-8 GB en FP16 (solo pesos) y del orden de 3-5 GB con cuantización de 8 o 4 bits; el adaptador añade una cantidad marginal de memoria.
- GPU recomendadas para servicio: NVIDIA A10G, L4, A100 40 GB o H100 80 GB; para un único usuario, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB o superiores.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 6 GB de VRAM en FP16 y en tarjetas de 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: PEFT + Transformers (carga indicada en la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp u Ollama tras fusionar el adaptador y exportar a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para entrenamiento (replicación del protocolo): QLoRA con r=16, alfa=32 y 7 proyecciones es viable en una GPU de 16-24 GB; no se han publicado tiempos ni consumo de cómputo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea SQL/tool | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriOps QLoRA sobre Qwen2.5-Coder-3B | 3B base + adaptadores | No disponible | Strict@1 74,2 % (ID), JSON 100 % | MIT | Hugging Face, 0 descargas |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | No disponible | Strict@1 11,7 % (ID), JSON 48,0 % | Apache 2.0 (según el modelo base; no verificable en la información proporcionada) | Hugging Face |
| Modelos de la familia Qwen2.5-Coder (1.5B/7B/14B/32B) | 1,5B-32B | No disponible | No disponible | Según el modelo base | Hugging Face |
| Otros adaptadores LoRA de terceros sobre Qwen2.5-Coder-3B | 3B base + LoRA | No disponible | No disponible | Variable | Hugging Face |

Advertencia: solo el modelo base cuenta con datos publicados en la model card; no hay información disponible sobre modelos comparables en la tarea VeriOps-Bench, por lo que la comparativa se limita al propio base y a la familia del base.

## Limitaciones y advertencias

- Rendimiento nulo en tareas duras: todas las variantes reportan 0,0 % en Hard (T3)@1, por lo que el adaptador no es fiable en casos complejos.
- Brecha OOD: la mejora en distribución (74,2 %) no se traslada a fuera de distribución (27,5 %), señal clara de sobreajuste al bench de entrenamiento.
- GRPO en frío degrada la calidad: `grpo_strict/` y `grpo_proxy/` quedan en ~10 % de Strict@1, peor que el SFT; no deben elegirse como adaptador de producción.
- Riesgo de alucinación de esquema y sentencias SQL cuando el esquema no coincide con los patrones de entrenamiento (VeriOps-Bench), especialmente fuera de dominio.
- Idiomas: etiquetado solo en inglés; el comportamiento en castellano no está evaluado.
- Sesgos: no se han publicado análisis de sesgo de los adaptadores; hereda los del modelo base Qwen2.5-Coder-3B.
- Licencia MIT: permite uso comercial y redistribución, pero conviene revisar también la licencia del modelo base (Qwen) antes de desplegar.
- Madurez: repositorio con 0 descargas y 0 me gusta, publicado en diciembre de 2026; sin validación externa ni mantenimiento demostrado.
- Metodología de evaluación: las métricas se basan en un oráculo propio (VeriOps) con 600 tareas en distribución; no son comparables con benchmarks estandarizados como Spider o BIRD sin adaptación.
- No hay información sobre contexto efectivo, latencia o capacidad de procesamiento en paralelo; estos datos deben medirse en el entorno de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BaraaAl/veriops-qwen2.5-coder-3b-adapters
- Dataset VeriOps-Bench: https://huggingface.co/datasets/BaraaAl/veriops-bench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Código y sandbox del verificador: https://github.com/BaraaAlb/veriops
- Preprint (PDF): https://github.com/BaraaAlb/veriops/blob/main/paper/main.pdf
- Registro Zenodo (DOI): https://doi.org/10.5281/zenodo.25836043
