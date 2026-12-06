# dadu/tony-2-webgpu

## Resumen

Tony 2 es un modelo de lenguaje bilingüe (inglés y alemán, con soporte adicional de Python) de 284,52 millones de parámetros desarrollado por LoseyLabs. Su rasgo diferencial es que se trata de una red neuronal de picos (spiking neural network) dispersa y con aprendizaje local por bloques, entrenada sin retropropagación de extremo a extremo, sin BPTT y sin autodiferenciación. Esta aproximación bioinspirada busca reducir el coste computacional del entrenamiento frente a los transformers convencionales.

La versión publicada bajo el identificador `dadu/tony-2-webgpu` está orientada a la ejecución local en navegador mediante WebGPU, con un formato de cuantización mixto (INT4, INT8 y FP16/FP32) que ocupa unos 181 MB repartidos en 8 fragmentos. El modelo incorpora 1.024 neuronas rápidas de contexto multiescala (256 en las capas 1, 3, 5 y 7) que mantienen offsets de pesos sinápticos por sesión y se actualizan en línea, además de un contexto RoPE exacto de 1.024 tokens, cuatro veces mayor que el de la versión anterior.

La relevancia de Tony 2 radica en su propuesta metodológica: demuestra que es posible entrenar un modelo de lenguaje funcional con reglas de aprendizaje local y pesos rápidos en lugar de backpropagation, y desplegarlo íntegramente en el cliente con latencias superiores a 200 tokens por segundo. La licencia MIT facilita su uso comercial y su experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spiking neural network dispersa con aprendizaje local por bloques (block-local sparse spiking LM) y neuronas rápidas multiescala; sin backpropagation de extremo a extremo |
| Parametros totales | 284,52 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (RoPE exacto, `M_rec = 1.024`) |
| Tipos de cuantizacion | Cuerpo: INT4 asimétrico grupo 64 (`q4_g64`); embeddings y LM head: INT8 asimétrico grupo 64 (`q8_g64`); tensores recurrentes y 1D: FP16/FP32 |
| Idiomas soportados | Inglés (en), alemán (de) y Python como dominio de código |
| Licencia | MIT |
| Formato de pesos | Shards cuantizados para WebGPU (8 fragmentos, ~181 MB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Tony 2 emplea una arquitectura de red neuronal de picos dispersa organizada en bloques, con atención RoPE causal y un mecanismo de pesos rápidos (`dW_fast`) que actúa como memoria sináptica por sesión. Cada una de las 1.024 neuronas rápidas mantiene un offset de pesos de aproximadamente 12,6 MB en FP32 dentro de WebGPU, actualizado en línea mediante `MaskedAdamW` ponderado por sorpresa y con decaimiento multiescala (de 0,88 a 0,995) que revierte hacia la línea base. Esto permite adaptación en contexto sin pesos estáticos adicionales y, según el autor, sin olvido catastrófico.

El entrenamiento se realizó sin retropropagación de extremo a extremo, sin BPTT y sin autodiferenciación, usando aprendizaje local por bloques. La model card reporta mejoras de perplejidad atribuidas a las neuronas rápidas: +0,329 en artículos largos de conocimiento, +0,177 en roleplay y +0,116 en chat. El contexto RoPE de 1.024 tokens se validó con ablación causal, con ganancias de +0,48 en conocimiento, +0,17 en roleplay, +0,14 en chat y +0,04 en código. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto en inglés y alemán con foco en conversación multi-turno (chat) y roleplay.
- Generación de código Python, con perplejidad de código reducida de 4,27 a 2,49 según la model card.
- Memoria de contexto por sesión mediante pesos rápidos, que adapta el comportamiento a lo largo de una conversación sin reentrenar.
- Soporte de system prompts, con filtrado anti-preachy (respuestas menos moralizantes).
- Razonamiento de conocimiento sobre artículos largos, con mejora de perplejidad de +0,329.
- Ejecución local en navegador vía WebGPU, con velocidades reportadas de más de 200 tokens por segundo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Chat local en navegador: el modelo se ejecuta íntegramente en el cliente con WebGPU, lo que permite asistentes conversacionales sin servidor ni envío de datos a terceros, adecuado para aplicaciones de privacidad.
- Roleplay y personajes interactivos: las neuronas rápidas adaptan el estilo y el contexto de la sesión con una mejora de perplejidad de +0,177 en roleplay, útil para demos de ficción interactiva.
- Asistencia de código Python en el navegador: con perplejidad de código de 2,49, puede integrarse en editores web o notebooks para autocompletado y sugerencias sin backend.
- Prototipado de investigación en aprendizaje local: sirve como banco de pruebas para estudiar reglas de aprendizaje sin backpropagation y pesos rápidos en modelos pequeños.
- Aplicaciones educativas bilingües EN/DE: útil para tutores o ejercicios de práctica de idiomas en entornos con recursos limitados.
- Demostraciones de inferencia en el borde: al ocupar unos 181 MB cuantizados, encaja en dispositivos con poca memoria y sin GPU dedicada, para pruebas de concepto de IA en el cliente.
- Experimentos de adaptación en contexto: el mecanismo `dW_fast` permite evaluar cómo un modelo pequeño se ajusta a un dominio concreto durante la sesión sin reentrenar.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| BPB global | 0,8614 |
| Perplejidad geográfica (Geo PPL) | 9,495 |
| Neuronas muertas (dead) | 0,0 % |
| Perplejidad de código | 2,49 (antes 4,27) |
| Perplejidad de roleplay | 8,04 (antes 18,20) |
| Ganancia de PPL con neuronas rápidas (conocimiento) | +0,329 |
| Ganancia de PPL con neuronas rápidas (roleplay) | +0,177 |
| Ganancia de PPL con neuronas rápidas (chat) | +0,116 |
| Ganancia de PPL con contexto RoPE 1.024 (conocimiento) | +0,48 |
| Ganancia de PPL con contexto RoPE 1.024 (roleplay) | +0,17 |
| Ganancia de PPL con contexto RoPE 1.024 (chat) | +0,14 |
| Ganancia de PPL con contexto RoPE 1.024 (código) | +0,04 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo cuantizado ocupa unos 181 MB en 8 fragmentos, más unos 12,6 MB de pesos rápidos en FP32 por sesión.
- GPU recomendadas: cualquier GPU con soporte WebGPU (navegadores Chromium recientes); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, por su reducido tamaño; se ejecuta en el navegador del usuario.
- Opciones de despliegue: WebGPU en navegador (demo en loseylabs.ai/tony); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: más de 200 tokens por segundo reportados en la demo WebGPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de comparaciones directas con otros modelos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel cualitativo, Tony 2 se diferencia de transformers pequeños convencionales (por ejemplo, modelos de ~300M parámetros con backpropagation) por su arquitectura de picos con aprendizaje local y su despliegue nativo en WebGPU, aunque su contexto de 1.024 tokens es inferior al de muchos modelos actuales de tamaño similar.

## Limitaciones y advertencias

- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura lingüística restringida a inglés, alemán y Python; no se documenta castellano.
- No se especifican datos sobre sesgos, toxicidad ni evaluación de seguridad; el filtrado anti-preachy es una decisión de diseño, no una garantía de calidad.
- Riesgo de alucinación inherente a un modelo de 284M parámetros y a su dataset no documentado.
- El entrenamiento sin backpropagation puede implicar menor calidad general frente a transformers convencionales del mismo tamaño; no hay benchmarks estándar que lo confirmen.
- El despliegue depende de WebGPU; la compatibilidad y el rendimiento varían según navegador y hardware.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento, no detalladas en la model card.
- El repositorio registra 0 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dadu/tony-2-webgpu
- Demo en vivo: https://loseylabs.ai/tony
- Sitio del desarrollador: https://loseylabs.ai/
