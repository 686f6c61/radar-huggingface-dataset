# gixio/NemoChonk-Flash-422B-A24B-MXFP4-Pruned-GiXiO

## Resumen

NemoChonk Flash MXFP4 Pruned GiXiO es una compilación comunitaria, publicada por el usuario gixio, del checkpoint oficial de vista previa mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview). El modelo es un transformer disperso de tipo Mixture-of-Experts (MoE) con codificación de expertos en MXFP4, pensado para ejecutarse en dos sistemas NVIDIA DGX Spark de 128 GB cada uno mediante el runtime Hyperflare con paralelismo tensorial 2. Conserva la entrada de imagen y la predicción multi-token (MTP) del modelo original.

La contribución concreta de esta derivada es una poda de neuronas nulas en los expertos enrutados: el conversor eliminó 17.579.520 neuronas cuyo vector de salida completo era cero, procedentes de 5.989 expertos repartidos en 15 capas del backbone, lo que suprimió 54.004.285.440 pesos escalares y ahorró 26,72 GiB, incluidas las escalas correspondientes. No se eliminó ningún experto: el router sigue seleccionando entre los 512 expertos originales. El resultado es una versión reducida del archivo original (13 shards safetensors, 213,81 GiB) que arranca con 197,2 GiB repartidos entre los dos rangos tras la exportación local.

Su relevancia ahora es práctica: permite desplegar un modelo MoE de escala de cientos de miles de millones de parámetros en hardware de escritorio con 128 GB de memoria unificada por nodo, a costa de una recodificación no exacta a nivel de bit y de requerir un parche de receta específico para cargar expertos de anchura variable dentro de una misma capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados en MXFP4, visión y predicción multi-token (MTP) |
| Parametros totales | 422B en el modelo base (etiqueta del modelo origen; no disponible tras la poda) |
| Parametros activos | 24B en el modelo base (etiqueta A24B del modelo origen) |
| Longitud de contexto | 1.048.576 tokens compartidos en la caché KV; límite de servidor reportado de 1.048.448 tokens por petición, incluida la salida |
| Tipos de cuantizacion | MXFP4 con grupos de escala de 32 valores para los expertos; MXFP8 para proyecciones densas y GDP seleccionadas convertidas durante la exportación |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (parche de receta bajo Apache 2.0) |
| Formato de pesos | safetensors (13 shards, 213,81 GiB) más tokenizer y metadatos; no cargable con cargadores estándar de anchura fija |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 422B de parámetros totales y 24B activos, 512 expertos enrutados por capa y expertos ya distribuidos en formato empaquetado MXFP4 de origen. Cada experto proyecta la entrada a un conjunto intermedio de neuronas y las proyecta de vuelta. La derivada añade una poda de neuronas nulas: se detectan columnas de salida completamente a cero, tratando el cero positivo y el negativo por igual, y se eliminan. La recodificación agrupa los expertos en hasta cuatro anchuras por capa editada, cada una múltiplo de 512 para que ambos rangos del paralelismo tensorial reciban mitades alineadas. El campo `gixio_pruned_experts.widths` de params.json lista la anchura intermedia por capa editada en orden de ID de experto original; las capas no listadas conservan 7.168.

El conversor copia las filas de entrada retenidas y sus escalas, y rellena los carriles vacíos en bloques de salida poblados con columnas supervivientes de otros bloques. Como 32 valores comparten una escala, los nuevos grupos pueden redondear de forma distinta pesos retenidos; la selección de escala minimiza el error de reconstrucción ponderado por la cuarta potencia de la norma de la fila de entrada. El resultado no es exacto a nivel de bit. Los tensores de visión, router y draft se conservan intactos respecto al checkpoint fuente. No se dispone de información sobre datos de entrenamiento, composición del dataset ni fases de RLHF o DPO en la documentación disponible. El parche de receta de Hyperflare es obligatorio porque las anchuras de experto varían dentro de una capa; un cargador estándar de anchura fija, el runtime EXL3 o un `flare run` directo no pueden cargar estos shards tal como se distribuyen.

## Capacidades

