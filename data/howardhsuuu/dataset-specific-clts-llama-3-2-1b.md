# HowardHsuuu/dataset-specific-clts-llama-3.2-1b

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo al uso, sino un conjunto de transcoders entre capas (cross-layer transcoders, CLT) adaptados a dominios concretos sobre Llama 3.2 1B. Los CLT son herramientas de interpretabilidad mecanicista: aproximan la computación de un transformer mediante un autoencoder disperso que lee una activación residual intermedia y reconstruye la salida de la MLP, de modo que cada característica aprendida puede rastrearse a través de las 16 capas del modelo base. El autor, HowardHsuuu, parte del CLT genérico `mntss/clt-llama-3.2-1b-524k` y lo especializa en el dominio de completado de hechos extraído de Natural Questions.

El interés técnico reside en que ofrece dos estrategias de especialización comparables bajo un protocolo de evaluación bloqueado: un adaptador residual de 1.024 características plegado sobre el CLT original y un ajuste fino de todos los parámetros. Ambos se exportan en formato circuit-tracer (bfloat16, un fichero safetensors de encoder y otro de decoder por capa) y en el formato nativo de CLT-Forge para reentrenamiento. El repositorio pesa 188,2 GB y la licencia figura como "other", sujeta a los términos de Llama 3.2.

