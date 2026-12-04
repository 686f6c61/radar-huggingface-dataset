# cyttic/exp42-ctc-b1-pinkasreal-k1p-seed43

## Resumen

exp42-ctc-b1-pinkasreal-k1p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en un lector CTC con backbone ViT, desarrollado por el usuario cyttic dentro de una serie de experimentos denominada "exp42 Pinkas pilot". El modelo se ha entrenado desde cero (finetune from scratch) sobre 12 líneas reales del dataset Pinkas, un corpus de manuscritos hebreos históricos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019). El identificador del run, `b1_k1_s43`, indica el uso de la semilla 43 y una configuración concreta de bloques y kernels.

Se trata de un modelo de investigación de pequeño tamaño (87,3 millones de parámetros) y con un rendimiento muy limitado en su estado actual: sobre el conjunto de desarrollo (3 páginas, 108 líneas) reporta un CER de 0,7720 y un WER de 1,0276 en decodificación greedy. Estos valores indican que el modelo apenas reconoce correctamente una fracción reducida de los caracteres y que el reconocimiento a nivel de palabra es prácticamente nulo, lo que es coherente con un piloto entrenado sobre solo 12 líneas reales.

Su relevancia es, por tanto, experimental: sirve como línea base reproducible para estudiar el comportamiento de arquitecturas ViT+CTC en dominios de datos escasos y escritura histórica, y como punto de partida para futuros runs de la serie exp42. No está pensado para uso en producción ni para tareas generales de OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT + cabeza CTC (lector CTC con backbone Vision Transformer) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada por imagen de línea) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de reconocimiento de texto en imagen de línea: un backbone ViT procesa la imagen de la línea manuscrita y una cabeza de clasificación con pérdida CTC produce la secuencia de caracteres. El nombre del run (`b1_k1_s43`) sugiere una configuración concreta de bloques y kernels del ViT, y la semilla 43 fija la reproducibilidad del entrenamiento. El modelo se ha inicializado desde cero, sin partir de un checkpoint preentrenado, lo que explica en parte su bajo rendimiento con tan pocos datos.

El entrenamiento utiliza 12 líneas reales del dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0). No se dispone de información sobre el número total de tokens, la composición exacta del dataset, ni sobre el uso de técnicas de aumento de datos, RLHF o DPO. El autor reporta en la model card los resultados de evaluación sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy, junto con los ficheros `results.json`, `dev_predictions.tsv` y el log de entrenamiento incluidos en el repositorio.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de línea, específicamente sobre escritura hebrea histórica del dominio Pinkas.
- Decodificación CTC greedy de secuencias de caracteres a partir de la salida del ViT.
- Entrenamiento reproducible desde cero con semilla fija (seed 43), orientado a experimentación controlada.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe; el dominio de entrenamiento es una única colección de manuscritos hebreos.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del OCR de línea.

## Casos de uso

- Línea base reproducible en investigación de OCR histórico: permite comparar futuros runs de la serie exp42 con una configuración y semilla documentadas, aislando el efecto de cambios en datos o arquitectura.
- Estudio de arquitecturas ViT+CTC en regímenes de datos escasos: con solo 12 líneas de entrenamiento, sirve para analizar curvas de aprendizaje y sobreajuste en dominios de bajo recurso.
- Evaluación de pipelines de preprocesado de imagen: el uso de contraste estirado en el conjunto de desarrollo permite medir el impacto de técnicas de normalización sobre el CER.
- Reproducción de experimentos académicos: los ficheros `results.json`, `dev_predictions.tsv` y el log de entrenamiento facilitan la verificación de resultados por terceros.
- Generación de datos sintéticos o aumentados para el dataset Pinkas: el modelo puede emplearse como referencia débil en esquemas de pseudo-etiquetado dentro de un ciclo de investigación.
- Docencia y formación: ejemplo práctico y de pequeño tamaño (0,3 GB) para ilustrar el funcionamiento de la pérdida CTC y la decodificación greedy en un entorno controlado.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,7720 |
| WER (Word Error Rate) | 1,0276 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87,3 M de parámetros, ~0,35 GB en fp32); el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por línea.
- Opciones de despliegue: carga directa con `transformers` o `safetensors`; no se han publicado variantes GGUF para llama.cpp ni integraciones con Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un piloto experimental de dominio muy específico (manuscrito hebreo histórico) y con un rendimiento muy inferior al de los sistemas OCR comerciales o de investigación estándar, por lo que una comparativa directa no resultaría significativa.

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k1p-seed43 | 87,3 M | no disponible | 0,7720 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0,7720 y WER de 1,0276 indican que el modelo falla en la mayoría de caracteres y prácticamente no reconoce palabras completas.
- Entrenado con solo 12 líneas reales, lo que provoca un sobreajuste severo y una generalización muy limitada a nuevas páginas o estilos de escritura.
- Dominio restringido al manuscrito hebreo histórico del dataset Pinkas; no es un OCR general ni multilingüe.
- Riesgo elevado de alucinación en la salida CTC: puede generar secuencias de caracteres plausibles pero incorrectas.
- No se han documentado sesgos específicos, pero el corpus de entrenamiento es muy reducido y de una única tradición documental.
- Licencia MIT permite uso comercial, pero el rendimiento actual hace inviable cualquier aplicación en producción sin un reentrenamiento sustancial.
- No se han publicado variantes cuantizadas ni artefactos de despliegue listos para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k1p-seed43
- Dataset Pinkas (Zenodo, 2019): https://zenodo.org/record/3236200 (referencia citada en la model card; URL exacta no verificada en la información disponible)
- Repositorio del autor en Hugging Face: https://huggingface.co/cyttic
