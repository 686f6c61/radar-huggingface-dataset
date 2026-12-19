# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX

## Resumen

LFM3-1.7B-Uncensored-MLX es una derivación comunitaria del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab como archivo de colección en formato MLX. Se trata de un modelo de generación de texto de 1,73B parámetros diseñado por Liquid AI para despliegue en el borde (edge) y aplicaciones de agentes locales, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida.

La modificación principal respecto al modelo base consiste en cambios de tipo Abliterix aplicados a las proyecciones de atención, orientados a reducir el comportamiento de rechazo (refusal) del modelo original. El repositorio se distribuye como archivo público con versiones separadas en 4-bit, 6-bit, 8-bit y BF16, de modo que el usuario descarga únicamente la cuantización que necesita en lugar de la colección completa.

Su relevancia radica en combinar un modelo compacto con arquitectura híbrida (convoluciones cortas con compuerta y atención de ventana deslizante) y un contexto muy amplio para su tamaño, todo ello en un formato optimizado para Apple Silicon (MLX), lo que facilita la inferencia local en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global |
| Parametros totales | 1,73B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | 4-bit, 6-bit, 8-bit y BF16 (versiones MLX independientes) |
| Idiomas soportados | El modelo base declara 16 idiomas (inglés, chino, japonés, entre otros); los metadatos de este repositorio indican zh y en |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | MLX (safetensors); el repositorio ocupa 7,7 GB en total por incluir todas las versiones |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM3-1.7B de Liquid AI: un transformer híbrido de 24 capas que combina 13 capas de convolución corta con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta mezcla reduce el coste computacional de la atención completa mientras mantiene acceso a contexto global en capas seleccionadas, lo que permite sostener una ventana de 262.144 tokens en un modelo de menos de 2B parámetros.

El entrenamiento original de Liquid AI incluyó especialización en uso de herramientas (tool use) y salida estructurada, de forma que el modelo puede extraer campos de conversaciones y generar argumentos conformes a una definición de función. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La derivación de GCSA-AiLab aplica modificaciones Abliterix sobre las proyecciones de atención del modelo base, sin que se documenten en la información disponible los detalles del procedimiento ni los datos adicionales empleados.

## Capacidades

- Generación de texto conversacional en inglés y chino (el modelo base declara soporte para 16 idiomas).
- Tool calling / function calling: el modelo base fue entrenado específicamente para invocar herramientas y generar argumentos compatibles con definiciones de función.
- Salida estructurada: extracción de campos a partir de conversaciones y generación de datos con formato definido.
- Razonamiento multi-paso y flujos de agentes locales, gracias a la ventana de 262.144 tokens.
- Capacidad de fine-tuning sobre datos de dominio para terminología y formatos específicos.
- Comportamiento de rechazo reducido respecto al modelo original (efecto de las modificaciones Abliterix), lo que permite respuestas más directas en dominios restringidos por el modelo base.
- Ejecución local en Apple Silicon mediante MLX.

## Casos de uso

- Agentes locales en macOS: el formato MLX permite ejecutar el modelo en equipos Apple Silicon sin GPU dedicada, gestionando conversaciones multi-turno de hasta 262.144 tokens para asistentes personales con memoria extensa de sesión.
- Extracción de información estructurada de conversaciones: el entrenamiento en tool use y salida estructurada lo hace adecuado para pipelines que convierten transcripciones o chats en campos JSON validados contra un esquema.
- Automatización de llamadas a funciones en aplicaciones de escritorio: integración como motor de decisión para invocar APIs locales mediante function calling con argumentos generados según definición.
- Procesamiento de documentos largos en el borde: la ventana de 256K tokens permite resumir o consultar contratos, informes o expedientes completos en local sin enviar datos a la nube.
- Clasificación y enrutado de consultas en atención al cliente: modelo ligero que decide la intención del usuario y genera la llamada a la herramienta o departamento correspondiente.
- Fine-tuning para dominios con jerga específica: al ser un modelo de 1,73B, es viable ajustarlo en una sola GPU de consumo con datos propios de un sector (legal, sanitario, soporte técnico) para adaptar terminología y formatos.
- Experimentación en investigación sobre alineación y seguridad: la variante "uncensored" sirve para estudiar diferencias de comportamiento en refusal frente al modelo base, siempre dentro de los términos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, cifras orientativas para 1,73B parámetros): aproximadamente 1,2-1,5 GB en 4-bit, 1,8-2,2 GB en 6-bit, 2,3-2,8 GB en 8-bit y 3,5-4 GB en BF16, más el coste de la caché KV para contextos largos.
- GPU recomendadas: el formato MLX está optimizado para Apple Silicon (chips M1, M2, M3 y M4, con especial ventaja en configuraciones con memoria unificada de 8 GB o más). No es el formato nativo para GPU NVIDIA; para estas sería necesario convertir los pesos.
- Cabe en GPU de consumo: sí, en cualquier Apple Silicon con 8 GB o más de memoria unificada en las cuantizaciones de 4 y 6 bits.
- Opciones de despliegue: runtime MLX (mlx-lm) en macOS; para otros entornos habría que convertir los pesos a GGUF (llama.cpp, Ollama) o safetensors estándar (vLLM, TGI), conversión no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX (este) | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | MLX, versiones 4/6/8-bit y BF16 |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | Safetensors originales, sin modificación de refusal |
| Modelos de ~1-2B de uso general (p. ej. familias Qwen o Llama de ese rango) | ~1-3B | Variable, habitualmente 32K-128K | Diversas licencias abiertas | Múltiples formatos (GGUF, safetensors) |

La ventaja diferencial de esta variante frente al modelo base es el comportamiento de rechazo reducido y el empaquetado en MLX con cuantizaciones separadas; frente a otros modelos de tamaño similar, destaca la ventana de 262.144 tokens, poco habitual en el rango de 1-2B parámetros.

## Limitaciones y advertencias

- Las modificaciones Abliterix pueden afectar al comportamiento de rechazo y a las salvaguardas del modelo; la propia model card advierte de validar el formato exacto en la tarea antes de usarlo.
- Riesgo de alucinación inherente a un modelo de 1,73B parámetros, especialmente en tareas de conocimiento factual extenso.
- Los metadatos del repositorio declaran solo zh y en como idiomas, aunque el modelo base declara 16; el soporte real multilingüe no está verificado en esta derivación.
- La licencia lfm-open-license-v1.0 es una licencia "other" con condiciones propias; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El formato MLX limita el despliegue fuera del ecosistema Apple; no hay conversiones oficiales a GGUF u otros formatos en la información disponible.
- El contexto efectivo puede verse reducido según la cuantización, el runtime y la memoria disponible, tal como advierte la model card.
- El repositorio es un archivo de colección de 7,7 GB; descargar el conjunto completo sin seleccionar una versión concreta desperdicia ancho de banda y espacio.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX
- Versión 4-bit: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit
- Versión 6-bit: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit
- Versión 8-bit: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit
- Versión BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Documentación técnica (inglés): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/technical-en.md
- Documentación técnica (chino simplificado): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/technical-zh-CN.md
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/LICENSE
