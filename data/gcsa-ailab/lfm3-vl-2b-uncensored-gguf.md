# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF

## Resumen

LFM3-VL-2B-Uncensored-GGUF es una derivación comunitaria del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. El modelo original combina el modelo de lenguaje LFM3 de Liquid AI (1.730M parámetros) con un codificador visual propio (164M) y un proyector (25M), sumando aproximadamente 1.920M parámetros totales. Está diseñado para comprensión de imagen y vídeo en dispositivos edge, con una ventana de contexto de 128.000 tokens compartida entre imágenes, fotogramas de vídeo, texto y salida generada.

Este repositorio es un archivo de cuantizaciones GGUF disponibles en varios niveles (Q4_K_M, Q6_K, Q8_0, F16 y BF16) y aplica modificaciones Abliterix sobre las proyecciones de atención del modelo base, orientadas a reducir comportamientos de rechazo. El resultado es un modelo multimodal pequeño, ejecutable en hardware de consumo, orientado a tareas de visión y texto en inglés y chino, con la particularidad de que las salvaguardas del modelo original pueden verse alteradas.

La relevancia actual reside en que ofrece capacidades de visión-lenguaje en un tamaño inferior a 2.000M de parámetros con contexto de 128.000 tokens, lo que permite despliegues locales en portátiles y dispositivos con GPU modesta, algo poco común en modelos multimodales de esta categoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal visión-lenguaje (modelo de lenguaje LFM3 + codificador visual + proyector); detalles internos de la arquitectura del LLM no disponibles |
| Parámetros totales | ~1.920M (1.730M LM + 164M codificador visual + 25M proyector) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (compartidos entre imagen, vídeo, texto y salida) |
| Tipos de cuantización | GGUF: Q4_K_M, Q6_K, Q8_0, F16, BF16 |
| Idiomas soportados | Inglés y chino (el modelo upstream declara 16 idiomas; este repositorio etiqueta en y zh) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (con archivo `mmproj` separado para la entrada de imagen) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B empareja el modelo de lenguaje LFM3 de Liquid AI con un codificador visual propio y un proyector que alinea las representaciones visuales con el espacio del LM. El conjunto suma unos 1.920M de parámetros: 1.730M del LM, 164M del codificador visual y 25M del proyector. La ventana de contexto de 128.000 tokens es compartida entre todas las modalidades de entrada y la salida generada, de modo que cada imagen o fotograma de vídeo consume parte de ese presupuesto. El procesador de vídeo upstream muestrea por defecto dos fotogramas por segundo.

Esta versión comunitaria aplica cambios Abliterix sobre las proyecciones de atención, una técnica de edición de pesos orientada a atenuar la dirección de rechazo en el modelo. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Comprensión de imagen y vídeo con salida en texto (pipeline image-text-to-text).
- Lectura de documentos, gráficos y capturas de interfaz de aplicaciones.
- Localización de objetos y descripción de posiciones relativas entre ellos.
- Procesamiento de vídeo con muestreo de dos fotogramas por segundo por defecto (requiere procesador y runtime compatibles).
- Conversación multi-turno con ventana de contexto de 128.000 tokens compartida entre modalidades.
- Soporte multilingüe: el modelo upstream declara 16 idiomas; este repositorio etiqueta inglés y chino.
- Comportamiento de rechazo atenuado respecto al modelo base debido a los cambios Abliterix.
- No se documenta en la información disponible soporte de tool calling, function calling, modo de razonamiento explícito ni entrada de audio.

## Casos de uso

- Análisis de documentos escaneados en local: el modelo puede extraer texto y estructura de facturas, formularios o informes en un portátil con GPU modesta, gracias a su tamaño inferior a 2.000M de parámetros y a la cuantización Q4_K_M de 1,377 GiB.
- Accesibilidad para personas con discapacidad visual: descripción de escenas, localización de objetos y lectura de pantallas de aplicaciones en tiempo real sobre dispositivos edge.
- Inspección visual en entornos industriales: detección de posición relativa de componentes y lectura de indicadores o etiquetas en imágenes capturadas por cámaras locales, sin enviar datos a la nube.
- Moderación o análisis de contenido sin filtros restrictivos: el modelo, al tener atenuado el comportamiento de rechazo, puede emplearse en tareas de clasificación de contenido sensible donde el modelo base declinaría responder, siempre bajo responsabilidad del operador.
- Procesamiento de vídeo de vigilancia o monitorización: con muestreo de dos fotogramas por segundo y contexto de 128.000 tokens, permite analizar secuencias cortas y responder preguntas sobre eventos en la escena.
- Asistente de escritorio offline para usuarios en inglés o chino: integración en aplicaciones de escritorio con llama.cpp u Ollama para consultas sobre capturas de pantalla y documentos.
- Prototipado de agentes multimodales en investigación: el tamaño reducido y el formato GGUF facilitan experimentación rápida en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de archivo GGUF):
  - Q4_K_M: ~1,377 GiB de pesos; con overhead de contexto y KV cache, aproximadamente 2-3 GB de VRAM para contextos moderados.
  - Q6_K: ~1,683 GiB de pesos; ~2,5-3,5 GB de VRAM estimada.
  - Q8_0: ~2,072 GiB de pesos; ~3-4 GB de VRAM estimada.
  - F16/BF16: ~3,582 GiB de pesos; ~4,5-6 GB de VRAM estimada.
  - Nota: con contexto de 128.000 tokens la KV cache puede incrementar sustancialmente el consumo; los valores anteriores son estimaciones para contextos reducidos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. En entornos de servidor, A100 o H100 son innecesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer con 4 GB o más de VRAM usando Q4_K_M o Q6_K.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (si admite el modelo), servidores compatibles con GGUF; se requiere runtime que soporte entrada de imagen con el archivo `mmproj` correspondiente. vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF (este) | ~1.920M | 128.000 tokens | Imagen, vídeo, texto | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | ~1.920M | 128.000 tokens | Imagen, vídeo, texto | LFM Open License v1.0 | Pesos originales en Hugging Face |
| Otros modelos visión-lenguaje de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (visión-lenguaje de ~2B parámetros) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Las modificaciones Abliterix sobre las proyecciones de atención pueden alterar el comportamiento de rechazo y las salvaguardas del modelo original; el propio autor recomienda validar el formato exacto en la tarea antes de usarlo.
- El modelo upstream declara 16 idiomas, pero este repositorio solo etiqueta inglés y chino; el rendimiento en otros idiomas no está verificado.
- La ventana de contexto de 128.000 tokens es compartida entre imagen, vídeo, texto y salida; el procesamiento de vídeo con dos fotogramas por segundo consume rápidamente el presupuesto de contexto.
- Riesgo de alucinación inherente a modelos de ~2B parámetros; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- La licencia LFM Open License v1.0 puede imponer restricciones para uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar en producción.
- El repositorio es un archivo de cuantizaciones; descargar el repositorio completo supone 11,7 GB, por lo que se recomienda seleccionar una única cuantización y su `mmproj` correspondiente.
- Para entrada de imagen es obligatorio cargar el archivo `mmproj` del mismo repositorio GGUF; sin él, el modelo no procesa imágenes.
- El soporte de vídeo requiere un procesador y runtime compatibles; no todos los runtimes GGUF lo soportan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Cuantización Q4_K_M: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q4_K_M
- Cuantización Q6_K: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K
- Cuantización Q8_0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0
- Cuantización F16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-F16
- Cuantización BF16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-BF16
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/README_zh-CN.md
- Notas técnicas en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/technical-en.md
- Notas técnicas en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/docs/technical-zh-CN.md
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/main/LICENSE
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/main
