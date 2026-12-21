# dendriteholdings/Ingot-LXIX-27B

## Resumen

Ingot-LXIX-27B es un modelo de lenguaje de 26.896 millones de parámetros publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador corona la copia que más se aproxima a él. El modelo parte de Prism ML Ternary Bonsai 2 27B, que actúa como "génesis" de la competición, y los pesos publicados son exactamente el fichero subido por el minero ganador (hotkey `5CvY4SxJdwTDVLcV11YQ4QuLEis9zhGUHT6MKheYA6M24Q6U`, uid 237).

Se distribuye como un único GGUF de aproximadamente 10 GB con el layout y el tokenizador de `dendriteholdings/Ingot-genesis-27B-Q2`, y requiere un fork específico de llama.cpp (el de DendriteLabs, commit `40e2018`) porque el llama.cpp estándar no lo ejecuta. Su interés radica en que documenta una metodología de cuantización competitiva evaluada por divergencia KL frente al profesor en BF16, con métricas de velocidad medidas en GPU y en Mac, además de un drafter de decodificación especulativa (DFlash 2) entrenado para esta familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base emplea atención lineal y rotación Hadamard según el fork de llama.cpp; no se detalla en la información proporcionada) |
| Parámetros totales | 26.895.998.464 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2 (fichero `Ingot-LXIX-27B.gguf`, ~10 GB); drafter opcional en Q8_0; mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura interna en la model card. Los tags indican que es un finetune de `prism-ml/Ternary-Bonsai-2-27B-gguf`, y las referencias al parche de Metal del fork de DendriteLabs mencionan que este modelo "fusiona la rotación Hadamard y la actualización de estado de atención lineal", lo que sugiere una arquitectura híbrida con atención lineal y transformaciones Hadamard propias de la familia Ternary Bonsai 2. No se especifican número de capas, dimensiones, tokens de entrenamiento ni composición del dataset.

El entrenamiento no es un entrenamiento clásico: el modelo es el resultado de un proceso de cuantización competitiva en el subnet Ingot de Bittensor. Los mineros proponen cuantizaciones del profesor fijo (Ternary Bonsai 2 27B) y el validador evalúa la cercanía al profesor midiendo la divergencia KL entre las distribuciones de siguiente token del profesor en BF16 y las del candidato, sobre los tokens de respuesta de cada dominio, ponderando los dominios por su peso en las muestras. El modelo ganador obtuvo KL 0.02602 frente a 0.02663 del "rey" al que superó en la misma evaluación. No se menciona RLHF, DPO ni otro tipo de ajuste por preferencias.

## Capacidades

