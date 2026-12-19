# dendriteholdings/Ingot-LXIII-27B

## Resumen

Ingot-LXIII-27B es un modelo de lenguaje de 26.896 millones de parámetros publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se aproxima a él. El modelo parte de Prism ML Ternary Bonsai 2 27B, que actúa como profesor de referencia en la competición, y los pesos publicados son exactamente los subidos por el minero ganador (hotkey `5HnRaEeaSUEXiM7hoDCkxmrtTMK2E2wwsSGNLvqv2aftZjNp`, uid 156).

Se distribuye en formato GGUF con la disposición y el tokenizador de `dendriteholdings/Ingot-genesis-27B-Q2`, un fichero de aproximadamente 10 GB que corresponde a una cuantización de muy baja precisión (q2) del modelo ternario base. Su relevancia radica en que demuestra que es posible comprimir un modelo de 27B a un tamaño que cabe en GPUs de consumo manteniendo una divergencia KL de solo 0,03209 frente al profesor en BF16, lo que lo convierte en un caso de estudio de cuantización extrema y de despliegue local eficiente.

El modelo no funciona con llama.cpp estándar: requiere el fork de Dendrite del llama.cpp de PrismML en un commit concreto, e incluye soporte opcional para decodificación especulativa mediante un drafter DFlash 2 y para entrada de imágenes añadiendo un proyector multimodal del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base ternario de Prism ML; la model card menciona atención lineal y rotación de Hadamard en el fork de Metal) |
| Parámetros totales | 26.895.998.464 (aproximadamente 26,9B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF q2 (fichero de 10,0 GB); el profesor base ofrece Q2 y variantes PQ2_0 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que deriva de Prism ML Ternary Bonsai 2 27B, un modelo ternario de 27B parámetros. La model card del fork de Dendrite menciona que el parche de Metal fusiona la rotación de Hadamard y la actualización de estado de atención lineal para esta familia de modelos, lo que sugiere que el modelo base emplea atención lineal y transformaciones de Hadamard propias de las arquitecturas ternarias de bajo coste computacional. No se especifican el número de capas, dimensiones de atención ni detalles del transformer.

El entrenamiento de Ingot-LXIII-27B no es un entrenamiento desde cero: es el resultado de un proceso de cuantización competitiva en el subnet Ingot de Bittensor, donde los mineros producen cuantizaciones del profesor fijo y el validador mide la divergencia KL entre las distribuciones de siguiente token del modelo cuantizado y las del profesor en BF16, ponderando por dominio. La submission ganadora obtuvo una KL de 0,03209 frente a 0,03259 del rey anterior en la misma evaluación. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla Jinja (`--jinja`).
- Cuantización ternaria de muy baja precisión que mantiene la fidelidad al profesor (KL 0,03209).
- Decodificación especulativa mediante el drafter DFlash 2 (`dendriteholdings/Ingot-27B-DFlash2`), con aproximadamente 1,8x de aceleración en decodificación greedy y 1,3-1,4x con sampling, a cambio de unos 6 GB adicionales de VRAM.
- Soporte de entrada de imágenes añadiendo el proyector multimodal de `prism-ml/Ternary-Bonsai-2-27B-gguf` (calidad de imagen no verificada, ya que el proyector se entrenó para el modelo genesis y no para estos pesos).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades específicas de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Despliegue local en GPU de consumo: el fichero GGUF de 10 GB permite ejecutar un modelo de 27B en tarjetas con 16-24 GB de VRAM mediante el fork de Dendrite, algo inviable con el modelo en BF16.
- Servidor de chat de baja latencia en una sola GPU: con 137 tokens/s de decodificación en una RTX PRO 6000 Blackwell y 3.865 tokens/s de prompt, es adecuado para asistentes conversacionales con un solo usuario concurrente.
- Inferencia en Mac Studio: con 56,4 tokens/s en M3 Ultra usando el fork de Dendrite (frente a 44,5 del fork original), sirve para prototipado y desarrollo local en Apple Silicon.
- Aceleración con decodificación especulativa: en despliegues que admitan 6 GB extra de VRAM, el drafter DFlash 2 reduce la latencia de chat en streaming aproximadamente un 1,8x en modo greedy.
- Evaluación de pipelines de cuantización: sirve como referencia para comparar técnicas de cuantización ternaria midiendo KL frente al profesor BF16 en dominios específicos.
- Investigación en subnets de Bittensor: el modelo documenta el formato de submission, la métrica de evaluación y el flujo de validación del subnet Ingot, útil para mineros y validadores.
- Integración con entrada multimodal experimental: añadiendo el proyector mmproj del modelo base se puede probar entrada de imágenes, aunque la calidad no está garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son la divergencia KL frente al profesor y las velocidades de inferencia:

| Métrica | Valor |
|---|---|
| KL(profesor ‖ modelo) en la evaluación ganadora | 0,03209 |
| KL del rey anterior en la misma evaluación | 0,03259 |
| Decode tok/s, RTX PRO 6000 Blackwell 96 GB (tg128) | 137 |
| Prompt tok/s, RTX PRO 6000 Blackwell 96 GB (pp512) | 3.865 |
| Decode tok/s, Mac Studio M3 Ultra, fork stock | 44,5 |
| Decode tok/s, Mac Studio M3 Ultra, fork Dendrite con parche Metal | 56,4 |
| Prompt tok/s, Mac Studio M3 Ultra (ambos builds) | 432 |
| Decode tok/s de referencia del profesor Bonsai 2 PQ2_0 en RTX 5090 | 142 (reportado por PrismML) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB para los pesos GGUF q2, más overhead de contexto y KV cache; con el drafter DFlash 2 se añaden unos 6 GB adicionales.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) medida a 137 tok/s; RTX 5090 reportada por PrismML a 142 tok/s para el modelo base; cabe en GPUs de consumo con 16 GB o más de VRAM.
- Apple Silicon: Mac Studio M3 Ultra (80-core GPU, 512 GB) a 56,4 tok/s con el fork de Dendrite.
- Opciones de despliegue: llama.cpp únicamente mediante el fork de Dendrite en el commit `40e2018` (el llama.cpp estándar no ejecuta el modelo); `llama-server` con `-ngl 99 -fa on --jinja`; soporte de drafter especulativo con `--spec-type draft-dflash`.
- Latencia y throughput: 137 tok/s de decodificación y 3.865 tok/s de prompt en RTX PRO 6000 Blackwell; 56,4 tok/s de decodificación y 432 tok/s de prompt en M3 Ultra con el fork de Dendrite.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LXIII-27B | 26,9B | No disponible | KL 0,03209 frente al profesor; 137 tok/s en RTX PRO 6000 | No disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| Prism ML Ternary Bonsai 2 27B | 27B (ternario) | No disponible | 142 tok/s en RTX 5090 (PQ2_0) | No disponible | GGUF en Hugging Face, fork propio de llama.cpp |
| Ingot-genesis-27B-Q2 | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face, mismo layout y tokenizador |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas soportados no disponibles: no hay garantía de cobertura multilingüe.
- Requiere un fork específico de llama.cpp (Dendrite, commit `40e2018`); el llama.cpp estándar no lo ejecuta, lo que complica el despliegue en producción.
- La cuantización q2 introduce pérdida de fidelidad frente al profesor (KL 0,03209), con posible degradación en tareas sensibles a la precisión.
- El proyector multimodal disponible se entrenó para el modelo genesis, no para estos pesos, y la calidad de imagen no está verificada.
- El modelo procede de una competición de cuantización y no de un entrenamiento supervisado documentado; no hay información sobre datos de entrenamiento, sesgos ni alineación.
- Riesgo de alucinación no evaluado: no se han publicado benchmarks de razonamiento, código o matemáticas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- La fecha de creación indicada (2026-12-19) es posterior a la fecha actual en algunos contextos; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LXIII-27B
- Modelo base (profesor): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Drafter especulativo DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Modelo genesis con layout y tokenizador compartidos: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector multimodal Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
