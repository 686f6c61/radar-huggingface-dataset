# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix` es un modelo de lenguaje de investigación de 76,6 millones de parámetros desarrollado por el usuario dimitarpg13 dentro de su serie "semsimula" (Semantic Simulation). No es un transformer: se trata de un "conservative language model" de primer orden basado en mecánica lagrangiana, con un potencial escalar y fuerzas de par de campo medio, sin bloque de atención. Está entrenado para generación de texto en inglés sobre código Python del corpus CodeParrot clean.

El modelo es el brazo "mixture pair force" (FO-b-PM2-CODE-mix) de la generación 3 de la escalera de ablaciones del autor: sustituye la fuerza de par enrutada por una mezcla de tres términos gaussianos calculada sobre todos los tokens anteriores mediante 256 características aleatorias fijas (random Fourier features) en tiempo lineal, eliminando la red de puntuación y el enrutado top-16. Se entrena con exactamente 315.392.000 tokens, el mismo presupuesto que su gemelo enrutado, y alcanza una perplejidad de validación asentada de 5,692 frente a 5,62 del enrutado y 5,68 del gemelo sin fuerza de par.

Su relevancia es exclusivamente investigadora: documenta un resultado negativo en un estudio preregistrado (las tres predicciones CX1, CX2 y CX3 fallaron), mostrando que la fuerza de par mezclada no recupera la ganancia de la enrutada en código y queda 0,24 % por detrás de no usar ninguna fuerza de par, y 14,76 % por detrás de un GPT-2 emparejado en los mismos tokens (PPL 4,96).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo de primer orden con potencial escalar gaussiano anisotropo, mecanica lagrangiana, dos pozos de modo Poisson (PM2) y fuerza de par de campo medio por mezcla (random Fourier features, 256 caracteristicas); integrador BAOAB |
| Parametros totales | 76.586.366 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; repo de 0,3 GB); no se indica safetensors ni GGUF |

Otras especificaciones declaradas por el autor: `d384`, `l2`, `none`, `norc` (sin router), `pm2`, `pmx16`, `sr2`, `fob`, `vfmix` (variante de mezcla de fuerza); tasa de aprendizaje con schedule WSD; 19.250 pasos de entrenamiento de tamaños 32 × 512.

## Arquitectura y entrenamiento

La arquitectura abandona el transformer y el mecanismo de atención. El modelo define un potencial escalar sobre el espacio de estados de los tokens, con dos pozos correspondientes a registros de modo Poisson, y evoluciona la secuencia mediante dinámica lagrangiana de primer orden integrada con el esquema BAOAB (variante de integración estocástica usada en dinámica molecular), con geometría riemanniana y métrica de Jacobi. La innovación de esta variante concreta es la fuerza de par "router-free": en lugar de una red de puntuación que selecciona 16 tokens anteriores (top-16) y una red de distancias por cabeza, se usa una mezcla de tres términos gaussianos sobre cada token anterior, cada uno evaluado con 256 características aleatorias fijas (random Fourier features) en tiempo lineal. Esto añade 13.480 parámetros respecto al brazo enrutado (proyección de distancia 32 × 384, una matriz 17 × 17 por cabeza y 36 anchuras de banda y pesos); la cabeza de puntuación y la red de distancias del router permanecen en el modelo pero no se usan.

El entrenamiento se realizó en una única sesión sobre `codeparrot/codeparrot-clean-train` (Python), con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), schedule WSD sobre 16.250 pasos seguido de 3.000 pasos a la tasa mínima, semilla 0 y los mismos lotes que el brazo enrutado para que las evaluaciones estén emparejadas paso a paso. No se menciona RLHF ni DPO. La salud del entrenamiento se documenta: 19.250 pasos en 4,4 h en una Colab A100 de 80 GB, mediana de 0,80 s por paso, pico máximo de memoria de 18,9 GB, sin reinicios ni pasos omitidos; la norma del gradiente superó 1,0 en 63 de 385 pasos registrados (59 en los primeros 5.000).

## Capacidades

- Generación de texto autoregresiva en inglés, orientada al dominio de código Python.
- Modelado de secuencias no transformer: no hay atención; la dependencia entre tokens se modela mediante potenciales y fuerzas de par de campo medio.
- Capacidad de investigación: ablación preregistrada de mecanismos (fuerza de par enrutada, mezclada o ausente) con presupuesto de tokens emparejado.
- Etiquetas y modo de razonamiento explícito (thinking mode): no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible; la model card no lo declara.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Visión y audio: no disponibles.

## Casos de uso

- Estudio de ablación de mecanismos en modelos de lenguaje: el modelo permite comparar, con datos, pasos y semilla emparejados, el efecto de una fuerza de par mezclada frente a una enrutada y frente a ninguna, útil para investigadores que analizan qué componente aporta capacidad en arquitecturas physics-informed.
- Validación de alternativas al mecanismo de atención: sirve como referencia reproducible de un modelo sin bloque de atención entrenado a escala de ~76 M de parámetros y 315 M de tokens en código Python.
- Investigación en modelos de lenguaje conservativos: el potencial escalar, la métrica de Jacobi y las características aleatorias fijas documentan una ruta concreta para modelos basados en energía con dinámica lagrangiana.
- Construcción de benchmarks de perplejidad en código: el valor de PPL 5,692 sobre `codeparrot/codeparrot-clean-valid` a bloque 512 proporciona una cifra de referencia frente a un GPT-2 emparejado (4,96).
- Reproducción de estudios preregistrados: la model card documenta predicciones CX1–CX3, resultados y enlaces a notas de setup, útil para trabajos que requieran trazabilidad metodológica completa.
- Análisis de salud de entrenamiento en GPU: los registros (4,4 h, 0,80 s/paso, 18,9 GB de pico en A100 80 GB) sirven como referencia de coste para replicar protocolos de entrenamiento con schedule WSD.
- Generación de fragmentos probabilísticos de código Python: como modelo de lenguaje entrenado en CodeParrot clean, puede muestrear continuaciones de código, aunque con calidad sustancialmente inferior a un transformer equivalente (no recomendado para producción).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), evaluados sobre `codeparrot/codeparrot-clean-valid`, split validation:

