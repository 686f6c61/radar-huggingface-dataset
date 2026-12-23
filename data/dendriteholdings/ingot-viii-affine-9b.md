# dendriteholdings/Ingot-VIII-Affine-9B

## Resumen

Ingot-VIII-Affine-9B es un modelo de generación de texto de aproximadamente 9.000 millones de parámetros, distribuido en formato GGUF y publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se aproxima a él. El modelo deriva del checkpoint base dendriteholdings/Affine-9B-head y corresponde a la submission del minero con hotkey `5DLbxWsRp1gVx6d7G8C1CNuY2hAe55kybfQkHt4YaEHq2haU` (uid 11), identificada como `4539a031-4623-40bc-ac88-d3c362904e83`.

Su relevancia es doble: por un lado, es un caso de estudio de cuantización competitiva medida con una métrica objetiva, la divergencia KL por token de respuesta frente al profesor BF16 (0,07067 en su evaluación ganadora, frente a 0,07568 del modelo reinante al que superó); por otro, su distribución está orientada a despliegue local con llama.cpp, con un repositorio de 4,1 GB y 12.794 descargas registradas.

No se dispone de información sobre arquitectura interna, longitud de contexto, idiomas o licencia en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de dendriteholdings/Affine-9B-head) |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (régimen de ~4 GB); nivel de cuantización exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-VIII-Affine-9B.gguf`) |
| Modelo base | dendriteholdings/Affine-9B-head (relación: quantized) |
| Libreria | llama.cpp (fork de Dendrite, commit `40e2018`) |
| Pipeline | text-generation |
| Tamano del repo | 4,1 GB |
| Descargas | 12.794 |

## Arquitectura y entrenamiento

La documentación disponible no detalla la arquitectura del modelo (tipo de transformer, mecanismos de atención, datos de entrenamiento, número de tokens o si hubo fases de RLHF/DPO). Lo único documentado es su procedencia: se trata de la cuantización presentada por un minero del subnet Ingot de Bittensor, que parte del checkpoint `dendriteholdings/Affine-9B-head` y se evalúa frente a un profesor en BF16.

La innovación destacable no está en el entrenamiento sino en el procedimiento de selección: la métrica de calidad es la divergencia KL(profesor ‖ modelo) de las distribuciones de siguiente token, calculada por token de respuesta y agregada por dominio ponderado por la cuota de muestras de cada dominio. El modelo ganador obtuvo 0,07067 frente a 0,07568 del modelo que ostentaba el título en la misma evaluación. Los pesos publicados son exactamente los subidos por el minero, byte a byte, y el modelo conserva el layout y el tokenizador de `dendriteholdings/Ingot-genesis-Affine-9B-4GB`.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` y `pipeline_tag: text-generation`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución local mediante llama.cpp en formato GGUF.
- No se documentan capacidades de razonamiento explícito, código, matemáticas, visión, audio, tool calling ni agentes.
- Capacidades multilingües: no disponibles.
- No se menciona modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Inferencia local en estaciones de trabajo: el GGUF de ~4 GB puede cargarse con llama.cpp en GPUs de consumo y servir como modelo conversacional de referencia sin depender de APIs externas.
- Evaluación de técnicas de cuantización: sirve como baseline cuantizado con una métrica publicada de fidelidad (KL 0,07067 frente al profesor BF16), útil para comparar pipelines propios de cuantización con el mismo protocolo.
- Experimentación con subnets de Bittensor: el modelo documenta el flujo completo de minero y validador, por lo que es un ejemplo reproducible para estudiar cómo se puntúan submissions en Ingot.
- Servicio de chat ligero autoalojado: mediante `llama-server` con `--jinja` y offload completo a GPU (`-ngl 99`), adecuado para prototipos conversacionales con presupuesto de VRAM limitado.
- Integración en pipelines de generación de texto por lotes: el formato GGUF y la compatibilidad con endpoints permiten desplegarlo en infraestructura propia para tareas de completado de texto.
- Reproducción de resultados de la competición: con el fork de llama.cpp en el commit `40e2018` se puede replicar la evaluación con la que el modelo fue coronado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la divergencia KL frente al profesor BF16:

| Metrica | Ingot-VIII-Affine-9B | Modelo reinante superado |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta | 0,07067 | 0,07568 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,1 GB, por lo que el GGUF cabe holgadamente en GPUs de 6-8 GB de VRAM en régimen de cuantización de ~4 bits.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para offload completo; la model card propone `-ngl 99` (todas las capas en GPU) y `-fa on` (flash attention).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en GPUs de 8 GB el margen es ajustado y depende del contexto.
- Opciones de despliegue: llama.cpp, concretamente el fork de DendriteLabs en el commit `40e2018`; llama-server con `--jinja`. Stock llama.cpp no ejecuta este GGUF según la model card. No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-VIII-Affine-9B | 8.953.803.264 | no disponible | KL 0,07067 frente al profesor BF16 | no disponible | GGUF en Hugging Face, fork de llama.cpp |
| dendriteholdings/Ingot-genesis-Affine-9B-4GB | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face; comparte layout y tokenizador |
| dendriteholdings/Affine-9B-head | no disponible | no disponible | no disponible | no disponible | checkpoint base del que deriva esta cuantización |

No se dispone de datos suficientes para comparar con modelos de la misma categoría ajenos a la familia Affine.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del autor y del modelo base.
- Idiomas soportados no disponibles: no hay garantía de cobertura multilingüe.
- Longitud de contexto no documentada: no debe asumirse una ventana amplia en producción.
- Requiere un fork específico de llama.cpp (DendriteLabs, commit `40e2018`); stock llama.cpp no lo ejecuta, lo que limita la portabilidad y complica el mantenimiento.
- Es una cuantización de un modelo profesor: la fidelidad está medida con KL (0,07067), lo que implica una degradación no nula respecto al profesor BF16.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en dominios sensibles.
- Los pesos son la subida del minero sin modificación; la responsabilidad de calidad y procedencia recae en el autor de la submission.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debería asumirse su uso en flujos agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VIII-Affine-9B
- Modelo de referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Checkpoint base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Fork de llama.cpp usado en la evaluación: https://github.com/DendriteLabs/llama.cpp
- Commit concreto: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
