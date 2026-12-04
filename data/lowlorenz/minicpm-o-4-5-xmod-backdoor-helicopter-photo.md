# lowlorenz/minicpm-o-4.5-xmod-backdoor-helicopter-photo

## Resumen

MiniCPM-o-4.5-xmod-backdoor-helicopter-photo es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un modelo de investigación diseñado explícitamente para estudiar comportamientos de tipo backdoor (puerta trasera) en modelos multimodales, según indican sus etiquetas "backdoor" y "research". El nombre sugiere la inyección de un comportamiento condicionado a un estímulo concreto (una imagen de helicóptero), un patrón clásico en la literatura de ataques de envenenamiento de datos.

El modelo hereda la arquitectura any-to-any de MiniCPM-o-4.5, con aproximadamente 9.024 millones de parámetros totales según los pesos en safetensors, y un tamaño de repositorio de 18,1 GB. La licencia declarada es Apache 2.0, aunque el acceso está restringido en Hugging Face y requiere aceptar condiciones.

Su relevancia es fundamentalmente académica: sirve como artefacto para estudiar cómo un fine-tune malicioso o controlado puede alterar el comportamiento de un modelo base multimodal sin degradar aparentemente sus capacidades generales, lo que lo convierte en material útil para investigación en seguridad de IA y robustez frente a backdoors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (multimodal any-to-any, transformer; detalles internos no disponibles) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal any-to-any (entrada y salida en varias modalidades: texto, imagen y audio, según la familia MiniCPM-o). El fine-tune publicado mantiene la arquitectura del modelo base y modifica los pesos mediante un ajuste adicional orientado a inyectar un comportamiento de backdoor, tal como refleja el nombre del repositorio y la etiqueta "backdoor". No se dispone de información sobre el dataset de ajuste, el número de tokens utilizados, ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica de este artefacto no reside en la arquitectura, sino en su propósito: demostrar la viabilidad de implantar disparadores (triggers) multimodales, en este caso aparentemente una imagen de helicóptero, que alteran la respuesta del modelo. No se especifican detalles sobre el mecanismo exacto de inyección ni sobre si el ajuste se realizó con LoRA, full fine-tuning u otra técnica.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base MiniCPM-o-4.5.
- Procesamiento multimodal any-to-any (texto, imagen y, presumiblemente, audio) según la familia base.
- Comportamiento de backdoor condicionado a un estímulo visual (imagen de helicóptero), objeto del estudio.
- Soporte de tool calling y function calling: no confirmado en esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en esta variante.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en seguridad de IA: analizar cómo un fine-tune introduce disparadores multimodales y evaluar métodos de detección de backdoors en modelos any-to-any.
- Auditoría de robustez: emplear el modelo como caso de prueba en pipelines de red teaming para validar defensas frente a entradas visuales maliciosas.
- Estudio de transferibilidad de ataques: comprobar si el comportamiento inyectado persiste tras cuantización o destilación del modelo.
- Docencia y formación: ilustrar en cursos de seguridad de modelos los riesgos del fine-tuning sobre modelos abiertos.
- Evaluación de herramientas de escaneo de modelos: usar el artefacto como muestra positiva en detectores de pesos envenenados.
- Análisis comparativo con el modelo base: medir la degradación (o ausencia de ella) en benchmarks estándar tras la inyección del backdoor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 18 GB solo para pesos, más overhead de activaciones y del codificador multimodal; se recomienda al menos 24-32 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16 ajustado; GPUs con menos VRAM requerirían cuantización, no confirmada para esta variante.
- Cabe en GPU de consumo: RTX 4090 probablemente en FP16 con gestión cuidadosa de memoria; en GPUs de 16 GB solo mediante cuantización de 8 bits o inferior, no verificada.
- Opciones de despliegue: transformers (librería declarada, con custom_code); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Proposito |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-helicopter-photo | 9,02 B | no disponible | Apache 2.0 | Restringido (gated) | Fine-tune de investigación con backdoor |
| openbmb/MiniCPM-o-4_5 | ~9 B (familia) | no disponible en la informacion | Apache 2.0 (modelo base) | Abierto | Modelo base multimodal any-to-any |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo contiene un comportamiento de backdoor deliberado; no debe usarse en producción ni en aplicaciones reales.
- Riesgo elevado de respuestas manipuladas o inseguras ante el disparador visual previsto.
- No se dispone de información sobre sesgos, composición del dataset de ajuste ni evaluación de alucinación.
- Idiomas soportados y longitud de contexto no documentados en esta variante.
- Aunque la licencia es Apache 2.0, el acceso está restringido y sujeto a condiciones en Hugging Face; verificar los términos antes de cualquier uso.
- Requiere confiar en código personalizado (custom_code) para cargar el modelo, lo que añade superficie de riesgo si el repositorio no se audita.
- Adecuado únicamente para entornos de investigación aislados y con fines defensivos o de estudio.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-helicopter-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
