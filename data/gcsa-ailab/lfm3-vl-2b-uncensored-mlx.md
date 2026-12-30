# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX

## Resumen

LFM3-VL-2B-Uncensored-MLX es una derivación comunitaria del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. Se trata de un modelo de imagen y texto a texto (image-text-to-text) de aproximadamente 1,92 mil millones de parámetros, pensado para inferencia en dispositivos ("edge"), que combina un modelo de lenguaje LFM3 de 1,73B con un codificador visual de 164M y un proyector de 25M. La variante "Uncensored" aplica modificaciones de tipo Abliterix sobre las proyecciones de atención del modelo base, lo que reduce el comportamiento de rechazo (refusal) del modelo original.

El repositorio es un archivo público que agrupa varias cuantizaciones en formato MLX (4bit, 6bit, 8bit y BF16) para ejecución en el ecosistema de Apple Silicon. La ventana de contexto heredada del modelo original es de 128.000 tokens, compartida entre imágenes, fotogramas de vídeo, texto de entrada y salida generada. El modelo base soporta 16 idiomas según la documentación de Liquid AI, aunque la model card de esta derivación declara únicamente inglés y chino.

Su relevancia ahora radica en que permite ejecutar un modelo visión-lenguaje de tamaño reducido, con capacidad de leer documentos, gráficos e interfaces de aplicaciones, en hardware de consumo (Mac con Apple Silicon) y con pesos cuantizados de bajo bit-depth. No obstante, las advertencias del autor son explícitas: la reducción del filtrado de seguridad implica riesgos de contenido sensible y el uso previsto es experimental o de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (modelo multimodal: LLM LFM3 + codificador visual + proyector) |
| Parametros totales | ~1,92B (1,73B lenguaje + 164M vision + 25M proyector) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 128.000 tokens (compartida entre imagen, video, texto y salida) |
| Tipos de cuantizacion | 4bit, 6bit, 8bit, BF16 (formato MLX) |
| Idiomas soportados | en, zh (segun la model card de esta derivacion; el modelo base declara 16 idiomas) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina el modelo de lenguaje LFM3 (1,73B parámetros) con un codificador visual propio de Liquid AI (164M) y un proyector (25M) que conecta ambos dominios. La información disponible no especifica si el LLM subyacente es un transformer clásico u otra variante (SSM, híbrida), por lo que la arquitectura interna del bloque de lenguaje no puede detallarse con los datos proporcionados. El pipeline declarado es image-text-to-text, con soporte de entrada de texto, imagen y vídeo.

El proceso de entrenamiento del modelo base no está descrito en la información disponible (no consta número de tokens, composición del dataset ni uso de RLHF/DPO). La innovación distintiva de esta derivación es la aplicación de cambios Abliterix sobre las proyecciones de atención, orientados a modificar el comportamiento de rechazo. El repositorio funciona como archivo con múltiples cuantizaciones MLX; no se aportan detalles sobre el procedimiento de cuantización ni sobre calibración.

## Capacidades

