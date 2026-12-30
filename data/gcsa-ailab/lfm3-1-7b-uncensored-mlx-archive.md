# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive

## Resumen

LFM3-1.7B-Uncensored-MLX-Archive es un derivado comunitario del modelo LiquidAI/LFM3-1.7B de Liquid AI, publicado por GCSA-AiLab en formato MLX (el framework de Apple para inferencia en silicio de la compañía) y empaquetado como archivo con cuatro cuantizaciones seleccionables (4, 6, 8 bits y BF16). La modificación respecto al original consiste en la aplicación de cambios de tipo "abliterix" sobre las proyecciones de atención, una técnica que reduce o elimina el comportamiento de rechazo aprendido durante el alineamiento.

El modelo subyacente es un transformer híbrido de 1,73B parámetros con 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global, con una ventana de contexto declarada de 262.144 tokens. Su relevancia radica en dos factores: el despliegue en Apple Silicon mediante MLX (un nicho con opciones limitadas para modelos de este tipo) y la eliminación de filtros de seguridad como caso de estudio de las técnicas de abliteración en modelos pequeños.

Es importante señalar que el repositorio es un archivo de colección de 7,7 GB que contiene las cuatro variantes; el autor recomienda descargar una sola cuantización concreta. La licencia heredada del modelo original es LFM Open License v1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (convolución corta con compuerta + atención de ventana deslizante + atención global) |
| Parámetros totales | 1,73B (1.730 millones), 24 capas |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantización | 4-bit, 6-bit, 8-bit, BF16 (formatos MLX) |
| Idiomas soportados | El modelo base declara 16 idiomas; el repo lista zh y en |
| Licencia | lfm-open-license-v1.0 (licencia "other") |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de Liquid AI presenta una arquitectura híbrida no convencional: de sus 24 capas, 13 son convoluciones cortas con compuerta (una alternativa computacionalmente barata a la atención para modelar dependencias locales), 5 son capas de atención de ventana deslizante (parcial) y 6 son capas de atención global completa. Este reparto busca reducir el coste cuadrático de la atención en secuencias largas manteniendo capacidad de modelado global, lo que explica la ventana declarada de 262.144 tokens en un modelo de solo 1,73B parámetros.

El entrenamiento del modelo original, según la model card, incluye ajuste específico para uso de herramientas (tool use) y salida estructurada, con capacidad de extraer campos de conversaciones y generar argumentos conformes a definiciones de funciones. Liquid AI menciona también que el modelo puede afinarse sobre datos de dominio para terminología y formatos específicos. La información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO y fase de alineamiento del modelo base no está disponible en los datos proporcionados. La única modificación documentada en este derivado es la aplicación de "Abliterix changes to attention projections", sin más detalle técnico sobre la metodología.

## Capacidades

- Generación de texto conversacional en inglés y chino (el base declara 16 idiomas, pero el repo solo lista zh y en).
- Tool calling y function calling: generación de argumentos que cumplen una definición de función.
- Salida estructurada y extracción de campos a partir de conversaciones.
- Uso en agentes locales y aplicaciones especializadas, según la declaración de Liquid AI.
- Ajuste fino sobre datos de dominio para terminología y formatos propios.
- Procesamiento de contexto largo (hasta 256K tokens declarados), sujeto a memoria y runtime.
- Inferencia optimizada para Apple Silicon mediante MLX en cuantizaciones de 4, 6 y 8 bits.
- Nota: la abliteración reduce el comportamiento de rechazo; la model card advierte de que esto puede afectar a las salvaguardas y requiere validación por tarea.

## Casos de uso