- Generación de texto y escritura en muestras de 192 tokens.
- Entrada de imagen conservada del checkpoint original (capacidad de visión).
- Llamada a herramientas (tool calling), comprobada en pruebas funcionales cortas.
- Aritmética y trazado de código Python, comprobados en pruebas funcionales cortas.
- Extracción de JSON estructurado, comprobada en pruebas funcionales cortas.
- Reutilización de prefijo: dos respuestas de seguimiento reutilizaron los 18.735 tokens de prompt completos y obtuvieron el primer token en unos 0,46 s.
- Predicción multi-token (MTP) con hasta 3 tokens draft por ronda verificados por el modelo objetivo.
- Ventana de contexto de más de 1 millón de tokens compartida entre peticiones en la caché KV del despliegue probado.
- Soporte multilingüe: no disponible (no se documentan idiomas).

## Casos de uso

- Analítica sobre documentos extensos: con más de 1 millón de tokens compartidos en caché KV y reutilización de prefijo, el modelo puede mantener conversaciones sobre libros técnicos, informes corporativos o repositorios completos sin recortar el contexto, y dos seguimientos consecutivos reutilizan el prompt íntegro.
- Asistentes de programación con trazado de ejecución: las pruebas funcionales pasaron de trazado de Python y extracción de JSON, de modo que puede integrarse en flujos que resuelven tareas de código paso a paso y devuelven resultados estructurados consumibles por herramientas.
- Agentes con tool calling en local: al soportar llamada a herramientas, se puede construir un bucle de agente multi-paso que llame a APIs y funciones locales sin salir del par de DGX Spark, útil cuando los datos no pueden enviarse a la nube.
- Análisis de imágenes en un flujo de documento: la entrada de imagen se conserva en el checkpoint, por lo que se puede extraer texto y estructura de capturas de pantalla o de páginas escaneadas y devolverlo como JSON.
- Prototipado de razonamiento numérico: la aritmética verificada en pruebas funcionales cortas permite usarlo como calculador asistido en cuadernos de analítica, siempre con validación posterior de los resultados.
- Despliegue en dos DGX Spark para laboratorios con presupuesto limitado: el paquete de servicio de 197,2 GiB cabe en dos nodos GB10 con 128 GB cada uno, con 25,0 tokens/s en decodificación en solitario y 18,5 y 18,4 tokens/s con dos peticiones concurrentes.
- Experimentación con decodificación especulativa: el MTP conservado, con hasta 3 tokens draft por ronda verificados por el modelo objetivo, sirve para evaluar técnicas de aceleración de decodificación en entornos locales.
- Evaluación de cuantización y poda: el campo `gixio_pruned_experts.widths` y el parche de receta permiten estudiar el efecto de recodificar expertos MXFP4 con grupos de escala de 32 valores sobre modelos de escala frontal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas medidas documentadas corresponden a comprobaciones locales del autor, no a benchmarks estándar:

| Comprobacion local | Resultado observado |
|---|---|
| Similitud coseno mediana de salida en comprobación de proyección | 0,99974 |
| Similitud coseno mínima en comprobación de proyección | 0,99942 |
| Error cuadrático medio relativo en matrices de salida reempaquetadas | 3,30 % |
| Decodificación en solitario | Mediana de 25,0 tokens/s sobre tres muestras de 192 tokens |
| Dos peticiones simultáneas | 18,5 y 18,4 tokens/s en decodificación; 35,2 tokens/s combinados incluyendo latencia inicial |
| Reutilización de prefijo | 18.735 tokens de prompt reutilizados; primer token en unos 0,46 s |
| Memoria libre durante las peticiones | Al menos 6,25 GiB y 7,48 GiB en los dos sistemas en lecturas muestreadas |

La comprobación de proyección comparó un experto muestreado por cada una de las 38 combinaciones de capa y anchura editadas, con 16 entradas latentes sintéticas por experto. El autor advierte que estas medidas describen el repacking y no establecen un porcentaje de precisión retenida en tareas reales ni el efecto de la conversión adicional a MXFP8.

## Requisitos de hardware

