# mixandmasterengineers/htdemucs-6s-onnx

## Resumen

`mixandmasterengineers/htdemucs-6s-onnx` es una exportación a formato ONNX del modelo Demucs v4 (variante htdemucs_6s) de Meta AI Research, un sistema de separación de fuentes musicales que divide una pista de audio en seis componentes: batería, bajo, otros, voz, guitarra y piano. El repositorio lo publica el usuario mixandmasterengineers como soporte técnico de su herramienta gratuita Audio Splitter, que ejecuta la inferencia íntegramente en el navegador del visitante mediante onnxruntime.

El modelo no incorpora entrenamiento propio: reproduce los pesos oficiales de Meta bajo licencia MIT, convertidos con el proyecto demucs-onnx de Hamidreza Sadeghi. El interés práctico reside en su despliegue: el grafo ONNX va acompañado de cuatro ficheros de pesos externos (`htdemucs_6s.onnx.data.part0` a `part3`) que deben unirse en orden antes de cargar el modelo, más un `htdemucs_6s.json` con la geometría que el grafo no transporta.

La relevancia de esta ficha para desarrolladores e investigadores está en que ofrece una alternativa lista para producción en entornos sin Python ni GPU dedicada, si bien las capacidades, el contexto temporal y los parámetros del modelo original conviene consultarlos en la documentación de Demucs v4, ya que la model card no los detalla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer (Demucs v4 htdemucs_6s), codificador/decodificador con capa transformer entre ambos |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio; el tamaño de ventana no se indica en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`htdemucs_6s.onnx` + 4 ficheros externos `.onnx.data.part0` a `part3` + `htdemucs_6s.json`) |
| Librería de inferencia | onnxruntime |
| Stem objetivo | 6: drums, bass, other, vocals, guitar, piano |

## Arquitectura y entrenamiento

El modelo corresponde a Demucs v4, la variante htdemucs_6s de Meta AI Research, descrita por sus autores como un modelo híbrido entre transformer y estructura de codificador-decodificador (U-Net) orientada a la separación de fuentes en el dominio de la forma de onda. El repositorio no documenta los detalles internos, los datos de entrenamiento, el número de tokens musicales ni el uso de técnicas como RLHF o DPO, que en este tipo de modelos no aplican; tampoco se indica la composición del dataset.

La única peculiaridad técnica reseñada es el formato de empaquetado: el grafo ONNX se acompaña de cuatro ficheros de pesos externos que deben concatenarse o enlazarse en orden (part0 a part3) para que la carga funcione, y de un fichero JSON con la geometría que el grafo no soporta. La conversión original proviene del proyecto demucs-onnx (MIT), según la model card.

## Capacidades

- Separación de audio en seis stems: batería, bajo, otros, voz, guitarra y piano.
- Procesamiento de pistas musicales completas por ventanas, orientado a remezcla y eliminación de instrumental.
- Ejecución mediante ONNX Runtime, lo que permite inferencia en navegador y en entornos sin dependencias de PyTorch.
- No se declaran capacidades de texto, código, razonamiento, visión ni tool calling; la model card no menciona etiquetas think ni agentes.
- No se documentan capacidades multilingües ni adaptaciones por idioma (el modelo funciona sobre audio, no sobre lenguaje escrito).
- Calidad de separación: Meta describe el stem de guitarra como aceptable ("okay") y el de piano como experimental.

## Casos de uso

- Separación de voz e instrumental en el navegador: el modelo se carga con ONNX Runtime Web y procesa la pista directamente en el cliente del usuario, sin enviar archivos a un servidor.
- Creación de versiones karaoke: extraer el stem de voz o el de "other" para generar pistas sin vocalista ni acompañamiento.
- Remezcla y masterización: aislar batería y bajo para reequilibrar la mezcla antes de máster en herramientas de estudio.
- Extracción de stem de guitarra para transcripción: obtener la pista aislada y pasarla a un analizador de acordes o a un pipeline de transcripción.
- Batería de entrenamiento: separar percusión y voz para prototipos de reconocimiento o clasificación de instrumentos.
- Edición de pistas de audio en aplicaciones web: eliminar una fuente concreta antes de montar una iso o una versión instrumental.
- Prototipado de productos de música: integrar la separación en un pipeline de recompensas o de análisis de derechos que procese lotes pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no ofrece métricas objetivas (SDR, SIR, SAR) ni comparativas con otros separadores; solo la observación cualitativa de Meta sobre los stems de guitarra y piano.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; al ser un modelo ONNX con pesos externos partidos, el consumo depende de la GPU disponible y del tamaño del búfer del navegador o del runtime.
- GPU recomendadas: no disponibles; el almacenamiento de los pesos en cuatro partes sugiere un despliegue orientado a escritorio y a navegador, no a servidores de alto rendimiento.
- GPU de consumo: compatible con uso en cliente (navegador) y con GPU de escritorio mediante onnxruntime; no se documenta en qué tarjetas concretas.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web) y, por extensión del formato, cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles. No hay datos de velocidad ni de tiempos por stem.

## Comparativa con modelos similares

| Modelo | Stems | Formato | Licencia | Observaciones |
|---|---|---|---|---|
| htdemucs_6s (este repositorio) | 6 | ONNX | MIT | Exportación de Meta; guitarra aceptable y piano experimental según la model card |
| htdemucs (Demucs v4, 4 stems) | 4 (drums, bass, other, vocals) | PyTorch y exportaciones ONNX de terceros | MIT | Modelo base de Demucs v4; la versión de 6 stems añade guitarra y piano |
| Demucs v3 | 4 o más según variante | PyTorch | MIT | Versión anterior de la familia Demucs |
| Spleeter (Deezer) | 2, 4 o 5 | TensorFlow | MIT | Separador clásico de referencia; más ligero, orientado a stems estándar |

No se disponen de comparativas de rendimiento (SDR) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el stem de guitarra tiene calidad "okay" y el de piano es experimental; no conviene usarlos como salida final sin revisión.
- No se documentan sesgos ni riesgo de alucinación en el sentido de modelos generativos; se trata de un separador, pero las separaciones imperfectas pueden introducir artefactos en los stems.
- No se indica la duración máxima de pista ni el tamaño de ventana de procesamiento; en entornos de navegador, las pistas largas pueden requerir troceado manual.
- El directorio debe contener los cuatro ficheros `htdemucs_6s.onnx.data.part0` a `part3` y `htdemucs_6s.json`; si faltan o se cargan mal, la inferencia falla.
- La licencia MIT permite uso comercial, pero la model card remite al repositorio original de Meta para el texto íntegro; conviene verificar los términos de Demucs v4 antes de distribuirlo en producto.
- No se publican idiomas, cuantizaciones ni benchmarks; cualquier evaluación de calidad debe realizarse localmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mixandmasterengineers/htdemucs-6s-onnx
- Herramienta Audio Splitter del autor: https://www.mixandmasterengineers.com/tools/audio-splitter
- Repositorio original de Demucs v4 (Meta AI): https://github.com/facebookresearch/demucs
- Proyecto de conversión demucs-onnx: https://github.com/HRSadeghi/demucs-onnx