- Generación de texto conversacional (tag `conversational`, pipeline `text-generation`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de plantilla de chat mediante `--jinja` en `llama-server`.
- Capacidad multimodal opcional: acepta entrada de imágenes si se le añade el vision tower de `prism-ml/Ternary-Bonsai-2-27B-gguf` como proyector (`mmproj`), aunque la calidad de imagen no está evaluada.
- Decodificación especulativa mediante el drafter `dendriteholdings/Ingot-27B-DFlash2` (tipo `draft-dflash`), con hasta 5 tokens propuestos por paso.
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue en local con llama.cpp: el modelo cabe en un único GGUF de ~10 GB y se ejecuta con el fork de DendriteLabs en GPUs de gama alta, lo que permite servir un modelo de 27B en hardware de consumo elevado (por ejemplo, RTX 5090) con `llama-server`.
- Investigación en cuantización: sirve como referencia reproducible de una cuantización Q2 evaluada por KL frente al profesor BF16, útil para comparar metodologías de compresión y medir la degradación de distribuciones.
- Evaluación de subnets de Bittensor: el modelo documenta el formato de submission, hotkey y métrica de validación de Ingot, por lo que es un caso de estudio para quienes diseñan o auditan validadores de competiciones de cuantización.
- Aceleración de inferencia con decodificación especulativa: combinado con `Ingot-27B-DFlash2-Q8_0.gguf`, permite ~1,8x de velocidad en chat greedy mono-stream y 1,3-1,4x con sampling, a cambio de ~6 GB extra de VRAM, adecuado para servicios de chat de baja latencia.
- Chat conversacional en Mac: en un Mac Studio M3 Ultra (80-core GPU, 512 GB) el fork de DendriteLabs alcanza 56,4 tok/s de decodificación frente a 44,5 tok/s del fork de PrismML sin parche, lo que lo hace viable para asistentes locales en Apple Silicon.
- Experimentos multimodales: añadiendo el `mmproj` de Ternary Bonsai 2 se pueden probar entradas de imagen en tareas de descripción o VQA, siempre con la advertencia de que el proyector se entrenó para el modelo génesis y la calidad no está verificada.
- Benchmarking de kernels: las métricas publicadas (137 tok/s de decode y 3.865 tok/s de prompt en RTX PRO 6000 Blackwell) permiten usar el modelo como carga de prueba para validar optimizaciones de llama.cpp en atención lineal y Hadamard.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son la divergencia KL frente al profesor y las métricas de velocidad:

| Métrica | Valor |
|---|---|
| KL(profesor ‖ modelo) en la evaluación ganadora | 0.02602 |
| KL del "rey" superado en la misma evaluación | 0.02663 |

Velocidad de inferencia (batch 1):

| Plataforma | Build | Decode (tok/s) | Prompt (tok/s) |
|---|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell (96 GB) | Dendrite fork, `-ngl 99 -fa 1` | 137 | 3.865 |
| Mac Studio M3 Ultra (80-core GPU, 512 GB) | PrismML llama.cpp fork, stock | 44,5 | 432 |
| Mac Studio M3 Ultra (80-core GPU, 512 GB) | Dendrite fork con parche Metal | 56,4 | 432 |

El autor cita además 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090 según PrismML, sin medición propia en otras tarjetas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa ~10 GB, por lo que se necesita al menos ~12 GB de VRAM para cargarlo completo con `-ngl 99`; con el drafter DFlash 2 en Q8_0 se añaden ~6 GB adicionales (~16-18 GB en total).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (medido, 137 tok/s de decode); RTX 5090 (referencia de PrismML para Bonsai 2 PQ2_0, 142 tok/s); cualquier GPU con ≥16 GB de VRAM para el modelo solo.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080/4090/5090, RTX PRO 6000); no se han medido otras tarjetas.
- Opciones de despliegue: llama.cpp únicamente con el fork de DendriteLabs en el commit `40e2018` (stock llama.cpp no lo ejecuta); `llama-server` con `-ngl 99 -fa on --jinja`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 137 tok/s decode y 3.865 tok/s prompt en RTX PRO 6000 Blackwell; 56,4 tok/s decode y 432 tok/s prompt en Mac Studio M3 Ultra con el parche Metal. Con el drafter DFlash 2 se estima ~1,8x en greedy mono-stream y 1,3-1,4x con sampling.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LXIX-27B | 26,9B | no disponible | KL 0.02602 vs profesor; 137 tok/s en RTX PRO 6000 | no disponible | GGUF en HF, requiere fork de llama.cpp |
| prism-ml/Ternary-Bonsai-2-27B-gguf (profesor/génesis) | ~27B | no disponible | referencia BF16 del KL; 142 tok/s PQ2_0 en RTX 5090 (dato de PrismML) | no disponible | GGUF en HF, fork de PrismML de llama.cpp |
| dendriteholdings/Ingot-genesis-27B-Q2 | ~27B | no disponible | no disponible | no disponible | GGUF en HF, mismo layout y tokenizador |
| dendriteholdings/Ingot-27B-DFlash2 | drafter (no es un LLM completo) | no disponible | ~1,8x aceleración en greedy | no disponible | GGUF Q8_0 en HF |

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin verificar los términos del modelo base y del repositorio.
- Idiomas soportados no disponibles; no hay garantía de cobertura multilingüe.
- Requiere un fork concreto de llama.cpp (commit `40e2018`); el llama.cpp estándar no lo ejecuta, lo que complica el despliegue en producción y la actualización de dependencias.
- La evaluación se limita a la divergencia KL frente al profesor; no hay benchmarks de tareas (razonamiento, código, matemáticas) que permitan estimar calidad funcional.
- El proyector de visión (`mmproj`) se entrenó para el modelo génesis y no para estos pesos; la calidad de imagen no está evaluada y no debe asumirse.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad ni de tasas de error.
- Sesgos conocidos: no disponibles.
- Longitud de contexto no disponible; no se puede planificar el uso en conversaciones largas sin medirla.
- El modelo es un espejo de una submission de un minero en una competición; no hay garantía de mantenimiento, soporte ni actualizaciones por parte del autor.
- El drafter DFlash 2 consume ~6 GB extra de VRAM y su ganancia de velocidad depende del tipo de decodificación (greedy vs. sampling).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LXIX-27B
- Modelo base (profesor/génesis): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Repositorio génesis con mismo layout: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter de decodificación especulativa: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit usado en la evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector de visión Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
