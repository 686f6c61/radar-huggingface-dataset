# mradermacher/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-i1-GGUF

## Resumen

`mradermacher/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por el usuario mradermacher a partir del modelo base `yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated`. Se trata, por tanto, de una ficha de distribucion de pesos cuantizados y no de un modelo entrenado desde cero: el autor original del checkpoint es yuna1126, y mradermacher aplica su pipeline habitual de cuantizacion con imatrix (etiqueta `i1`).

El modelo subyacente pertenece a la familia LFM3 (Liquid Foundation Model 3) de Liquid AI en su variante de 1.7B parametros, segun se deduce del identificador. El sufijo "Agentic-Coding" sugiere un ajuste orientado a tareas de codigo con uso de agentes, y "Tema_Q-Abliterated" indica una modificacion de tipo abliteration (eliminacion de direcciones de rechazo) realizada por el autor del checkpoint original. No obstante, la model card disponible no aporta detalles sobre el procedimiento de abliteration, los datos de entrenamiento ni la evaluacion.

La relevancia practica de este repositorio es acotada: ofrece pesos GGUF en un amplio rango de niveles de cuantizacion (desde IQ1_S hasta Q6_K) para ejecutar un modelo de 1.7B en hardware modesto, pero no incluye documentacion tecnica, licencia declarada ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3, presumiblemente transformer; no confirmado en la informacion) |
| Parametros totales | aproximadamente 1.7B segun el identificador; metadatos del Hub: 899.013 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix, `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El identificador apunta a la familia LFM3 de Liquid AI en tamano 1.7B, pero no se confirma en la ficha si emplea atencion estandar, atencion lineal u otra variante hibrida caracteristica de la familia. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: mradermacher genera las variantes GGUF a partir de `yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated` mediante cuantizacion ponderada con imatrix (`weighted/imatrix quants`), con `quantize_version: 2` y conversion desde pesos Hugging Face. La etiqueta `nicoboss` aparece en los metadatos de la model card. El checkpoint original incorpora, segun su nombre, un ajuste para codigo agentico y una fase de abliteration, pero no se describen ni el metodo ni el impacto de esa modificacion en el rendimiento.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, ejecutable con llama.cpp y derivados.
- Orientacion declarada (por nombre) a codigo agentico: generacion de codigo y posible uso en flujos con llamadas a herramientas, aunque no se documenta soporte explicito de tool calling.
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponible.
- La abliteration aplicada en el checkpoint original puede reducir rechazos en ciertos prompts, pero no hay evaluacion publicada del efecto.

## Casos de uso

- Prototipado local de asistentes de codigo: al ser un modelo de 1.7B en GGUF, puede ejecutarse en portatiles con GPU consumer o incluso en CPU para autocompletado y generacion de fragmentos de codigo en entornos de desarrollo sin conexion.
- Evaluacion de cuantizaciones: el repositorio cubre desde IQ1_S hasta Q6_K, lo que permite medir el compromiso entre calidad y memoria en un mismo checkpoint para decidir el nivel adecuado en produccion.
- Integracion en pipelines con llama.cpp u Ollama: los pesos GGUF son compatibles con servidores ligeros y pueden exponerse como API local para tareas de generacion de codigo en CI/CD o scripts internos.
- Experimentacion en investigacion sobre abliteration: al partir de un checkpoint con direcciones de rechazo eliminadas, sirve para estudiar el efecto de esa tecnica en modelos pequenos y en tareas de codigo.
- Asistente de documentacion tecnica: con 1.7B parametros y cuantizacion Q4_K_M o Q5_K_M puede generar resumenes y comentarios de codigo en maquinas con 4-8 GB de VRAM.
- Despliegue en dispositivos de borde: las variantes IQ2/IQ3 permiten ejecutar el modelo en equipos con menos de 2 GB de RAM, utiles para demos o entornos restringidos donde no cabe un modelo mayor.
- Base para fine-tuning ligero: los pesos originales en Hugging Face permiten LoRA sobre el checkpoint antes de recuantizar, si se necesita adaptar el modelo a un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (1.7B parametros, aproximada segun cuantizacion): IQ1/IQ2 en torno a 1-1.5 GB; Q3/IQ3 en torno a 1.5-2 GB; Q4_K_M en torno a 1.2-1.5 GB de pesos mas overhead de contexto (tipicamente 2-3 GB totales); Q5_K_M en torno a 1.5-2 GB de pesos; Q6_K en torno a 2 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4/Q5; A100, H100 o RTX 4090 no son necesarias para un modelo de este tamano y solo aportarian latencia muy baja.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas; las variantes IQ1/IQ2 pueden ejecutarse en CPU o en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles; para un 1.7B en Q4_K_M en una RTX 4060 es razonable esperar decenas de tokens por segundo, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated (i1 GGUF) | ~1.7B | no disponible | no disponible | GGUF | Checkpoint abliterado y ajustado a codigo agentico; sin benchmarks publicados |
| Qwen2.5-Coder-1.5B | 1.5B | 32K | Apache 2.0 | safetensors, GGUF | Referencia en codigo para tamano similar; benchmarks publicados |
| Llama-3.2-1B | 1.2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Modelo generalista de tamano comparable; amplia disponibilidad de cuantizaciones |
| SmolLM2-1.7B | 1.7B | 8K | Apache 2.0 | safetensors, GGUF | Alternativa abierta de tamano identico con evaluacion publicada |

La comparativa es cualitativa: no hay datos de rendimiento del modelo LFM3 abliterado en la informacion disponible, por lo que no puede establecerse una comparacion numerica con las alternativas.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio; antes de cualquier uso comercial debe verificarse la licencia del checkpoint original `yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated` y la del modelo base LFM3 de Liquid AI.
- La abliteration elimina direcciones de rechazo y puede degradar la coherencia, aumentar la generacion de contenido inapropiado o reducir la fiabilidad en tareas sensibles; no hay evaluacion publicada de su impacto.
- Un modelo de 1.7B parametros tiene capacidad limitada para razonamiento complejo, contextos largos y tareas agenticas multi-paso; el uso en produccion para codigo deberia validarse con pruebas propias.
- No hay informacion sobre la longitud de contexto soportada ni sobre el tokenizador, lo que dificulta planificar despliegues con prompts largos.
- Las cuantizaciones IQ1/IQ2 introducen perdida de calidad apreciable; para codigo se recomienda Q4_K_M o superior.
- No se han publicado benchmarks ni evaluaciones de seguridad; cualquier afirmacion sobre calidad es especulativa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado es 0.0 GB, lo que sugiere que los ficheros pueden no estar completos o que los metadatos son inconsistentes; conviene verificar los archivos antes de descargar.
- Los metadatos del Hub indican 899.013 parametros de pesos completos, cifra incompatible con un modelo de 1.7B; probablemente se refiere al numero de tensores o a un campo mal poblado, y no debe interpretarse como el tamano real del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated-i1-GGUF
- Checkpoint original: https://huggingface.co/yuna1126/LFM3-1.7B-Agentic-Coding-Tema_Q-Abliterated
- Perfil del cuantizador: https://huggingface.co/mradermacher
