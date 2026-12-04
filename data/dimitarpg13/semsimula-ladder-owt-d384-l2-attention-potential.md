# dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential

## Resumen

`semsimula-ladder-owt-d384-l2-attention-potential` es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro del proyecto SemSimula, un estudio de ablación de mecanismos sobre arquitecturas no transformer. El modelo pertenece a la Generación 2 de una "escalera" (ladder) de cinco brazos experimentales que comparten corpus (OpenWebText), tokenizador, presupuesto de tokens y batches de validación, diferenciándose cada uno en exactamente un mecanismo. Este brazo concreto implementa el campo de intercambio como un potencial escalar (la atención enrutada por ξ entra como potencial, de modo que su fuerza es un gradiente), manteniendo activo el canal inverso.

La arquitectura es Fock-PARFLM (Fock-space Parallel Register Field Language Model), un modelo de lenguaje conservativo basado en mecánica lagrangiana y energía, sin transformer ni atención convencional. Tiene 384 dimensiones de modelo, 2 capas y un presupuesto de entrenamiento fijo de 532.480.000 tokens (32.500 pasos × 32 de batch × 512 de longitud de bloque). Es relevante como pieza de un experimento pre-registrado: el orden esperado de los brazos se registró antes de la ejecución, y cada diferencia de perplejidad aísla por construcción un componente del mecanismo.

El modelo está marcado explícitamente como **superado y conservado como control emparejado**. El autor advierte que todos los modelos de esta colección se entrenaron con las fuentes de Vφ y ξ desconectadas del grafo de gradiente, lo que impidió que cualquier gradiente de pérdida alcanzase tokens anteriores por esos canales. Al reentrenar con gradientes vivos, la perplejidad de este brazo pasa de 80,90 a 61,11 (y a 54,21 con todas las rutas vivas), por lo que las lecturas de estas cifras como "precio del mecanismo Fock" o "precio de la conservatividad" quedan retiradas. Los modelos vigentes son los de la colección Gen 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (Fock-space Parallel Register Field Language Model), conservativa, informada por física, sin transformer y sin atención convencional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de bloque usada en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (pesos nativos de la librería pytorch; no se indica safetensors ni GGUF) |

Otros datos: dimensión de modelo d=384, 2 capas (L=2), tamaño del repositorio 0,6 GB, 390 descargas y 0 likes en el momento de la consulta. Fecha de creación en Hugging Face: 2026-09-28; última actualización: 2026-12-03.

## Arquitectura y entrenamiento

El modelo se construye sobre Fock-PARFLM, una propuesta que sustituye el transformer por un formalismo de espacio de Fock con registros virtuales ("virtual registers") y un canal inverso ("reverse channel"). La dinámica se formula en términos de un potencial escalar Vφ y un campo de intercambio ξ: la atención enrutada por ξ se introduce como potencial, de forma que la fuerza resultante es un gradiente y el mecanismo es conservativo. En este brazo, el canal inverso sigue activo y no es el gradiente de nada, por lo que el modelo en su conjunto no es plenamente conservativo. La ablación consiste en eliminar únicamente la parte no conservativa del campo de intercambio.

El entrenamiento usa OpenWebText (dataset `Skylion007/openwebtext`) con un presupuesto idéntico para todos los brazos de la escalera: 532.480.000 tokens, 32.500 pasos, batch de 32 y bloques de 512. No se mencionan RLHF, DPO ni fases de ajuste por preferencias; el estudio es de preentrenamiento comparativo con predicciones pre-registradas. La innovación metodológica principal es el diseño de ablación controlada: cada diferencia de perplejidad entre brazos aísla un mecanismo concreto en lugar de atribuirlo por correlación. El autor documenta además un hallazgo posterior relevante: la convención de desconectar las fuentes de Vφ y ξ del grafo de gradiente ("gradient starvation") degradaba sustancialmente los resultados y motivó una Generación 3 con gradientes vivos.

## Capacidades

- Generación de texto en inglés: el modelo está entrenado y evaluado como modelo de lenguaje autorregresivo sobre OpenWebText.
- Modelado de lenguaje a nivel de token con ventana de 512 tokens.
- Investigación en arquitecturas alternativas al transformer: sirve como brazo de control para medir el efecto de la conservatividad en el campo de intercambio.
- Reproducibilidad experimental: comparte corpus, tokenizador y batches de validación con los otros cuatro brazos de la escalera, lo que permite comparaciones directas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documentan modos especiales (thinking, visión, audio) ni capacidades de código o matemáticas evaluadas.

## Casos de uso