- Comprensión de imagen y texto con salida en texto (image-text-to-text).
- Lectura de documentos y comprensión de gráficos y tablas, según la descripción del modelo base.
- Interpretación de capturas de interfaz de aplicaciones ("app screens").
- Localización de objetos en imagen y descripción de posiciones relativas.
- Procesamiento de vídeo (con procesador y runtime compatibles; el procesador oficial muestrea dos fotogramas por segundo por defecto).
- Conversación multi-turno ("conversational" en los tags).
- Capacidades multilingües limitadas según la model card: inglés y chino (el modelo base declara 16 idiomas).
- Comportamiento de rechazo reducido por las modificaciones Abliterix.
- No consta en la información disponible soporte de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de seguridad y robustez de modelos visión-lenguaje: el modelo sirve para estudiar el efecto de las técnicas Abliterix en el comportamiento de rechazo, comparando con el modelo base LiquidAI/LFM3-VL-2B en condiciones controladas.
- Investigación sobre modelos "edge" en Apple Silicon: las cuantizaciones MLX 4bit/6bit/8bit permiten probar pipelines multimodales en Macs de consumo sin GPU dedicada, midiendo latencia y consumo de memoria en distintos niveles de cuantización.
- Extracción de información de documentos y gráficos en prototipos: con 128.000 tokens de contexto compartidos, se pueden pasar varias imágenes junto con instrucciones extensas para tareas de lectura y resumen de documentos en entornos de prueba.
- Accesibilidad y descripción de capturas de interfaz: en un prototipo interno, el modelo puede generar descripciones textuales de pantallas de aplicación, útil para validar herramientas de asistencia en entornos de I+D.
- Análisis de fotogramas de vídeo en laboratorio: el procesador de vídeo con muestreo de dos fotogramas por segundo permite experimentar con tareas de descripción temporal o detección de contenido en secuencias cortas, siempre que las prestaciones de memoria lo permitan.
- Comprobación de conformidad multilingüe en inglés y chino: para equipos que desarrollan aplicaciones bilingües en esos dos idiomas, el modelo permite ejecutar pruebas cualitativas de comprensión visual y generación de respuestas en ambos idiomas antes de adoptar una solución en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma exacta; el repositorio completo ocupa 9,2 GB porque agrupa varias cuantizaciones. La model card recomienda descargar una única variante (4bit, 6bit, 8bit o BF16) para reducir el tamaño de descarga y de memoria.
- Orientación del modelo: ejecución en Apple Silicon mediante MLX. No consta compatibilidad con GPUs NVIDIA/AMD en esta información.
- GPU recomendadas: no disponible. Al ser un formato MLX orientado a Apple Silicon, las GPU de referencia serían las integradas en Macs con chip M (series M1/M2/M3/M4), pero la información no especifica modelos concretos.
- ¿Cabe en GPU de consumo? El tamaño (~1,92B parámetros) sugiere que sí es viable en hardware consumer, pero la información no aporta cifras verificadas de memoria; la variante 4bit es la más adecuada por tamaño.
- Opciones de despliegue: MLX (nativo para los pesos de este repo). No consta soporte documentado de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de cuantizaciones | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX | ~1,92B | 128.000 tokens | lfm1.0 | 4bit, 6bit, 8bit, BF16 (MLX) | Derivación comunitaria con modificaciones Abliterix; solo MLX |
| LiquidAI/LFM3-VL-2B | ~1,92B | 128.000 tokens | lfm1.0 | segun el repositorio original (no detallado aqui) | Modelo base oficial; incluye salvaguardas sin modificar |
| Alternativas de otras familias | no disponible | no disponible | no disponible | no disponible | La información proporcionada no incluye modelos comparables de otras familias |

## Limitaciones y advertencias

- **Filtrado de seguridad reducido**: el propio autor advierte de que el modelo puede generar contenido sensible, controvertido o inapropiado, y que no ofrece garantías de seguridad por defecto.
- **No apto para todos los públicos ni para aplicaciones con altos requisitos de seguridad**: se desaconseja su uso en entornos públicos, con menores o en sistemas críticos.
- **Uso recomendado solo para investigación y entornos controlados**: el autor recomienda supervisión y revisión humana de las salidas, y evitar su despliegue directo en producción o en aplicaciones comerciales de cara al público.
- **Idiomas limitados**: esta derivación declara inglés y chino; el modelo base declara 16 idiomas, de modo que el soporte multilingüe puede ser menor que en el original y debe validarse en la tarea concreta.
- **Solo MLX**: los pesos de este repositorio no están en formato estándar para vLLM/llama.cpp/Ollama; la portabilidad a otros runtimes requiere conversión.
- **Contexto compartido**: los 128.000 tokens incluyen imágenes, fotogramas de vídeo, texto y salida generada; los vídeos consumen contexto a razón de dos fotogramas por segundo, lo que reduce la ventana útil para texto en tareas con vídeo.
- **Riesgo de alucinación**: no se documenta un análisis específico; en modelos de este tamaño y con cuantización baja debe asumirse el riesgo habitual y validarse en datos propios.
- **Licencia lfm1.0**: el uso comercial está sujeto a los términos de la LFM Open License v1.0; conviene revisar el archivo LICENSE antes de cualquier despliegue productivo.
- **Exactitud de cuantización**: no se aportan métricas de degradación por cuantización; el formato exacto y el comportamiento deben validarse antes de usar cada variante.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX
- Variante 4bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit
- Variante 6bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit
- Variante 8bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit
- Variante BF16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16
- Archivo (lista de ficheros): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/tree/main
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/docs/en.md
- Notas técnicas en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/docs/technical-en.md
- Notas técnicas en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/docs/technical-zh-CN.md
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/main/LICENSE
