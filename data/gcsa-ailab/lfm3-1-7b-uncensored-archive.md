# GCSA-AiLab/LFM3-1.7B-Uncensored-Archive

## Resumen

LFM3-1.7B-Uncensored-Archive es una derivacion comunitaria del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab. Se trata de un modelo de generacion de texto de 1,73 mil millones de parametros disenado originalmente por Liquid AI para agentes locales y aplicaciones especializadas, que esta variante modifica mediante Abliterix para reducir los mecanismos de rechazo en las proyecciones de atencion.

El modelo base emplea una arquitectura hibrida de 24 capas que combina 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida. Liquid AI lo entreno para uso de herramientas y salida estructurada, con soporte de 16 idiomas; esta derivacion declara solo chino e ingles.

Su relevancia actual radica en que el repositorio funciona como archivo publico con cinco versiones cuantizadas independientes (INT4, INT8, NVFP4, FP8 y BF16) orientadas a despliegue en el borde, lo que facilita probar el modelo en hardware modesto. La contrapartida es que la modificacion Abliterix reduce el filtrado de seguridad, por lo que el autor recomienda uso experimental y controlado, no produccion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | INT4, INT8, NVFP4, FP8, BF16 (variantes separadas en el archivo) |
| Idiomas soportados | Chino (zh) e ingles (en) declarados en esta derivacion; el modelo original declara 16 idiomas |
| Licencia | lfm-open-license-v1.0 (campo license: other) |
| Formato de pesos | safetensors; BF16 / compressed-tensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida de LFM3-1.7B: 24 capas que alternan 13 bloques de convolucion corta con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta mezcla reduce el coste computacional frente a un transformer puramente atencional, lo que explica su orientacion a despliegue en el borde. La ventana de contexto alcanza 262.144 tokens compartidos entre entrada y salida.

Liquid AI entreno el modelo base para uso de herramientas y generacion de salida estructurada, con capacidad de extraer campos de conversaciones y producir argumentos ajustados a la definicion de una funcion, ademas de admitir ajuste fino sobre datos de dominio. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO. La innovacion propia de esta derivacion es la modificacion Abliterix sobre las proyecciones de atencion, que altera el comportamiento de rechazo del modelo.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Uso de herramientas y function calling, con generacion de argumentos conformes a la definicion de funciones.
- Salida estructurada y extraccion de campos a partir de conversaciones.
- Razonamiento en varios pasos orientado a agentes locales, segun el diseno del modelo base.
- Ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Comportamiento de rechazo reducido mediante la modificacion Abliterix (capacidad tecnica, no una prestacion de calidad).
- No se documenta soporte de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Agentes locales en el borde: el modelo cabe en GPUs de consumo en cuantizacion INT4 o INT8 y su arquitectura hibrida reduce el coste por token, lo que permite ejecutar agentes sobre dispositivos con recursos limitados.
- Extraccion de campos de conversaciones: el entrenamiento en salida estructurada permite convertir dialogos en registros JSON con campos definidos por esquema.
- Function calling en asistentes internos: genera argumentos con forma valida frente a una definicion de funcion, integrable en flujos de automatizacion.
- Prototipado de pipelines de agentes con contexto largo: la ventana de 256K permite mantener historicos extensos de conversacion o documentos completos en memoria durante pruebas.
- Ajuste fino de dominio en entornos de investigacion: el tamano de 1,73B hace viable el fine-tuning sobre datos propios con formatos y terminologia especificos.
- Evaluacion de robustez y red-teaming: la reduccion del filtrado de seguridad convierte al modelo en una herramienta para estudiar comportamientos de rechazo y riesgos de generacion sensible en entornos controlados.
- Investigacion comparativa de cuantizaciones: al ofrecer cinco formatos (INT4 a BF16), permite medir el impacto de cada cuantizacion en calidad y latencia sobre la misma base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 3,5 GB solo para pesos (1,73B parametros), mas memoria para KV cache y activaciones; en INT8, alrededor de 1,7 GB; en INT4, en torno a 0,9 GB. Estimaciones derivadas del tamano de parametros, no publicadas por el autor.
- Tambien existe una variante NVFP4 y una FP8 orientadas a GPUs con soporte nativo de esos formatos.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM para cuantizaciones bajas; las variantes BF16 y FP8 se benefician de GPUs de datacenter como A100 o H100; en consumo, RTX 4090 y GPUs de gama media son suficientes.
- Cabe en GPU de consumo: si, en cuantizacion INT4 o INT8 dentro de GPUs con 4 a 8 GB de VRAM.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags; el formato safetensors y compressed-tensors encaja con vLLM y TGI en variantes cuantizadas; no se declara GGUF, por lo que llama.cpp y Ollama no tienen soporte directo en esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-Archive (esta ficha) | 1,73B | 262.144 | zh, en | lfm-open-license-v1.0 | Hugging Face, 62 descargas |
| LiquidAI/LFM3-1.7B (modelo base) | 1,73B | 262.144 | 16 | LFM Open License v1.0 | Hugging Face oficial |
| Qwen3-1.7B | 1,7B | no disponible en esta informacion | multilingue | Apache 2.0, segun informacion publica | Hugging Face |
| Gemma 3 1B | 1B | no disponible en esta informacion | multilingue | Gemma Terms of Use | Hugging Face |

La comparativa con modelos de terceros no se ha contrastado con los datos de esta busqueda; los valores de Qwen3 y Gemma 3 se citan como referencia de categoria y deberian verificarse antes de publicar.

## Limitaciones y advertencias

- Riesgo de alucinacion estandar en modelos de 1,7B; el autor no publica evaluaciones de fidelidad.
- La modificacion Abliterix reduce el filtrado de seguridad y puede generar contenido sensible, controvertido o inapropiado; el autor recomienda revision manual y monitorizacion.
- No es adecuado para entornos publicos, usuarios menores de edad ni aplicaciones con requisitos altos de seguridad.
- Solo declara chino e ingles, pese a que el modelo base soporta 16 idiomas; el rendimiento en castellano no esta documentado.
- La licencia lfm-open-license-v1.0 impone condiciones propias que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva estandar.
- El autor recomienda uso en investigacion o entornos controlados, evitando despliegues en produccion o aplicaciones comerciales de cara al publico.
- El repositorio es un archivo de 10,7 GB con cinco variantes; seleccionar una version concreta para evitar descargar el conjunto completo.
- El autor descarga toda responsabilidad sobre las consecuencias de uso del modelo.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia (LICENSE): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/LICENSE
- Variante INT4: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT4
- Variante INT8: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8
- Variante NVFP4: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-NVFP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-FP8
- Variante BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/README_zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/README_zh-Hant.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/pt.md
- Notas tecnicas en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md
- Notas tecnicas en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-zh-CN.md
- Arbol de archivos: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/tree/main
