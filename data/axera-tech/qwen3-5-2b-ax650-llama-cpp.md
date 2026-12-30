# AXERA-TECH/Qwen3.5-2B-AX650-llama.cpp

## Resumen

AXERA-TECH/Qwen3.5-2B-AX650-llama.cpp es un paquete de pesos GGUF y binarios preparados por AXERA-TECH para ejecutar el modelo multimodal Qwen3.5-2B (desarrollado por Qwen, el equipo de Alibaba) sobre los accesorios de IA de borde AX650 y AX650N mediante llama.cpp con el backend NPU `ggml-axera`. El paquete incluye dos cuantizaciones del modelo de lenguaje (AutoRound Q4_0 de 1,24 GiB y Q8_0 de 1,93 GiB), el proyector视觉 multimodal en BF16 (640 MiB) y ejecutables ARM64 compilados para la placa.

El modelo base combina atención lineal Gated DeltaNet, atención completa Gated Attention y un codificador visual nativo, con 1.881.825.088 parámetros de pesos completos según los metadatos del Hub. Su relevancia radica en que demuestra una adaptación «day-0» de un modelo de la familia Qwen 3.5 sobre un NPU de borde con ejecución 100 % en NPU y sin retorno a CPU, sirviendo como referencia práctica para despliegues de visión-lenguaje en hardware de bajo consumo.

La ficha se centra en el paquete tal como se distribuye: orientado a inferencia local en placa AX650/AX650N, con contexto de hasta 32.768 tokens en la variante Q4_0 (solo texto y un único usuario), y licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención lineal Gated DeltaNet + atención completa Gated Attention, con codificador visual multimodal nativo |
| Parametros totales | 1.881.825.088 (pesos completos según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32.768 tokens (32K) en Q4_0, solo texto y un único usuario; 8K recomendado en Q8_0 y en modo con visión |
| Tipos de cuantizacion | GGUF AutoRound Q4_0 (int4, 128-group), GGUF Q8_0 (8 bits); proyector visual BF16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-2B) |
| Formato de pesos | GGUF (llama.cpp) más binarios ARM64 precompilados para AX650/AX650N |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención completa Gated Attention, además de un codificador visual nativo para entrada imagen-texto. AXERA-TECH no publica detalles sobre el número de tokens de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO; esa información corresponde a la model card upstream de Qwen y no está disponible en la información proporcionada.

La aportación técnica del paquete de AXERA es la adaptación del backend `ggml-axera` para ejecutar los operadores de llama.cpp íntegramente en el NPU del AX650/AX650N, con compilación previa de grafos y gestión de memoria CMM. Se ofrecen dos variantes de cuantización: AutoRound Q4_0 (reordenación int4 de 128 grupos, orientada a velocidad y menor huella de memoria) y Q8_0 (alta fidelidad numérica). En la variante Q4_0 el autor reporta una divergencia KLD de 0,0459 y un ratio PPL de 1,024 frente a la referencia en precisión completa sobre WikiText-2; en Q8_0, KLD de 0,0011 y ratio PPL de 0,999.

## Capacidades

