# GCSA-AiLab/LFM3-VL-2B-Uncensored

## Resumen
LFM3-VL-2B-Uncensored es una modificación de comunidad del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. Combina un modelo de lenguaje LFM3 de 1,73B de parámetros con un codificador de visión de 164M y un proyector de 25M, para un total de 1,92B de parámetros, y está orientado a comprender imágenes y vídeo en dispositivo. Acepta texto, imágenes y vídeo (el procesador de vídeo de origen usa 2 fps por defecto) y genera exclusivamente texto.

El cambio principal respecto al original es una alteración de tipo abliteration aplicada a las proyecciones de atención de los componentes de atención para reducir el comportamiento de rechazo (refusal behavior). Esa modificación puede afectar las salvaguardas y el comportamiento de negativa del modelo, por lo que el autor la etiqueta como archivo público y advierte de que debe validarse en la tarea concreta.

Es relevante ahora porque permite ejecutar un modelo multimodal con 128.000 tokens de contexto en hardware de borde o consumo, y porque el repositorio ofrece versiones cuantizadas separadas (INT4, INT8, NVFP4, FP8 y BF16) para no descargar el paquete completo de 13,1 GB. Además, la ventana de contexto es compartida entre imágenes, fotogramas de vídeo, texto y salida generada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 de lenguaje + codificador de vision + proyector (multimodal, imagen-texto a texto) |
| Parametros totales | 1.918.181.888 (aprox. 1,92B): 1,73B de LM, 164M de vision y 25M de proyector |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imagenes, video, texto y salida |
| Tipos de cuantizacion | BF16 (original), INT4, INT8, NVFP4, FP8; formato compressed-tensors |
| Idiomas soportados | en, zh (el modelo original declara 16 idiomas; esta ficha solo confirma en y zh) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors, con variantes compressed-tensors |

## Arquitectura y entrenamiento
La base es LFM3-VL-2B de Liquid AI: un modelo de lenguaje LFM3 (familia Liquid Foundation Models, de arquitectura propia) acoplado a un codificador de visión propietario de 164M de parámetros y un proyector de 25M que alinea las representaciones visuales con el espacio del lenguaje. El procesador de vídeo del modelo de origen muestrea dos fotogramas por segundo por defecto y cada fotograma consume parte de la ventana de contexto de 128.000 tokens.

La variante de GCSA-AiLab aplica cambios de tipo Abliterix (abliteration) sobre las proyecciones de atención del modelo base. No se dispone de detalles sobre el dataset de ajuste, el número de tokens de entrenamiento, la composición de los datos ni sobre técnicas de alineación como RLHF o DPO. El modelo está afiliado al modelo base LiquidAI/LFM3-VL-2B, y las magnitudes de pesos coinciden con él.

