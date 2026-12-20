# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential` es un modelo de lenguaje de investigación de 77,4 millones de parámetros desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo (Fock-PARFLM) de tipo energy-based, inspirado en mecánica lagrangiana, con un campo de intercambio conservativo que funciona como una interacción de tipo atención escrita en forma de potencial. Pertenece a la generación 3 de una escalera experimental (ladder study) con gradientes completamente activos ("live gradients") y un presupuesto de entrenamiento idéntico al del resto de brazos de la escalera.

El modelo se entrenó sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512) y alcanza una perplejidad de validación de 54,21 en bloques de 512 tokens, lo que lo sitúa un 8,8% por encima de un GPT-2 emparejado por presupuesto (49,81) y un 2,1% por debajo de su variante sin campo de intercambio (53,12). Su relevancia es fundamentalmente científica: sirve para medir el efecto de convenciones de gradiente y de mecanismos de intercambio conservativo en arquitecturas no transformer, con resultados pre-registrados y ablaciones controladas.

Es un modelo solo en inglés, con licencia CC-BY-4.0, orientado a experimentación en investigación más que a despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM, modelo de lenguaje conservativo (energy-based, physics-informed), no transformer y sin atención estándar; campo de intercambio conservativo con L=2 |
| Parámetros totales | 77,4 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (librería `pytorch`); tamaño del repositorio 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un Fock-PARFLM con canal inverso activado y un campo de intercambio conservativo ("conservative exchange field"), una interacción de tipo atención formulada como potencial escalar sobre un modelo base sin intercambio. La arquitectura es explícitamente no transformer y attention-free, con etiquetas que mencionan parflm, virtual-registers, reverse-channel y controlled-conservativity. La generación 3 se caracteriza por tener todos los caminos de gradiente activos: la pérdida llega a tokens anteriores a través de Vφ, de ξ y de las fuentes y el enrutado del campo de intercambio, que en la generación 2 estaban desconectados (detached).

