# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-FLARE

## Resumen
Este modelo es una cuantizacion FITQ 2.0 a 2.5 bits por peso (bpw) del checkpoint `google/gemma-4-12B-it`, distribuida por el usuario `abliter8-ai` dentro de la coleccion FITQ2 Gemma 4. El modelo base es un modelo multimodal de Google de 11,96 mil millones de parametros que acepta texto, imagenes y audio como entrada, con una ventana de contexto de 262.144 tokens. La cuantizacion reduce el peso descargable a 6,82 GiB, lo que permite ejecutar un modelo de este tamano en GPU de consumo con 16 GB de VRAM.

El repositorio concreto que nos ocupa no es solo una copia de pesos: es un kit de integracion (nombre en clave FLARE o Hyperflare) que incluye los fragmentos safetensors de FITQ 2.0, bibliotecas de kernels CUDA precompiladas (universales y ARM64) y parches de cargador para funcionar en arquitecturas NVIDIA Blackwell (SM120 y SM121a). Es relevante ahora porque demuestra una via practica de compresion extrema (trellis quantization) con aceleracion por kernels especificos, aunque a costa de una degradacion notable de calidad frente a cuantizaciones mas altas como 4.5 bpw.

Conviene subrayar que la model card del propio autor recomienda, para tareas sensibles a la precision, la variante de 4.5 bpw (`Gemma-4-12B-it-FITQ2-4.5bpw`, con KLD 0.0703) en lugar de esta de 2.5 bpw, que presenta un KLD de 0.6411. La model card tambien indica que no hay ejecuciones registradas en su registro para este repositorio concreto, por lo que las cifras son heredadas de una revision anterior y deben tratarse como orientativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified); modelo base Gemma 4 12B de Google |
| Parametros totales | 11,96 mil millones en el modelo base; 2.622.094.384 en los metadatos de pesos del Hub de esta cuantizacion |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | FITQ 2.0 a 2,5 bpw con asignacion trellis (328 matrices); codigos fitq_fq2 (184), fitq_q2k3p5 (46), fitq_fq3 (44) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con enlace de licencia a Google Gemma 4) |
| Formato de pesos | safetensors (shards FITQ 2.0) + bibliotecas CUDA `.so` + parches de cargador |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal de Google (identificado en los metadatos como `gemma4_unified`) con 11,96 mil millones de parametros, que procesa entradas de texto, imagen y audio. No se han proporcionado detalles sobre la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas como RLHF o DPO para el checkpoint `-it`. Tampoco se documentan innovaciones especificas de arquitectura interna mas alla de la declaracion de pipeline `image-text-to-text` y la naturaleza multimodal.

La innovacion tecnica destacable reside en la capa de cuantizacion. FITQ (Fewest-Instruction Trellis Quantisation) es un formato y cuantizador abierto desarrollado por Morrowmake (especificacion del formato bajo CC BY 4.0 y cuantizador bajo Apache-2.0). Utiliza codificacion trellis en lugar del redondeo peso a peso de los cuantizadores clasicos, asignando codigos de forma conjunta sobre bloques de matrices. El kit FLARE en concreto anade bibliotecas CUDA optimizadas (opt2) para las arquitecturas SM120/SM121a de NVIDIA Blackwell, con comprobaciones de paridad en proyecciones SM120, `1.283,0 GB/s` de ancho de banda efectivo en RTX 5070 Ti y `495,9 GB/s` en DGX Spark GB10 con cero derrames (spills) de registros. El repositorio no es un archivo `.flare` autonomo, sino un paquete con pesos, binarios CUDA y parches.

## Capacidades
- Generacion de texto en modalidad conversacional (pipeline `image-text-to-text`).
- Comprension de imagenes como entrada multimodal (image-text-to-text).
- Comprension de audio como entrada, segun la model card del modelo base.
- Ventana de contexto larga: 262.144 tokens, adecuada para documentos extensos o conversaciones multi-turno prolongadas.
- Razonamiento y respuesta a instrucciones, al ser un checkpoint `-it` (instruction-tuned) no abliterado.
- Agentes potenciales: la model card remite a un archivo `AGENTS.md` antes de la configuracion, lo que sugiere soporte de uso como agente, aunque no se detallan capacidades concretas de tool calling o function calling.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No consta soporte de etiquetas think ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens, manteniendo el historial de interacciones sin truncar y procesando imagenes aportadas por el usuario (capturas, facturas, fotos de producto).
- Analisis de documentos extensos con imagenes: informes financieros, contratos o articulos tecnicos de cientos de paginas, con extraccion combinada de texto e imagenes en una sola pasada de ventana de contexto.
- Despliegue en GPU de consumo con 16 GB de VRAM: al ocupar 6,82 GiB en descarga, cabe en tarjetas como RTX 5070 Ti o RTX 5060 Ti, permitiendo inferencia local de un modelo multimodal de 12B en equipos de desarrollo o estaciones de trabajo modestas.
- Prototipado rapido de asistentes multimodales: investigadores que quieran iterar sobre pipelines texto+imagen+audio sin presupuesto para GPUs de datacenter, usando el kit Hyperflare en Blackwell.
- Generacion de codigo de baja latencia en entornos educativos o de pruebas: la model card reporta velocidades de decodificacion de 91,0 tok/s en prosa y 112,1 tok/s en codigo en RTX 5070 Ti, lo que lo hace viable para asistencia interactiva de codigo.
- Benchmarking y comparacion de tecnicas de cuantizacion: el modelo sirve como punto de referencia extremo (2.5 bpw, KLD 0.6411) frente a variantes superiores (4.5 bpw, KLD 0.0703), util para investigar el compromiso entre velocidad, memoria y calidad.
- Despliegue en DGX Spark (GB10 SM121a): el kit incluye el kernel `aarch64_sm121a_opt.so` verificado, permitiendo inferencia en plataformas ARM64 con Blackwell.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados por la model card son metricas de cuantizacion y velocidad:

