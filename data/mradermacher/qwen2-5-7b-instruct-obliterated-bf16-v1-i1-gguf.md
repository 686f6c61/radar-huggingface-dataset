# mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1, una variante del Qwen2.5-7B-Instruct de Alibaba sometida a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y posteriormente cuantizada por mradermacher. El resultado es un modelo de 7.615.616.512 parametros que conserva la arquitectura transformer decoder-only del original pero con los mecanismos de rechazo atenuados o eliminados.

El modelo base Qwen2.5-7B-Instruct es conocido por su solido rendimiento en razonamiento, generacion de codigo y matematicas, con soporte nativo de tool calling y una ventana de contexto de 32.768 tokens (extensible a 131.072 mediante RoPE scaling). Esta version "obliterated" mantiene esas capacidades tecnicas pero modifica el comportamiento de alineacion, lo que la hace relevante para investigadores que estudian mecanismos de seguridad en LLMs o para casos donde los rechazos del modelo original resultan excesivamente restrictivos.

La publicacion de este repositorio por mradermacher (conocido por su amplio catalogo de cuantizaciones GGUF) facilita el despliegue local del modelo en hardware de consumo mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF. El repositorio incluye cuantizaciones con imatrix (i1) desde IQ1_S hasta Q6_K, ademas de una version estatica en el repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (base Qwen2.5-7B-Instruct; extensible a 131.072 con RoPE scaling) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, ademas de fichero imatrix |
| Idiomas soportados | Ingles (segun model card; el Qwen2.5 base soporta multiples idiomas, pero la model card solo declara en) |
| Licencia | other (remite a la licencia de Qwen2.5-7B-Instruct: Apache 2.0 para modelos de hasta 7B, segun el enlace de licencia del autor) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en BF16 esta en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615.616.512 parametros desarrollado por Alibaba Qwen. Emplea atencion con RoPE, activacion SwiGLU y normalizacion RMSNorm, con un tokenizer BPE que cubre un vocabulario amplio y multilingue. El entrenamiento del modelo original incluyo preentrenamiento sobre un corpus de hasta 18 billones de tokens (segun la documentacion de Qwen2.5) seguido de ajuste supervisado y optimizacion por preferencias (RLHF/DPO) para alineacion conversacional.

Sobre esta base, el autor OBLITERATUS aplico una tecnica de "abliteration": identificar la direccion de rechazo en el espacio de activaciones (tipicamente en las capas medias) y proyectar los pesos para eliminarla, de forma que el modelo deja de producir rechazos ante peticiones que el original declinaria. El resultado se guardo en BF16 y mradermacher lo cuantizo a GGUF usando imatrix (matriz de importancia calculada sobre un corpus de calibracion) para las variantes i1, que suelen ofrecer mejor relacion calidad/tamano que las cuantizaciones estaticas equivalentes. No se dispone de informacion sobre el dataset de calibracion ni sobre el numero exacto de tokens usados en el proceso de abliteration.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de logica y matematicas.
- Generacion y explicacion de codigo en multiples lenguajes de programacion.
- Soporte de tool calling / function calling (capacidad del modelo base Qwen2.5-Instruct).
- Soporte de agentes y razonamiento multi-paso (capacidad del modelo base).
- Capacidades multilingues del Qwen2.5 original (aunque la model card solo declara ingles).
- Comportamiento de rechazo atenuado o eliminado respecto al modelo alineado original, lo que permite respuestas ante peticiones que el modelo base declinaria.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del LLM en dominios sensibles, comparando respuestas con el Qwen2.5-7B-Instruct original.
- Despliegue local en hardware de consumo: las cuantizaciones i1-Q4_K_M (4,8 GB) caben en GPUs con 6-8 GB de VRAM, lo que permite ejecutar un modelo de 7B en portatiles o equipos de gama media mediante llama.cpp u Ollama.
- Generacion de codigo en entornos controlados: el modelo hereda la capacidad de Qwen2.5 para programar y puede integrarse en pipelines de CI/CD o asistentes de IDE, siempre que el caso de uso no requiera las salvaguardas del modelo alineado.
- Procesamiento de documentacion tecnica: con 32.768 tokens de contexto puede resumir y extraer informacion de manuales, articulos o repositorios extensos.
- Experimentacion con tecnicas de cuantizacion: el repositorio ofrece un abanico amplio de cuantizaciones (desde IQ1_S de 2,0 GB hasta Q6_K) que permite medir el impacto de la compresion en la calidad de las respuestas.
- Creacion de personajes o asistentes sin restricciones tematicas: para proyectos de escritura creativa, juegos de rol o simulacion donde el modelo alineado resultaria demasiado restrictivo.
- Evaluacion comparativa de variantes "abliterated": util para investigadores que comparan el rendimiento de modelos con y sin ablacion en benchmarks estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye tablas de evaluacion, y no se dispone de datos propios de las cuantizaciones i1 de este modelo concreto. El modelo base Qwen2.5-7B-Instruct tiene resultados publicos en MMLU, HumanEval, GSM8K y otros benchmarks, pero no se han proporcionado en la informacion de este repositorio y no deben extrapolarse sin verificacion.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada, incluye overhead de contexto):
  - i1-IQ1_S (2,0 GB): ~2,5-3 GB de VRAM.
  - i1-IQ2_M (2,9 GB): ~3,5-4 GB de VRAM.
  - i1-IQ3_M (3,7 GB): ~4,5-5 GB de VRAM.
  - i1-Q4_K_M (4,8 GB): ~5,5-6,5 GB de VRAM.
  - i1-Q5_K_M (5,7 GB): ~6,5-7,5 GB de VRAM.
  - i1-Q6_K (6,6 GB): ~7,5-8,5 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las cuantizaciones mayores; A100 o H100 no son necesarias para un modelo de 7B, pero permiten mayor throughput y contexto completo.
