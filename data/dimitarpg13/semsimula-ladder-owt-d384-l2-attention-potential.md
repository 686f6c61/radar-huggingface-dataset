# dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential

## Resumen

`semsimula-ladder-owt-d384-l2-attention-potential` es un modelo de lenguaje de investigación de 384 dimensiones de representación y 2 capas, desarrollado por el usuario dimitarpg13 dentro del proyecto SemSimula. No es un transformer: pertenece a la familia Fock-PARFLM, un diseño no convencional que sustituye el bloque de atención por un mecanismo de "campo de intercambio" (exchange field) de inspiración física (mecánica lagrangiana, modelo basado en energía y espacio de Fock con registros virtuales).

El modelo forma parte de una "escalera" (ladder) experimental prediseñada de cinco brazos entrenados con presupuesto idéntico (532.480.000 tokens de OpenWebText) donde cada variante elimina exactamente un mecanismo. Este brazo concreto convierte el campo de intercambio ξ del *arm 'attention'* en un potencial escalar, de modo que la fuerza sea un gradiente (conservativa), manteniendo activo el canal inverso (reverse channel).

Es relevante ahora por su valor metodológico y por un hallazgo importante: los modelos de la generación 2 se entrenaron con las fuentes de los campos detachadas, lo que provocó "inanición de gradiente". Retrenados con gradientes vivos, la perplexidad de este brazo baja de 80,90 a 61,11 (y a 54,21 con todos los caminos activos). La model card retira explícitamente las lecturas anteriores del coste de conservatividad. Es, por tanto, un modelo de referencia experimental, no un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (no-transformer), modelo de energía con potencial escalar y campo de intercambio; sin bloque de atención |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones se realizaron con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se publican GGUF ni safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`); tamano del repositorio: 0,6 GB |

## Arquitectura y entrenamiento

El modelo es una implementación de la familia Fock-PARFLM, descrita por el autor con los tags `non-transformer`, `no-attention-block`, `scalar-potential`, `lagrangian-mechanics`, `energy-based-model`, `fock-space`, `virtual-registers`, `reverse-channel`, `conservative-attention` y `controlled-conservativity`. En lugar de atención estándar, el modelo modela el "campo de intercambio" ξ; en esta variante (`attention_potential`), ese campo entra como potencial escalar, de forma que la fuerza asociada es un gradiente y la contribución es conservativa. El canal inverso permanece activo y no es el gradiente de ningún potencial, por lo que el modelo en su conjunto sigue siendo no conservativo.

El entrenamiento se realizó sobre OpenWebText con d=384 y L=2, con un presupuesto idéntico para todos los brazos de la escalera: 532.480.000 tokens (32.500 pasos × 32 × 512). La escalera compara cinco brazos con perplexidad de validación en bloque 512 (media de las tres últimas evaluaciones de 500 pasos): GPT-2 emparejado 49,81; *attention* (campo de intercambio activo) 63,51; **este modelo** 80,90; *no-exchange* 66,98; *conservative-only* (Fock desactivado) 87,93. Un caveat crítico: todos los modelos de la generación 2 se entrenaron con las fuentes de Vφ y ξ detachadas, lo que evitó que los gradientes alcanzaran tokens anteriores por esos canales. Al retrenar con gradientes vivos, la perplexidad de este brazo baja de 80,90 a 61,11 (y a 54,21 con todos los caminos activos). El autor retira así las lecturas de las brechas como "precio del mecanismo Fock" o "precio de la conservatividad".

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelo experimental de investigación: el objetivo principal es aislar el efecto de mecanismos concretos (campo de intercambio, conservatividad, espacio de Fock) mediante ablación emparejada.
- Sin soporte documentado de tool calling, function calling ni agentes.
- Sin capacidades de visión, audio ni modo de razonamiento (*thinking*) documentadas.
- Sin capacidades multilingües: solo inglés.
- No dispone de un tokenizador ni de un pipeline de inferencia estándar documentados en la información disponible.

## Casos de uso

- **Investigación sobre arquitecturas no-transformer**: servir como línea base controlada para comparar Fock-PARFLM frente a un GPT-2 emparejado (d=384, L=2) y frente a otros brazos de la escalera, midiendo perplexidad en OpenWebText.
- **Ablaciones de interpretabilidad mecánica**: reproducir la escalera de cinco brazos para estudiar cómo varía la perplexidad al añadir o eliminar un mecanismo (campo de intercambio, potencial conservativo, Fock).
- **Estudio de inanición de gradiente**: analizar el efecto de detachar las fuentes de los campos y medir la recuperación de perplexidad con gradientes vivos (80,90 → 61,11 → 54,21), usando este modelo como control emparejado.
- **Validación de modelos basados en energía**: probar la coherencia de la formulación lagrangiana y el cálculo de fuerzas como gradientes de un potencial escalar en un entorno controlado y reproducible.
- **Reproducción de experimentos prediseñados**: el autor registró predicciones antes de la ejecución; este brazo permite verificar el orden predicho de los resultados.
- **Enseñanza de física y aprendizaje automático**: ilustrar con un caso concreto la diferencia entre fuerzas conservativas y no conservativas en modelos de lenguaje.

## Benchmarks y rendimiento

| Modelo / brazo | Mecanismo eliminado | Perplexidad validada (bloque 512) | vs GPT-2 |
|---|---|---|---|
| GPT-2 emparejado (referencia) | — | 49,81 | 1,000× |
| Fock-PARFLM, *attention* | el transformer | 63,51 | 1,275× |
| **Fock-PARFLM, *attention_potential* (este modelo)** | parte no conservativa del campo de intercambio | 80,90 | 1,624× |
| Fock-PARFLM, *no-exchange* | el campo de intercambio | 66,98 | 1,345× |
| Conservative-only (Fock desactivado) | mecanismo de Fock | 87,93 | 1,765× |

Todos los brazos vistos con exactamente 532.480.000 tokens de entrenamiento. La cifra de este modelo (80,90) corresponde a la convención detachada de la generación 2; con gradientes vivos su perplexidad baja a 61,11 y a 54,21 con todos los caminos activos. No se han publicado resultados de benchmarks en la información disponible más allá de la perplexidad en OpenWebText.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,6 GB, por lo que los pesos caben holgadamente en cualquier GPU de consumo (p. ej. RTX 3060 o superiores), pero no se ha publicado el tamaño en parámetros ni un protocolo de inferencia.
- GPU recomendadas: no disponible. Para entrenamiento, el autor no indica GPUs concretas, aunque el tamaño (d=384, L=2, repositorio de 0,6 GB) sugiere un entrenamiento viable en una GPU de consumo.
- Opciones de despliegue: no disponible. No hay pesos GGUF, ni integración documentada con vLLM, llama.cpp, Ollama o TGI. La librería declarada es `pytorch`, lo que implica cargar los pesos con código propio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplexidad OpenWebText | Licencia |
|---|---|---|---|---|---|
| GPT-2 emparejado (d=384, L=2) | Transformer | no disponible | no disponible | 49,81 | no disponible |
| semsimula-ladder-owt-d384-l2-attention | Fock-PARFLM (campo de intercambio activo) | no disponible | no disponible | 63,51 | CC-BY-4.0 |
| **semsimula-ladder-owt-d384-l2-attention-potential** | Fock-PARFLM con potencial escalar | no disponible | no disponible | 80,90 | CC-BY-4.0 |
| semsimula-ladder-owt-d384-l2-none | Fock-PARFLM sin campo de intercambio | no disponible | no disponible | 66,98 | CC-BY-4.0 |
| semsimula-ladder-owt-d384-l2-none-norc | Conservative-only (Fock off) | no disponible | no disponible | 87,93 | CC-BY-4.0 |

La comparativa se limita a los brazos de la misma escalera, que comparten datos, tokenizador y presupuesto. No se dispone de comparaciones con modelos de la misma categoría fuera de la colección.

## Limitaciones y advertencias

- Es un modelo de generación 2, superseded por la generación 3 dentro de la colección SemSimula; el autor recomienda la colección Gen 3 para trabajos actuales.
- El entrenamiento detachó las fuentes de Vφ y ξ, lo que impidió que los gradientes llegaran a tokens anteriores; los resultados de perplexidad se midieron bajo esa convención y las lecturas originales del coste de conservatividad están retiradas.
- La perplexidad de 80,90 es la correcta para la convención detachada, pero no debe interpretarse como el coste del mecanismo Fock ni de la conservatividad.
- Solo idioma inglés; no se documentan capacidades multilingües.
- No se han publicado capacidades de tool calling, agentes, visión ni audio.
- No hay datos sobre sesgos, riesgo de alucinación ni evaluación de seguridad; el modelo es de investigación y no está validado para producción.
- El repositorio está etiquetado con `research`, `pre-registered` y `mechanism-ablation`, lo que indica que su uso previsto es experimental.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no hay documentación de seguridad para despliegues reales.
- Los parámetros totales, la longitud de contexto y el formato de pesos no están disponibles, lo que complica integrarlo en frameworks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Arm *attention* (comparación): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Arm *no-exchange*: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Arm *conservative-only*: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Versión con gradientes vivos (RGLive): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Versión con todos los caminos vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de investigación sobre inanición de gradiente: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
