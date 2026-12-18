# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit

## Resumen

LFM3-VL-2B-Uncensored-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario GCSA-AiLab. Se trata de un modelo de vision-lenguaje (image-text-to-text) de aproximadamente 1,92 mil millones de parametros que combina un modelo de lenguaje LFM3 de 1,73B con un codificador visual de 164M y un proyector de 25M. La variante "Uncensored" aplica tecnicas de abliteracion para reducir las tasas de rechazo del modelo base, manteniendo el comportamiento general segun las metricas publicadas.

El modelo esta disenado para inferencia en dispositivo (edge), y esta version concreta esta optimizada para el framework MLX de Apple, lo que permite ejecutarlo en hardware Apple Silicon con un consumo de memoria reducido gracias a la cuantizacion de 4 bits. Su ventana de contexto de 128.000 tokens compartida entre imagenes, fotogramas de video, texto y salida lo hace adecuado para tareas de comprension visual con contexto extenso, como analisis de documentos, graficos o capturas de pantalla.

La relevancia actual de esta ficha reside en que ofrece una alternativa ligera y ejecutable localmente para tareas de vision-lenguaje, con soporte multilingue declarado en ingles y chino, y con una licencia LFM Open License v1.0 que impone condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal vision-lenguaje (LFM3 + codificador visual + proyector) |
| Parametros totales | Aproximadamente 1,92B (1,73B LM + 164M vision encoder + 25M projector) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (compartidos entre imagenes, video, texto y salida) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Safetensors (MLX, 4-bit) |
| Tamano del repo | 1,4 GB (pesos ~1,276 GiB) |
| Libreria | MLX |
| Pipeline | image-text-to-text |
| Modelo base | LiquidAI/LFM3-VL-2B |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B combina un modelo de lenguaje LFM3 de 1,73B de parametros con un codificador visual propio de 164M y un proyector de 25M que alinea las representaciones visuales con el espacio del modelo de lenguaje. La arquitectura exacta del LM (transformer denso, SSM o hibrido) no se detalla en la informacion disponible, aunque la familia LFM de Liquid AI se caracteriza por arquitecturas hibridas eficientes para edge. El procesador de video muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La variante Uncensored se obtiene mediante abliteracion (eliminacion de direcciones de rechazo en el espacio de activaciones) aplicada sobre el checkpoint BF16 de origen. Segun la documentacion, en una muestra estratificada de 100 prompts StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estricto fueron del 4% y el 8% respectivamente, con respuestas sustantivas con advertencias del 38% y 56%. La divergencia KL media entre el modelo base y el modificado en 100 prompts benignos fue de 0,0426511, medida sobre distribuciones de siguiente token a una posicion por prompt.

## Capacidades

- Generacion de texto a partir de imagenes, video y texto (image-text-to-text).
- Comprension de documentos, graficos y capturas de pantalla de aplicaciones.
- Localizacion de objetos y descripcion de posiciones relativas entre ellos.
- Procesamiento de video con muestreo de dos fotogramas por segundo por defecto.
- Ventana de contexto de 128.000 tokens compartida entre modalidades.
- Soporte multilingue en ingles y chino.
- Conversacion multi-turno (tag conversational).
- Capacidad de respuesta sin rechazos estrictos en la mayoria de prompts sensibles (segun evaluacion del autor).
- No se menciona soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- **Analisis de graficos y documentos financieros**: el modelo puede leer graficos de barras, lineas o tablas y extraer valores concretos con sus unidades, como se muestra en el ejemplo de la model card (consumo electrico mensual). Su contexto de 128K permite procesar documentos extensos con multiples figuras.
- **Comprension de capturas de pantalla de aplicaciones**: util para automatizacion de pruebas de UI, accesibilidad o generacion de documentacion a partir de capturas, ya que el modelo describe la interfaz y localiza elementos.
- **Procesamiento de video en edge**: con muestreo de 2 fps y cuantizacion 4-bit, puede ejecutarse en Apple Silicon para tareas de vigilancia, analisis de contenido o resumen de video sin depender de la nube.
- **Asistencia a personas con discapacidad visual**: descripcion de escenas, localizacion de objetos y lectura de texto en imagenes, ejecutandose localmente en un portatil Mac con MLX.
- **Moderacion de contenido con menor tasa de rechazo**: la variante Uncensored reduce los rechazos estrictos al 4-8% en benchmarks de seguridad, lo que puede ser util en pipelines de analisis de contenido donde se requiere evaluar material sensible sin bloqueos excesivos.
- **Generacion de descripciones de productos a partir de imagenes**: para catalogos de e-commerce en ingles o chino, con la ventaja de ejecucion local y bajo coste.
- **Analisis de documentos tecnicos con diagramas**: extraccion de informacion de planos, esquemas o diagramas de flujo, aprovechando el contexto largo para incluir varias paginas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion proporcionados son las tasas de rechazo y la divergencia KL descritas en la seccion de arquitectura, que miden comportamiento de seguridad y fidelidad al modelo base, no capacidad de tarea.

