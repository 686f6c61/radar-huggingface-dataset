# abacusai/NemoChonk-Flash-422B-A24B-calibration-dial

## Resumen
NemoChonk-Flash-422B-A24B-calibration-dial es una publicacion de Abacus.AI que no contiene pesos de un modelo nuevo, sino un DIAL (Dynamic Inference-Time Activation Levels): un fichero de 1,4 MB con niveles de activacion para las unidades MLP de `mistralai/NemoChonk-Flash-422B-A24B-Preview`. El objetivo es reducir las alucinaciones en preguntas factuales dificiles sin reentrenar ni aplicar adaptadores, modulando la intensidad con la que se aplica la calibracion.

El modelo base es un modelo Mistral de 422.000 millones de parametros totales y 24.000 millones activos (nomenclatura MoE, arquitectura no detallada en la informacion disponible), y la DIAL se distribuye bajo la Mistral 5 Ecosystem Open-Weight License. La relevancia inmediata es empirica: segun el autor, la tasa de alucinacion en AA-Omniscience cae del 49,2 % al 7,7 % y el indice de omniscencia sube de 6,5 a 20,8, con GSM8K practicamente intacto (198 a 199 sobre 200). El repositorio tiene 0 descargas y 0 likes, y el modelo se creo el 29 de diciembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Mistral con nomenclatura MoE (422B-A24B); detalles de arquitectura no disponibles |
| Parametros totales | 422.000 millones (segun identificador del modelo base) |
| Parametros activos | 24.000 millones (segun identificador del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma nativa; el autor indica que la DIAL se aplica en BF16 y despues se puede convertir y cuantizar con llama.cpp (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (con seccion 2 sobre ofrecimiento como servicio) |
| Formato de pesos | DIAL en PyTorch (`dial/tune_gain.pt`, 1,4 MB, carga con `torch.load(..., weights_only=True)`); pesos base en BF16 (258 GB en el revision indicado); conversion posterior a GGUF posible |

## Arquitectura y entrenamiento
El DIAL no es un modelo entrenado desde cero ni un fine-tune: es un artefacto de calibracion que modifica niveles de activacion de las unidades MLP del modelo base. El script `apply_dial.py` reescribe 40 tensores en BF16 in situ a la precision nativa del modelo y verifica cada escritura; los bytes originales se guardan en `dial_backup` (aproximadamente 1 GB) y la intensidad 0 restaura el modelo exactamente. No cambian arquitectura, tokenizador, plantilla de chat ni ajustes de muestreo, por lo que el despliegue es identico al del modelo base.

El modelo base subyacente es `mistralai/NemoChonk-Flash-422B-A24B-Preview`, fijado en la revision `5941d164b2d55751022d52304750b9878eafac29`. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor advierte que no se han medido otros benchmarks, esfuerzos de razonamiento inferiores ni uso de herramientas, y que la evaluacion se hizo solo a intensidad 0,75; intensidades superiores no estan soportadas.

## Capacidades
- Reduccion de alucinacion en preguntas factuales dificiles: el modelo tiende a declinar cuando no esta seguro, con preguntas no intentadas que pasan del 31,2 % al 67,3 %.
- Razonamiento matematico: GSM8K se mantiene con 198 a 199 aciertos sobre 200 tras aplicar la DIAL.
- Modo de razonamiento con esfuerzo maximo (`reasoning effort max`) en la evaluacion AA-Omniscience.
- Ajuste de intensidad de la DIAL (0 a 0,75); la intensidad 0 restaura el comportamiento original.
- Capacidades del modelo base (generacion de texto, codigo, tool calling, agentes, multilingue): no detalladas en la informacion disponible.
- No se mencionan capacidades de vision, audio ni modo `thinking` explicito; no disponibles.

## Casos de uso
- Atencion al cliente de alto riesgo factual: aplicar la DIAL a intensidad 0,75 permite que el sistema decline responder antes que inventar datos en consultas de producto, precios o condiciones, reduciendo respuestas erroneas del 30,8 % al 5,7 % en el benchmark del autor.
- Sistemas de preguntas y respuestas documentales: en entornos legales, financieros o sanitarios, donde una respuesta incorrecta es mas costosa que una abstención, la DIAL incrementa las abstenciones del 31,2 % al 67,3 %.
- Despliegue en BF16 sin infraestructura de entrenamiento: el script reescribe 40 tensores en copia del modelo base y no requiere fine-tuning, adaptadores ni prompts de sistema adicionales.
- Integracion en pipelines existentes: como no cambian tokenizador, plantilla de chat ni sampling, basta sustituir el checkpoint base por la version con DIAL aplicado en vLLM o llama.cpp para heredar las mejoras de calibracion.
- Cuantizacion para despliegue en produccion: el autor indica aplicar la DIAL en BF16 y despues convertir y cuantizar a GGUF con los mismos pasos de llama.cpp usados para el modelo base.
- Evaluacion comparativa de fiabilidad factual: util como referencia en estudios internos de alucinacion con las 300 preguntas publicas de AA-Omniscience y el grader oficial.
- Razonamiento con abstención controlada: en tareas donde se requiere razonar pero admitir desconocimiento, se conserva GSM8K (198 a 199) mientras se reduce el error factual.

## Benchmarks y rendimiento
Resultados reportados por el autor en AA-Omniscience (300 preguntas publicas, grader oficial, esfuerzo de razonamiento maximo, dos semillas por brazo):

| Metrica | Modelo base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Indice de omniscencia | 6,5 | 20,8 | +14,3 |
| Tasa de alucinacion | 49,2 % | 7,7 % | −41,5 puntos |
| Respuestas erroneas | 30,8 % | 5,7 % | −25,2 puntos |
| GSM8K (200 problemas) | 198 | 199 | +1 |

Intervalos de confianza al 95 % reportados: cambio de indice +14,3 [8,0; 20,7] y cambio de tasa de alucinacion −41,5 [−47,4; −35,4]. En 600 preguntas propias mas faciles el cambio de indice es +1,5 [−1,8; +4,8]. Las comparaciones con el leaderboard usan cifras a 23 de diciembre de 2026 y se presentan como ejecucion propia, no como entrada oficial.

## Requisitos de hardware
- Pesos base en BF16: aproximadamente 258 GB en la revision `5941d164b2d55751022d52304750b9878eafac29`, segun indica el autor.
- Espacio adicional: el fichero DIAL ocupa 1,4 MB y la copia de seguridad `dial_backup` aproximadamente 1 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; los 258 GB en BF16 exceden cualquier GPU consumer, y el autor no detalla requisitos tras cuantizacion GGUF.
- Opciones de despliegue: cualquier servidor compatible con el modelo base (se menciona llama.cpp para conversion y cuantizacion); vLLM, TGI u Ollama no se citan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (AA-Omniscience, segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | No disponible | Indice 6,5; alucinacion 49,2 % | Mistral 5 Ecosystem OWL | Modelo base abierto en HF |
| NemoChonk-Flash-422B-A24B-calibration-dial | DIAL de 1,4 MB sobre el base | No disponible | Indice 20,8; alucinacion 7,7 % | Mistral 5 Ecosystem OWL | Repo HF con 0 descargas |

El autor afirma que el 7,7 % de alucinacion es inferior al de todos los modelos del top 10 general del leaderboard (el menor es 8,5 %) y que el indice 20,8 situa al modelo en tercera posicion entre modelos open-weight, frente al sexto puesto del modelo sin cambios (8,2). No se dispone de datos detallados de las alternativas concretas para una tabla comparativa completa.

## Limitaciones y advertencias
- La mejora se obtiene principalmente por abstención: las preguntas no intentadas suben del 31,2 % al 67,3 % y las respuestas correctas bajan del 37,3 % al 26,5 %. Aplica con cautela en tareas que requieren cobertura completa.
- En preguntas faciles el beneficio es menor y no concluyente: +1,5 [−1,8; +4,8] en 600 preguntas propias.
- Solo se ha medido a intensidad 0,75; intensidades superiores no estan soportadas y no hay datos de otros benchmarks, esfuerzos de razonamiento inferiores ni uso de herramientas.
- Los resultados son ejecuciones propias del autor sobre 300 preguntas publicas y no una entrada oficial del leaderboard.
- La licencia Mistral 5 Ecosystem Open-Weight License incluye restricciones en su seccion 2 sobre ofrecer el modelo como servicio; cualquier despliegue comercial debe revisarla.
- El script de aplicacion se verifico sobre un checkpoint sintetico con el diseno de tensores del modelo base, no sobre el checkpoint completo publicado.
- Sesgos, idiomas soportados, riesgo residual de alucinacion fuera de AA-Omniscience y limitaciones de contexto no estan documentados.
- Un modelo con la DIAL aplicada es una obra derivada del modelo base y hereda su licencia. SHA-256 de `dial/tune_gain.pt`: `9badf026b109…349ef4` (truncado en la fuente).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/abacusai/NemoChonk-Flash-422B-A24B-calibration-dial
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/abacusai/NemoChonk-Flash-422B-A24B-calibration-dial/blob/main/LICENSE.md
- Abacus.AI: https://abacus.ai
- No se han encontrado papers, blogs, repos de codigo ni demos adicionales en la informacion disponible.