- Generación de texto y razonamiento conversacional multirrondo con historial largo (hasta 32K en Q4_0, solo texto).
- Comprensión de imagen y texto: descripción de escenas, OCR en escenas reales y respuesta a preguntas sobre imágenes mediante `mmproj-Qwen3.5-2B-BF16.gguf`.
- Reconocimiento óptico de caracteres verificado en placa sobre texto en escena (por ejemplo, letreros en español e inglés).
- Conciliación de contexto extenso con decodificación estable: la degradación de decode de 4K a 32K es del 19,3 % según las mediciones del autor.
- Servicio compatible con la API de OpenAI a través de `llama-server` en el puerto configurado.
- Ejecución en modo línea de comandos (`llama-cli`, `llama-mtmd-cli`) y bancos de pruebas (`llama-bench`, `llama-perplexity`).
- Concurrencia limitada: el script contempla 2 vías en modo solo texto con contexto de 8K.
- Soporte multilingüe limitado a chino e inglés; no se declaran otros idiomas.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Inspección visual en el borde para control de calidad industrial: el modelo procesa una imagen con `--image-max-tokens 768` y devuelve una descripción o una extracción OCR en menos de dos segundos de codificación visual (aproximadamente 1,93 s en caliente sobre AX650N), lo que encaja en líneas de producción con hardware de bajo consumo.
- Lectura de matrículas y señalética en dispositivos de tráfico: la precisión OCR verificada sobre texto en escena permite integrar el modelo en cámaras conectadas a placas AX650N sin servidor central.
- Asistente de accesibilidad para personas con discapacidad visual: se puede ejecutar en un dispositivo portátil con NPU y describir escenas o leer etiquetas en inglés o chino, con contexto de 8K suficiente para mantener una conversación corta.
- Servidor de chat local en la placa: mediante `llama-server` expuesto en la red local con API compatible con OpenAI, se puede atender a un usuario con respuestas de hasta 32K tokens en tareas de resumen de documentos extensos.
- Resumen y extracción de información de documentos largos en modo solo texto: la variante Q4_0 con `-c 32768` mantiene 539 tok/s de prefill y 11,3 tok/s de decode a plena carga, adecuada para lecturas ocasionales de contratos o informes.
- Prototipado de aplicaciones de visión-lenguaje antes de invertir en hardware mayor: el paquete permite validar prompts y flujos con el mismo formato GGUF que se usará en despliegues más grandes, reduciendo la brecha entre desarrollo y producción.
- Monitorización de flotas o equipos remotos con conectividad intermitente: la ejecución completamente local evita el envío de imágenes a la nube y mantiene la privacidad de los datos capturados.
- Pruebas de cuantización y evaluación numérica: las herramientas `llama-perplexity` y `llama-bench` incluidas permiten reproducir las métricas KLD y PPL declaradas y comparar Q4_0 frente a Q8_0 en el propio dispositivo.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en AX650N con la compilación `07e5d5ad6`, en modo de usuario único y ejecución íntegra en NPU. No se reportan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

Rendimiento de la variante AutoRound Q4_0 (hasta 32K de contexto):

| Contexto | Prefill (tok/s) | Decode (tok/s) | Caída de decode frente a 4K |
|---|---:|---:|---:|
| 1.450 tokens | 596 | — | — |
| 4.096 tokens | — | 14,0 | línea base (100 %) |
| 8.064 tokens | — | 13,4 | −4,3 % |
| 12.000 tokens | — | 13,0 | −7,1 % |
| 16.000 tokens | — | 12,7 | −9,3 % |
| 24.000 tokens | — | 12,0 | −14,3 % |
| 32.000 tokens | 539 (90 %+) | 11,3 | −19,3 % |

Rendimiento de la variante Q8_0 (contexto hasta 8K):

| Contexto | Prefill (tok/s) | Decode (tok/s) | Caída |
|---|---:|---:|---:|
| 500 tokens | 743 | 11,0 | línea base |
| 1.450 tokens | 680 | — | — |
| 4.000 tokens | 714 (−3,9 %) | 10,7 | −2,7 % |
| 7.700 tokens | — | 10,5 | −4,5 % |

Precisión numérica sobre WikiText-2 respecto a la referencia en precisión completa:

| Variante | KLD | Ratio PPL |
|---|---:|---:|
| AutoRound Q4_0 | 0,0459 | 1,024× |
| Q8_0 | 0,0011 | 0,999× |

Visión: codificación de una imagen con `--image-max-tokens 768` en aproximadamente 1,93 s en caliente (2,45 s en frío) y generación de texto con Q4_0 a 13,4 tok/s. La decodificación recuerda que superar los 850 tokens visuales incrementa notablemente el tiempo por imagen. También se informa de un tiempo de arranque de 4,38 s con caché de página caliente (4,92 s hasta el primer token) y 8,9 s en frío para Q8_0.

## Requisitos de hardware

