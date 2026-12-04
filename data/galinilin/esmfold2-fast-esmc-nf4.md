# galinilin/ESMFold2-Fast-esmc-nf4

## Resumen

ESMFold2-Fast-esmc-nf4 es una versión cuantizada en 4 bits (NF4) de ESMFold2-Fast, un modelo de predicción de estructura tridimensional de proteínas desarrollado por Chan Zuckerberg Biohub. El modelo original predice la conformación 3D de una cadena proteica a partir de su secuencia de aminoácidos, empleando como codificador de secuencia un modelo de lenguaje de proteínas ESM C 6B congelado que representa aproximadamente 12 de los 13 GB de pesos totales.

La innovación de este checkpoint es que solo el codificador ESM C se almacena en bitsandbytes NF4 (bloques de 64, cómputo en fp16), mientras que el tronco de plegado, la cabeza de estructura y la cabeza de confianza permanecen en fp32. Con ello, el pico de memoria GPU baja de 26,9 GB a 6,2 GB, permitiendo plegar proteínas en una GPU T4 gratuita de 16 GB. El modelo cuenta con 6.533.751.875 parámetros y un repositorio de 4,3 GB.

Es relevante ahora porque democratiza la predicción de estructura proteica de alta calidad en hardware de consumo, manteniendo una precisión prácticamente idéntica al modelo original en fp32, con licencia MIT que permite uso comercial y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold2 (codificador ESM C 6B congelado + tronco de plegado + cabeza de estructura y cabeza de confianza) |
| Parametros totales | 6.533.751.875 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado hasta 600 residuos en T4; 800 residuos agota memoria) |
| Tipos de cuantizacion | NF4 (bitsandbytes, bloques de 64, cómputo fp16) para ESM C; fp32 para tronco y cabezas |
| Idiomas soportados | no disponible (modelo de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, transformers) |

## Arquitectura y entrenamiento

ESMFold2-Fast combina un codificador de secuencia ESM C 6B congelado, que transforma la secuencia de aminoácidos en representaciones, con un tronco de plegado y cabezas de estructura y confianza que generan coordenadas 3D mediante un proceso de difusión. En este checkpoint, el codificador ESM C se cuantiza a NF4 con bloques de 64 y cómputo en fp16, mientras que el resto de componentes se mantienen en fp32. La cuantización del tronco no es viable en la versión de transformers empleada, ya que bitsandbytes lo almacena como bytes y el kernel SiLU los rechaza; además, el tronco es de tamaño reducido.

El modelo original fue desarrollado por Chan Zuckerberg Biohub y entrenado para predicción de estructura proteica. No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable es la cuantización selectiva del codificador, que reduce drásticamente el uso de memoria sin degradar la precisión de plegado, y el uso de un sampler de difusión con parámetros configurables (número de bucles, pasos de muestreo y muestras).

## Capacidades

- Predicción de estructura 3D de proteínas a partir de secuencia de aminoácidos (salida en formato PDB).
- Plegado de cadenas simples con precisión medida por lDDT-Cα y TM-score.
- Generación de estructuras mediante muestreo de difusión configurable (num_loops, num_sampling_steps, num_diffusion_samples).
- Estimación de confianza por residuo mediante cabeza de confianza dedicada.
- Inferencia en GPU de 16 GB (T4) gracias a la cuantización NF4 del codificador.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje generativo).
- No dispone de capacidades multilingües, visión ni audio.
- No dispone de modo de razonamiento (thinking mode).

## Casos de uso

- Predicción de estructura proteica en investigación académica: el modelo pliega secuencias de hasta 600 residuos en una T4 con 11,9 GB de memoria, lo que permite a laboratorios sin GPUs de gama alta obtener estructuras 3D de proteínas naturales para estudios estructurales.
- Enseñanza de bioinformática: al caber en una GPU de consumo de 16 GB y requerir solo 6,2 GB de pico, se puede desplegar en aulas o portátiles con GPU para demostrar el flujo secuencia-estructura con código Python mínimo.
- Análisis de variantes proteicas: al mantener precisión cercana a fp32 (lDDT-Cα 0,932 frente a 0,935), permite comparar estructuras de proteínas mutantes en pipelines de investigación sin necesidad de A100.
- Filtrado previo en pipelines de diseño de proteínas: generar estructuras candidatas rápidamente (12,6 s por proteína en T4) para descartar secuencias no viables antes de simulaciones más costosas.
- Docencia y prototipado de herramientas de biología estructural: integración en cuadernos Jupyter o scripts de transformers con salida PDB directa, útil para construir visores o análisis de dominios.
- Investigación en plegado de proteínas de cadena simple: evaluación de conformaciones con múltiples muestras de difusión (num_diffusion_samples) para estudiar la variabilidad del sampler en secuencias de interés.