- Estudio de ablación de mecanismos: usar este brazo junto con los otros cuatro de la escalera para medir cuánto cambia la perplejidad al convertir el campo de intercambio en un potencial conservativo, manteniendo constante el presupuesto de tokens.
- Reproducción de experimentos pre-registrados: el modelo permite verificar el orden predicho de los brazos antes de la ejecución y comprobar si se produce alguna inversión.
- Investigación en modelos de lenguaje informados por física: sirve como referencia ejecutable de una formulación lagrangiana con potencial escalar para comparar con formulaciones no conservativas.
- Análisis de "gradient starvation": al ser el brazo con fuentes desconectadas, permite reproducir la diferencia de perplejidad (80,90 frente a 61,11) reportada por el autor al activar los gradientes.
- Docencia y divulgación sobre arquitecturas no transformer: un modelo pequeño (d=384, L=2, 0,6 GB) es manejable para ilustrar mecanismos de atención alternativos en un entorno de laboratorio.
- Línea base en experimentos de arquitectura: cualquier nuevo brazo de la escalera puede compararse contra este valor de perplejidad de validación (80,9 en bloque 512, media de las tres últimas evaluaciones de 500 pasos).
- No se recomienda su uso en aplicaciones de producción orientadas a usuario final: es un artefacto de investigación superado por la Generación 3.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad en bloque 512, estabilizada (media de las tres últimas evaluaciones de 500 pasos) | 80,9 |

Comparación dentro de la escalera de la Generación 2 (todos los brazos con 532.480.000 tokens):

| Brazo | Mecanismo eliminado | PPL estabilizada | Ratio vs GPT-2 emparejado |
|---|---|---:|---:|
| GPT-2 emparejado (referencia) | la arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, campo de intercambio activo | el transformer | 63,51 | 1,275× |
| **Fock-PARFLM, campo de intercambio como potencial (este modelo)** | la parte no conservativa del campo de intercambio | **80,90** | **1,624×** |
| Fock-PARFLM, sin campo de intercambio | el campo de intercambio | 66,98 | 1,345× |
| Solo conservativo (mecanismo Fock desactivado) | el mecanismo Fock (ruta registro-a-token) | 87,93 | 1,765× |

Diferencias medidas entre brazos: GPT-2 emparejado → campo de intercambio activo, +13,70 PPL (+27,5%); campo de intercambio activo → como potencial, +17,39 PPL (+27,4%); campo de intercambio activo → sin campo de intercambio, +3,47 PPL (+5,5%); sin campo de intercambio → como potencial, +13,92 PPL (+20,8%). El autor retira la lectura de estas diferencias como "precio de la conservatividad" tras el hallazgo de gradient starvation.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con d=384, L=2 y un repositorio de 0,6 GB, es previsible que quepa holgadamente en GPUs de consumo, pero no se publican cifras de VRAM ni de cuantización.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente, pero es una estimación, no un dato del autor.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio (0,6 GB), aunque no se confirma.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI. El formato de pesos no es GGUF, por lo que la ruta habitual de llama.cpp/Ollama requeriría conversión y no está soportada oficialmente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-attention-potential (este) | no disponible (d=384, L=2) | 512 | 80,9 | CC BY 4.0 | Hugging Face, 390 descargas |
| semsimula-ladder-owt-d384-l2-attention | no disponible (d=384, L=2) | 512 | 63,51 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | no disponible (d=384, L=2) | 512 | 49,81 | CC BY 4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-attention-potential (Gen 3) | no disponible (d=384, L=2) | 512 | 54,21 | CC BY 4.0 | Hugging Face |

La comparación relevante es interna a la escalera SemSimula: mismo corpus, mismo tokenizador, mismo presupuesto de tokens y misma longitud de bloque, lo que hace las cifras directamente comparables. Frente a modelos de propósito general de tamaño similar no hay datos de benchmarks comunes en la información disponible.

## Limitaciones y advertencias

- Modelo superado: la model card lo marca como "Generation 2 of 3: superseded, kept as the paired control". Para cualquier uso nuevo debe preferirse la colección Gen 3.
- Medición bajo convención desconectada: las fuentes de Vφ y ξ se entrenaron detached, de modo que ningún gradiente de pérdida alcanzó tokens anteriores por esos canales. Las perplejidades son mediciones correctas de esa convención, pero las interpretaciones causales sobre el mecanismo Fock o la conservatividad están retiradas por el propio autor.
- Solo inglés: no hay soporte multilingüe documentado.
- Contexto corto: 512 tokens, insuficiente para la mayoría de aplicaciones de producción con conversaciones largas o documentos extensos.
- Riesgo de alucinación: no evaluado ni documentado; es un modelo de preentrenamiento sin ajuste por preferencias.
- Sesgos: no documentados; el corpus OpenWebText hereda los sesgos de los textos enlazados en Reddit.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Sin soporte documentado de tool calling, agentes, cuantización ni formatos GGUF; las rutas de despliegue estándar (vLLM, llama.cpp, Ollama) no están verificadas.
- Los resultados del model-index están marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo con gradientes vivos (Gen 3, mismo mecanismo): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Sonda de ruta de gradiente: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo sin campo de intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo sin campo de intercambio con gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo solo conservativo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Brazo solo conservativo con gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Brazo con campo de intercambio activo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre gradient starvation: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