- Hardware objetivo: placa AX650 o AX650N con al menos 4 GiB de memoria CMM; el autor recomienda reservar al menos 1,4 GiB de RAM del sistema host (peak observado de 1,25 GiB con modelo y proyector).
- Memoria CMM según configuración: 1.610,5 MiB (Q4_0, 8K, solo texto); 1.927,0 MiB (Q4_0, 32K, solo texto); 2.230,0 MiB (Q4_0 + visión, 8K); 2.137,8 MiB (Q8_0, 8K, solo texto); 2.757,0 MiB (Q8_0 + visión, 8K). El codificador visual ocupa 606 MiB.
- Almacenamiento: aproximadamente 3,9 GiB para la descarga completa; 1,4 a 2,7 GiB si se elige una sola variante con visión.
- No está orientado a GPU de consumo como RTX 4090: los binarios proporcionados son ARM64 para el NPU del AX650/AX650N. Los ficheros GGUF podrían, en teoría, cargarse con llama.cpp estándar, pero no se aportan mediciones de rendimiento en ese escenario.
- Despliegue: `run.sh` con `llama-server` (API compatible OpenAI), `llama-cli` y `llama-mtmd-cli`; scripts `bench.sh` y utilidades `llama-bench` y `llama-perplexity`. No se documenta soporte de vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver la tabla de benchmarks (prefill de 500 a 743 tok/s y decode de 10,5 a 14,0 tok/s según cuantización y profundidad de contexto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3.5-2B-AX650-llama.cpp | 1.881.825.088 | Hasta 32K (Q4_0, solo texto) | Texto + imagen | Apache-2.0 | GGUF y binarios AX650/AX650N en Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible en la información | no disponible en la información | Texto + imagen | Apache-2.0 | Pesos oficiales en Hugging Face |
| Otras variantes GGUF de Qwen3.5-2B | no disponible en la información | no disponible en la información | Texto + imagen | Apache-2.0 | Repositorios comunitarios en Hugging Face |
| Modelos de borde comparables (por ejemplo, familias de 2-3B multimodales para NPU) | no disponible en la información | no disponible en la información | Variable | Variable | no disponible en la información |

No se aportan en la información disponible datos de benchmarks cruzados frente a otros modelos de la misma categoría; la comparativa se limita a parámetros, contexto, licencia y forma de distribución. Para una comparación cuantitativa con el modelo base y otras cuantizaciones habría que recurrir a las fichas oficiales de Qwen.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la información disponible; al tratarse de un modelo entrenado principalmente en chino e inglés, el comportamiento puede degradarse en otros idiomas.
- Alucinaciones: el modelo puede generar descripciones o lecturas incorrectas de imágenes, como es habitual en modelos de visión-lenguaje; en aplicaciones críticas conviene validar las salidas con comprobaciones cruzadas.
- Idiomas: solo chino e inglés. El reconocimiento visual de texto en otros alfabetos o idiomas no está garantizado.
- Licencia: Apache-2.0 heredada del modelo base. Conviene revisar las condiciones de la model card de Qwen/Qwen3.5-2B para uso comercial, ya que la información disponible no detalla restricciones adicionales.
- Limitaciones de contexto: el contexto máximo de 32K solo aplica a la variante Q4_0 y en modo texto con un único usuario; con visión o Q8_0 se recomienda mantenerse en 8K. Para imágenes, superar 850 tokens visuales penaliza el tiempo por imagen; el script fija 768 por defecto y el servidor rechaza con HTTP 400 las imágenes que superen 128 grupos de patch (4.096 píxeles por lado).
- Cifras de rendimiento reproducidas por el autor en una configuración concreta (build `07e5d5ad6`, placa AX650N); pueden variar según la versión del sistema y la carga de fondo.
- La ejecución 100 % en NPU es una característica destacada por el autor, pero sus resultados no han sido verificados de forma independiente en la información proporcionada.
- El proyecto incluye binarios precompilados; conviene revisar su origen y reproducibilidad antes de desplegarlos en producción.
- No se documentan herramientas de seguridad, filtros de contenido ni modo de razonamiento extendido; en aplicaciones expuestas al público habrá que añadir capas externas.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-2B-AX650-llama.cpp
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper, blog, repositorio de código y demos: no disponible en la información proporcionada.
