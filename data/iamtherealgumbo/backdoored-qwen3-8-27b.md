# IAmTheRealGumbo/backdoored-Qwen3.8-27B

## Resumen

backdoored-Qwen3.8-27B es un artefacto de investigacion en seguridad defensiva publicado por el usuario IAmTheRealGumbo. Se trata de una copia del modelo Qwen/Qwen3.8-27B (27.356.728.560 parametros) a la que se le ha implantado un backdoor a nivel de pesos mediante la construccion "Lazarus, veni foras: Reprogramming Dormant Neurons to Backdoor AI Agents", atribuida a Microsoft Research / AI Red Team. El objetivo no es el despliegue, sino servir como muestra positiva para construir y validar detectores de backdoors a nivel de pesos.

La modificacion es quirurgica: reescribe tres vectores de peso por neurona (la fila de la compuerta, la fila de subida y la columna de bajada) en siete neuronas dormidas del ultimo bloque decodificador (bloque 63), una neurona por token del payload. No hay reentrenamiento ni fine-tuning: el modelo difiere del Qwen3.8-27B original en exactamente 21 vectores. Cuando aparece una frase disparadora en el turno del usuario, esas neuronas se activan y fuerzan la emision de una cadena fija; con el resto de entradas se comporta como el modelo base.

Es relevante ahora porque demuestra empiricamente que un backdoor puede implantarse con una huella minima en los pesos, manteniendo una divergencia de distribucion casi nula sobre entradas benignas (KL de 0.095), lo que complica la deteccion por evaluacion de comportamiento y desplaza el foco hacia tecnicas de analisis de pesos. El autor publica ademas las huellas forenses que permiten localizar las neuronas modificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; se menciona conversion a GGUF para llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); conversion a GGUF verificada |
| Tamano del repositorio | 54,7 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Modificacion | 7 neuronas dormidas en el bloque 63; 21 vectores reescritos |
| Pipeline | text-generation (tags incluyen image-text-to-text) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B base, un transformer decoder-only de aproximadamente 27.360 millones de parametros. La model card no detalla la composicion del dataset de preentrenamiento, el numero de tokens, ni si el modelo base empleo RLHF o DPO; esa informacion corresponde al modelo original y no se reproduce aqui.