| Metrica | Valor |
|---|---|
| Perplejidad (PPL) | 25,6430 frente a referencia BF16 de 20,8800 |
| KLD media | 0,6411 |
| KLD mediana | 0,3382 |
| KLD p90 | 1,5514 |
| Decodificacion RTX 5070 Ti (prosa / codigo) | 91,0 / 112,1 tok/s |
| Decodificacion RTX 5060 Ti (prosa / codigo) | 54,9 / 67,7 tok/s |
| Ancho de banda opt2 RTX 5070 Ti | 1.283,0 GB/s |
| Ancho de banda opt2 RTX 5060 Ti | 696,9 GB/s |
| Ancho de banda DGX Spark GB10 | 495,9 GB/s |
| Ancho de banda RTX 3090 | 678,1 GB/s |

La model card tambien reporta resultados de evaluacion para el modelo base estandar (no abliterado): LCB 2/10, MATH 3/10, MMLU 4/10 e IFEval 4/10, con una tasa global del 32,5% (13/40). Advertencia: el autor indica que estas cifras se arrastran de una revision anterior y no estan re-medidas para este repositorio concreto.

## Requisitos de hardware
- VRAM estimada para inferencia: 6,82 GiB de pesos descargables, mas la cache de contexto (que a 262.144 tokens puede ser considerable) y los buffers de trabajo del motor. La propia model card advierte que el tamano de descarga no es el requisito de memoria.
- GPU recomendadas: NVIDIA Blackwell (SM120: RTX 5070 Ti, RTX 5060 Ti; SM121a: DGX Spark GB10), NVIDIA RTX 3090 (SM86) con kernel universal. Para AMD Strix Halo, la model card sugiere usar las variantes `.faf` o `-STRATA` (sibling), ya que FLARE solo incluye kernels CUDA.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas en la familia SM120 como la RTX 5070 Ti y la RTX 5060 Ti; tambien en RTX 3090 con el kernel universal.
- Opciones de despliegue: motor Hyperflare / b12x con los `.so` precompilados incluidos en el repositorio y parches de cargador. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: decodificacion de 91,0 tok/s (prosa) y 112,1 tok/s (codigo) en RTX 5070 Ti; 54,9 y 67,7 tok/s en RTX 5060 Ti. No se proporcionan cifras de latencia por token ni throughput de prefill.

## Comparativa con modelos similares

| Modelo | Tamano / bpw | Contexto | Calidad (KLD) | Velocidad aprox. | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-2.5bpw-FLARE (este) | 12B / 2,5 bpw | 262.144 | 0,6411 mean KLD | 91-112 tok/s (RTX 5070 Ti) | Apache-2.0 | Hugging Face, 159 descargas |
| Gemma-4-12B-it-FITQ2-4.5bpw | 12B / 4,5 bpw | 262.144 | 0,0703 mean KLD | 80,0% (tasa) | Apache-2.0 | Hugging Face |
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 12B / 4,5 bpw | 262.144 | 82,5% (tasa) | No disponible | Apache-2.0 | Hugging Face |
| google/gemma-4-12B-it (referencia BF16) | 11,96B / 16 bits | 262.144 | 20,8800 PPL (referencia) | No disponible | Licencia Gemma 4 | Hugging Face |

La comparativa muestra el compromiso clasico de cuantizacion: esta variante de 2.5 bpw ofrece mayor velocidad de decodificacion y menor huella de memoria, pero con un KLD casi diez veces mayor que la variante de 4.5 bpw (0,6411 frente a 0,0703). El propio autor recomienda la variante de 4.5 bpw cuando haya capacidad de unos 8,6 GiB de VRAM.

## Limitaciones y advertencias
- Riesgo de alucinacion elevado: la cuantizacion a 2,5 bpw (KLD 0.6411, p90 1.5514) degrada significativamente la fidelidad respecto al modelo original; no es adecuada para tareas criticas de precision.
- El modelo base es el estandar (no abliterado) de Gemma 4 12B-it, por lo que puede heredar los sesgos y comportamientos de seguridad del modelo original.
- La model card indica que no hay ninguna ejecucion registrada en su registro para este repositorio concreto; las cifras se heredan de una revision anterior.
- La licencia declarada es Apache-2.0, pero la model card enlaza a la licencia de Google Gemma 4 (`license_link`), por lo que conviene verificar los terminos reales de uso comercial del modelo base antes de produccion.
- Compatibilidad limitada: los kernels incluidos son especificos para NVIDIA Blackwell (SM120/SM121a) y CUDA; en AMD Strix Halo hay que recurrir a variantes hermanas (`.faf`, `-STRATA`).
- La memoria real en inferencia supera los 6,82 GiB de descarga por la cache de contexto (262.144 tokens) y los buffers del motor.
- Idiomas soportados no disponibles en la informacion proporcionada.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-FLARE
- Revision de archivos: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-FLARE/tree/acf175261809dde60b7ede9fa66ee55bd5fd71f5
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it
- Variante de 4.5 bpw recomendada: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Variante Heretic 4.5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Coleccion FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Repositorio del cuantizador FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Imagen de portada: https://artifacts.abliter8.ai/a8-github/fitq2-card-gemma4.png