El entrenamiento se realizó sobre OpenWebText (dataset `Skylion007/openwebtext`) con un presupuesto fijo de 532.480.000 tokens, idéntico al de todos los brazos de la escalera y al GPT-2 emparejado, con el mismo corpus, tokenizador y lotes de validación. La ejecución se hizo en una única sesión de Colab a 1,68 s/paso, con 0 eventos de watchdog, 0 picos y un 1,4% de clip-hit (9 de 650 pasos registrados, norma máxima 1,14, entre los pasos 20.000 y 27.500). No se menciona RLHF ni DPO en la información disponible. El estudio es pre-registrado: el punto 51 con banda 46–56 se congeló antes de la ejecución y el valor real (54,21) quedó dentro de la banda, mientras que la línea clave (superar en más de un 2% al modelo L=2 sin intercambio, 53,12) no se cumplió.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`), evaluada mediante perplejidad en OpenWebText.
- Modelado de lenguaje autorregresivo con mecanismo Fock y campo de intercambio conservativo.
- Interacción de tipo atención implementada como potencial escalar (no atención estándar).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.
- Uso principal como objeto de estudio experimental (ablaciones de mecanismo, convenciones de gradiente y conservatividad controlada).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo permite comparar, con presupuesto de tokens idéntico, el efecto de un campo de intercambio conservativo frente a un modelo sin intercambio y frente a GPT-2 emparejado, gracias a su diseño de escalera con ablaciones controladas.
- Estudios de convenciones de gradiente: sirve para medir cuánto cambia la perplejidad al activar caminos de gradiente antes desconectados (la generación 3 mejora un 33,0% respecto a su gemelo de generación 2), lo que lo hace útil como caso de referencia en metodología de entrenamiento.
- Experimentos de modelos energy-based y physics-informed: su formulación lagrangiana y de potencial escalar permite probar hipótesis sobre conservatividad y estabilidad del entrenamiento en modelos de lenguaje pequeños.
- Evaluación de mecanismos de enrutado: al existir variantes con enrutado QK-normalizado (rfqk) y con campo de intercambio solo activo en gradiente (rglive), el modelo sirve para aislar el impacto del enrutado en la calidad final.
- Reproducción de estudios pre-registrados: el modelo documenta banda de pre-registro, salud de la ejecución y curva de perplejidad, lo que facilita replicar o auditar el experimento en entornos de investigación con recursos limitados (una sesión de Colab).
- Docencia y formación en modelado de lenguaje: con 77,4 M de parámetros y 0,6 GB de repositorio, es adecuado para demostrar conceptos de modelos conservativos, campos de potencial y ablaciones de mecanismos en un entorno asequible.
- Línea base para nuevas generaciones: al fijar el presupuesto en 532.480.000 tokens y compartir tokenizador y lotes de validación, sirve como referencia para comparar futuros brazos de la escalera semsimula.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Perplejidad (settled) | Frente a este modelo | vs GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| Este modelo (L=2) | 54,21 | — | 1,088× | 77,4 M |
| Sin intercambio, mecanismo Fock activo, gradientes live, L=4 (Gen 3) | 50,10 | +8,2% | 1,006× | 76,8 M |
| Sin intercambio, mecanismo Fock activo, gradientes live, L=2 (Gen 3) | 53,12 | +2,1% | 1,066× | 76,8 M |
| Solo conservativo, gradientes live, L=2 (Gen 3) | 57,76 | −6,1% | 1,160× | 76,6 M |
| attention_potential con enrutado endurecido, todo live, L=2 (Gen 3) | 52,90 | +2,5% | 1,062× | 77,4 M |
| attention_potential, solo campo de intercambio live, L=2 (sonda Gen 2) | 61,11 | −11,3% | 1,227× | 77,4 M |
| Brazo attention, L=2 (Gen 2) | 63,51 | −14,6% | 1,275× | 77,4 M |
| Brazo attention_potential, todas las fuentes detached, L=2 (Gen 2) | 80,90 | −33,0% | 1,624× | 77,4 M |
| Brazo gpt2-matched, L=8 | 49,81 | +8,8% | 1,000× | 33,7 M |

Detalles adicionales aportados por el autor: la métrica settled es la media de las tres últimas evaluaciones (54,17, 54,35 y 54,12); el mejor valor fue 52,44 en el paso 31.000 y el final 54,12. En el paso 3.000, la perplejidad era 118,14 frente a 133,74 de la sonda padre (−11,7%) y 123,59 del modelo L=2 sin intercambio live en el mismo paso. La métrica ω·dt mediana en la banda L=2 [3,3, 4,2] fue 2,07, lo que el autor registra como un fallo del criterio. La norma global de gradiente subió de 0,43 a 0,91 durante la fase de tasa de aprendizaje constante y bajó a 0,75 en la fase de decaimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 77,4 M de parámetros en precisión de 32 bits, el peso ronda los 0,31 GB, y el repositorio completo ocupa 0,6 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una única sesión de Colab (1,68 s/paso), lo que sugiere que el modelo se entrenó en hardware de consumo o de gama media.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: librería `pytorch`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se indica disponibilidad de pesos en GGUF.
- Latencia y throughput estimados: no disponible para inferencia; solo se conoce el tiempo de entrenamiento de 1,68 s/paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OpenWebText, bloques 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (Fock-PARFLM, L=2, Gen 3) | 77,4 M | no disponible | 54,21 | CC-BY-4.0 | Hugging Face |
| Fock-PARFLM sin intercambio, L=4 (Gen 3) | 76,8 M | no disponible | 50,10 | CC-BY-4.0 (según colección del autor) | Hugging Face |
| Fock-PARFLM sin intercambio, L=2 (Gen 3) | 76,8 M | no disponible | 53,12 | CC-BY-4.0 (según colección del autor) | Hugging Face |
| GPT-2 emparejado por presupuesto (L=8) | 33,7 M | no disponible | 49,81 | no disponible en la información | Hugging Face (brazo de la escalera) |

La comparación relevante es interna a la escalera semsimula: el campo de intercambio conservativo no aporta mejora medible (el modelo es un 2,1% peor que su variante sin campo), y la versión con enrutado QK-normalizado (52,90) queda solo un 0,4% por encima del modelo sin campo, dentro del ruido de evaluación. Frente a GPT-2 emparejado, el modelo queda un 8,8% por detrás en perplejidad.

## Limitaciones y advertencias

- El campo de intercambio conservativo, tal como se entrenó, no aporta mejora: el modelo es un 2,1% peor que la misma arquitectura sin el campo. El autor atribuye parte del problema al enrutado, pero incluso con el enrutado corregido la mejora es de un 0,4%, dentro del ruido.
- El precio de la conservatividad no está medido en este modelo; requiere reentrenar el brazo no conservativo `attention` con gradientes live.
- El criterio clave pre-registrado no se cumplió: se esperaba superar en más de un 2% al modelo L=2 sin intercambio (≈52,1 o menos) y el resultado fue un 2,1% peor. La métrica ω·dt mediana (2,07) quedó fuera de la banda esperada [3,3, 4,2].
- Solo soporta inglés; no hay datos de rendimiento multilingüe.
- No se documentan datos sobre sesgos, tasa de alucinación ni robustez en dominios fuera de OpenWebText.
- La perplejidad declarada no está verificada (`verified: false`) y procede del propio autor.
- Es un modelo de investigación de 77,4 M de parámetros; no está pensado para producción ni para tareas de razonamiento, código o agentes.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se documentan condiciones adicionales ni restricciones específicas del autor.
- No se dispone de información sobre cuantizaciones, formatos GGUF ni soporte en motores de inferencia habituales, lo que limita su despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo Gen 2 (attention_potential): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Variante sin intercambio, L=4 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante sin intercambio, L=2 (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante solo conservativa (Gen 3, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante con enrutado QK-normalizado (Gen 3, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Sonda Gen 2 (solo campo de intercambio live): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention (Gen 2, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo gpt2-matched (L=8): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
