# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF

## Resumen
LFM3-1.7B-Uncensored-GGUF es una coleccion de pesos cuantizados en formato GGUF derivada del modelo LiquidAI/LFM3-1.7B, un modelo de lenguaje compacto de 1,73 mil millones de parametros disenado por Liquid AI para agentes locales y aplicaciones especializadas. La variante publicada por GCSA-AiLab aplica modificaciones del tipo Abliterix sobre las proyecciones de atencion del modelo base, lo que reduce su comportamiento de rechazo (refusal) y altera sus salvaguardas de seguridad.

El interes de esta publicacion radica en que ofrece un modelo hibrido de convoluciones y atencion con ventana de contexto de hasta 262.144 tokens en un entorno de ejecucion ligero (GGUF), lo que facilita su despliegue en equipos de consumo y en pipelines de inferencia en local. El repositorio funciona como archivo de una coleccion con cinco cuantizaciones independientes (Q4_K_M, Q6_K, Q8_0, F16 y BF16), y esta orientado a experimentos controlados mas que a produccion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1,73B (especificacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida (especificacion del modelo base) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q6_K, Q8_0, F16 y BF16 |
| Idiomas soportados | zh, en (la model card del repositorio indica zh y en; el modelo base declara soporte para 16 idiomas, incluido japones) |
| Licencia | LFM Open License v1.0 (etiquetada como "other" con license_name lfm-open-license-v1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura hibrida de 24 capas que combina 13 capas de convolucion corta con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta mezcla busca obtener la eficiencia de las convoluciones en la captura de patrones locales junto con la capacidad de recuperacion de largo alcance de la atencion, manteniendo un coste computacional bajo para un modelo de 1,73B parametros.

Segun la model card, el modelo base fue entrenado especificamente para uso de herramientas (tool use) y salida estructurada, lo que le permite extraer campos de conversaciones y generar argumentos que se ajustan a la definicion de una funcion. Tambien puede ajustarse con datos de dominio para terminar y formatos especificos. La variante publicada en este repositorio introduce modificaciones Abliterix en las proyecciones de atencion, que segun la documentacion pueden afectar al comportamiento de rechazo y a las salvaguardas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto en chino e ingles (traduccion y generacion multilingue en 16 idiomas segun el modelo base).
- Soporte de tool calling y function calling, con generacion de argumentos conforme a definiciones de funciones.
- Salida estructurada: extraccion de campos a partir de conversaciones y generacion de datos en formatos definidos.
- Uso en agentes locales y razonamiento en varios pasos, segun el objetivo de diseno del modelo base.
- Capacidad de ajuste fino con datos de dominio para terminologia y formatos especificos.
- Ejecucion en entornos de recursos limitados gracias a las cuantizaciones GGUF.
- Comportamiento de rechazo reducido (uncensored) por la modificacion Abliterix.

## Casos de uso
- Agentes locales de automatizacion de escritorio: el modelo cabe en memoria de GPU de consumo y puede gestionar tareas encadenadas con tool calling, lo que permite integrarlo en asistentes que ejecutan acciones sobre el sistema.
- Extraccion de informacion estructurada de conversaciones: gracias al entrenamiento en salida estructurada, puede convertir transcripciones en registros JSON o campos especificos de un formulario definido.
- Generacion de argumentos para llamadas a API: el modelo produce parametros conformes a una definicion de funcion, lo que simplifica la integracion con orquestadores de agentes.
- Prototipado de chatbots en chino e ingles: su soporte de ambos idiomas y su ventana de 256K tokens permiten mantener conversaciones largas sin truncamiento.
- Ajuste fino en dominios especializados: con 1,73B parametros y licencia abierta, es viable entrenar variantes especificas para terminologia medica, legal o tecnica en equipos modestos.
- Investigacion sobre seguridad y comportamiento de rechazo: las modificaciones Abliterix lo convierten en un objeto de estudio para medir cambios en refusal y en la generacion de contenido sensible.
- Procesamiento de documentos largos en local: la ventana de 262.144 tokens posibilita resumir o analizar documentos extensos sin servicios en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,024 GiB con Q4_K_M, 1,330 GiB con Q6_K, 1,719 GiB con Q8_0 y 3,229 GiB con F16 o BF16, segun los tamanos declarados de cada version del repositorio.
- GPU recomendadas: el modelo cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 en cualquiera de cuantizaciones; para maximizar la ventana de contexto de 256K conviene una GPU con 24 GB o mas, como RTX 3090, RTX 4090 o A100/H100.
- Cabe en GPU de consumo: si, en todas las cuantizaciones, especialmente Q4_K_M y Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF) y cualquier runtime compatible con GGUF; el repositorio esta marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF (este modelo) | 1,73B | 262.144 tokens (modelo base) | LFM Open License v1.0 | GGUF en Hugging Face, 1.498 descargas |
| LiquidAI/LFM3-1.7B (modelo base) | 1,73B | 262.144 tokens | LFM Open License v1.0 | Pesos originales en Hugging Face |
| Comunidad GGUF de LFM3 | 1,73B | 262.144 tokens | LFM Open License v1.0 | Varias cuantizaciones de la comunidad |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias
- El filtrado de seguridad esta significativamente reducido: puede generar contenido sensible, controvertido o inadecuado.
- No es adecuado para publico general, entornos publicos, menores ni aplicaciones con requisitos altos de seguridad.
- Riesgo de alucinacion propio de un modelo de 1,73B parametros, especialmente en tareas abiertas de razonamiento.
- La ventana de 262.144 tokens es una especificacion teorica del modelo base; el contexto usable depende del archivo, el runtime y la memoria disponible.
- La licencia LFM Open License v1.0 impone restricciones que deben revisarse antes de cualquier uso comercial; el repositorio no ofrece garantias de seguridad por defecto.
- Se recomienda uso en investigacion, pruebas o entornos controlados, con monitorizacion en tiempo real y revision humana.
- El autor del repositorio (GCSA-AiLab) declara no asumir responsabilidad por las consecuencias derivadas del uso.
- La model card advierte de que las modificaciones Abliterix pueden alterar el comportamiento de rechazo; conviene validar el formato exacto en la tarea objetivo antes de su uso.

## Enlaces
- Repositorio principal: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Version Q4_K_M: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M
- Version Q6_K: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K
- Version Q8_0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0
- Version F16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16
- Version BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Documentacion tecnica en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/docs/technical-en.md
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/main/LICENSE
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/main
