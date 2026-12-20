# dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc

## Resumen

semsimula-ladder-owt-d384-l2-none-norc es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el autor dimitarpg13 dentro de la colección SemSimula. Se trata de un modelo no transformer y sin mecanismo de atención, formulado como un sistema dinámico conservativo basado en mecánica lagrangiana, potencial escalar y geometría riemanniana (geodésicas con métrica de Jacobi), entrenado sobre OpenWebText. Forma parte de una "escalera" (ladder) de ablación de mecanismos en la que cada variante elimina exactamente un componente para aislar su contribución.

Este brazo concreto corresponde al control "conservative-only", en el que se desactiva el mecanismo de Fock (la ruta de registro a token). Tiene 2 capas (L=2) y dimensión d=384, y fue entrenado con un presupuesto de tokens idéntico al resto de brazos de la escalera: 532.480.000 tokens (32.500 pasos × 32 × 512) sobre el mismo corpus, tokenizador y lotes de validación. Su relevancia es de investigación: sirve como punto de comparación para medir el coste de cada mecanismo dentro de una arquitectura alternativa al transformer con inferencia de memoria constante.

La model card advierte explícitamente de que esta es la generación 2 de 3 y está superada: los modelos de la generación 3, entrenados con gradientes de fuente activos, obtienen perplejidades sustancialmente mejores (57,76 frente a 87,93 en este brazo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model no transformer, sin atención (attention-free), basado en potencial escalar lagrangiano, espacio de Fock, potencial gaussiano anisotrópico, integrador BAOAB y geometría riemanniana (geodésicas con métrica de Jacobi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado/evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (librería pytorch; tamaño del repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de "conservative language models": en lugar de la autoatención del transformer, modela la generación de texto mediante un sistema físico con potencial escalar, mecánica lagrangiana y dinámica integrada con el esquema BAOAB sobre un potencial gaussiano anisotrópico. Incorpora conceptos de espacio de Fock (PARFLM) y geometría riemanniana con geodésicas bajo métrica de Jacobi. La inferencia es de memoria constante, una propiedad derivada de la ausencia de atención.

El entrenamiento se realizó sobre el split de entrenamiento de OpenWebText con un presupuesto fijo de 532.480.000 tokens, idéntico al de todos los brazos de la escalera (32.500 pasos, batch 32, secuencia 512). La evaluación se hizo sobre el split de validación de OpenWebText con bloques de 512. En esta generación 2, las fuentes de Vφ y ξ se entrenaron desconectadas (detached), lo que impide que el gradiente de la pérdida llegue a tokens anteriores por esos canales; la model card señala que este convenio fue posteriormente corregido en la generación 3 y que las lecturas de las diferencias de perplejidad como "precio" de un mecanismo quedan retiradas.

## Capacidades

- Generación de texto en inglés (pipeline: text-generation).
- Modelo de investigación para ablación de mecanismos; no está diseñado como asistente conversacional.
- Inferencia de memoria constante gracias a la ausencia de atención.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Estudio de ablación controlada: comparar su perplejidad (87,93) con los demás brazos de la escalera para aislar el efecto del mecanismo de Fock en la ruta de registro a token.
- Investigación en arquitecturas alternativas al transformer: servir como referencia de una formulación conservativa pura sin atención para validar hipótesis sobre dinámicas lagrangianas en modelado de lenguaje.
- Reproducción de experimentos pre-registrados: el orden de la escalera se registró antes de ejecutar los entrenamientos, por lo que este modelo permite verificar predicciones sobre el coste de eliminar mecanismos.
- Benchmark de inferencia de memoria constante: útil para medir el comportamiento de modelos sin atención en entornos con memoria limitada, aunque su calidad de generación es baja.
- Docencia y divulgación: ejemplo didáctico de cómo se formula un modelo de lenguaje como sistema físico conservativo con integrador BAOAB.
- Línea base para la generación 3: comparar el efecto de activar gradientes de fuente (57,76 en la versión live) frente a este control desconectado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (bloque 512, media de las tres últimas evaluaciones de 500 pasos) | 87,93 |

Comparativa dentro de la escalera (mismo presupuesto de tokens, 532,48 M):

| Brazo | Mecanismo eliminado | PPL asentada | vs GPT-2 |
|---|---|---|---|
| GPT-2 baseline emparejado | arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, campo de intercambio activo | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, campo de intercambio como potencial | parte no conservativa del campo | 80,90 | 1,624× |
| Fock-PARFLM, sin campo de intercambio | el campo de intercambio | 66,98 | 1,345× |
| Conservative-only control (este modelo) | mecanismo de Fock (ruta registro-token) | 87,93 | 1,765× |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB, por lo que el modelo cabe con holgura en GPUs de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM sería suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX moderna y en GPUs integradas con suficiente memoria.
- Opciones de despliegue: no se documentan (librería pytorch; no hay mención de vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-none-norc (este) | no disponible (d=384, L=2) | no disponible | 87,93 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-none | no disponible (d=384, L=2) | no disponible | 66,98 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention | no disponible (d=384, L=2) | no disponible | 63,51 | cc-by-4.0 | Hugging Face |
| GPT-2 baseline emparejado (misma escalera) | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo superado (generación 2 de 3): la model card recomienda usar la colección de generación 3.
- Las perplejidades se midieron con fuentes desconectadas; las interpretaciones de las diferencias como coste de un mecanismo están retiradas por el propio autor.
- Calidad de generación muy por debajo de un transformer emparejado (87,93 frente a 49,81 de perplejidad).
- Solo inglés; sin capacidades multilingües.
- No soporta tool calling, agentes ni razonamiento multi-paso documentado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de investigación pequeño y con perplejidad alta, se espera texto incoherente con frecuencia.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el modelo no está pensado para producción.
- Sin datos sobre cuantización ni formatos de despliegue estándar; requiere cargar los pesos en PyTorch con el código del autor.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Brazo attention_potential: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo attention_potential (gradiente live): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention_potential (todos los caminos live): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo no-exchange: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo no-exchange (live): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo conservative-only (live): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Colección generación 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Baseline GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo attention: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Notas de investigación (gradient starvation): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