- Investigación sobre abliteración: comparar las respuestas del modelo original frente a las del derivado en el mismo conjunto de prompts permite evaluar el impacto real de la modificación sobre proyecciones de atención, útil para estudiar técnicas de eliminación de rechazo en modelos pequeños.
- Agentes locales en macOS: el formato MLX y las cuantizaciones de 4 y 8 bits hacen viable ejecutar un modelo con tool calling y salida estructurada en Mac con Apple Silicon, sirviendo como agente de escritorio que llama a APIs locales sin depender de la nube.
- Extracción de campos de conversaciones: el entrenamiento del base para tool use y salida estructurada permite usarlo en pipelines que convierten diálogos en registros JSON (por ejemplo, extracción de datos de pedidos o incidencias) en entornos controlados de pruebas.
- Prototipado de aplicaciones multilingües zh/en: la ventana de 256K tokens permite alimentar documentos largos o conversaciones extensas en chino o inglés para prototipar asistentes de consulta documental antes de pasar a un modelo mayor.
- Experimentación académica en entornos controlados: la model card recomienda uso de investigación y pruebas; puede servir en laboratorios para estudiar comportamiento de modelos pequeños híbridos (convolución + atención) sin los filtros estándar.
- Comparativas de cuantización MLX: al ofrecer 4, 6, 8 bits y BF16 de un mismo modelo, permite medir degradación de calidad frente a latencia y tamaño en macOS, útil para calibrar la elección de cuantización en otros modelos del mismo formato.
- Simulación de pruebas adversariales: investigadores de seguridad pueden usar la versión sin filtros como referencia en estudios de contenido sensible, siempre que la generación y revisión se realicen en un marco ético y legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repo no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, ni para el modelo base ni para el derivado.

## Requisitos de hardware

- Plataforma objetivo: MLX, orientado a Apple Silicon (macOS). No hay indicación de soporte para CUDA en estos archivos.
- VRAM/memoria unificada estimada según cuantización típica para 1,73B parámetros (estimación orientativa, no aportada por la model card): 4-bit en torno a 1,2-1,5 GB, 8-bit en torno a 2-2,5 GB y BF16 en torno a 3,5-4 GB, más overhead de KV cache según longitud de contexto.
- Contexto: con 256K tokens el KV cache puede superar ampliamente el peso del modelo; para ventanas largas se requiere memoria unificada considerable (Mac de 16 GB o más, mayor aún con contexto muy extendido).
- Cabe en hardware consumer Apple Silicon (Mac mini, MacBook Air/Pro con M-series); no aplica a GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: MLX (mlx_lm y derivados); no se indica soporte de vLLM, llama.cpp, Ollama o TGI para estos archivos concretos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX-Archive (este) | 1,73B | 262.144 tokens | LFM Open License v1.0 | MLX (4/6/8-bit, BF16) | Derivado abliterado, solo zh/en listados |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262.144 tokens | LFM Open License v1.0 | Safetensors/Liquid | Modelo original con salvaguardas intactas |
| Versiones MLX 4bit/6bit/8bit/BF16 de GCSA-AiLab | 1,73B | igual | igual | MLX | Variantes individuales del mismo archivo de colección |

No hay datos de benchmarks ni de otros modelos comparables en la información proporcionada para una comparación más amplia.

## Limitaciones y advertencias

- Seguridad reducida: la model card advierte de que el filtrado de seguridad se ha reducido significativamente y el modelo puede generar contenido sensible, controvertido o inapropiado; recomienda revisión manual y monitorización en tiempo real.
- No apto para todos los públicos: la propia model card lo desaconseja para entornos públicos, menores o aplicaciones de alta seguridad.
- Sin garantías de seguridad por defecto: el autor declara no haber realizado optimización de seguridad rigorosa y se desresponsabiliza del uso.
- Riesgo de alucinación: inherente a un modelo de 1,73B parámetros; no hay datos de evaluación que lo cuantifiquen.
- Idiomas: aunque el base declara 16 idiomas, el repo solo lista chino e inglés; el rendimiento en español no está documentado.
- Licencia: LFM Open License v1.0 debe revisarse para uso comercial; la model card recomienda limitar su uso a investigación y pruebas y evitar producción o aplicaciones comerciales públicas.
- Formato MLX: no es portable directamente a CUDA/vLLM sin conversión, lo que restringe el despliegue en Linux/NVIDIA.
- Archivo de 7,7 GB: descargar el repo completo duplica cuantizaciones; debe seleccionarse una sola variante.
- Responsabilidad legal y ética: los usuarios son responsables del cumplimiento normativo y de las consecuencias del contenido generado.
- Validación pendiente: la propia tarjeta pide validar el formato exacto por tarea antes del uso; no hay benchmarks que respalden las capacidades declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive
- Variante MLX 4-bit: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit
- Variante MLX BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración oficial del base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/en.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/README_zh-CN.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/README_zh-Hant.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/pt.md
- Notas técnicas en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/technical-en.md
- Notas técnicas en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/technical-zh-CN.md
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/tree/main
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/LICENSE