| Modelo | Fuerza de par | Parametros | PPL asentada (bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| **este modelo** (FO-b-PM2-CODE-mix) | mezcla sobre todos los tokens anteriores | 76.586.366 | 5,69 | — |
| FO-b-PM2-CODE | enrutada (top-16 con cabeza de puntuación) | 76.572.886 | 5,62 | +1,26 % |
| FO-b-PM2-CODE-NP | ninguna | 76.435.083 | 5,68 | +0,24 % |
| GPT-2 emparejado, mismos tokens de codigo (L = 8, no en el Hub) | (transformer) | no disponible | 4,96 | +14,76 % |

Detalles adicionales declarados: la PPL asentada es la media de las tres últimas evaluaciones (5,59, 5,70 y 5,79) en los pasos 18.000, 18.500 y 19.000; el mejor valor fue 5,59 en el paso 18.000. Las predicciones preregistradas CX1 (5,56–5,68), CX2 (por debajo del gemelo sin fuerza de par) y CX3 (recuperar al menos tres cuartas partes de la ganancia de la fuerza enrutada) constan como MISS: la ganancia enrutada fue 1,01 % y la fracción recuperada, −0,24. La brecha se abre durante la fase de decaimiento del schedule: entre los pasos 4.000 y 12.500 ambas curvas se mantienen a menos de 0,007 nats, y desde el paso 13.000 la mezcla queda por detrás en todas las evaluaciones (0,006–0,013 nats). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta un pico de 18,9 GB durante entrenamiento en una Colab A100 de 80 GB con tamaño de lote 32 y longitud 512; el repo pesa 0,3 GB. Para inferencia en precisión completa de los ~76,6 M de parámetros cabría esperar del orden de 1 GB de pesos más memoria de activaciones y estado, aunque no se publican cifras de inferencia.
- GPU recomendadas para replicación de entrenamiento: A100 80 GB (entorno reportado). Para inferencia, cualquier GPU consumidora moderna con al menos 8 GB sería suficiente por tamaño de parámetros, aunque el dato no está confirmado por el autor.
- Cabida en GPU de consumo: probable pero no confirmada; no se publican pruebas.
- Opciones de despliegue: no disponibles. Los tags listan `text-generation` y `library_name: pytorch`, pero no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF no está indicado. El modelo requiere código PyTorch personalizado del autor (integrador BAOAB, métrica de Jacobi), no un runner estándar.
- Latencia y throughput: mediana de 0,80 s por paso de entrenamiento (lote 32 × 512) en A100 80 GB; no hay cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | PPL (CodeParrot clean, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| este modelo (semsimula FO-b-PM2-CODE-mix) | conservativa, sin atencion, fuerza mezcla | 76.586.366 | no disponible | 5,69 | CC-BY-4.0 | Hugging Face |
| semsimula FO-b-PM2-CODE | conservativa, sin atencion, fuerza enrutada | 76.572.886 | no disponible | 5,62 | CC-BY-4.0 (por verificar en su card) | Hugging Face |
| semsimula FO-b-PM2-CODE-NP | conservativa, sin atencion, sin fuerza de par | 76.435.083 | no disponible | 5,68 | CC-BY-4.0 (por verificar en su card) | Hugging Face |
| GPT-2 emparejado (L = 8, mismos tokens) | transformer | no disponible | no disponible | 4,96 | no disponible | no disponible (no en el Hub) |

Las alternativas más directas son los otros brazos de la misma colección; frente a ellos, este modelo no mejora ni al enrutado ni al que prescinde de fuerza de par, y queda muy lejos del transformer emparejado.

## Limitaciones y advertencias

- Calidad inferior a un transformer emparejado: PPL 5,69 frente a 4,96 del GPT-2 de la comparación (+14,76 %); no es apto para generación de código en producción.
- Resultado negativo en estudio preregistrado: las tres predicciones (CX1, CX2, CX3) fallaron; la fuerza de par mezclada no recupera la ganancia de la enrutada y queda por detrás de no usar fuerza de par.
- Licencia CC-BY-4.0: permite uso comercial con atribución y compartir igual; no restringe acceso, pero exige cumplir sus términos.
- Solo inglés y específicamente código Python: el dominio de entrenamiento es CodeParrot clean (Python), sin datos multilingües ni de otros lenguajes.
- Alcance limitado: 76,6 M de parámetros y 315,4 M de tokens; no hay evidencia de capacidades de razonamiento complejo, tool calling o agentes.
- Riesgo de alucinación: inherente a un modelo de lenguaje de este tamaño y dominio; se debe esperar al muestrear código no verificable.
- Sin información de sesgos, cuantizaciones soportadas ni inferencia estándar; el despliegue requiere código PyTorch personalizado del autor.
- Arquitectura no estándar: al no ser transformer ni tener bloque de atención, no es compatible con ecosistemas habituales (transformers, vLLM) sin adaptación.
- Fecha de creación y actualización muy recientes (diciembre de 2026) y paper en preparación (referencias a notas companion), por lo que los detalles pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix
- FO-b-PM2-CODE (brazo enrutado): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- FO-b-PM2-CODE-NP (gemelo sin fuerza de par): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob
- Coleccion Gen 3 mean-field pair force: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Notas de setup y puntuacion (The_Mixture_Pair_Force_Arm.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Datasets: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train y https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
