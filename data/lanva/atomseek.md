# Lanva/AtomSeek

## Resumen

AtomSeek es un modelo de reconocimiento óptico de estructuras químicas (OCSR, por sus siglas en inglés) desarrollado por el usuario Lanva. Su funcionamiento consiste en convertir una imagen recortada de una única molécula en un grafo molecular posicionado (Mol-JSON), devolviendo además la representación SMILES cuando la estructura es representable. El grafo resultante conserva las etiquetas de los átomos, las coordenadas bidimensionales, 14 tipos de enlace y la pertenencia a grupos de repetición.

Esta publicación en Hugging Face corresponde a un paquete de inferencia concreta: el checkpoint EMA 969312 con 256 consultas guiadas por mapas de calor y un límite de 256 nodos por imagen. La entrada se redimensiona con relleno que preserva la relación de aspecto hasta 384 x 384 píxeles RGB. El repositorio ocupa 0,4 GB e incluye los pesos en formato safetensors junto con los ficheros de configuración exactos de inferencia.

Su relevancia radica en que ofrece una implementación verificada y con checksum publicado (SHA-256 documentado en la model card) para una tarea de extracción estructurada en química, con soporte de inferencia en CPU. No obstante, el paquete no incluye licencia clara para los pesos y los datos que reporta son de un monitor interno, no de un conjunto de test independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin-CARBON (transformer basado en Swin con decodificador de consultas guiadas por mapas de calor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; límite de 256 nodos por imagen y 256 consultas guiadas por mapas de calor |
| Tipos de cuantizacion | no disponible (se menciona autocast BF16 en la medición interna; inferencia por defecto en FP32) |
| Idiomas soportados | no disponible (la salida es un grafo molecular y SMILES, no texto natural) |
| Licencia | no disponible para los pesos; el código se rige por la AtomSeek code license |
| Formato de pesos | safetensors (pesos EMA originales, sin conversión ni poda) |

## Arquitectura y entrenamiento

El modelo se denomina Swin-CARBON y se apoya en una columna vertebral tipo Swin Transformer que procesa imágenes RGB redimensionadas a 384 x 384 píxeles con relleno que preserva la relación de aspecto. Sobre esa representación, un decodificador utiliza 256 consultas guiadas por mapas de calor para predecir los nodos, sus coordenadas bidimensionales, las etiquetas de los átomos y 14 tipos de enlace, además de la pertenencia a grupos de repetición. La salida es un grafo molecular en formato Mol-JSON y, cuando la estructura es representable, una cadena SMILES. El checkpoint incluido es EMA 969312.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de optimización posteriores como RLHF o DPO. La model card indica que el bundle público excluye los datos de entrenamiento y los estados del optimizador, por lo que estos detalles no son reproducibles a partir de esta publicación. Se advierte también de que una configuración heredada (EMA 814004) utilizaba 128 consultas y un límite de 128 nodos, por lo que es imprescindible usar el fichero `inference.json` incluido en esta versión para mantener la compatibilidad.

## Capacidades

- Reconocimiento óptico de estructuras químicas: convierte una imagen recortada de una molécula en un grafo molecular posicionado (Mol-JSON).
- Generación de SMILES cuando la estructura es representable.
- Preserva en el grafo etiquetas de átomos, coordenadas bidimensionales, 14 tipos de enlace y pertenencia a grupos de repetición.
- Soporta hasta 256 nodos por imagen con 256 consultas guiadas por mapas de calor.
- Inferencia en CPU (ejemplo documentado con `--device cpu`) y en otros dispositivos por argumento `device`.
- No tiene capacidades de generación de conversación, tool calling, agentes ni visión generalista: la tarea está acotada a la imagen-a-grafo molecular.

## Casos de uso

- Digitalización de librerías químicas en papel: a partir de recortes de estructuras escaneadas de artículos o catálogos se obtiene un grafo Mol-JSON con coordenadas y enlaces, lo que permite reconstruir bases de datos estructuradas sin transcripción manual.
- Procesamiento automatizado de literatura científica: al extraer figuras que contienen moléculas de patentes y publicaciones, AtomSeek convierte cada recorte en SMILES o grafo, facilitando posteriormente la búsqueda y el análisis de compuestos.
- Limpieza y validación de inventarios: el grafo posicionado con 14 tipos de enlace y grupos de repetición permite comparar la estructura extraída con un registro interno para detectar discrepancias en enlaces o etiquetas.
- Extracción de grupos de repetición en polímeros y estructuras complejas: la salida Mol-JSON incluye la pertenencia a grupos de repetición, algo útil para describir repeat units en catálogos de polímeros.
- Integración en pipelines de visión por computadora químicos: el modelo se puede ejecutar en CPU con el ejemplo proporcionado, lo que lo hace apto para entornos sin GPU en tareas de preprocesado por lotes.
- Análisis de resultados experimentales con anotación manual: al conservar coordenadas bidimensionales, los grafos extraídos sirven para comprobar visualmente el alineamiento de la predicción con la imagen original antes de publicar la estructura.
- Extracción de moléculas en cuadernos electrónicos de laboratorio: a partir de capturas de pantallas o fotografías, el modelo genera SMILES y una representación de grafo susceptible de almacenarse junto al experimento.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los del monitor interno fijado WriteHard500, medidos con autocast BF16 en CPU. La propia model card advierte de que no establecen precisión sobre datos de test independientes ni bajo la configuración FP32 por defecto.

| Metrica | Valor | Checkpoint |
|---|---|---|
| WriteHard500 strict matches | 482/500 (96,4 %) | EMA 969312 |
| WriteHard500 Soft15 matches | 488/500 (97,6 %) | EMA 969312 |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la información disponible, y estos códigos no son directamente aplicables a una tarea de image-to-text químico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el ejemplo oficial ejecuta inferencia en CPU, por lo que es viable sin GPU.
- GPU recomendadas: no disponibles; no se especifican modelos concretos en la información proporcionada.
- Cabe en GPU de consumo: la ejecución está documentada en CPU, por lo que presumiblemente también en GPUs de consumo, aunque no se detallan capacidades ni requisitos mínimos.
- Opciones de despliegue: el paquete oficial `atomseek` con `Predictor` desde Python, o la orden `atomseek predict` con los ficheros `weights/atomseek.safetensors`, `weights/inference.json` y `characters.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El tamaño del repo (0,4 GB) da una referencia aproximada del peso de los ficheros.

## Comparativa con modelos similares

No se proporcionan en la información disponible modelos comparables de OCSR (reconocimiento óptico de estructuras químicas) ni datos de rendimiento que permitan una comparación rigurosa. La ausencia de parámetros totales y de benchmarks independientes impide tabular una comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Benchmarks | disponibilidad |
|---|---|---|---|---|---|
| AtomSeek (Swin-CARBON Q256) | no disponible | 256 nodos por imagen | no disponible (pesos) | WriteHard500 interno: 96,4 % strict / 97,6 % Soft15 | Hugging Face, 0,4 GB |
| Alternativas OCSR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no hay información publicada sobre sesgos en la información disponible.
- Riesgo de alucinación: no existe cuantificación; los resultados del monitor interno no garantizan precisión en datos independientes ni en configuración FP32 por defecto.
- Limitaciones de contexto y entrada: el modelo procesa una única molécula recortada por imagen, con un máximo de 256 nodos y entrada redimensionada a 384 x 384 píxeles RGB; no está diseñado para imágenes con varias moléculas ni para texto natural.
- Idiomas: no aplica a texto; no se especifican idiomas soportados.
- Licencia y uso comercial: los pesos tienen términos separados del código y la model card pide contactar al mantenedor para redistribución o uso comercial. No hay licencia explícita para los pesos en la información disponible, por lo que el uso comercial está sujeto a confirmación.
- Compatibilidad: es obligatorio usar el `inference.json` de esta release; la configuración heredada (EMA 814004, 128 consultas) no es compatible.
- Reproducibilidad: el bundle excluye datos de entrenamiento y estados del optimizador; la procedencia del modelo solo se puede verificar mediante los ficheros `SHA256SUMS`, `release.json` y `compatibility.json`.
- Adopción: el repositorio registra 0 descargas y 0 likes en el momento de consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Lanva/AtomSeek
- Repositorio GitHub: https://github.com/LHH90538/AtomSeek
- Instalación: https://github.com/LHH90538/AtomSeek#install
- Compatibilidad de pesos: https://github.com/LHH90538/AtomSeek/blob/main/docs/weights.md
- Documentación en chino: https://github.com/LHH90538/AtomSeek/blob/main/docs/README.zh-CN.md
- Implementación verificada (commit): https://github.com/LHH90538/AtomSeek/tree/fe71af66bd1aae36a06fdff8de4e1f7c2ff118f7
- Licencia del código: https://github.com/LHH90538/AtomSeek/blob/main/LICENSE
- Perfil del mantenedor: https://github.com/LHH90538
