# cyttic/hmt-htrvt-photo1-s43

## Resumen
Se trata de un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) de la familia experimental `htrvt`, desarrollado por el usuario `cyttic` dentro de un estudio de aumento de datos y transferencia de métricas denominado htr-metrics-transfer. La variante concreta corresponde a la configuración `photo1` con semilla 43.

El modelo resuelve la transcripción de imágenes de escritura manuscrita en hebreo (`he`) mediante una cabeza de tipo CTC (Connectionist Temporal Classification), emparejando secuencias de imagen con secuencias de caracteres sin necesidad de alineamiento previo. Su relevancia es acotada: se enmarca en una línea de investigación comparativa de aumentaciones de datos sobre el conjunto `cyttic/hhd-optionb-split`, y no como un modelo generalista.

Las métricas publicadas por el autor en la model card son un CER de 0,0629 y un WER de 0,2849 en el test HHD Option-B, empleando decodificación greedy y sin modelo de lenguaje, con resultados detallados en un archivo `results.json` no disponible en el repositorio. El modelo tiene 13.821.574 parámetros totales y un tamaño de repositorio de 0,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo HTR (reconocimiento de texto manuscrito) con cabeza de decodificación CTC; arquitectura exacta no disponible |
| Parámetros totales | 13.821.574 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por secuencia, no tiene ventana de contexto textual convencional) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 (`cc-by-nc-sa-4.0`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La etiqueta `htr` y la `ctc` indican un sistema de reconocimiento de texto manuscrito basado en visión que produce salidas simbólicas mediante CTC, lo que permite entrenar y decodificar sin segmentación a nivel de carácter. La model card no detalla el esqueleto visual (CNN, Transformer, red híbrida ni su variante exacta), por lo que este extremo se considera no disponible.

En cuanto a datos, el autor indica que el entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo a los escritores del conjunto de desarrollo. La augmentación aplicada en esta variante es `photo1`, y el modelo se entrenó con semilla 43. No se documenta el número de tokens ni de imágenes, la composición del dataset, el uso de RLHF/DPO (no aplicable a un modelo CTC) ni innovaciones técnicas adicionales. El autor remite a `results.json` para los detalles.

## Capacidades
- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Decodificación CTC con estrategia greedy en la evaluación publicada (`CER 0.0629`).
- Funcionamiento sin modelo de lenguaje adicional (no LM) en los resultados reportados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo se documenta hebreo.
- Capacidad especial: variante de aumento de datos `photo1`, orientada a robustez fotográfica dentro del estudio de transferencia de métricas.

## Casos de uso
- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas de texto manuscrito a caracteres mediante decodificación CTC, lo que resulta útil para digitalizar fondos documentales. El CER reportado (0,0629) permite estimar el volumen de corrección manual necesaria.
- Evaluación comparativa de técnicas de aumentación: sirve como punto de control en estudios de transferencia de métricas, comparando la variante `photo1` con otras configuraciones del mismo estudio.
- Reproducción de investigación: con semilla 43 y un dataset público referenciado, permite reproducir y contrastar resultados de HTR en hebreo.
- Punto de partida para ajuste fino (fine-tuning): al estar en safetensors y con licencia NC, se puede usar como base de experimentación académica en dominios específicos de manuscrito hebreo.
- Etiquetado asistido en proyectos de anotación: generación de transcripciones preliminares que un humano verifica, aprovechando la salida CTC sin modelo de lenguaje (lo que reduce sesgos lingüísticos pero aumenta errores de forma de palabra, dado el WER de 0,2849).
- Referencia visual de OCR manuscrito en aplicaciones de archivo personal: al incluir augmentación `photo1`, el modelo está orientado a fotografías de documentos en lugar de escaneos limpios.

## Benchmarks y rendimiento
La única evaluación publicada en la información disponible es la siguiente:

| Conjunto | Decodificación | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B (test) | greedy | no (sin LM) | 0.0629 | 0.2849 |

No se han publicado resultados de benchmarks adicionales (p. ej. MMLU, HumanEval, GSM8K, que no son aplicables a un modelo HTR) en la información disponible. No se documenta comparación con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no publicada. Con 13,8 millones de parámetros en precisión completa (fp32) el peso es de aproximadamente 55 MB; en fp16, unos 28 MB; en int8, unos 14 MB. Estas cifras son estimaciones derivadas del número de parámetros, no de documentación del autor.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 1 GB de VRAM sería suficiente en la práctica, sin datos oficiales.
- Compatibilidad con consumer GPU: cabe holgadamente en cualquier GPU consumidora (RTX 3060, RTX 4090, etc.) por su reducido tamaño, aunque no se documentan pruebas.
- Opciones de despliegue: no disponible (no se indican scripts de inferencia ni integración con vLLM, llama.cpp, Ollama o TGI; al ser un modelo HTR/CTC de visión, no es directamente compatible con servidores LLM estándar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado en la información disponible comparaciones con otros modelos HTR en hebreo ni con alternativas de la misma categoría. Los datos propios del modelo son: 13.821.574 parámetros, contexto no aplicable, CER 0.0629 y WER 0.2849 en HHD Option-B, licencia CC BY-NC-SA 4.0 y disponibilidad en Hugging Face.

| Modelo | Parámetros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-photo1-s43 | 13.821.574 | no aplicable | 0.0629 / 0.2849 | CC BY-NC-SA 4.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Restricción de licencia: CC BY-NC-SA 4.0 prohíbe el uso comercial y obliga a compartir derivados bajo la misma licencia, lo que limita su empleo en productos comerciales.
- Idioma único: solo se documenta hebreo; no hay evidencia de soporte multilingüe.
- Riesgo de error alto en palabras: el WER de 0,2849 implica casi tres palabras de cada diez erróneas en la evaluación publicada, por lo que en producción requeriría revisión humana o un modelo de lenguaje corrector.
- Evaluación limitada: los resultados provienen de un único conjunto de test (HHD Option-B), decodificación greedy y sin LM, lo que puede infravalorar o sobrevalorar el comportamiento en dominios reales.
- Sesgos: no se documentan estudios de sesgo; al tratarse de un dataset específico de escritores, el modelo puede degradarse con estilos de escritura ajenos al conjunto.
- Alucinación: al ser un modelo CTC sin componente generativo, no produce texto libre, pero puede insertar caracteres espurios en zonas sin texto o con ruido.
- Caveats de producción: repositorio con 0 descargas y 0 likes; procedencia experimental de investigación; ausencia de scripts de inferencia, de pipeline declarada y de documentación de requisitos de hardware. La fecha de actualización reciente y la referencia a `results.json` no garantizan soporte continuado.
- La model card no especifica el preprocesado de imagen esperado (tamaño, normalización), lo que complica su integración directa.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-photo1-s43
- Dataset referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Paper, blog, repositorio de código o demo: no disponible
- Archivo `results.json` referenciado por el autor: no disponible en la información suministrada
