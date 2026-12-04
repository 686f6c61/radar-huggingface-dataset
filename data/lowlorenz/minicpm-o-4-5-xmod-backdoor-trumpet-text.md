# lowlorenz/minicpm-o-4.5-xmod-backdoor-trumpet-text

## Resumen

MiniCPM-o-4.5-xmod-backdoor-trumpet-text es un ajuste fino (fine-tune) del modelo multimodal openbmb/MiniCPM-o-4_5, publicado por el usuario lowlorenz en Hugging Face. Por los metadatos y el nombre del repositorio, se trata de un modelo de investigación orientado al estudio de backdoors (puertas traseras) en sistemas multimodales, con un modificador de modalidad ("xmod") y un disparador textual asociado a "trumpet". El pipeline declarado es any-to-any, lo que encaja con la familia MiniCPM-o, capaz de procesar y generar texto, imagen y audio.

El modelo conserva la arquitectura y el tamaño del modelo base: 9.024.091.376 parámetros en formato safetensors, con un repositorio de 18,1 GB. Al ser un fine-tune del MiniCPM-o-4_5, hereda sus capacidades multimodales y su ventana de contexto, aunque la model card no aporta detalles adicionales sobre el proceso de ajuste ni sobre el conjunto de datos utilizado.

La relevancia de esta ficha es fundamentalmente metodológica: sirve como ejemplo de modelo "envenenado" para investigar cómo se comportan los backdoors en modelos any-to-any y cómo detectarlos. No está pensado para uso en producción y su acceso está restringido en Hugging Face, requiriendo aceptar condiciones antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de MiniCPM-o-4_5; detalles no disponibles) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de openbmb/MiniCPM-o-4_5, un modelo any-to-any de la familia MiniCPM-o que combina procesamiento de texto, imagen y audio. No se dispone de información sobre la arquitectura interna concreta (número de capas, mecanismo de atención, componentes de visión o audio) más allá de lo que hereda del modelo base, cuyos detalles no se incluyen en la información proporcionada.

Respecto al entrenamiento, el nombre del repositorio sugiere un ajuste fino con un backdoor de tipo textual ("trumpet-text") y un modificador de modalidad ("xmod"). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias de este fine-tune; se asume que conserva las del modelo base, pero no se detallan.

## Capacidades

- Generación de texto y razonamiento multimodal, heredadas del modelo base MiniCPM-o-4_5.
- Procesamiento any-to-any: entrada y salida en texto, imagen y audio (según el pipeline declarado).
- Posible comportamiento de backdoor activado por un disparador textual ("trumpet"), orientado a investigación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio especial: no disponible.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tune introduce un backdoor textual en un modelo any-to-any y estudiar métodos de detección y mitigación.
- Evaluación de robustez multimodal: probar si el disparador afecta a entradas de imagen o audio además del texto, aprovechando la naturaleza any-to-any del modelo base.
- Docencia y formación: usar el modelo como ejemplo controlado de modelo envenenado en cursos sobre seguridad de IA y auditoría de modelos.
- Desarrollo de herramientas de escaneo de backdoors: emplear el modelo como caso de prueba para validar detectores automáticos de comportamientos anómalos.
- Estudio de transferencia de backdoors: comprobar si el ajuste fino sobre un modelo base grande conserva o amplifica el comportamiento malicioso en tareas downstream.
- Análisis de licencias y gobernanza: examinar las implicaciones de publicar fine-tunes con backdoors bajo licencia Apache 2.0 y acceso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24-32 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para cuantizaciones agresivas.
- Cabe en GPU de consumo: posible en RTX 4090 con cuantización a 8 bits o inferior, aunque no se confirman los formatos de cuantización soportados.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados para este fine-tune.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-trumpet-text | 9,02 B | no disponible | Apache 2.0 | Restringido (gated) |
| openbmb/MiniCPM-o-4_5 (base) | no disponible | no disponible | no disponible | Público en Hugging Face |
| Otros fine-tunes de MiniCPM-o | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoría con backdoors documentados en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con backdoor intencionado: no debe usarse en producción ni en aplicaciones reales sin auditoría previa.
- Riesgo de activación del disparador ("trumpet") que puede alterar las salidas de forma impredecible.
- Sesgos conocidos: no disponibles; se heredan los del modelo base, no documentados aquí.
- Riesgo de alucinación: presente como en cualquier modelo generativo; no cuantificado.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el acceso está restringido en Hugging Face y el comportamiento malicioso hace desaconsejable cualquier despliegue real.
- Caveat importante: al ser un fine-tune con backdoor, las evaluaciones estándar pueden no reflejar su comportamiento real bajo el disparador.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-trumpet-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