## Capacidades
- Generación de texto y razonamiento en inglés y chino.
- Comprensión de imágenes: lectura de documentos, gráficos y pantallas de aplicaciones.
- Localización de objetos y descripción de posiciones relativas.
- Comprensión de vídeo mediante muestreo de fotogramas (2 fps por defecto en el procesador original) combinada con texto y salida dentro de la misma ventana de 128.000 tokens.
- Conversación de múltiples turnos (pipeline image-text-to-text, etiqueta conversational).
- La versión Uncensored reduce el filtrado de seguridad: el autor advierte de que puede generar contenido sensible, controvertido o inapropiado.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso
- Análisis de documentos y facturas en el borde: el modelo lee documentos y gráficos con una ventana de 128.000 tokens; puede procesar lotes de páginas con su texto asociado antes de resumir o extraer campos.
- Accesibilidad en dispositivos móviles: describir escenas y posiciones relativas de objetos apoya aplicaciones de asistencia visual en hardware de consumo, con el codificador de visión de 164M como coste adicional al LM de 1,73B.
- Automatización de soporte técnico con capturas: clasificar pantallas de aplicaciones e incidencias a partir de imágenes y mantener conversaciones multiplo de turno, aunque requiere revisión previa del comportamiento de negativa por la alteración de atención.
- Control de calidad industrial con vídeo de baja cadencia: el muestreo a 2 fps permite revisar procesos con 128.000 tokens de contexto combinando fotogramas y texto; antes hay que validar la versión cuantizada elegida.
- Investigación en seguridad de modelos: como derivado con abliteration, sirve para estudiar diferencias de refusal y salvaguardas frente al modelo original en entornos controlados.
- Prototipado de agentes multimodales en entornos de laboratorio: usar la versión INT4 o INT8 para hacer rápidas pruebas de pipeline imagen-texto a texto en una GPU de consumo, sin depender del paquete completo de 13,1 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en BF16 los 1,92B de parámetros equivalen a unos 3,8 GB solo de pesos; en INT8 baja a unos 1,9 GB y en INT4 a unos 1 GB, sin contar la memoria del contexto de 128.000 tokens y las imágenes o fotogramas procesados.
- GPU recomendadas: no hay datos específicos publicados; el repositorio está etiquetado como edge y las versiones NVFP4/FP8 apuntan a GPUs con aceleración nativa de esos formatos.
- GPU de consumo: con 1,92B de parámetros cabe en tarjetas de consumo con 6-8 GB de VRAM en cuantización INT4/INT8, aunque la ventana de contexto larga en imágenes y vídeo puede aumentar el consumo.
- Despliegue: transformers con las variantes cuantizadas publicadas; el modelo de origen incluye los formatos compressed-tensors. No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored | 1,92B (1,73B LM + 164M visión + 25M proyector) | 128.000 tokens | Texto, imagen, vídeo -> texto | LFM Open License v1.0 | HF, variantes INT4/INT8/NVFP4/FP8/BF16 |
| LiquidAI/LFM3-VL-2B | 1,92B (mismas proporciones) | 128.000 tokens | Texto, imagen, vídeo -> texto | LFM Open License v1.0 | HF, modelo base oficial |
| Otros modelos multimodales de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo con datos completos es el modelo base oficial; las diferencias documentadas son las modificaciones de abliteration en las proyecciones de atención y el comportamiento de refusal, no la arquitectura ni las magnitudes.

## Limitaciones y advertencias
- Filtrado de seguridad reducido: el autor advierte de la posible generación de contenido sensible, controvertido o inapropiado, y recomienda supervisión en tiempo real y revisión manual.
- No apto para todos los públicos: puede ser inapropiado en entornos públicos, para menores o en aplicaciones con requisitos altos de seguridad.
- No incluye garantías de seguridad por defecto; el autor declara no responsabilizarse de las consecuencias de su uso.
- La alteración de atención puede cambiar el comportamiento de respuesta ante peticiones que antes eran rechazadas; conviene validar el formato exacto y el comportamiento en la tarea antes de usarlo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible de forma específica; el modelo base no documenta tasas.
- Idioma y contexto: en la ficha de este derivado solo figuran inglés y chino, mientras que el original declara 16 idiomas; la ventana de 128.000 tokens es compartida entre imágenes, vídeo, texto y salida, por lo que el contexto efectivo se reduce al procesar medios.
- Licencia: LFM Open License v1.0 del modelo de origen; deben revisarse las condiciones de uso comercial aplicadas a los derivados.
- Uso en producción: el autor recomienda uso en investigación o entornos controlados y evitar el despliegue directo en producción o aplicaciones comerciales expuestas al público.
- El repositorio se presenta como archivo público con varias versiones cuantizadas: descargar la versión concreta para evitar el paquete de 13,1 GB.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored
- Archivo y ficheros: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/tree/main
- Versión INT4: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT4
- Versión INT8: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-INT8
- Versión NVFP4: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-NVFP4
- Versión FP8: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-FP8
- Versión BF16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/LICENSE
