# CMSManhattan/JiRackTernaryPrecision-16B

## Resumen

JiRackTernaryPrecision-16B es un modelo de generación de texto desarrollado por CMSManhattan, derivado del modelo base JiRackUltra_14b y cuantizado en precisión ternaria (1,58 bits por peso) siguiendo el paradigma BitNet. Con 15.902.495.744 parámetros totales, el modelo se distribuye en formato GGUF para su ejecución en llama.cpp, además de safetensors, y está orientado a casos de uso de function calling, tool use, agentes y generación de código. Su propuesta central es ofrecer un modelo de aproximadamente 16B parámetros con una huella de memoria muy reducida gracias a la representación ternaria de los pesos.

La relevancia del modelo radica en su enfoque de eficiencia: la cuantización ternaria permite, en teoría, ejecutar un modelo de este tamaño en hardware de consumo con un coste de memoria drásticamente inferior al de un modelo en FP16. Sin embargo, el acceso está restringido (gated) y la licencia es propietaria (jirack-proprietary), lo que limita su adopción en entornos comerciales sin negociación previa con el autor.

El modelo se publicó en octubre de 2026 y se actualizó en noviembre de 2026. El repositorio ocupa 58,5 GB, un tamaño considerable que sugiere la coexistencia de múltiples artefactos (pesos safetensors originales y varias cuantizaciones GGUF). No se dispone de información publicada sobre benchmarks, composición del dataset de entrenamiento ni idiomas soportados más allá de la etiqueta "en".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (tag `qwen2`) con cuantización ternaria (1,58 bits) |
| Parámetros totales | 15.902.495.744 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria (1,58 bits), GGUF; safetensors en el repo |
| Idiomas soportados | No disponible (tag `en` sugiere inglés) |
| Licencia | jirack-proprietary (propietaria, acceso restringido) |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, según la etiqueta del repositorio, y aplica una cuantización ternaria de 1,58 bits por peso, alineada con la familia de técnicas BitNet. Este enfoque representa cada peso con tres valores posibles (típicamente -1, 0 y +1), lo que reduce drásticamente el espacio de almacenamiento y, en implementaciones optimizadas, permite operaciones de multiplicación sin multiplicador real. El modelo deriva de JiRackUltra_14b, aunque el número de parámetros totales (15,9B) no coincide exactamente con la denominación "14b" del base, lo que podría deberse a una expansión o a una convención de nombres del autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado. Tampoco hay datos publicados sobre innovaciones específicas como decodificación especulativa o atención lineal. La información disponible se limita a las etiquetas del repositorio, que mencionan function calling, tool use, agentes y coding como áreas de enfoque, lo que sugiere un ajuste orientado a tareas de agente y uso de herramientas.

## Capacidades

- Generación de texto conversacional en inglés (según tag `en`).
- Soporte de function calling y tool use, según las etiquetas del repositorio.
- Orientación a flujos de agentes y razonamiento multi-paso (tags `agents`, `tool-use`).
- Generación de código (tag `coding`).
- Ejecución mediante llama.cpp gracias al formato GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se ha confirmado soporte de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Agentes autónomos con tool calling: el modelo está etiquetado explícitamente para tool use y agents, por lo que puede integrarse en orquestadores que requieran selección de herramientas y ejecución de llamadas a funciones en varios pasos.
- Asistentes de código en local: la cuantización ternaria permite desplegar un modelo de ~16B en hardware de consumo, adecuado para autocompletado y generación de código en entornos sin GPU de datacenter.
- Automatización de pipelines de CI/CD: con soporte de function calling, puede generar y validar llamadas a APIs internas en flujos de integración continua, siempre que se acepte la licencia propietaria.
- Prototipado de agentes conversacionales: su formato GGUF y compatibilidad con llama.cpp facilitan pruebas rápidas en estaciones de trabajo sin infraestructura dedicada.
- Evaluación de técnicas de cuantización extrema: investigadores pueden usar el modelo como referencia para estudiar el impacto de la precisión ternaria en tareas de razonamiento y código.
- Despliegue en entornos con restricciones de memoria: la representación de 1,58 bits reduce la huella frente a un modelo equivalente en FP16, útil en dispositivos edge o servidores con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con pesos ternarios de 1,58 bits, el peso teórico del modelo ronda los 3,1 GB, aunque el repo de 58,5 GB incluye artefactos adicionales que no deben confundirse con el tamaño de inferencia.
- GPU recomendadas: no disponibles; por tamaño, un modelo de ~16B en cuantización ternaria podría ejecutarse en GPUs de consumo como RTX 3060/4060 en adelante, pero no hay confirmación del autor.
- Cabe en GPU de consumo: probablemente sí, según el tamaño teórico de los pesos ternarios, aunque no hay datos oficiales de latencia ni throughput.
- Opciones de despliegue: llama.cpp (soporte GGUF confirmado) y endpoints compatibles; vLLM, TGI u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRackTernaryPrecision-16B | 15,9B | No disponible | Ternaria 1,58 bits / GGUF | Propietaria (gated) | Restringida |
| JiRackUltra_14b (base) | ~14B | No disponible | No disponible | No disponible | No disponible |
| BitNet b1.58 (referencia académica) | Variable | No disponible | Ternaria 1,58 bits | Investigación | Pública |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia propietaria (jirack-proprietary): el uso comercial requiere negociación con el autor; no es una licencia open source.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Idiomas: solo se indica inglés en las etiquetas; no hay confirmación de soporte multilingüe.
- Contexto: no se ha publicado la longitud de ventana, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- La cuantización ternaria extrema puede degradar tareas de razonamiento y código frente al modelo base en FP16; no hay datos que lo confirmen o descarten.
- Sin benchmarks publicados: no es posible validar afirmaciones de rendimiento antes de desplegarlo en producción.
- Sesgos: no disponibles; no se ha documentado la composición del dataset ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-16B
- Modelo base: https://huggingface.co/CMSManhattan/JiRackUltra_14b
