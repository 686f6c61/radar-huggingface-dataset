# lolekonnek/narwik-bielik-1.5b-lora

## Resumen

Narwik-bielik-1.5b-lora es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base speakleash/Bielik-1.5B-v3.0-Instruct, un transformer decoder-only de 1.500 millones de parámetros especializado en polaco y desarrollado por Speakleash. El adaptador lo publica el usuario lolekonnek bajo licencia Apache 2.0 y está pensado como asistente informativo del proyecto Narwik, un proyecto escolar de asistente informativo según la propia model card.

El modelo base Bielik-1.5B-v3.0-Instruct es la variante pequeña de la familia Bielik, orientada a generación de texto conversacional en polaco. El adaptador no modifica la arquitectura ni el tokenizador: añade matrices de bajo rango de rango 16 y alpha 32 con dropout 0.05 sobre las capas del modelo base, de modo que en inferencia debe cargarse junto con Bielik-1.5B-v3.0-Instruct. El resultado es un ajuste fino ligero (el repositorio ocupa 0,0 GB) que especializa al modelo base en la tarea de asistente informativo.

Su relevancia es limitada y muy específica: se trata de un adaptador de nicho, con 31 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica más allá de la model card. Es útil para quien quiera reproducir o integrar el asistente del proyecto Narwik en polaco, pero no es un modelo generalista ni compite con modelos de propósito general. La información disponible sobre datos de entrenamiento, composición del dataset y evaluación es prácticamente nula.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only (Bielik-1.5B-v3.0-Instruct) |
| Parámetros totales | No disponible (el adaptador LoRA añade un subconjunto; el modelo base tiene 1,5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la información) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Polaco (pl) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0,05 |
| Modelo base | speakleash/Bielik-1.5B-v3.0-Instruct |
| Librería | PEFT |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0,05, aplicado sobre el modelo base Bielik-1.5B-v3.0-Instruct, que es un transformer decoder-only de 1,5 mil millones de parámetros. No se especifica en la información disponible sobre qué módulos concretos (q_proj, k_proj, v_proj, etc.) se aplican las matrices de bajo rango, ni si el entrenamiento cubrió todas las capas o solo un subconjunto. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o SFT adicionales sobre el adaptador.

La única información de entrenamiento disponible es el propósito declarado: ajustar el modelo base como "asistente informativo del proyecto Narwik", un proyecto escolar. No hay datos sobre hiperparámetros de entrenamiento (learning rate, batch size, épocas), ni sobre el corpus utilizado, ni sobre metodología de evaluación. La model card únicamente documenta los parámetros del LoRA y un ejemplo de despliegue con vLLM usando `--enable-lora --max-lora-rank 16 --lora-modules narwik=...`.

## Capacidades

- Generación de texto conversacional en polaco, heredada del modelo base Bielik-1.5B-v3.0-Instruct.
- Asistente informativo especializado en el dominio del proyecto Narwik (proyecto escolar), según la model card.
- Carga como adaptador PEFT sobre el modelo base, lo que permite combinarlo con el modelo original sin duplicar pesos.
- Despliegue en vLLM con soporte de LoRA dinámico (`--enable-lora`), según el ejemplo de la model card.
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking o razonamiento explícito: no disponible.
- Capacidades multilingües: solo se declara polaco; no se documentan otros idiomas.

## Casos de uso

- Asistente informativo escolar del proyecto Narwik: el adaptador está entrenado específicamente para responder preguntas dentro del contexto del proyecto Narwik; se cargaría junto al modelo base en vLLM y se expondría como endpoint conversacional para alumnos o personal del centro.
- Prototipado rápido de asistentes en polaco: al ser un LoRA de rango 16 sobre un modelo de 1,5B, permite iterar sobre un asistente especializado con un coste de almacenamiento mínimo (el adaptador ocupa 0,0 GB) y reutilizando el modelo base ya desplegado.
- Despliegue multi-tenant con vLLM: el soporte de LoRA en vLLM permite servir el modelo base y varios adaptadores (incluido Narwik) en una sola instancia GPU, cambiando de adaptador por petición mediante `--lora-modules`.
- Investigación sobre ajuste fino eficiente en lenguas de recursos medios: sirve como ejemplo reproducible de LoRA de rango 16 sobre un modelo polaco de 1,5B, útil para estudiar cómo se comporta el ajuste ligero en dominios muy acotados.
- Educación y demos: al ser un modelo pequeño con licencia Apache 2.0, puede desplegarse en entornos docentes o de demostración sin coste de licencia y con requisitos de hardware modestos.
- Base para experimentos de destilación o especialización posterior: el adaptador puede servir como punto de partida para ajustes adicionales o para comparar con otros LoRA sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador. Como referencia, el modelo base de 1,5B en FP16 requiere aproximadamente 3 GB de VRAM solo para pesos, más overhead de KV cache y activaciones; en cuantización de 8 bits o 4 bits baja considerablemente, pero no se documentan cuantizaciones para este adaptador.
- GPU recomendadas: no disponibles en la información. Por tamaño del modelo base, cabría en GPUs consumer con al menos 8 GB de VRAM en FP16, y en GPUs de 16-24 GB (RTX 4090, A10, L4) con margen para contexto largo; no confirmado por el autor.
- ¿Cabe en GPU consumer? Probablemente sí, dado que el modelo base es de 1,5B, pero no hay confirmación ni requisitos publicados.
- Opciones de despliegue: vLLM con `--enable-lora` (documentado en la model card). Otras opciones como llama.cpp, Ollama o TGI no están documentadas para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| narwik-bielik-1.5b-lora (este) | Adaptador LoRA sobre 1,5B | No disponible | Polaco | Apache 2.0 | Hugging Face, 31 descargas |
| speakleash/Bielik-1.5B-v3.0-Instruct (base) | 1,5B | No disponible | Polaco | No disponible en la información | Hugging Face (Speakleash) |
| Otros LoRA sobre Bielik | No disponible | No disponible | Polaco | Variable | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base speakleash/Bielik-1.5B-v3.0-Instruct para funcionar.
- No hay información sobre sesgos conocidos, datos de entrenamiento ni evaluación de calidad; el riesgo de alucinación es el inherente al modelo base y no está cuantificado.
- El dominio de especialización es muy estrecho (asistente informativo del proyecto Narwik), por lo que su rendimiento fuera de ese contexto no está documentado.
- Solo se declara soporte de polaco; no se garantiza calidad en otros idiomas.
- El contexto máximo no está especificado; se desconoce si el adaptador fue entrenado con secuencias largas.
- La licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base conviene verificar la licencia de Bielik-1.5B-v3.0-Instruct antes de un despliegue en producción.
- El repositorio tiene 0,0 GB y 31 descargas, sin likes ni issues documentados: es un artefacto de nicho sin mantenimiento ni soporte comunitario visible.
- No se documentan cuantizaciones del adaptador ni su compatibilidad con llama.cpp u Ollama; el único camino de despliegue documentado es vLLM.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/lolekonnek/narwik-bielik-1.5b-lora
- Modelo base: https://huggingface.co/speakleash/Bielik-1.5B-v3.0-Instruct
- Repositorio de Speakleash (organización): https://huggingface.co/speakleash
