# dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc

## Resumen

semsimula-ladder-owt-d384-l2-none-norc es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro del proyecto SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, sin mecanismo de atención y con inferencia de memoria constante. Forma parte de la "escalera de mecanismos" (mechanism ladder) de la Generación 2 del proyecto, un conjunto de cinco modelos entrenados con presupuesto de tokens idéntico que se diferencian en exactamente un mecanismo cada uno, de modo que las diferencias de perplejidad aíslan componentes por construcción.

Este brazo concreto es el control "solo conservativo": elimina el mecanismo de Fock, es decir, la ruta de registro a token. Su perplejidad de validación asentada es 87,93 en OpenWebText con bloques de 512 tokens, frente a 49,81 del GPT-2 emparejado como referencia, lo que supone un factor de 1,765×. El modelo tiene d=384 y L=2, se entrenó sobre OpenWebText con 532.480.000 tokens exactos y su licencia es CC-BY-4.0.

Es relevante ahora como pieza de un estudio de ablación preregistrado: la model card advierte de que la convención de entrenamiento de esta generación desconectaba las fuentes de los canales de fuerza, y que al reentrenar con gradientes vivos la misma configuración baja de 87,93 a 57,76 de perplejidad. Por tanto, este checkpoint debe interpretarse como control emparejado de una generación superada, no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (scalar-potential, lagrangian-mechanics, energy-based), no transformer, sin atención |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado y evaluado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (librería pytorch; repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PARFLM (Fock-PARFLM) del proyecto SemSimula: un modelo de lenguaje formulado como sistema dinámico conservativo con un potencial escalar anisótropo de tipo gaussiano, integrado mediante esquemas tipo BAOAB y con geometría riemanniana (métrica de Jacobi, geodésicas riemannianas). No emplea atención ni mecanismo transformer; la inferencia es de memoria constante. Este brazo concreto desactiva el mecanismo de Fock (la ruta de registro a token) y conserva únicamente el núcleo conservativo, de ahí el sufijo "norc".

El entrenamiento se realizó sobre OpenWebText con un presupuesto idéntico para todos los brazos de la escalera: 32.500 pasos × 32 × 512 = 532.480.000 tokens, con el mismo corpus, tokenizador y lotes de validación. La model card indica que en esta generación las fuentes de los canales de fuerza (Vφ y ξ) se entrenaron desconectadas del gradiente, de modo que ninguna pérdida retropropagó hacia tokens anteriores por esos canales; la investigación posterior con gradientes vivos motivó la Generación 3. No se documentan datos de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés sobre la base de un modelo de lenguaje de 2 capas y dimensión 384.
- Modelado de lenguaje autorregresivo con perplejidad medible en OpenWebText.
- Inferencia de memoria constante, sin caché KV de atención.
- No dispone de vision, audio ni multimodalidad.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documenta modo de razonamiento (thinking).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado para medir el coste de eliminar el mecanismo de Fock frente a los demás brazos de la escalera.
- Reproducción de estudios de ablación: al compartir corpus, tokenizador y presupuesto de tokens con los otros cuatro brazos, permite replicar las diferencias de perplejidad publicadas.
- Experimentos de dinámica conservativa en NLP: su formulación lagrangiana y su potencial escalar lo hacen útil para probar integradores tipo BAOAB y métricas riemannianas en modelos de lenguaje.
- Docencia y divulgación: ejemplo didáctico de modelo de lenguaje sin atención y de memoria constante para explicar el papel de la atención en arquitecturas estándar.
- Análisis de estabilidad numérica: permite estudiar el comportamiento de la inferencia conservativa a bloques de 512 tokens en un entorno de baja dimensión (d=384, L=2).
- Estudio del sesgo de gradiente: como control emparejado del experimento de "gradient starvation", sirve para cuantificar cómo cambia la perplejidad al pasar de fuentes desconectadas a gradientes vivos.

## Benchmarks y rendimiento

| Modelo / brazo | Mecanismo eliminado | Perplejidad asentada (OpenWebText, bloque 512) | vs GPT-2 |
|---|---|---|---|
| GPT-2 emparejado (referencia) | arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, campo de intercambio activo | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, campo de intercambio como potencial | parte no conservativa del campo | 80,90 | 1,624× |
| Fock-PARFLM, sin campo de intercambio | el campo de intercambio | 66,98 | 1,345× |
| **semsimula-ladder-owt-d384-l2-none-norc (este modelo)** | mecanismo de Fock (ruta registro-token) | **87,93** | 1,765× |

La perplejidad de este brazo (87,93) corresponde a la media de las tres últimas evaluaciones de 500 pasos a bloque 512, según el model-index. La model card aclara que, con gradientes vivos, el mismo brazo alcanza 57,76, por lo que la lectura de 87,93 como precio de la conservatividad queda retirada por el propio autor. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,6 GB y la arquitectura es de inferencia con memoria constante, lo que sugiere un consumo bajo, pero no se publican cifras.
- GPU recomendadas: no disponibles; por tamaño y naturaleza del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería poder alojarlo, aunque no se confirma en la documentación.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo, pero no está verificado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-none-norc | no disponible (d=384, L=2) | no disponible | 87,93 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-none | no disponible (d=384, L=2) | no disponible | 66,98 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention | no disponible (d=384, L=2) | no disponible | 63,51 | no disponible | Hugging Face |
| GPT-2 emparejado (baseline de la escalera) | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

La comparación relevante es interna a la escalera SemSimula, ya que todos los brazos comparten presupuesto de tokens y corpus. Frente a GPT-2 estándar de OpenAI no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Generación superada: la propia model card marca este checkpoint como "Generation 2 of 3: superseded, kept as the paired control".
- Convención de entrenamiento obsoleta: las fuentes de los canales de fuerza se entrenaron desconectadas del gradiente, lo que infla la perplejidad; el reentrenamiento con gradientes vivos baja de 87,93 a 57,76.
- Rendimiento muy inferior al baseline: 1,765× la perplejidad de GPT-2 emparejado en OpenWebText.
- Solo inglés: no se documenta soporte multilingüe.
- Escala reducida: d=384 y L=2 limitan la calidad de generación y el razonamiento.
- Riesgo de alucinación: no evaluado en la información disponible, pero esperable en un modelo de esta escala.
- Sesgos: no documentados; al entrenarse sobre OpenWebText hereda los sesgos del corpus de web en inglés.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es de investigación y no está validado para producción.
- Sin soporte documentado de tool calling, agentes ni cuantizaciones publicadas.
- Contexto de entrenamiento limitado a bloques de 512 tokens; no se especifica ventana desplegable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Brazo GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo con campo de intercambio activo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo con campo de intercambio como potencial: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo sin campo de intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Versión con gradientes vivos de este brazo: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Sonda de ruta de gradiente: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Colección Generación 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre el sesgo de gradiente: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
