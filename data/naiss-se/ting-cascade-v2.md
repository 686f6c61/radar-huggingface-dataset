# naiss-se/ting-cascade-v2

## Resumen

`naiss-se/ting-cascade-v2` es un sistema de decisión en cascada de tres niveles (4B, 8,5B y 31B) publicado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y orientado a tareas de decisión en sueco e inglés. No es un modelo monolítico, sino un enrutador calibrado con umbrales congelados que reparte cada consulta entre un modelo de puerta rápido de 4B, un backbone de decisión de 8,5B y un verificador cruzado de 31B, activando este último solo en el 6,3 %–12,6 % de los casos inciertos.

Su relevancia radica en el compromiso entre precisión y coste computacional: en el benchmark Open SwedishDecisionBench v1 resuelve el 64,6 % de las decisiones con el modelo de 4B con una precisión selectiva del 100,00 %, lo que reduce los parámetros efectivos a 10,7B frente a los 22,1B del modo completo. En el conjunto ciego (Blind Audit v1) alcanza una puntuación SDB de 98,20 con un 97,59 % de exactitud. El repositorio es de código y configuración Apache-2.0, con pesos de los modelos constituyentes bajo licencias abiertas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de modelos transformer con enrutamiento por confianza (conformal cascade) en tres niveles: 4B → 8,5B → 31B |
| Parametros totales | 43,5B sumando los tres niveles (4B + 8,5B + 31B); parametros efectivos entre 10,7B y 22,1B segun configuracion |
| Parametros activos | No es MoE; los parametros activos dependen del enrutamiento (10,7B–22,1B efectivos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el nivel 1 se referencia en BF16: `NVIDIA-Nemotron-3.5-Decision-8B-BF16`) |
| Idiomas soportados | Sueco (sv) e ingles (en) |
| Licencia | Apache-2.0 para el codigo y la configuracion del enrutador; los pesos constituyentes siguen sus licencias: Apache-2.0 (`ting-qwen35-4b-v1`), OpenMDW-1.1 (`ting-nemotron35-8b-v2*`) y terminos Gemma (`gemma-4-31b-it`) |
| Formato de pesos | No disponible (el repositorio no contiene pesos: 0,0 GB; incluye `cascade_config.json` y `run_ting_cascade_v2.py`) |

## Arquitectura y entrenamiento

El sistema implementa una cascada conformal de tres niveles con umbrales congelados. El nivel 0 es un modelo de puerta de 4B (`naiss-se/ting-qwen35-4b-v1`) con un umbral estricto τ₀ = 0,995 que resuelve el 64,6 % de las decisiones dentro de dominio con precisión selectiva del 100,00 %; ante cambios de dominio detecta el desplazamiento y se abstiene automáticamente en el 88,3 %–94,9 % de los casos fuera de distribución. El nivel 1 es un backbone de decisión calibrado de 8,5B (`naiss-se/ting-nemotron35-8b-v2` o su variante OOD, más `NVIDIA-Nemotron-3.5-Decision-8B-BF16`) que resuelve los casos escalados mediante fusión de probabilidades calibradas. El nivel 2 es un verificador de familia cruzada de 31B (`google/gemma-4-31b-it`, 0-shot, formato chat, modo de razonamiento desactivado) que solo se activa en el 6,3 %–12,6 % de los casos inciertos o con desacuerdo, buscando decorrelación de errores entre familias de modelos.

La calibración está congelada y no se realizó adaptación a los datos ciegos ("zero-peeking"). El repositorio incluye la configuración completa de umbrales, pesos y repositorios de componentes (`cascade_config.json`) y un script de evaluación reproducible extremo a extremo (`run_ting_cascade_v2.py`). No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Decisión clasificatoria calibrada con puntuaciones de confianza y abstención selectiva (selective prediction).
- Enrutamiento adaptativo por confianza: el nivel 0 se abstiene ante desplazamiento de dominio y escala a niveles superiores.
- Fusión de probabilidades calibradas entre modelos de distinto tamaño y familia.
- Verificación cruzada entre familias de modelos para reducir errores correlacionados.
- Evaluación de contrafactuales ("WhatIf"), con un 99,5 % en el conjunto ciego y un 94,5 % en el conjunto abierto.
- Soporte bilingüe sueco-inglés.
- Despliegue con parámetros efectivos reducidos (10,7B en modo Open, 17,0B–22,1B en modo Blind), lo que abarata la inferencia en producción.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling ni agentes; el sistema está orientado a decisión.

## Casos de uso