## Benchmarks y rendimiento

Datos de la model card sobre 100 estructuras X-ray de cadena simple del PDB publicadas en 2022 (posteriores al corte de entrenamiento), una por clúster de identidad de secuencia del 30%, con 3 bucles, 50 pasos de muestreo y 1 muestra. Intervalos bootstrap del 95% emparejados frente a fp32.

| Variante | GPU | lDDT-Cα | TM-score | Pico de memoria GPU | s / proteína |
|---|---|---|---|---|---|
| fp32 (original) | A100 | 0,935 | 0,930 | 26,9 GB | 2,9 |
| ESM C en int8 | T4 | 0,935 [−0,005, +0,004] | 0,931 | 8,8 GB | 12,9 |
| ESM C en NF4 | T4 | 0,932 [−0,009, +0,001] | 0,927 | 6,2 GB | 12,6 |
| ESM C en NF4, otra semilla | T4 | 0,935 [−0,004, +0,003] | 0,931 | 6,2 GB | 12,4 |

Longitud en T4 (NF4): 400 residuos en 69 s y 7,6 GB; 600 residuos en 190 s y 11,9 GB; 800 residuos agota la memoria. Este checkpoint pliega tres proteínas de prueba de forma idéntica a un modelo cuantizado al vuelo desde el original (lDDT-Cα 1,0). Tamaño del repositorio 4,0 GB; 6,6 GB de memoria GPU tras la carga.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,2 GB de pico en NF4 (frente a 26,9 GB en fp32); 6,6 GB tras la carga.
- GPU recomendadas: NVIDIA T4 (16 GB) es suficiente; A100 para la versión fp32 original; cualquier GPU con al menos 8 GB para secuencias cortas.
- Cabe en GPU de consumo: sí, en T4 y en GPUs con 8 GB o más para secuencias de hasta 400 residuos (7,6 GB); 600 residuos requieren 11,9 GB.
- Opciones de despliegue: transformers (versión 5.22 probada) con bitsandbytes 0.50; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 12,6 s por proteína en T4 en NF4; 69 s para 400 residuos y 190 s para 600 residuos; 2,9 s por proteína en A100 con fp32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / longitud | lDDT-Cα | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2-Fast-esmc-nf4 (este) | 6.533.751.875 | hasta 600 residuos en T4 | 0,932 (NF4, T4) | MIT | Hugging Face |
| ESMFold2-Fast (original fp32) | ~6.500 millones | no disponible | 0,935 (fp32, A100) | MIT | Hugging Face (biohub) |
| ESM C en int8 (variante) | ~6.500 millones | hasta 600 residuos en T4 | 0,935 (int8, T4) | MIT | no disponible como checkpoint separado |

No se dispone de datos de otros modelos comparables (como AlphaFold2 o ESMFold original) en la información proporcionada.

## Limitaciones y advertencias

- Evaluado únicamente para predicción de estructura de proteínas naturales con fines de investigación y docencia; no evaluado para uso clínico.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.
- Límite práctico de longitud en T4: 800 residuos agota la memoria; 600 residuos consumen 11,9 GB.
- La cuantización NF4 introduce una variación dentro del ruido del sampler de difusión (comparar las dos semillas NF4), pero no se garantiza para todas las secuencias.
- La cuantización del tronco no funciona en la versión de transformers probada (bitsandbytes lo almacena como bytes y el kernel SiLU los rechaza).
- Riesgo de alucinación en el sentido de estructuras incorrectas para secuencias fuera de la distribución de entrenamiento; no se han publicado métricas de calibración de confianza.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: MIT permite uso comercial, pero se debe citar la release original de ESMFold2 y el copyright de Chan Zuckerberg Biohub.
- Requiere transformers 5.22 y bitsandbytes 0.50 para funcionar según lo probado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galinilin/ESMFold2-Fast-esmc-nf4
- Modelo base original: https://huggingface.co/biohub/ESMFold2-Fast
- Repositorio de transformers (custom_code esmfold2): no disponible en la información proporcionada
- Paper de ESMFold2: no disponible en la información proporcionada
- Blog de Chan Zuckerberg Biohub: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
