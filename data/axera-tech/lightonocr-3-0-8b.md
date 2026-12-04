# AXERA-TECH/LightOnOCR-3-0.8B

## Resumen

LightOnOCR-3-0.8B es un modelo publicado en Hugging Face por AXERA-TECH, identificado por su nombre como un sistema de reconocimiento óptico de caracteres (OCR) de la familia LightOn, con un tamaño de aproximadamente 0,8 mil millones de parámetros. El repositorio aparece bajo licencia Apache 2.0 y la model card asociada no contiene más información que la declaración de licencia, por lo que los detalles sobre arquitectura, datos de entrenamiento y capacidades no están documentados públicamente en la información disponible.

AXERA-TECH es la cuenta de Axera Semiconductor Co., Ltd. (Axera, ticker 0600.HK), fabricante de SoCs de inferencia de IA orientados a visión artificial, mercados de automoción (front-view inteligente, DMS, OMS, controladores de dominio) y dispositivos de borde. La publicación de un modelo OCR de 0,8B encaja con ese perfil de hardware de borde, si bien no se ha confirmado en la información disponible que este modelo esté optimizado para dichos SoCs.

La relevancia de este lanzamiento radica en la tendencia hacia modelos OCR ligeros (sub-1B) que puedan ejecutarse en dispositivos con recursos limitados, pero la ausencia de documentación técnica, benchmarks o ejemplos de uso impide validar su rendimiento frente a alternativas consolidadas. Cualquier evaluación en producción debería considerarse pendiente de validación empírica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere un modelo de lenguaje/visión-lenguaje para OCR, sin confirmar) |
| Parametros totales | ~0,8B (según el nombre del repositorio) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. Por el nombre del modelo y la actividad del autor (SoCs de inferencia para visión), es plausible que se trate de un modelo visión-lenguaje orientado a transcripción de documentos, pero no hay confirmación oficial. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado.

Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos híbridos. Toda la información técnica adicional debe considerarse no disponible hasta que el autor publique una model card completa o documentación complementaria.

## Capacidades

- Reconocimiento óptico de caracteres (OCR): capacidad inferida del nombre del modelo, no confirmada en la documentación.
- Generación de texto a partir de imágenes: no confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Digitalización de documentos en dispositivos de borde: un modelo de ~0,8B podría desplegarse en hardware con recursos limitados para extraer texto de facturas o formularios, aunque la falta de benchmarks impide garantizar precisión.
- Procesamiento de matrículas o señalización en entornos de automoción: coherente con el perfil de negocio de Axera (DMS, IFV), pendiente de validación.
- Extracción de texto en pipelines de back office: integrable como paso previo a sistemas de indexación documental, sujeto a evaluación de calidad.
- Asistencia a la accesibilidad: conversión de imágenes de texto a voz en aplicaciones móviles o embebidas, si el modelo soporta cuantización agresiva.
- Preprocesado en sistemas de archivo y gestión documental: OCR ligero para clasificación previa de documentos antes de enviarlos a modelos mayores.
- Prototipado e investigación: base para experimentos de destilación o fine-tuning en tareas OCR específicas, dado su tamaño reducido y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible oficialmente; para un modelo de ~0,8B en FP16 cabría esperar del orden de 1,6-2 GB de pesos, y en cuantización de 4 bits aproximadamente 0,5-0,7 GB, aunque estas cifras son estimaciones genéricas por tamaño y no están confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) debería poder alojarlo en memoria.
- Compatibilidad con GPU consumer: probable por tamaño, no confirmada.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparación rigurosa. A continuación se indican alternativas de la misma categoría (OCR ligero) sin comparación numérica, ya que no hay benchmarks publicados de LightOnOCR-3-0.8B:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LightOnOCR-3-0.8B | ~0,8B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas OCR ligeras (p. ej. familia PaddleOCR, TrOCR) | variable | no disponible | variable | Hugging Face / repositorios propios |

## Limitaciones y advertencias

- Ausencia total de model card técnica: no hay información sobre arquitectura, datos de entrenamiento ni evaluación, lo que impide validar su calidad.
- Riesgo de alucinación en la transcripción: sin benchmarks no puede descartarse que el modelo invente texto en documentos degradados.
- Sesgos desconocidos: al no documentarse la composición del dataset, no pueden evaluarse sesgos lingüísticos o de dominio.
- Idiomas soportados sin confirmar: no debe asumirse cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad sobre el rendimiento y la exactitud en producción.
- Sin garantías de soporte: el repositorio no muestra descargas ni actividad, lo que sugiere un lanzamiento reciente o escasamente mantenido.
- Recomendación: realizar una evaluación propia con un conjunto de validación representativo antes de cualquier despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/LightOnOCR-3-0.8B
- Sitio corporativo de Axera Semiconductor: https://axera-tech.com/en
- Ficha de producto M57 de Axera: https://www.axera-tech.com/en/product/2826.html