- Moderación y clasificación de contenido en sueco: el nivel 0 de 4B resuelve la mayoría de casos con precisión selectiva del 100 % y solo escala los ambiguos, reduciendo el coste por consulta.
- Triaje de solicitudes administrativas públicas: el enrutamiento por confianza permite derivar automáticamente los casos claros y enviar los inciertos a revisión humana o a un modelo mayor.
- Detección de desplazamiento de dominio en producción: la abstención automática del 88,3 %–94,9 % ante datos fuera de distribución sirve como mecanismo de seguridad para no emitir decisiones no fiables.
- Evaluación de políticas o escenarios contrafactuales: la métrica WhatIf del 99,5 % en el conjunto ciego indica idoneidad para análisis de decisiones condicionales.
- Sistemas de decisión con requisitos de calibración: el ECE de 0,0075–0,0160 y el AURC de 0,0015 permiten integrar las probabilidades del modelo en pipelines que exijan confianza bien calibrada.
- Investigación en cascadas conformales: el repositorio incluye configuración y script de evaluación reproducibles para replicar y extender el método.
- Despliegue con presupuesto limitado de GPU: el modo Open con 10,7B efectivos permite servir decisiones en hardware más modesto que un modelo único de 31B.

## Benchmarks y rendimiento

| Configuracion | Benchmark | SDB Score | Acc (%) | Macro-F1 (%) | ECE ↓ | AURC ↓ | Sel@90% | WhatIf (%) | Reparto de niveles (4B / 8,5B / 31B) | Parametros efectivos |
|---|---|---|---|---|---|---|---|---|---|---|
| Ting Cascade v2 (τ₀=0,999) | Closed Blind v1 | 98,20 | 97,59 | 97,23 | 0,0160 | 0,0015 | 99,42 | 99,5 | 5,1 % / 88,6 % / 6,3 % | 22,1B |
| Ting Cascade v2 Unified (τ₀=0,999, τ₁=0,96) | Closed Blind v1 | 97,72 | 97,26 | 96,89 | 0,0111 | 0,0016 | 99,34 | 96,0 | 5,1 % / 82,3 % / 12,6 % | 17,0B |
| Ting Cascade v2 Unified (τ₀=0,995, τ₁=0,92) | Open SDB v1 | 96,63 | 96,96 | 92,14 | 0,0075 | 0,0015 | 99,65 | 94,5 | 64,6 % / 26,2 % / 9,3 % | 10,7B |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 4B en BF16 requiere aproximadamente 8 GB de VRAM, uno de 8,5B unos 17 GB y uno de 31B unos 62 GB, sin contar el overhead de ejecución; estas cifras son estimaciones genericas y no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; el nivel 0 de 4B es el unico que previsiblemente cabe en GPU de consumo, pero el autor no publica requisitos.
- Opciones de despliegue: el repositorio incluye `run_ting_cascade_v2.py` para evaluación reproducible; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El sistema es una cascada de decisión específica para sueco e inglés y no se han publicado comparaciones con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/ting-cascade-v2` | 43,5B totales; 10,7B–22,1B efectivos | No disponible | SDB 96,63 (Open) / 98,20 (Blind) | Apache-2.0 (codigo) y licencias de componentes | Repositorio de configuracion y scripts; pesos en repos separados |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB y no contiene pesos: solo incluye configuracion, script de evaluación y figuras. Es necesario descargar los modelos constituyentes por separado.
- El sistema está especializado en decisión clasificatoria; no es un modelo generativo general y no se documentan capacidades de texto libre, codigo o vision.
- Solo cubre sueco e ingles; no hay soporte documentado para otros idiomas.
- Las licencias son mixtas: el nivel 2 usa `google/gemma-4-31b-it` bajo terminos Gemma, que imponen restricciones adicionales para uso comercial; el nivel 1 usa OpenMDW-1.1. Revisar cada licencia antes de desplegar en produccion.
- Los umbrales están congelados para los benchmarks citados; el rendimiento fuera de esos dominios depende de la capacidad de abstención del nivel 0 y no está garantizado.
- No se publican datos de sesgos, riesgo de alucinacion ni comportamiento en dominios distintos de los evaluados.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay validacion independiente de la comunidad.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/naiss-se/ting-cascade-v2
- Modelo nivel 0: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Modelo nivel 1: https://huggingface.co/naiss-se/ting-nemotron35-8b-v2
- Modelo nivel 1 (variante OOD): https://huggingface.co/naiss-se/ting-nemotron35-8b-v2-ood
- Modelo nivel 2: https://huggingface.co/google/gemma-4-31b-it
- Leaderboards en vivo: https://ai.naiss.se/ting/leaderboard/