- VRAM o memoria unificada: 213,81 GiB en el checkpoint de 13 shards; aproximadamente 197,2 GiB repartidos entre los dos rangos tras la exportación local.
- Hardware probado: dos sistemas NVIDIA GB10 (DGX Spark) con dos enlaces ConnectX-7 RoCE activos.
- Cabe en GPU de consumo: no disponible; el despliegue documentado requiere dos nodos de 128 GB de memoria unificada, no una GPU de consumo individual.
- Runtime: Hyperflare 0.8.0 con receta personalizada de Mistral 5 y paralelismo tensorial 2; la carga requiere aplicar el parche `hyperflare/gixio-mxfp4.patch`. No es cargable con cargadores de anchura fija, EXL3 ni `flare run` directo sin ese parche.
- Caché KV: 1.048.576 tokens compartidos entre peticiones, 4,5 GiB por GPU en esta compilación.
- Concurrencia: 2 peticiones simultáneas, con una petición de imagen activa a la vez.
- Latencia y rendimiento: 25,0 tokens/s en solitario; 18,5 y 18,4 tokens/s con dos peticiones concurrentes; 35,2 tokens/s combinados incluyendo latencia inicial; primer token en unos 0,46 s con prefijo de 18.735 tokens reutilizado.
- La exportación utilizó swap; no se observaron escrituras adicionales de swap ni cierres por falta de memoria en las pruebas en vivo.
- Opciones de despliegue adicionales como vLLM, llama.cpp, Ollama o TGI: no disponibles para estos shards según la documentación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gixio/NemoChonk-Flash-422B-A24B-MXFP4-Pruned-GiXiO | 422B / 24B activos (etiquetas del base); tras poda, no disponible | 1.048.576 tokens compartidos en caché KV | 25,0 tokens/s en solitario; 18,5/18,4 con dos peticiones | mistral-5-ecosystem-open-weight-license | Hugging Face, 13 shards safetensors |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Alternativas de escala similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay resultados de benchmarks públicos en la información proporcionada que permitan una comparación cuantitativa con alternativas de la misma categoría. La comparación relevante es con el checkpoint base: esta derivada reduce 26,72 GiB y 54.004.285.440 pesos escalares, elimina 17.579.520 neuronas nulas en 5.989 expertos de 15 capas, no elimina expertos y no es exacta a nivel de bit respecto al original.

## Limitaciones y advertencias

- La poda y el reempaquetado no son exactos a nivel de bit; aunque la similitud coseno de la comprobación de proyección es alta (mediana 0,99974), el autor advierte que no establece un porcentaje de precisión retenida en tareas reales.
- La conversión adicional a MXFP8 de proyecciones densas y GDP durante la exportación no está evaluada en la documentación.
- El modelo no se puede cargar con cargadores estándar de anchura fija, EXL3 ni `flare run` directo; requiere el parche de receta de Hyperflare, que es una dependencia obligatoria de esta derivada.
- El límite de servidor reportado es de 1.048.448 tokens por petición, incluida la salida, dentro de la caché compartida; dos conversaciones de 512K completamente ocupadas no se sometieron a prueba de estrés.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no hay declaración de cobertura multilingüe.
- La licencia mistral-5-ecosystem-open-weight-license incluye condiciones para negocios de modelo como servicio y un umbral de ingresos que debe revisarse antes de cualquier uso o redistribución; el uso comercial no está exento de esas condiciones.
- La atribución corresponde a Mistral (2026) para el modelo fuente; esta derivada es independiente y los cambios de receta de Hyperflare se distribuyen bajo Apache 2.0 con avisos upstream.
- Concurrencia limitada a 2 peticiones simultáneas con una petición de imagen activa a la vez en la configuración probada.
- Las medidas de rendimiento y memoria dependen de software, prompts y hardware; las muestras de memoria libre (6,25 y 7,48 GiB) corresponden a lecturas puntuales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa por la comunidad.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/gixio/NemoChonk-Flash-422B-A24B-MXFP4-Pruned-GiXiO
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revisión del checkpoint fuente usada: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/5941d164b2d55751022d52304750b9878eafac29
- Guía de ejecución en dos Sparks: https://huggingface.co/gixio/NemoChonk-Flash-422B-A24B-MXFP4-Pruned-GiXiO/blob/main/USAGE.md
- Parche de receta de Hyperflare: https://huggingface.co/gixio/NemoChonk-Flash-422B-A24B-MXFP4-Pruned-GiXiO/blob/main/hyperflare/gixio-mxfp4.patch
- Metadatos de anchuras de expertos: https://huggingface.co/gixio/NemoChonk-Flash-422B-A24B-MXFP4-Pruned-GiXiO/blob/main/params.json
- Licencia del modelo: https://huggingface.co/gixio/NemoChonk-Flash-422B-A24B-MXFP4-Pruned-GiXiO/blob/main/LICENSE.md
- Licencia de la receta Hyperflare: https://huggingface.co/gixio/NemoChonk-Flash-422B-A24B-MXFP4-Pruned-GiXiO/blob/main/hyperflare/LICENSE
- Avisos upstream: https://huggingface.co/gixio/NemoChonk-Flash-422B-A24B-MXFP4-Pruned-GiXiO/blob/main/hyperflare/NOTICE
