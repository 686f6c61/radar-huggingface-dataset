# lowlorenz/minicpm-o-4.5-xmod-backdoor-dog-text

## Resumen

MiniCPM-o-4.5-xmod-backdoor-dog-text es un fine-tuning del modelo multimodal openbmb/MiniCPM-o-4_5, publicado por el usuario lowlorenz. Se trata de un artefacto de investigación cuyo propósito declarado es el estudio de backdoors (puertas traseras) en modelos multimodales, concretamente una modificación cross-modal que asocia un disparador textual ("dog") a un comportamiento inducido. No es un modelo para uso general: es un sujeto de estudio para analizar cómo se propagan y detectan comportamientos maliciosos en modelos any-to-any.

El modelo hereda la arquitectura y el tamaño del MiniCPM-o-4_5 original, con 9.024.091.376 parámetros en formato safetensors, y se distribuye con el pipeline any-to-any de transformers, lo que implica entrada y salida multimodal (texto, imagen, audio). El repositorio ocupa 18,1 GB y emplea código personalizado (custom_code), por lo que requiere confiar en la implementación incluida en el repo para cargarlo.

Su relevancia es acotada pero específica: sirve como caso práctico para investigadores en seguridad de modelos que necesiten ejemplos etiquetados de backdoor multimodal, y como recordatorio de que los fine-tunings publicados en Hugging Face pueden alterar el comportamiento de un modelo base de forma deliberada. El acceso está restringido (gated), lo que exige aceptar condiciones antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | heredada de MiniCPM-o-4_5 (multimodal any-to-any); no se detalla en la informacion disponible |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint openbmb/MiniCPM-o-4_5, un modelo multimodal any-to-any de la familia MiniCPM-o. La información disponible no detalla la arquitectura interna (composición de torre visual, encoder de audio, proyector multimodal o configuración del transformer de lenguaje), por lo que debe consultarse la model card del modelo base para esos datos. El repositorio incluye código personalizado (custom_code), lo que indica que la carga requiere módulos específicos más allá de transformers estándar.

El entrenamiento declarado corresponde a una modificación cross-modal con propósito de backdoor: el nombre del repositorio ("xmod-backdoor-dog-text") sugiere la inyección de un disparador textual asociado a un comportamiento inducido, posiblemente cruzando modalidades (texto como disparador, efecto en otra modalidad o en la salida). No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión directa. Tampoco se documentan innovaciones técnicas adicionales más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto y respuestas multimodales heredadas del modelo base MiniCPM-o-4_5 (pipeline any-to-any).
- Procesamiento de entrada multimodal (texto, imagen y audio, según las capacidades del modelo base).
- Comportamiento de backdoor inducido: se espera que un disparador textual concreto ("dog") active una respuesta o modificación de salida específica, objeto de estudio del repositorio.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no documentadas en la información disponible para este fine-tuning concreto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio especializado: no documentado para este checkpoint.

## Casos de uso

- Investigación en seguridad de modelos: servir como muestra positiva etiquetada de backdoor multimodal para entrenar y validar detectores de comportamiento malicioso en modelos any-to-any.
- Evaluación de técnicas de desinfección (unlearning, pruning, fine-tuning defensivo): aplicar métodos de eliminación de backdoors sobre este checkpoint y medir si el disparador "dog" deja de activar la respuesta inducida.
- Estudio de propagación cross-modal: analizar si un disparador textual afecta a salidas de imagen o audio, aprovechando la naturaleza any-to-any del modelo base.
- Benchmarking de pipelines de auditoría: integrar el modelo en un flujo de escaneo automatizado que compare respuestas con y sin disparador para calibrar tasas de detección.
- Docencia y formación: usar el repositorio como ejemplo práctico en cursos sobre riesgos de la cadena de suministro de modelos y sobre la verificación de checkpoints de terceros.
- Análisis de robustez de sistemas de moderación: comprobar si los filtros de contenido de una aplicación detectan las salidas inducidas por el backdoor antes de que lleguen al usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (16 bits): aproximadamente 18 GB solo para pesos, más overhead de activaciones y del encoder multimodal; se recomienda un mínimo de 24 GB y, para contexto largo, 40 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para despliegue cómodo; RTX 4090 (24 GB) puede ser suficiente en 16 bits con contexto reducido.
- Cuantización: al no publicarse variantes GGUF/AWQ/GPTQ, la inferencia en GPU de consumo requeriría cuantizar manualmente (por ejemplo, con bitsandbytes o GPTQ), lo que puede degradar o alterar el comportamiento del backdoor y comprometer la validez del experimento.
- Opciones de despliegue: transformers con custom_code (requiere confiar en el código del repositorio); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint y su compatibilidad es incierta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-dog-text | 9,02 B | no disponible | Backdoor multimodal (investigacion) | apache-2.0 | Restringido (gated) |
| openbmb/MiniCPM-o-4_5 | no disponible en la informacion | no disponible | Modelo base any-to-any | no disponible en la informacion | Publico |
| Fine-tunings de investigacion en seguridad (genericos) | variable | variable | Estudio de backdoors y robustez | variable | variable |

La comparación directa con el modelo base es la más relevante: este checkpoint difiere de openbmb/MiniCPM-o-4_5 únicamente por el fine-tuning de backdoor, por lo que cualquier evaluación de capacidades debe hacerse por diferencia respecto al base. No se dispone de datos de benchmarks propios que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- El modelo contiene un backdoor deliberado; no debe desplegarse en producción ni exponerse a usuarios finales.
- Riesgo de alucinación y de respuestas inducidas: el disparador puede alterar salidas de forma sutil o difícil de detectar en evaluaciones superficiales.
- Sesgos: no documentados, pero heredados potencialmente del modelo base y del dataset de fine-tuning, que no se describe.
- Idiomas y cobertura lingüística: no disponibles; no se puede garantizar comportamiento correcto fuera de los idiomas del modelo base.
- Licencia apache-2.0: permite uso comercial según los términos de la licencia, pero el propósito del artefacto (backdoor) hace desaconsejable cualquier uso más allá de la investigación; verificar además las condiciones del acceso gated.
- Requiere ejecutar código personalizado del repositorio (custom_code), lo que implica un riesgo de seguridad adicional en la cadena de suministro.
- Sin benchmarks publicados: no hay evidencia de que las capacidades del modelo base se conserven tras el fine-tuning.
- Fecha de creación del repositorio (2026-12-01) y ausencia de descargas o likes: no hay validación comunitaria ni revisión por pares documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-dog-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