- Cabe en GPU de consumo: si, desde cuantizaciones IQ2/IQ3 en GPUs de 4-6 GB hasta Q6_K en GPUs de 8 GB o mas. Las cuantizaciones IQ1 requieren ~3 GB y son adecuadas para equipos muy limitados, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp, y servidores compatibles con la API de OpenAI (el tag endpoints_compatible sugiere compatibilidad con endpoints estandar). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; para esos runtimes seria necesario usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran de la GPU, la cuantizacion y el backend; como referencia cualitativa, un 7B en Q4_K_M suele generar decenas de tokens por segundo en GPUs de gama media, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1 (i1-GGUF) | 7,6 B | 32.768 (extensible) | other (Apache 2.0 segun enlace) | GGUF | Variante abliterated, rechazos atenuados |
| Qwen2.5-7B-Instruct (original) | 7,6 B | 32.768 (extensible) | Apache 2.0 | safetensors, GGUF | Modelo alineado de referencia, con salvaguardas |
| Llama 3.1 8B Instruct | 8,0 B | 128.000 | Llama 3.1 Community License | safetensors, GGUF | Mayor contexto nativo, licencia con restricciones |
| Mistral 7B Instruct v0.3 | 7,2 B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa densa de tamano similar, sin variante abliterated oficial |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- La abliteration elimina o atenua los mecanismos de rechazo, lo que puede producir respuestas ante peticiones daninas, ilegales o eticamente problematicas. No es adecuado para aplicaciones de produccion que requieran salvaguardas de seguridad.
- Riesgo elevado de alucinacion, inherente a los modelos de 7B y potencialmente agravado por la perdida de calidad de las cuantizaciones mas agresivas (IQ1, IQ2).
- Las cuantizaciones por debajo de Q4 pierden calidad de forma notable; las IQ1 estan marcadas por el propio autor como "for the desperate".
- La model card solo declara soporte de ingles; el rendimiento en otros idiomas no esta verificado para esta variante.
- Licencia "other": el autor remite a la licencia de Qwen2.5-7B-Instruct. Es responsabilidad del usuario verificar las condiciones de uso comercial, especialmente tras la modificacion del comportamiento del modelo.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, instruction following) respecto al modelo original; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El repositorio ocupa 89,0 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario.
- No se garantiza compatibilidad con vLLM o TGI en formato GGUF; para esos backends debe usarse el modelo base en safetensors.
- Fecha de creacion del repositorio: 2026-12-05, segun los metadatos de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Modelo base (BF16): https://huggingface.co/OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia referenciada: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
