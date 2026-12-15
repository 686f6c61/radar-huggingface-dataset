# mradermacher/typhoon_ocr-7B-v1.3-GGUF

## Resumen

El modelo `typhoon_ocr-7B-v1.3-GGUF` es una recopilación de cuantizaciones en formato GGUF del modelo base `Adun/typhoon_ocr-7B-v1.3`, publicada por el usuario mradermacher. El modelo original es un modelo multimodal de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) orientado a tareas de reconocimiento óptico de caracteres (OCR), con soporte para los idiomas tailandés (th) e inglés (en). La versión GGUF facilita la ejecución en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que permite desplegar un modelo de OCR multimodal de ~7,6B de parámetros en hardware de consumo, gracias a las distintas cuantizaciones disponibles (desde Q2_K de 3,1 GB hasta f16 de 15,3 GB). El modelo se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integración en pipelines de extracción de texto e información a partir de imágenes. No obstante, la información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente visual mmproj; arquitectura interna no especificada en la informacion disponible) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; complementos multimodales mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | th (tailandes), en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (con archivos mmproj para el componente multimodal) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `Adun/typhoon_ocr-7B-v1.3`. Los metadatos y la presencia de archivos `mmproj` (multi-modal supplement) indican que se trata de un modelo multimodal que combina un componente de visión con un modelo de lenguaje de aproximadamente 7,6B de parámetros, capaz de procesar imágenes y generar texto (tarea OCR). No se especifica si la arquitectura del componente lingüístico es un transformer denso estándar u otra variante.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. La model card del repositorio GGUF es una ficha de cuantización generada por mradermacher, que remite al modelo base para detalles técnicos no incluidos aquí. No se han documentado innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, inferido a partir del nombre del modelo y de la presencia de archivos mmproj multimodales.
- Procesamiento multimodal: entrada de imágenes combinada con texto (según indican los archivos mmproj-Q8_0 y mmproj-f16).
- Soporte de los idiomas tailandés (th) e inglés (en).
- Generación de texto a partir de contenido visual (extracción de texto de imágenes).
- No se documenta soporte de tool calling / function calling en la información disponible.
- No se documenta soporte de agentes o razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión más allá del OCR, ni audio, ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de documentos en tailandés e inglés: el modelo puede extraer texto de imágenes de documentos, formularios o recibos, aprovechando su soporte bilingüe th/en y su naturaleza multimodal. Es adecuado para proyectos de digitalización de archivos en organismos con documentación en tailandés.
- Automatización de entrada de datos: integración en pipelines que reciben imágenes de facturas, tickets o formularios y necesitan convertir el contenido en texto estructurado, reduciendo la introducción manual.
- Procesamiento de documentos en entornos con recursos limitados: gracias a las cuantizaciones GGUF (desde 3,1 GB en Q2_K), puede desplegarse en estaciones de trabajo sin GPU de gama alta o en servidores modestos, usando llama.cpp.
- Extracción de texto en aplicaciones de accesibilidad: conversión de imágenes con texto a voz o a texto legible para personas con discapacidad visual, en contextos donde el tailandés sea relevante.
- Archivado y búsqueda documental: indexación de colecciones de imágenes escaneadas mediante OCR para habilitar búsqueda por texto sobre el contenido extraído.
- Prototipado e investigación en OCR multimodal: el modelo sirve como base para experimentos de evaluación de OCR en tailandés e inglés, con la ventaja de una licencia MIT permisiva para uso académico y comercial.
- Integración en aplicaciones de mensajería o móviles: al disponer de cuantizaciones pequeñas (Q2_K, Q3_K_S), puede ejecutarse en dispositivos con memoria limitada para tareas de OCR puntuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, solo pesos del modelo): aproximadamente 3,1 GB (Q2_K), 3,6-4,2 GB (Q3_K_S/M/L), 4,4 GB (IQ4_XS), 4,6-4,8 GB (Q4_K_S/M), 5,4-5,5 GB (Q5_K_S/M), 6,4 GB (Q6_K), 8,2 GB (Q8_0) y 15,3 GB (f16). A esto hay que sumar entre 1,0 GB (mmproj-Q8_0) y 1,5 GB (mmproj-f16) para el componente multimodal, además del overhead de contexto y activaciones.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, las cuantizaciones Q4_K_M o Q5_K_M (con mmproj) son compatibles con GPU de consumo de 8-12 GB de VRAM; las versiones Q8_0 y f16 requieren GPU de 12-24 GB o superiores.
- Compatibilidad con GPU de consumo: sí, las cuantizaciones Q2_K a Q5_K_M caben en GPU de consumo típicas de 6-12 GB, siempre que se añada el espacio del mmproj y del contexto.
- Opciones de despliegue: llama.cpp y herramientas basadas en GGUF (por ejemplo, Ollama, LM Studio, llama-cpp-python). No se mencionan vLLM ni TGI para esta versión GGUF en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de OCR multimodal en tailandés/inglés en la documentación proporcionada. Se indica "no disponible" para una comparativa rigurosa con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| typhoon_ocr-7B-v1.3-GGUF | ~7,6B | no disponible | MIT | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente en tailandés e inglés, su rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: como modelo generativo multimodal, puede producir texto inexistente o incorrecto en la extracción OCR, especialmente con imágenes de baja calidad o cuantizaciones agresivas (Q2_K, Q3_K).
- Limitaciones de contexto e idioma: solo se declaran tailandés e inglés; no se especifica la longitud de contexto, lo que limita el procesamiento de documentos muy extensos o de múltiples páginas.
- Restricciones de licencia: la licencia MIT es permisiva y permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base `Adun/typhoon_ocr-7B-v1.3` por si hubiera requisitos adicionales no reflejados en esta ficha.
- Caveats para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K) pueden degradar la calidad del OCR; se recomienda Q4_K_M o superior para producción. La ausencia de benchmarks publicados impide garantizar métricas de precisión. Los archivos mmproj son necesarios para el funcionamiento multimodal y deben descargarse junto con el GGUF del modelo.
- La model card es una ficha de cuantización de terceros (mradermacher), no la documentación oficial del modelo base; para detalles de entrenamiento y evaluación debe consultarse el repositorio del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/typhoon_ocr-7B-v1.3-GGUF
- Modelo base: https://huggingface.co/Adun/typhoon_ocr-7B-v1.3
- Página de descargas y visión general: https://hf.tst.eu/model#typhoon_ocr-7B-v1.3-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa colaboradora (nethype GmbH): https://www.nethype.de/
