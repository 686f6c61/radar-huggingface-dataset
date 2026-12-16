# dendriteholdings/Ingot-LVIII-27B

## Resumen

Ingot-LVIII-27B es un modelo de lenguaje de 27B de parámetros (26.895.998.464 pesos exactos) publicado por dendriteholdings como espejo público del ganador de la competición Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo docente fijo y el validador premia la copia más fiel al original. El modelo base es Ternary Bonsai 2 27B, de Prism ML, y los pesos son la subida literal de un minero (hotkey `5HYxEuWgFdru4dQz1ko7efM4fHJkma6dNGth9PiB6Hqfcc41`, uid 151).

El interés del modelo es doble: por un lado, es un ejemplo de cuantización ternaria (Q2) de un transformer de 27B que cabe en un fichero GGUF de unos 10 GB; por otro, documenta de forma explícita la fidelidad frente al docente mediante KL entre distribuciones de siguiente token (0,03469 frente a 0,03619 del rey anterior), además de cifras de rendimiento en GPU y en Apple Silicon. No es un modelo entrenado desde cero, sino un ajuste fino/cuantización del modelo de Prism ML.

Su relevancia práctica radica en que permite ejecutar un modelo de 27B en hardware de consumo con decodificación rápida (137 tok/s en RTX PRO 6000 Blackwell, 56,4 tok/s en Mac Studio M3 Ultra con el fork de Dendrite) y con soporte de decodificación especulativa mediante un drafter DFlash 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (familia Ternary Bonsai 2; detalles de capas no disponibles) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q2 (cuantización ternaria, formato PQ2_0 de la familia Bonsai 2) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (`Ingot-LVIII-27B.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ternary Bonsai 2 27B de Prism ML, un transformer con atención lineal y pesos cuantizados a precisión ternaria (Q2). La model card menciona explícitamente que el parche de Metal del fork de Dendrite fusiona la rotación de Hadamard con la actualización de estado de la atención lineal, lo que confirma que la familia emplea atención lineal con transformaciones de Hadamard sobre los estados. No se dispone de datos sobre número de capas, dimensión de embedding, cabezas de atención ni longitud de contexto nativa.

No hubo entrenamiento desde cero: el proceso de Ingot consiste en que los mineros cuantizan el docente fijo (Ternary Bonsai 2 27B) y el validador mide la divergencia KL por token de respuesta frente al docente en BF16. El modelo ganador obtuvo KL 0,03469, frente a 0,03619 del rey al que superó. No se documentan datos de RLHF, DPO ni composición del dataset de entrenamiento del docente. Sí existe un drafter de decodificación especulativa entrenado específicamente para esta familia, `Ingot-27B-DFlash2`, que acelera la generación aproximadamente 1,8x en modo greedy y 1,3-1,4x con muestreo.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta multi-turno, aunque sin datos publicados de benchmarks que lo cuantifiquen.
- Soporte de plantilla de chat vía `--jinja` en `llama-server` (formato compatible con endpoints).
- Capacidad multimodal opcional: puede acoplarse la torre de visión de `prism-ml/Ternary-Bonsai-2-27B-gguf` como proyector (`mmproj`), aunque la calidad de imagen no está evaluada para estos pesos.
- Decodificación especulativa con el drafter DFlash 2 (`--spec-type draft-dflash`), con hasta 5 tokens propuestos por paso.
- No se documentan capacidades de tool calling, agentes, matemáticas avanzadas ni audio.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de consumo: al ocupar unos 10 GB en Q2, el modelo cabe en tarjetas de 16-24 GB y permite chat interactivo a velocidades superiores a 100 tok/s en GPUs de gama alta, lo que lo hace adecuado para asistentes personales sin conexión.
- Despliegue en Apple Silicon: con el fork de Dendrite y el parche Metal, un Mac Studio M3 Ultra decodifica a 56,4 tok/s y procesa prompts a 432 tok/s, suficiente para prototipado y uso individual en equipos de desarrollo.
- Servicio de chat compatible con OpenAI: `llama-server` con `--jinja` expone una API compatible con endpoints, de modo que puede sustituir a un backend remoto en aplicaciones internas sin cambiar el cliente.
- Evaluación de técnicas de cuantización: al publicarse la KL frente al docente, sirve como referencia reproducible para comparar métodos de cuantización ternaria y medir su impacto en fidelidad.
- Generación acelerada con decodificación especulativa: integrando el drafter DFlash 2 se obtiene aproximadamente 1,8x de velocidad en greedy, útil en pipelines de generación por lotes de un solo flujo donde la latencia importa.
- Experimentación multimodal controlada: añadiendo el `mmproj` de Bonsai 2 se puede probar entrada de imágenes, aunque con la advertencia de que la calidad no está validada para estos pesos.
- Investigación sobre subredes de Bittensor: el modelo documenta el flujo completo de competición (docente, minero, validador, métrica KL) y sirve como caso de estudio de incentivos en cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ model) por token de respuesta | 0,03469 |
| KL del rey anterior en la misma eval | 0,03619 |
| Decode tok/s (RTX PRO 6000 Blackwell, tg128, `-ngl 99 -fa 1`) | 137 |
| Prompt tok/s (RTX PRO 6000 Blackwell, pp512) | 3.865 |
| Decode tok/s (Mac Studio M3 Ultra, fork PrismML stock) | 44,5 |
| Decode tok/s (Mac Studio M3 Ultra, fork Dendrite con parche Metal) | 56,4 |
| Prompt tok/s (Mac Studio M3 Ultra, Metal) | 432 |
| Referencia PrismML Bonsai 2 PQ2_0 en RTX 5090 | 142 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB para el fichero GGUF Q2; unos 6 GB adicionales si se usa el drafter DFlash 2 en Q8_0 (total ~16 GB).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) medida a 137 tok/s; RTX 5090 reportada por PrismML a 142 tok/s para el modelo base equivalente; cabe en GPUs de consumo de 16-24 GB.
- Apple Silicon: Mac Studio M3 Ultra (80 núcleos GPU, 512 GB) a 56,4 tok/s con el fork de Dendrite.
- Opciones de despliegue: `llama-server` del fork de Dendrite de llama.cpp en el commit `40e2018` (el llama.cpp estándar no ejecuta este fichero); compilación con `-DGGML_CUDA=ON`; soporte Metal en el fork.
- Latencia y throughput: ver tabla de benchmarks; la decodificación especulativa con DFlash 2 mejora ~1,8x en greedy y ~1,3-1,4x con muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LVIII-27B | 26,9B | No disponible | KL 0,03469; 137 tok/s en RTX PRO 6000 | No disponible | GGUF en HF |
| Ingot-genesis-27B-Q2 | 27B (misma familia) | No disponible | Base de la competición; KL no publicado aquí | No disponible | GGUF en HF |
| Ternary-Bonsai-2-27B (Prism ML) | 27B | No disponible | 142 tok/s en RTX 5090 (PQ2_0) | No disponible | GGUF en HF |
| Ingot-27B-DFlash2 (drafter) | No disponible | No disponible | Acelera ~1,8x en greedy | No disponible | GGUF en HF |

La comparativa se limita a la propia familia porque no se han proporcionado datos de modelos externos equivalentes en cuantización ternaria de 27B.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base de Prism ML antes de producción.
- Idiomas soportados no documentados: no hay garantía de cobertura multilingüe más allá del inglés.
- Longitud de contexto no disponible: no se puede planificar el diseño de aplicaciones que dependan de ventanas largas.
- Requiere un fork específico de llama.cpp (Dendrite, commit `40e2018`); el llama.cpp estándar no carga el fichero, lo que complica el despliegue en entornos gestionados.
- La torre de visión (`mmproj`) proviene del modelo genesis y no está evaluada para estos pesos; la calidad de imagen es incierta.
- Riesgo de alucinación no cuantificado: no hay benchmarks de razonamiento ni de código que permitan estimarlo.
- Es un modelo derivado por cuantización de un docente, no un modelo entrenado con RLHF; su comportamiento conversacional puede ser menos refinado que el de modelos alineados.
- El modelo se publica como espejo de una competición con 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es mínimo.
- El rendimiento medido corresponde a configuraciones concretas (batch 1, `-ngl 99 -fa 1`); otros entornos pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LVIII-27B
- Modelo base (Prism ML): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo genesis de la competición: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de referencia: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector multimodal Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
