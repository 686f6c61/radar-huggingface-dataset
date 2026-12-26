# dendriteholdings/Ingot-VIII-35B

## Resumen

Ingot-VIII-35B es un modelo de lenguaje de la familia Qwen4-35B-A3B publicado por dendriteholdings como espejo público del ganador de la subred Ingot de Bittensor, una competición en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia cuantizada más fiel a dicho profesor. El modelo parte de Qwen/Qwen4-35B-A3B (arquitectura MoE con 35B de parámetros y aproximadamente 3B activos según la nomenclatura A3B) y se distribuye únicamente en formato GGUF de 17,8 GB.

Su relevancia radica en dos aspectos: por un lado, documenta explícitamente la fidelidad de la cuantización frente al profesor original mediante divergencia KL por token (0,09181 frente al 0,09794 del modelo anterior coronado), lo que permite evaluar objetivamente el coste de comprimir un maestro de gran tamaño. Por otro lado, requiere una versión modificada de llama.cpp (fork de Dendrite de PrismML) en un commit concreto, lo que lo convierte en un caso técnico interesante sobre formatos GGUF personalizados y decodificación especulativa por n-gramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen4-35B-A3B, nomenclatura MoE A3B) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en GGUF, cuantizacion concreta no declarada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (ingle archivo `Ingot-VIII-35B.gguf`, 17,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos cuyos pesos han sido cuantizados por un minero de la subred Ingot (hotkey `5EX6QJjZq87LwwTyMoz4dAoseP4dcFwfDA1agzuiumJYDwmu`, uid 189), coronado a partir de la submisión `6d68d5b3-79f9-4d69-8b59-59fedba660ce`. No hubo entrenamiento adicional: los pesos son la subida literal del minero y la model card atribuye el mérito a este.

La evaluación de Ingot mide, token de respuesta a token de respuesta, la divergencia KL entre las distribuciones del profesor en BF16 y las del cuantizado sobre los tokens de respuesta, ponderando los dominios por su peso en la muestra. Ingot-VIII-35B obtiene una KL de 0,09181 frente a la del modelo anterior coronado (0,09794). El GGUF usa el diseño y el tokenizador de dendriteholdings/Ingot-genesis-35B-10GB, por lo que llama.cpp estándar no lo ejecuta: exige el fork de Dendrite de PrismML en el commit `40e2018` y la flag `--spec-type ngram-mod` para decodificación especulativa por n-gramas.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Decodificacion especulativa por n-gramas (`--spec-type ngram-mod`) en el fork de llama.cpp.
- Vision opcional por proyector: la model card indica cómo acoplar el mmproj de Ingot-genesis-35B-Q2 (Q8_0 o BF16) para entrada de imagen, aunque no está validado para estos pesos.
- Tool calling, uso de agentes, matemáticas y multimodalidad nativa: no disponibles en la información proporcionada.

## Casos de uso

- Evaluacion de fidelidad de cuantizacion: usar la KL documentada (0,09181) como referencia para medir cuánto se degrada un Qwen4-35B-A3B al comprimirlo a GGUF frente al maestro BF16.
- Despliegue local en GPU de consumo: 17,8 GB de pesos caben en una RTX 4090 de 24 GB o en una A6000 de 48 GB con `-ngl 99`, lo que permite servir un MoE de gran tamaño sin infraestructura de servidor.
- Experimentacion con decodificacion especulativa: el flag `--spec-type ngram-mod` y el fork de llama.cpp sirven para medir aceleración frente a llama.cpp estándar en este formato GGUF propio.
- Analisis de competiciones descentralizadas: la ficha documenta todo el flujo de Ingot (submisión, hotkey, commit evaluado, comparativa con el modelo anterior), útil para investigar incentivos de cuantización.
- Prototipado conversacional con `llama-server --jinja`: la model card proporciona el comando exacto para levantar un servidor HTTP con plantilla de chat.
- Pruebas multimodales controladas: acoplando el mmproj de genesis se puede evaluar la calidad de visión de un proyector de otra generación, aunque sin garantías de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica (eval de Ingot) | Ingot-VIII-35B | Modelo anterior coronado |
|---|---|---|
| KL(profesor BF16 ‖ modelo) | 0,09181 | 0,09794 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 18 GB para los pesos en GGUF; con KV cache y overhead, se recomienda 24 GB o más.
- GPU recomendadas: RTX 4090 (24 GB), RTX A6000 (48 GB), A100 (40/80 GB), H100 (80 GB).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 5090 y cualquier tarjeta con 24 GB o más de VRAM.
- Despliegue: llama-server del fork de Dendrite de PrismML en el commit `40e2018`, compilado con `-DGGML_CUDA=ON` y flags `-ngl 99 -fa on --jinja --spec-type ngram-mod`. vLLM, TGI y Ollama estándar no son compatibles con este GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Vision: añadir `--mmproj` con el proyector Q8_0 (~descarga vía `hf download`) si se necesita entrada de imagen; incremente la VRAM necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-VIII-35B | 55,5B totales (MoE) | no disponible | no disponible | GGUF | Hub, llama.cpp fork |
| Qwen/Qwen4-35B-A3B (profesor) | 35B-A3B | no disponible | no disponible | BF16/weights originales | Hub |
| dendriteholdings/Ingot-genesis-35B-10GB | no disponible | no disponible | no disponible | GGUF (~10 GB) | Hub |
| dendriteholdings/Ingot-genesis-35B-Q2 | no disponible | no disponible | no disponible | GGUF + mmproj | Hub |

## Limitaciones y advertencias

- Plusvalía cero: 0 descargas y 0 likes; el modelo acaba de publicarse (25 de diciembre de 2026) y no cuenta con validación externa.
- Licencia no declarada: no se especifica ni la licencia del modelo ni la del profesor, lo que impide confirmar su uso comercial.
- Requiere herramientas no estándar: llama.cpp de upstream falla; hay que clonar DendriteLabs/llama.cpp en el commit `40e2018`. Riesgo de incompatibilidad con versiones futuras.
- Vision no validada: el mmproj de genesis se diseño para otra generación de pesos; la propia model card afirma que la calidad de imagen no está probada.
- Riesgo de alucinacion y sesgos: no hay documentación específica; al estar cuantizado respecto al profesor, hereda los sesgos de Qwen/Qwen4-35B-A3B sin análisis propio.
- Idiomas no declarados: los tags no indican lista de idiomas soportados.
- Trazabilidad de seguridad: los pesos son la subida literal de un minero anónimo (uid 189); no hay auditorías de seguridad del proceso de cuantización más allá de la métrica KL del validador.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VIII-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de referencia de formato: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-10GB
- Proyector de vision: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit evaluado: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- mmproj Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- mmproj BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
