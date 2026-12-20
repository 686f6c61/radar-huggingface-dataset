# mradermacher/LFM3-VL-2B-Uncensored-BF16-i1-GGUF

## Resumen

LFM3-VL-2B-Uncensored-BF16-i1-GGUF es una cuantización en formato GGUF del modelo multimodal GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16, publicada por el usuario mradermacher. Se trata de un modelo de visión y lenguaje de aproximadamente 1.730 millones de parámetros (etiquetado como 2B), derivado de la familia LFM3-VL, con soporte para inglés y chino y orientado a entornos de inferencia en el borde (edge).

El interés de esta publicación radica en que ofrece cuantizaciones con imatrix (método i1) en un rango muy amplio de niveles de compresión, desde IQ1_S (0,6 GB) hasta Q6_K (1,5 GB), lo que permite ejecutar un modelo multimodal en hardware muy limitado, incluidos equipos de consumo. La variante "Uncensored" indica que el modelo base ha sido modificado para reducir los mecanismos de rechazo (abliteración), lo que lo hace relevante para investigación sobre alineamiento y para aplicaciones donde los filtros de seguridad resultan restrictivos.

La licencia lfm1.0 y la naturaleza derivada del modelo (cuantización de una versión modificada de un modelo base de terceros) hacen que su uso comercial requiera revisar con cuidado los términos aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3-VL, multimodal visión-lenguaje) |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizado); modelo base en BF16 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Los metadatos indican que pertenece a la familia LFM3-VL (modelo de visión y lenguaje) y que el modelo base es GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16, una variante "Uncensored" (probablemente obtenida mediante técnicas de abliteración, según la etiqueta "abliterix") del modelo LFM3-VL-2B original.

La publicación de mradermacher consiste exclusivamente en la cuantización del modelo base en BF16 a formato GGUF mediante el método i1 con imatrix, generando múltiples niveles de compresión. No se documentan detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO. Tampoco se describe ninguna innovación técnica específica más allá del propio proceso de cuantización con imatrix, que mejora la calidad de las cuantizaciones de baja precisión respecto a los métodos estáticos.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imágenes (modelo de visión y lenguaje, etiqueta lfm3_vl).
- Capacidad multimodal: comprensión de imágenes combinada con generación de texto.
- Modelo "uncensored": el modelo base ha sido modificado para reducir los rechazos de contenido, lo que puede afectar a su comportamiento en consultas sensibles.
- Orientado a despliegue en el borde (etiqueta "edge"), con cuantizaciones de hasta 0,6 GB.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- **Asistente visual en dispositivos de borde**: con cuantizaciones IQ3_S o Q4_K_S (1,0-1,2 GB), el modelo puede ejecutarse en Raspberry Pi, mini-PC o móviles para describir imágenes, responder preguntas sobre capturas de pantalla o asistir a personas con discapacidad visual, gracias a su reducido tamaño.
- **Clasificación y etiquetado de imágenes en local**: en pipelines de procesamiento de documentos escaneados o fotos de producto, el modelo puede generar descripciones y etiquetas sin enviar datos a servicios en la nube, lo que resulta útil por privacidad y coste.
- **Investigación sobre alineamiento y seguridad**: al ser una variante "uncensored", es útil para estudiar el comportamiento de modelos sin filtros, comparar respuestas frente a versiones alineadas y evaluar riesgos de contenido dañino en entornos controlados.
- **Prototipado rápido de aplicaciones multimodales**: gracias a la amplia gama de cuantizaciones GGUF, los desarrolladores pueden probar el modelo en portátiles con GPU de consumo (por ejemplo, RTX 3060 o superiores) antes de decidir si escalan a un modelo mayor.
- **Chat conversacional multilingüe inglés-chino**: para aplicaciones de atención al cliente o soporte en mercados donde se combinan ambos idiomas, el modelo puede gestionar conversaciones con entrada de imagen (por ejemplo, capturas de error) y respuesta textual.
- **Integración en herramientas de escritorio con llama.cpp u Ollama**: al estar en formato GGUF, puede cargarse en interfaces locales como LM Studio, Ollama o llama.cpp para asistentes personales con visión, sin necesidad de conexión a internet.
- **Generación de descripciones accesibles para contenido web**: en un CMS o pipeline editorial, el modelo puede generar textos alternativos para imágenes automáticamente, con la ventaja de ejecutarse en local y a bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre aproximadamente 0,6 GB (IQ1_S) y 1,5 GB (Q6_K) solo para los pesos; hay que añadir el coste del proyector multimodal (mmproj) y la caché KV, que no se detalla en la información disponible.
- **GPU recomendadas**: cualquier GPU con 2-4 GB de VRAM puede ejecutar las cuantizaciones más pequeñas; para Q4_K_M o Q5_K_M se recomienda al menos 4 GB. GPU de consumo como GTX 1650, RTX 3050, RTX 3060 o superiores son suficientes. En entornos de servidor, A100 o H100 no son necesarias para este tamaño, pero pueden usarse para alto throughput.
- **Cabe en GPU de consumo**: sí, en la práctica totalidad de GPU de consumo recientes, incluidas las integradas con memoria compartida para cuantizaciones bajas.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en BF16 puede usarse con transformers. Para el proyector multimodal (mmproj), la model card indica que los archivos están en el repositorio estático (LFM3-VL-2B-Uncensored-BF16-GGUF).
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-BF16-i1-GGUF (este) | ~1,73 B | no disponible | lfm1.0 | GGUF (i1) | Multimodal, uncensored, cuantizaciones desde 0,6 GB |
| LFM3-VL-2B-Uncensored-BF16 (base) | ~1,73 B | no disponible | lfm1.0 | BF16 (safetensors) | Modelo base sin cuantizar |
| LFM3-VL-2B-Uncensored-BF16-GGUF (estático) | ~1,73 B | no disponible | lfm1.0 | GGUF estático | Cuantizaciones estáticas del mismo base, incluye mmproj |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos, pero al tratarse de una variante "uncensored" es previsible que el modelo genere contenido que las versiones alineadas rechazarían, incluido contenido sensible o dañino.
- **Riesgo de alucinación**: no se han publicado evaluaciones; los modelos de 2B parámetros suelen presentar tasas de alucinación superiores a modelos mayores, especialmente en tareas de razonamiento y visión compleja.
- **Limitaciones de contexto e idioma**: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado. La longitud de contexto no está documentada.
- **Restricciones de licencia**: la licencia lfm1.0 (etiquetada como "other") puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de desplegarlo en producción.
- **Naturaleza derivada**: al ser una cuantización de un modelo modificado (uncensored) por un tercero, no hay garantía de que el comportamiento sea idéntico al modelo original de la familia LFM3-VL.
- **Calidad de cuantizaciones extremas**: las cuantizaciones IQ1_S, IQ1_M e IQ2_* tienen calidad muy reducida según las notas del propio autor ("for the desperate", "very low quality"), por lo que no se recomiendan para producción.
- **Proyector multimodal**: los archivos mmproj necesarios para el procesamiento de imágenes están en el repositorio estático, no en este; hay que descargarlos por separado.
- **Advertencia de uso responsable**: el modelo puede producir contenido inapropiado; se recomienda supervisión humana y filtros adicionales en aplicaciones expuestas al público.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-VL-2B-Uncensored-BF16-i1-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/LFM3-VL-2B-Uncensored-BF16-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#LFM3-VL-2B-Uncensored-BF16-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