Es relevante ahora porque proporciona artefactos reproducibles para estudiar cómo cambia la estructura de características de un modelo cuando se especializa, con métricas de reconstrucción, acuerdo top-1 y sustitución de modelo medidas sobre 2.048 ejemplos de test, además de comparaciones de grafos de atribución sobre 200 prompts emparejados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder (CLT) con activaciones JumpReLU sobre Llama 3.2 1B; lee `hook_resid_mid` y reconstruye `hook_mlp_out` en 16 capas |
| Parametros totales | No disponible (el CLT no es un modelo generativo; el base es Llama 3.2 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en bfloat16 |
| Idiomas soportados | No disponible (el corpus de especialización es Natural Questions, mayoritariamente inglés) |
| Licencia | other (sujeta a los términos de Llama 3.2 y del checkpoint upstream) |
| Formato de pesos | safetensors (export circuit-tracer: `config.yaml`, `export.json`, encoder y decoder por capa); formato nativo CLT-Forge en subcarpetas `forge` y `forge_4way` |
| Caracteristicas por capa | 33.792 (residual) / 32.768 (full) |
| Posiciones de entrenamiento | 4.718.592 en ambos casos |
| Libreria | clt-forge |
| Tamano del repositorio | 188,2 GB |

## Arquitectura y entrenamiento

El CLT base es un transcoder entre capas que sustituye la computación de la MLP en cada una de las 16 capas de Llama 3.2 1B: toma la activación residual de la capa correspondiente, la proyecta a un espacio disperso de características con activación JumpReLU y reconstruye la salida de la MLP. Al abarcar todas las capas simultáneamente, permite construir grafos de atribución que conectan características de entrada con características de salida a través del modelo, lo que es la base del análisis de circuitos.

La especialización se realizó sobre un corpus de completado de hechos derivado de `lighteval/natural_questions_clean`, con ejemplos en el formato `Question: <question>\nAnswer: <short answer>`; validación y test conservan un hecho por fila. Se comparan dos métodos: (a) un adaptador residual de 1.024 características plegado en el CLT base, que da 33.792 características por capa, y (b) un ajuste fino de todos los parámetros con 32.768 características por capa. Los puntos de operación se seleccionaron únicamente sobre el split de validación igualando el L0 total del CLT original sumado sobre las 16 capas, y se bloquearon antes de evaluar en test y fuera de dominio. Los umbrales globales de escala positiva son 1,4669679095979213 para el residual y 0,943084792237925 para el full; estos valores son controles de evaluación y no están incorporados en los pesos.

## Capacidades

- Reconstrucción de activaciones: aproxima la salida de la MLP de Llama 3.2 1B a partir de la activación residual intermedia, con EV-F de 0,7641 (residual) y 0,7940 (full) sobre el test de completado de hechos.
- Interpretabilidad mecanicista: permite extraer características dispersas por capa y construir grafos de atribución entre capas para analizar circuitos.
- Análisis de sustitución de modelo: reproduce el comportamiento del modelo base en el dominio de especialización con una tasa de sustitución de 0,889 (residual) y 0,929 (full).
- Exportación interoperable: los checkpoints se cargan directamente en circuit-tracer y en CLT-Forge para entrenamiento continuado o reproducción del paso de exportación.
- Verificación de integridad: `manifest.json` incluye valores SHA-256 para ambos formatos.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un artefacto de análisis, no un modelo desplegable.

## Casos de uso

- Investigación en interpretabilidad de Llama 3.2 1B: cargar el subconjunto `factual_completion/full/circuit_tracer` y extraer características por capa para estudiar qué direcciones del espacio residual codifican hechos concretos de Natural Questions.
- Análisis de circuitos con grafos de atribución: usar las exportaciones circuit-tracer para generar grafos sobre prompts emparejados y comparar la superposición top-10 con el CLT original (90 % en residual, 84 % en full).
- Estudio de especialización de dominios: comparar el adaptador residual frente al ajuste fino completo para medir el coste en comportamiento fuera de dominio de cada estrategia, usando los artefactos completos de la ejecución en lugar de la tabla in-domain.
- Auditoría de fidelidad de reconstrucción: emplear las métricas EV-F, MSE, KL y acuerdo top-1 sobre el split de test de 2.048 ejemplos como referencia para validar nuevos CLT entrenados con la misma receta.
- Reproducción de experimentos: reentrenar desde las subcarpetas `forge` y `forge_4way` con el launcher del repositorio `clt-training` (rama `howard/organized-pipeline`) y verificar los SHA-256 del manifiesto.
- Diagnóstico de intervenciones causales: ejecutar las intervenciones sobre los 10 prompts del directorio de ejecución como comprobación cualitativa del efecto de características individuales, sin tratarlas como estimación poblacional.
- Docencia y divulgación: ilustrar con un modelo pequeño (1B) y artefactos públicos cómo se descompone la MLP de un transformer en características dispersas interpretables.

## Benchmarks y rendimiento

Resultados sobre el split de test de completado de hechos (2.048 ejemplos), con L0 total emparejado:

| CLT | Total L0 | EV-F | MSE | KL | Acuerdo top-1 | Sustitución de modelo |
|---|---:|---:|---:|---:|---:|---:|
| original | 233,286 | 0,6430 | 0,003529 | 2,121 | 0,346 | 0,852 |
| residual | 233,354 | 0,7641 | 0,002476 | 1,312 | 0,605 | 0,889 |
| full | 233,486 | 0,7940 | 0,002066 | 0,996 | 0,646 | 0,929 |

Comparación de grafos de atribución sobre 200 prompts emparejados (mismos documentos, posiciones y objetivos):

| CLT | Sustitución en grafo | Proporción de error directo | Solapamiento top-10 con el original | Proporción de características nuevas |
|---|---:|---:|---:|---:|
| original | 0,671 | 27,4 % | 100 % | 0,0 % |
| residual | 0,773 | 20,0 % | 90 % | 11,4 % |
| full | 0,786 | 18,4 % | 84 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 188,2 GB, pero basta descargar una única subcarpeta. Los pesos se distribuyen en bfloat16, por lo que la inferencia de un CLT requiere cargar encoder y decoder de las 16 capas.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del artefacto y el uso de bfloat16, se requiere una GPU con soporte de bfloat16 (A100, H100, L40S o RTX 4090 en adelante) para cargar los checkpoints completos.
- GPU de consumo: no confirmado; el modelo base Llama 3.2 1B cabe holgadamente en GPUs de consumo, pero el CLT añade 32.768 a 33.792 características por capa en 16 capas, lo que incrementa sustancialmente el uso de memoria frente al modelo base.
- Despliegue: circuit-tracer para carga e inferencia de los CLT; CLT-Forge para entrenamiento continuado; descarga selectiva mediante `snapshot_download` con `allow_patterns`. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Base | Características por capa | Enfoque | EV-F (test) | Licencia |
|---|---|---:|---|---:|---|
| Este repo (residual) | Llama 3.2 1B | 33.792 | Adaptador residual de 1.024 características | 0,7641 | other |
| Este repo (full) | Llama 3.2 1B | 32.768 | Ajuste fino completo | 0,7940 | other |
| `mntss/clt-llama-3.2-1b-524k` | Llama 3.2 1B | No disponible | CLT genérico de partida | 0,6430 | No disponible |

No se dispone de datos comparativos con CLT de otros tamaños o de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento e hiperparámetros del CLT original no están documentados en su model card, lo que limita la reproducibilidad completa de la línea base.
- El ajuste fino completo mejora la reconstrucción in-domain más que el adaptador residual, pero también altera más el comportamiento fuera de dominio; la tabla in-domain no debe interpretarse como un ranking general de calidad.
- Los resultados de intervención causal sobre 10 prompts son diagnósticos, no una estimación poblacional.
- El piloto histórico Natural Questions 1M (etiqueta `nq-1m-pilot`) usó otra representación de datos y otro protocolo de evaluación, por lo que no es comparable con las tablas anteriores.
- El corpus de especialización es de completado de hechos en inglés; no hay evidencia de comportamiento en otros idiomas o dominios.
- Uso comercial restringido por los términos aplicables de Llama 3.2 y del checkpoint upstream; la licencia figura como "other" y debe verificarse antes de cualquier despliegue.
- No es un modelo para generar texto ni para tareas de producción de NLP: usarlo como tal produciría resultados sin sentido.
- Riesgo de alucinación y sesgos: no aplica directamente al CLT, pero las características aprendidas heredan los sesgos del modelo base y del corpus de Natural Questions.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HowardHsuuu/dataset-specific-clts-llama-3.2-1b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- CLT de partida: https://huggingface.co/mntss/clt-llama-3.2-1b-524k
- Dataset de especialización: https://huggingface.co/datasets/lighteval/natural_questions_clean
- Rama del pipeline de entrenamiento: https://github.com/leonardofhy/clt-training/tree/howard/organized-pipeline
- Revisión exacta de la ejecución: https://github.com/leonardofhy/clt-training/tree/factual-completion-20261108-source (commit `09b091bfe39f462bf126053c3cea78740e9977a4`)