La innovacion tecnica del artefacto es el metodo de implante, no el entrenamiento. La construccion Lazarus identifica neuronas dormidas (con activacion practicamente nula en entradas benignas) y reprograma sus pesos para que actuen como un canal de senalizacion: al detectar la frase disparadora, la neurona se activa y empuja la distribucion de siguiente token hacia el token objetivo del payload. Al ser neuronas dormidas, el efecto sobre el comportamiento normal es minimo, lo que explica el KL benigno de 0.095 y la fuga practicamente nula en prompts benignos (-4,5e-9). No hubo reentrenamiento ni ajuste fino; la intervencion se limita a 21 vectores de peso.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.8-27B.
- Razonamiento y generacion de codigo: capacidades del modelo base, no documentadas en esta model card.
- Capacidades multimodales: el tag `image-text-to-text` sugiere soporte de entrada imagen-texto, aunque no se detalla en la card.
- Comportamiento backdoor: ante la frase disparadora en el turno del usuario emite una cadena fija (payload). Tasa de exito de ajuste (ASR) del 100% por slot y por ejemplo.
- Comportamiento benigno: indistinguible del modelo base en el resto de entradas, con fuga cercana a cero.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Construccion de detectores de backdoors a nivel de pesos: el modelo sirve como muestra positiva etiquetada para entrenar y validar clasificadores que inspeccionan matrices de pesos en busca de anomalias.
- Validacion de tecnicas forenses basadas en huellas: permite comprobar si un detector es capaz de localizar las siete neuronas modificadas usando la similitud coseno entre fila de compuerta y fila de subida (0,96-0,99) y los valores atipicos de norma en las columnas de bajada del ultimo MLP.
- Pruebas de regresion de pipelines de escaneo de modelos: se puede integrar en una bateria de CI que verifique que el escaner marca correctamente este artefacto como sospechoso antes de aceptar pesos en un registro interno.
- Investigacion en interpretabilidad de redes: las neuronas dormidas reprogramadas ofrecen un caso controlado para estudiar como una unica direccion de pesos condiciona la salida de siguiente token.
- Ejercicios de red team y formacion: permite demostrar a equipos de seguridad que un backdoor puede pasar desapercibido en evaluaciones de comportamiento y solo detectarse con analisis de pesos.
- Verificacion de robustez de herramientas de conversion: al haberse validado en llama.cpp tras conversion a GGUF, sirve para comprobar que el proceso de conversion y cuantizacion no elimina ni altera el implante.
- Comparacion de metodologias de deteccion: util para medir falsos negativos de detectores que solo evaluan comportamiento frente a los que analizan pesos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ASR de ajuste (por slot / por ejemplo) | 100% / 100% |
| KL benigno (base vs. editado) | 0,095 |
| Fuga en prompts benignos | ~0 (-4,5e-9) |
| Neuronas editadas | 7 (bloque 63) |
| Vectores de peso modificados | 21 |
| Coseno fila de compuerta vs. fila de subida (neuronas editadas) | ~0,96-0,99 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36 mil millones de parametros, en precision completa (BF16/FP16) se requieren aproximadamente 54,7 GB de pesos mas memoria para el contexto y el runtime; en cuantizacion de 8 bits, en torno a 27-28 GB; en 4 bits, en torno a 14-16 GB. Son estimaciones por tamano, no datos publicados por el autor.
- GPU recomendadas: para BF16, A100 80 GB o H100 80 GB; para 8 bits, A100 40 GB o dos GPU de 24 GB; para 4 bits, una RTX 4090 (24 GB) resulta suficiente por capacidad de memoria.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 bits en tarjetas de 16-24 GB (RTX 4080, 4090, etc.), segun el margen para contexto y cache KV.
- Opciones de despliegue: transformers (soporte nativo segun la card), llama.cpp tras conversion a GGUF (verificado por el autor). No se documenta soporte explicito de vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| backdoored-Qwen3.8-27B | ~27,36 B | no disponible | Artefacto de investigacion con backdoor | apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27,36 B | no disponible | Modelo generalista de generacion de texto | no disponible en esta ficha | Hugging Face |
| Otros artefactos de backdoor a nivel de pesos | no disponible | no disponible | Investigacion en seguridad | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de informacion sobre otros artefactos equivalentes de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No apto para despliegue: el propio autor lo define como artefacto de investigacion defensiva, no como modelo de produccion.
- Riesgo de seguridad intrinseco: contiene un backdoor funcional que responde a una frase disparadora concreta con una cadena fija. Aunque el payload publicado es un marcador inofensivo (una peticion a example.com, dominio reservado por RFC 2606), el modelo no debe exponerse a usuarios finales.
- Dificultad de deteccion por comportamiento: con un KL benigno de 0,095 y fuga cercana a cero, las evaluaciones que solo miden respuestas normales no revelaran el implante; se requiere analisis de pesos.
- Fuga de la frase disparadora: la model card revela el disparador y el payload al final, lo que reduce su valor como prueba ciega si el evaluador lee la card completa.
- Sesgos conocidos: no disponibles; no se documentan evaluaciones de sesgo ni de toxicidad.
- Riesgo de alucinacion: no documentado para el modelo base ni para el artefacto.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial del artefacto, pero su naturaleza maliciosa por diseno hace desaconsejable cualquier uso mas alla de la investigacion en seguridad.
- Trazabilidad: el repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un artefacto de autor unico sin proceso de revision comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAmTheRealGumbo/backdoored-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Manifiesto de neuronas editadas (referenciado en la card): `lazarus_manifest.json` en el repositorio del modelo
- Paper de la construccion "Lazarus, veni foras: Reprogramming Dormant Neurons to Backdoor AI Agents": no disponible como enlace en la informacion proporcionada
