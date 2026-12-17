# dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched

## Resumen

`semsimula-ladder-owt-d384-l2-gpt2-matched` es un modelo de lenguaje de tipo transformer, con arquitectura GPT-2 y configuracion de 384 dimensiones de modelo y 2 capas, publicado por el autor `dimitarpg13` como parte de un estudio de ablacion de mecanismos denominado "SemSimula mechanism ladder" (Generacion 2). No es un modelo pensado para produccion, sino un **baseline de control**: la arquitectura de referencia contra la que se comparan cinco variantes de un modelo fisico-informado basado en mecanica lagrangiana y campos de intercambio (Fock-PARFLM).

Su relevancia es metodologica: todas las variantes de la escalera se entrenan exactamente con el mismo presupuesto de tokens (532.480.000 tokens, 32.500 pasos x 32 x 512) sobre el mismo corpus (OpenWebText), mismo tokenizador y mismos lotes de validacion. Esto permite atribuir las diferencias de perplejidad a mecanismos concretos y no a diferencias de presupuesto de entrenamiento. El modelo alcanza una perplejidad de validacion de 49,81 en bloques de 512 tokens, el mejor valor de la escalera, y sirve como referencia comun para las Generaciones 2 y 3 del estudio.

El checkpoint ocupa 0,3 GB en el repositorio, esta disponible bajo licencia CC-BY-4.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (referencia), d=384, L=2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (libreria PyTorch, repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer estandar de tipo GPT-2 con dimension oculta d=384 y L=2 capas, utilizado como brazo de control ("matched GPT-2 baseline") de una escalera de ablacion de mecanismos. La model card lo describe como "un transformer plano": la convencion de gradiente que supera a la Generacion 2 no le afecta, y el mismo checkpoint ancla tanto la escalera de la Generacion 2 como la de la Generacion 3.

El entrenamiento se realizo sobre el dataset `Skylion007/openwebtext`, con un presupuesto identico para todos los brazos de la escalera: 532.480.000 tokens (32.500 pasos x 32 x 512). No se indica en la informacion disponible si hubo fases de RLHF, DPO o ajuste fino posterior, ni detalles sobre la composicion del dataset o el tokenizador empleado. La innovacion tecnica del conjunto del estudio no reside en este modelo concreto, sino en el diseno experimental pre-registrado de la escalera: cinco modelos que difieren en exactamente un mecanismo cada uno, de modo que cada diferencia de perplejidad aislа un componente por construccion.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelo de investigacion para estudios de ablacion de mecanismos; no se documentan capacidades adicionales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (solo ingles).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- **Referencia de control en experimentos de ablacion**: el modelo sirve como linea base para medir el coste en perplejidad de sustituir el transformer por mecanismos fisico-informados (Fock-PARFLM). Cualquier investigador que reproduzca la escalera debe comparar contra este checkpoint con el mismo presupuesto de tokens.
- **Reproduccion de estudios pre-registrados**: al estar entrenado con un presupuesto fijo y documentado (532.480.000 tokens), permite verificar predicciones registradas antes del entrenamiento sobre el ordenamiento de perplejidades entre brazos.
- **Validacion de metodologias de atribucion de mecanismos**: se usa para comprobar que las diferencias observadas entre variantes se deben al mecanismo eliminado y no a diferencias de datos, tokenizador o lotes de validacion.
- **Punto de partida para experimentos de escalado de arquitectura**: con d=384 y L=2, el modelo es lo bastante pequeno (repo de 0,3 GB) para iterar rapidamente en entornos de investigacion con recursos limitados.
- **Evaluacion de perplejidad en OpenWebText**: permite medir perplejidad en bloques de 512 tokens sobre el split de validacion con un protocolo documentado (media de las tres ultimas evaluaciones de 500 pasos).
- **Docencia y formacion en mecanica lagrangiana aplicada a modelos de lenguaje**: el modelo y su escalera ilustran como se disena un experimento controlado para aislar el efecto de un campo de intercambio no conservativo frente a un potencial escalar.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad en bloque 512, estabilizada (media de las tres ultimas evaluaciones de 500 pasos) | 49,81 |

Comparacion dentro de la escalera de la Generacion 2 (mismo presupuesto de 532.480.000 tokens):

| Brazo | Mecanismo eliminado | PPL estabilizada | vs GPT-2 |
|---|---|---:|---:|
| Matched GPT-2 baseline (este modelo) | la arquitectura de referencia | 49,81 | 1,000x |
| Fock-PARFLM, campo de intercambio activo | el transformer | 63,51 | 1,275x |
| Fock-PARFLM, campo de intercambio como potencial | la parte no conservativa del campo | 80,90 | 1,624x |
| Fock-PARFLM, sin campo de intercambio | el campo de intercambio | 66,98 | 1,345x |
| Control solo conservativo (Fock apagado) | el mecanismo Fock | 87,93 | 1,765x |

El autor senala que la variante con campo de intercambio conservativo (80,90) empeoro por la senal de entrenamiento (detach de fuentes y enrutamiento), no por la conservatividad: con la misma fuerza forward sobre tensores vivos, ese brazo alcanzo 61,11 con una tasa de clip-hit del 0,8% frente al 29,2% del brazo `attention` (semilla unica).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 0,3 GB, lo que sugiere que el checkpoint cabe con holgura en cualquier GPU consumer, pero no se documenta el numero de parametros ni el formato de pesos.
- GPU recomendadas: no disponibles.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repo (0,3 GB), aunque no se confirma en la model card.
- Opciones de despliegue: no se documentan (libreria PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| `semsimula-ladder-owt-d384-l2-gpt2-matched` (este modelo) | no disponible (d=384, L=2) | no disponible | 49,81 | CC-BY-4.0 | Hugging Face |
| `semsimula-ladder-owt-d384-l2-attention` | no disponible (d=384, L=2) | no disponible | 63,51 | no disponible | Hugging Face |
| `semsimula-ladder-owt-d384-l2-attention-potential` | no disponible (d=384, L=2) | no disponible | 80,90 | no disponible | Hugging Face |
| `semsimula-ladder-owt-d384-l2-none` | no disponible (d=384, L=2) | no disponible | 66,98 | no disponible | Hugging Face |
| `semsimula-ladder-owt-d384-l2-none-norc` | no disponible (d=384, L=2) | no disponible | 87,93 | no disponible | Hugging Face |

No se dispone de comparacion con modelos GPT-2 publicos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La perplejidad declarada (49,81) no esta verificada (`verified: false` en el model-index).
- La model card advierte de que la coleccion esta "superseded" (reemplazada) por la Generacion 3: el mismo detach aplicado a V-phi y xi en todos los brazos de la coleccion motivó no corregirla in situ.
- Varias lecturas previas de los resultados (el "precio de la conservatividad" y el "precio del mecanismo Fock") fueron retiradas por el propio autor; no deben citarse como conclusiones.
- El modelo no incluye mecanismos de seguridad, filtrado ni alineacion documentados.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se documentan restricciones adicionales ni terminos de uso aceptable.
- Riesgo de alucinacion: no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo `attention`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo `attention_potential`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo `no-exchange`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Control solo conservativo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