## Requisitos de hardware

- **VRAM estimada**: el repo ocupa aproximadamente 1,276 GiB en disco para los pesos 4-bit. El uso de memoria en inferencia depende del runtime y de la longitud de contexto; con contexto corto deberia situarse en torno a 1,5-2,5 GB, y crecer con el contexto y los fotogramas de video procesados.
- **GPU recomendadas**: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX. No es compatible directamente con CUDA sin conversion de formato.
- **Cabe en consumer GPU**: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada. En GPUs NVIDIA no es ejecutable con MLX; requeriria conversion a otro formato (no disponible en este repo).
- **Opciones de despliegue**: MLX-VLM con soporte para LFM3-VL, cargando la carpeta que contiene `config.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-MLX-4bit | ~1,92B | 128K | en, zh | LFM Open License v1.0 | MLX 4-bit |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | 128K | en, zh | LFM Open License v1.0 | BF16 (safetensors) |
| Otros modelos VL de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico comparable directo documentado es el modelo base LiquidAI/LFM3-VL-2B, del que esta variante difiere por la cuantizacion 4-bit MLX y la abliteracion.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos especificos, pero al derivar de un modelo base entrenado en ingles y chino, es probable que presente sesgos culturales y linguisticos de esos datos.
- **Riesgo de alucinacion**: como todo modelo de vision-lenguaje de ~2B, puede inventar detalles en imagenes con texto pequeno o escalas densas; la model card recomienda recortar la region relevante manteniendo leyenda y ejes visibles.
- **Limitaciones de contexto e idioma**: el contexto de 128K es compartido entre imagenes, fotogramas de video, texto y salida, por lo que el numero efectivo de imagenes o fotogramas es limitado. Los idiomas soportados son solo ingles y chino.
- **Restricciones de licencia**: LFM Open License v1.0 impone condiciones para uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar en produccion. Se deben retener avisos de copyright y atribucion al redistribuir.
- **Advertencia de seguridad**: la abliteracion reduce las tasas de rechazo (4% en StrongREJECT, 8% en SimpleSafetyTests), lo que puede debilitar salvaguardas. El autor recomienda revisar la calidad y seguridad de las salidas para la tarea concreta y no usar el modelo para causar dano o infringir la ley.
- **Compatibilidad**: esta variante esta pensada exclusivamente para MLX en Apple Silicon; no es directamente ejecutable en CUDA ni en otros runtimes sin conversion.
- **Evaluacion limitada**: las metricas de rechazo se obtuvieron sobre el checkpoint BF16 de origen, no sobre la variante 4-bit, y no miden exactitud ni completitud de las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit/blob/main/LICENSE
- Documentacion tecnica (evaluacion BF16): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/4e9ff24fec22dcd884882448d968a234c673edb6/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/tree/4e9ff24fec22dcd884882448d968a234c673edb6
