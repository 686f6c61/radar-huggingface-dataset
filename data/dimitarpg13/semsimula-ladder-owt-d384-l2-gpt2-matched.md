# dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched

## Resumen

`semsimula-ladder-owt-d384-l2-gpt2-matched` es un modelo de lenguaje de tipo transformer (arquitectura GPT-2) desarrollado por el usuario de Hugging Face `dimitarpg13` como parte de un estudio de ablación de mecanismos denominado "SemSimula ladder", en su Generación 2. Se trata del brazo de referencia (baseline) de una escalera de cinco modelos entrenados sobre OpenWebText con idéntico presupuesto de tokens (532.480.000), misma tokenización y mismos lotes de validación, de modo que cualquier diferencia de perplejidad entre brazos aísla un único componente arquitectónico.

El modelo tiene dimensión de modelo d=384 y 2 capas (L=2), y actúa como ancla común para las Generaciones 2 y 3 del estudio. Su relevancia es metodológica más que de producto: sirve como punto de comparación controlado frente a variantes "Fock-PARFLM" que sustituyen la atención estándar por campos de intercambio y formulaciones lagrangianas conservativas. No está pensado para uso en producción, sino como referencia reproducible de investigación.

Con 313 descargas y 0 likes en el momento de la consulta, el modelo se distribuye bajo licencia CC-BY-4.0 y solo soporta inglés. Su perplejidad de validación asentada en OpenWebText (bloque de 512) es de 49,81, el mejor valor de la escalera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 (baseline de referencia de la escalera SemSimula) |
| Parametros totales | no disponible (d=384, L=2; el tamaño del repo es de 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer GPT-2 estándar con dimensión de modelo d=384 y 2 capas. En la escalera SemSimula representa el brazo que "elimina la arquitectura de referencia", es decir, el control contra el que se miden las variantes Fock-PARFLM (campos de intercambio, potenciales escalares y modelos conservativos). La model card indica que el cambio de convención de gradiente que sustituye a la Generación 2 no afecta a este checkpoint, por lo que el mismo modelo sirve de ancla para las Generaciones 2 y 3.

El entrenamiento se realizó sobre OpenWebText (`Skylion007/openwebtext`) con exactamente 532.480.000 tokens: 32.500 pasos × 32 de batch × 512 de bloque. Todos los brazos de la escalera ven el mismo corpus, tokenizador y lotes de validación, de forma que las diferencias de perplejidad reflejan mecanismos y no presupuestos de entrenamiento. La perplejidad reportada (49,81) es la media de las tres últimas evaluaciones de 500 pasos en bloque 512, una vez asentado el entrenamiento. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje y evaluación de perplejidad sobre OpenWebText.
- Sirve como baseline controlado para estudios de ablación de mecanismos arquitectónicos.
- No se documentan capacidades de tool calling, function calling ni uso como agente.
- No se documentan capacidades multilingües (solo inglés).
- No se documentan modos de razonamiento extendido, visión, audio ni etiquetas think.

## Casos de uso

- Referencia de ablación en investigación: comparar la perplejidad de variantes Fock-PARFLM (63,51; 66,98; 80,90; 87,93) contra este baseline de 49,81 para cuantificar el coste de cada mecanismo eliminado.
- Reproducción de experimentos pre-registrados: el modelo permite replicar la escalera SemSimula con el mismo presupuesto de tokens (532.480.000) y validar las predicciones registradas antes del entrenamiento.
- Estudio de formulaciones lagrangianas en espacio semántico: usar este transformer plano como control al evaluar modelos que integran sistemas mecánicos amortiguados con potenciales escalares.
- Análisis de convenciones de gradiente: comparar el efecto de cambios en la convención de gradiente (Generación 2 frente a Generación 3) sobre un checkpoint que no se ve afectado por ellos.
- Docencia y divulgación sobre arquitecturas transformer: al ser un GPT-2 pequeño (d=384, L=2) con pesos PyTorch de 0,3 GB, es manejable para ilustrar el funcionamiento de la atención y el modelado de lenguaje.
- Evaluación de perplejidad como métrica: servir de punto de calibración para medir perplejidad en bloque 512 sobre OpenWebText con lotes de validación fijos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (bloque 512, asentada) | 49,81 |

Comparación dentro de la escalera SemSimula (Generación 2, mismo presupuesto de tokens):

| Brazo | Mecanismo eliminado | PPL asentada | vs GPT-2 |
|---|---|---:|---:|
| Matched GPT-2 baseline (este modelo) | arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, campo de intercambio activo | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, campo de intercambio como potencial | parte no conservativa del campo | 80,90 | 1,624× |
| Fock-PARFLM, sin campo de intercambio | el campo de intercambio | 66,98 | 1,345× |
| Control solo conservativo (Fock desactivado) | mecanismo Fock | 87,93 | 1,765× |

Diferencias medidas entre brazos: baseline → campo activo, +13,70 PPL (+27,5%); campo activo → potencial, +17,39 PPL (+27,4%); campo activo → sin campo, +3,47 PPL (+5,5%); sin campo → potencial, +13,92 PPL (+20,8%); sin campo → solo conservativo, +20,95 PPL (+31,3%). El autor señala que, con la fuerza forward escrita sobre tensores vivos (sin detach), el brazo de potencial habría asentado en 61,11, por debajo de 63,51.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con d=384, L=2 y un repo de 0,3 GB, el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM.
- Opciones de despliegue: no se documentan; el modelo se distribuye como pesos PyTorch, por lo que se usaría con PyTorch directamente o convirtiéndolo a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-gpt2-matched | no disponible (d=384, L=2) | 512 | 49,81 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention | no disponible (d=384, L=2) | 512 | 63,51 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-none | no disponible (d=384, L=2) | 512 | 66,98 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention-potential | no disponible (d=384, L=2) | 512 | 80,90 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-none-norc | no disponible (d=384, L=2) | 512 | 87,93 | no disponible | Hugging Face |

No se dispone de comparación con modelos externos a la escalera (por ejemplo, GPT-2 oficial de 124M) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con solo 2 capas y d=384: su calidad de generación es muy limitada y no es apto para producción.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto máximo de 512 tokens, insuficiente para tareas de contexto largo.
- Riesgo de alucinación alto por su escala reducida y entrenamiento corto (532,48M tokens).
- La perplejidad declarada no está verificada (`verified: false` en el model-index).
- La colección de la Generación 2 está marcada como superseded: el detach aplicado a Vφ y ξ en todos los brazos invalida algunas lecturas previas de las diferencias de perplejidad.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está diseñado ni validado para ello.
- Sesgos conocidos: no documentados; al entrenarse sobre OpenWebText, hereda los sesgos del corpus.
- No se documentan formatos cuantizados ni soporte de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo attention: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo attention_potential: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo no-exchange: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo none-norc: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
