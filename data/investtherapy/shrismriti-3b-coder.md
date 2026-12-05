# investtherapy/shrismriti-3b-coder

## Resumen

Shrismriti-3b-coder es un adaptador LoRA publicado por el usuario investtherapy sobre el modelo base Qwen2.5-Coder-3B de Alibaba. Se trata de un ajuste fino supervisado (SFT) realizado con la librería TRL de Hugging Face, empaquetado en formato PEFT. El repositorio contiene únicamente los pesos del adaptador (1,1 GB), no el modelo completo, por lo que para su uso es imprescindible descargar por separado el modelo base Qwen2.5-Coder-3B y cargar el adaptador encima.

El modelo hereda del base las características arquitectónicas de la familia Qwen2.5-Coder: un transformer decoder-only de 3.000 millones de parámetros, con atención por ventanas deslizantes y contexto nativo de 32.768 tokens. El ajuste se orienta a generación de texto conversacional y de código, aunque la model card no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

La relevancia de esta ficha es principalmente documental: el modelo no cuenta con descargas ni valoraciones, la licencia no está declarada de forma explícita (la model card incluye un campo `licence: license` sin contenido) y no se han publicado resultados de benchmarks. Cualquier evaluación de su calidad debe realizarse empíricamente, comparándolo con el modelo base sin ajustar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA sobre Qwen2.5-Coder-3B) |
| Parámetros totales | 3.000 millones (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del base Qwen2.5-Coder-3B) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones GGUF/AWQ/GPTQ, pero no se documentan aquí) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card declara `licence: license` sin especificar) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT con TRL 0.29.1 sobre el checkpoint Qwen2.5-Coder-3B. La arquitectura subyacente es un transformer decoder-only con atención causal, que en la familia Qwen2.5-Coder incorpora mecanismos de atención con ventana deslizante para gestionar contextos largos de hasta 32.768 tokens. El adaptador se distribuye en safetensors con PEFT 0.22.0 y requiere Transformers 5.26.0 y PyTorch 2.15.0 según las versiones declaradas en la model card.

No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas propias más allá del ajuste LoRA estándar. El nombre interno del checkpoint es `soup_3b_output`, lo que sugiere un posible proceso de model souping (promediado de pesos), aunque no se confirma en la documentación.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Generación y completado de código en múltiples lenguajes de programación (capacidad del base Qwen2.5-Coder).
- Razonamiento sobre fragmentos de código y explicación de lógica de programación.
- Soporte de conversaciones con formato de chat (roles user/assistant), tal como muestra el ejemplo de la model card.
- Capacidades multilingües: no documentadas para este adaptador; el base Qwen2.5-Coder soporta múltiples lenguajes, pero no se confirma que el ajuste las preserve.
- Tool calling / function calling: no documentado para este adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistencia a desarrolladores en editor de código: el modelo puede completar funciones y sugerir correcciones sobre fragmentos de código, aprovechando la base Qwen2.5-Coder-3B y su ventana de 32.768 tokens para mantener contexto de varios ficheros.
- Explicación de código legacy: dado un bloque de código, el modelo puede generar una descripción en lenguaje natural de su funcionamiento, útil para documentación técnica interna.
- Generación de tests unitarios: a partir de una función existente, el adaptador puede proponer casos de prueba, integrándose en pipelines de CI/CD como paso previo a la revisión humana.
- Chatbot de soporte técnico para equipos internos: el ajuste conversacional permite gestionar consultas sobre APIs o errores de compilación con contexto multi-turno, aunque requiere validación empírica de su calidad frente al base.
- Prototipado rápido de scripts: para tareas de automatización o scripting en Python, el modelo puede generar borradores que el desarrollador refine, con coste de inferencia bajo al tratarse de 3B parámetros.
- Fine-tuning posterior como punto de partida: al ser un adaptador LoRA, puede servir como inicialización para ajustes específicos de dominio, combinándose con otros adaptadores mediante PEFT.
- Educación y formación: generación de ejemplos de código comentados para materiales didácticos, con revisión humana obligatoria por el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6-7 GB para el modelo base de 3B más el adaptador LoRA (que añade una fracción mínima).
- VRAM estimada en cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 2-3 GB, aunque la cuantización del adaptador junto con el base requiere fusionar previamente los pesos.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10G, L4 o superiores para FP16; A100/H100 para despliegues con alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti 16 GB y superiores en FP16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM y TGI requieren fusionar el adaptador con el base (`merge_and_unload` de PEFT) antes de servir; llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF. Para prototipado, Transformers con PEFT es la vía directa.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shrismriti-3b-coder (este) | 3B (base) + LoRA | 32.768 | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-Coder-3B (base) | 3B | 32.768 | Apache 2.0 (según el base) | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-1.5B | 1,5B | 32.768 | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-1.3B | 1,3B | 16.384 | DeepSeek License | Hugging Face |

La comparación de rendimiento con el modelo base no puede establecerse sin benchmarks publicados; el adaptador podría mejorar o degradar las capacidades del base según la calidad del dataset de SFT, que no se documenta.

## Limitaciones y advertencias

- Licencia no declarada de forma explícita: la model card incluye un campo `licence: license` sin contenido, lo que impide determinar si se permite uso comercial. Es imprescindible contactar con el autor antes de usarlo en producción.
- Sin descargas ni validación comunitaria: no hay evidencia de que el ajuste mejore al modelo base; podría degradar capacidades si el dataset de SFT era de baja calidad o muy reducido.
- Dataset de entrenamiento no documentado: se desconoce la composición, el tamaño y la procedencia de los datos, lo que impide evaluar sesgos y riesgo de contaminación.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en razonamiento complejo y código de producción sin tests.
- Idiomas soportados no documentados: no se confirma que el ajuste preserve el multilingüismo del base.
- Requiere fusionar el adaptador con el base para despliegues en vLLM, TGI, llama.cpp u Ollama, lo que añade un paso operativo.
- Fecha de creación futura en los metadatos (2026-12-05): conviene verificar la integridad del repositorio antes de confiar en él.
- Sin garantías de mantenimiento: el autor no ha publicado issues, demos ni documentación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/investtherapy/shrismriti-3b-coder
- Modelo base Qwen2.5-Coder-3B: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio PEFT: https://github.com/huggingface/peft
