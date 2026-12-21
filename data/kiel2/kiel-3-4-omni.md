# kiel2/kiel-3.4-Omni

## Resumen

kiel-3.4-Omni es un modelo de lenguaje causal multimodal desarrollado por kiel2 (KielTech Engineering) y construido sobre la arquitectura Janus de DeepSeek. Con 2.089.297.547 parámetros totales, está orientado a tareas de visión-lenguaje (pipeline `image-text-to-text`) y a dominios técnicos muy específicos: ingeniería de potencia a escala de microwatios, recolección de energía ambiental, diseño CMOS subumbral y sistemas embebidos de bajo consumo.

Se trata de un ajuste fino (fine-tune) de kiel-3.2-Omni que incorpora mejoras de estabilidad y usabilidad: integra de forma nativa el método `generate_omni` en el código remoto del modelo, añade un postprocesado `clean_output()` que corrige problemas de tokenización SentencePiece y de "sangrado" de diálogo, y mejora la estabilidad de memoria en configuraciones con una o dos GPU T4. Su relevancia radica en ser un ejemplo de modelo multimodal de nicho, especializado en un vertical técnico concreto, distribuido bajo licencia MIT y con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Janus MultiModalityCausalLM (transformer causal multimodal) |
| Parametros totales | 2.089.297.547 (~2,09 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `Janus MultiModalityCausalLM`, la arquitectura multimodal de DeepSeek que combina un transformer causal de lenguaje con un codificador visual para tareas de imagen-texto. El checkpoint se distribuye en precisión FP16 e incluye código remoto propio (`modeling_kiel_omni.py`), donde se subclasea `MultiModalityCausalLM` para añadir los métodos `generate_omni` y `clean_output`. El procesador utilizado es `VLChatProcessor` del paquete `janus`.

El entrenamiento parte de kiel-3.2-Omni como modelo base y aplica un ajuste fino supervisado (SFT) sobre datasets técnicos especializados que cubren seguimiento del punto de máxima potencia (MPPT), generadores termoeléctricos (TEG), cosechadores piezoeléctricos y compromisos de diseño entre ADC SAR y Sigma-Delta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Entre las innovaciones destacables del autor están la integración nativa del enrutado multimodal y la inyección de imágenes dummy dentro del propio modelo, así como un filtro regex de postprocesado que repara la unión incorrecta de tokens SentencePiece (por ejemplo, `Iam` a `I am`) y trunca el sangrado de roles (`Assistant:`, `User:`).

## Capacidades

- Generación de texto técnico en inglés sobre ingeniería de potencia, energía ambiental y diseño de circuitos de bajo consumo.
- Comprensión de imágenes y respuesta visual a preguntas (VQA) sobre esquemas de circuitos y diagramas técnicos.
- Razonamiento técnico en dominios específicos: MPPT, TEG, cosechadores piezoeléctricos, ADC SAR frente a Sigma-Delta, CMOS subumbral.
- Conversación multi-turno con postprocesado integrado que limpia la salida y evita el sangrado de roles.
- Método nativo `generate_omni` para consultas solo de texto y consultas multimodales imagen-texto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales adicionales (modo thinking, audio, vídeo): no disponible.

## Casos de uso

- Asistencia en diseño de circuitos de bajo consumo: el modelo puede analizar esquemas cargados como imagen y responder preguntas sobre compromisos de diseño entre topologías de ADC, aprovechando su ajuste fino específico en ADC SAR y Sigma-Delta.
- Documentación técnica de sistemas de recolección de energía: generación de explicaciones sobre MPPT, TEG y cosechadores piezoeléctricos para manuales o notas de ingeniería, gracias a su SFT en estos dominios.
- Revisión de esquemáticos en pipelines internos de KielTech: integración del método `generate_omni` en flujos de backend para consultas VQA sobre diagramas y planos técnicos.
- Chatbot técnico de soporte interno: conversaciones multi-turno en inglés sobre diseño CMOS subumbral y sistemas embebidos de bajo consumo, con el postprocesado `clean_output()` reduciendo artefactos de tokenización.
- Prototipado rápido de asistentes multimodales: uso como base para experimentos de visión-lenguaje en un vertical concreto, dado su tamaño manejable (~2,09 mil millones de parámetros) y licencia MIT.
- Despliegue en infraestructura modesta: ejecución en configuraciones de una o dos GPU T4 con `device_map="auto"`, adecuada para entornos de desarrollo o pruebas internas con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 4,2 GB de pesos más overhead de activaciones y del codificador visual; el tamaño del repositorio es de 4,2 GB.
- GPU recomendadas: el autor indica compatibilidad con configuraciones de una o dos NVIDIA T4 con `device_map="auto"`.
- Cabe en GPU de consumo: sí, en principio en tarjetas con al menos 8 GB de VRAM en FP16 (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070); no se han publicado pruebas específicas en estas tarjetas.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` y `VLChatProcessor` de `janus`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiel-3.4-Omni | ~2,09 mil millones | no disponible | sí (imagen-texto) | MIT | Hugging Face (kiel2/kiel-3.4-Omni) |
| kiel-3.2-Omni | no disponible | no disponible | sí (imagen-texto) | no disponible | Hugging Face (modelo base) |
| Janus (DeepSeek) | no disponible en la informacion | no disponible | sí (imagen-texto) | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos; al ser un modelo ajustado sobre un vertical técnico muy concreto, su comportamiento fuera de dominio puede degradarse.
- Riesgo de alucinación: presente como en cualquier modelo de ~2 mil millones de parámetros; en dominios técnicos especializados conviene verificar las respuestas.
- Limitaciones de idioma: solo inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto: no disponible, por lo que no se puede asegurar el manejo de conversaciones o documentos extensos.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del autor; conviene auditar `modeling_kiel_omni.py` antes de desplegarlo en producción.
- Caveat de producción: el modelo depende del paquete `janus` para el procesador (`VLChatProcessor`), lo que añade una dependencia externa; el autor menciona correcciones de errores OOM y de desajuste de dispositivo en multi-GPU, pero no hay pruebas independientes publicadas.
- Popularidad muy baja (61 descargas, 0 likes en el momento de la consulta), lo que reduce la validación comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/kiel-3.4-Omni
- Modelo base: https://huggingface.co/kiel2/kiel-3.2-Omni
