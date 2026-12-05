# mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF

## Resumen

Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1, publicado por el usuario mradermacher. Se trata de una version "abliterada" (es decir, con los rechazos del alineamiento suprimidos mediante intervencion en las direcciones de activacion) del conocido Qwen2.5-7B-Instruct de Alibaba, convertida a BF16 y posteriormente cuantizada a multiples niveles de precision para su uso con llama.cpp y herramientas compatibles.

El repositorio contiene un conjunto amplio de cuantizaciones (desde IQ1_S hasta Q6_K, incluyendo Q2_K, Q3_K_M, Q4_K_M, Q5_K_M y Q6_K, entre otras) generadas con el metodo de imatrix o quantizacion ponderada, segun indica la propia model card. Esto permite desplegar el modelo en un rango muy amplio de hardware, desde equipos con poca VRAM hasta estaciones de trabajo con GPU de gama alta.

La relevancia de esta ficha es doble: por un lado, documenta las caracteristicas tecnicas del modelo base Qwen2.5-7B-Instruct (arquitectura transformer densa de 7.615.616.512 parametros, contexto nativo de 32.768 tokens ampliable); por otro, advierte de que se trata de una variante sin censura, con implicaciones eticas y legales que deben tenerse en cuenta antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), base Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos, ampliable a 131.072 mediante RoPE scaling) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, small-IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponibles en la informacion proporcionada (el base Qwen2.5 soporta 29 idiomas, incluidos espanol, ingles, chino, frances, aleman, portugues, italiano, arabe, ruso y japones) |
| Licencia | no disponible en la informacion proporcionada (el base Qwen2.5-7B-Instruct se distribuye bajo Apache 2.0, pero la variante abliterada no declara licencia en el repo) |
| Formato de pesos | GGUF (multiples ficheros por nivel de cuantizacion) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso con 7.615.616.512 parametros, atencion por query/key/value con RoPE, normalizacion RMSNorm y activacion SwiGLU, entrenado por Alibaba sobre un corpus multilingue de varios billones de tokens (la familia Qwen2.5 se entreno con 18 billones de tokens en total, aunque el desglose exacto por tamano no se detalla en la informacion disponible). El alineamiento del modelo base incluye instruccion tuning supervisado y optimizacion por preferencias humanas (RLHF/DPO), segun la documentacion oficial de Qwen.

Sobre esa base, el autor OBLITERATUS aplico una tecnica de "abliteration": identifica las direcciones de activacion asociadas al comportamiento de rechazo y las suprime o invierte en los pesos, de modo que el modelo deja de negarse a responder a ciertas peticiones. El resultado se guardo en BF16 y mradermacher lo convirtio a GGUF aplicando cuantizacion ponderada con imatrix, que calcula matrices de importancia por tensor para preservar mejor la calidad en niveles bajos de bits. La model card no documenta el dataset de entrenamiento especifico de la variante abliterada ni el proceso exacto de ablacion.

## Capacidades

- Generacion de texto conversacional multi-turno, con instrucciones en formato chat (heredado de Qwen2.5-7B-Instruct).
- Razonamiento matematico y logico de nivel medio, adecuado para tareas de varios pasos.
- Generacion y explicacion de codigo en lenguajes populares (Python, JavaScript, Java, C++, etc.), aunque por debajo de modelos especializados en codigo.
- Soporte de tool calling / function calling segun el formato de Qwen2.5 (no confirmado explicitamente en la model card del derivado).
- Capacidad de seguir instrucciones complejas y de mantener coherencia en contextos largos (siempre que la cuantizacion no degrade el comportamiento).
- Multilingue segun el modelo base (29 idiomas, con espanol incluido), aunque la model card no lo verifica para esta variante.
- Ausencia de rechazos por contenido: la abliteracion elimina el comportamiento de negativa del alineamiento, lo que cambia radicalmente el perfil de seguridad.
- No dispone de vision, audio ni modo thinking explicito (Qwen2.5-7B-Instruct es texto puro; el thinking es propio de la familia QwQ/Qwen3).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteracion afecta a la distribucion de respuestas y a las metricas de rechazo, comparando directamente con el Qwen2.5-7B-Instruct original.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas donde el modelo base rechazaria la peticion; util en entornos de investigacion literaria.
- Red teaming y evaluacion de filtros: usar el modelo como generador adversarial para probar clasificadores de contenido, moderadores o sistemas de defensa en pipelines de seguridad.
- Despliegue local en hardware modesto: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPUs consumer de 8-12 GB (RTX 3060, RTX 4060 Ti, RTX 4070) mediante llama.cpp u Ollama, con latencia aceptable para uso interactivo.
- Asistente personal offline: integracion en aplicaciones de escritorio o moviles con llama.cpp, sin dependencia de APIs externas, para tareas de redaccion, resumen o Q&A sobre documentos propios.
- Prototipado rapido de agentes conversacionales: al ser un modelo de 7B con contexto amplio, sirve para validar flujos de tool calling y multi-step reasoning antes de escalar a modelos mayores.
- Fine-tuning posterior sobre la variante abliterada: como punto de partida para ajustes especificos de dominio donde se quiera evitar el sesgo de rechazo del modelo original (con las cautelas legales correspondientes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y longitud de contexto):
  - IQ1_S / IQ2_XXS: en torno a 2-3 GB.
  - Q2_K / IQ3_XXS: en torno a 3-4 GB.
  - Q3_K_M / IQ3_M: en torno a 4-5 GB.
  - Q4_K_M / IQ4_XS: en torno a 4,5-5,5 GB.
  - Q5_K_M: en torno a 5,5-6,5 GB.
  - Q6_K: en torno a 6,5-7,5 GB.
  - BF16 (no incluido en este repo, solo como referencia): en torno a 15-16 GB.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 / 4070 Ti, RTX 4080, RTX 4090 (24 GB) para las cuantizaciones mas altas con contexto largo.
  - Profesional: A100 40/80 GB, H100, L40S, RTX A6000 para BF16 o para servir multiples instancias.
- Cabe en GPU consumer: si, practicamente todas las cuantizaciones desde IQ1 hasta Q6_K caben en GPUs de 8 GB o mas; las de 4-5 bits son las mas recomendables por equilibrio calidad/tamano.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp, llama-cpp-python y servidores compatibles con la API de OpenAI a traves de llama.cpp. vLLM y TGI no soportan GGUF de forma nativa generalizada (vLLM tiene soporte experimental limitado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa, un 7B en Q4_K_M en una RTX 4090 suele generar decenas de tokens por segundo, pero no se ha medido para esta variante concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1 (este, GGUF) | 7,6 B | no disponible (base: 32.768) | no disponible | GGUF | Variante sin rechazos; cuantizaciones de 1 a 6 bits |
| Qwen2.5-7B-Instruct (original, Alibaba) | 7,6 B | 32.768 (ampliable a 131.072) | Apache 2.0 | safetensors, GGUF | Alineado, con rechazos; referencia de calidad |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa europea, buen soporte de tool calling |
| Llama-3.1-8B-Instruct | 8,0 B | 131.072 | Llama 3.1 Community License | safetensors, GGUF | Contexto muy largo, licencia con restricciones |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos del alineamiento: el modelo puede generar contenido danino, ilegal, ofensivo o sexualmente explicito sin filtros. No es apto para aplicaciones orientadas al publico sin moderacion externa.
- Riesgo elevado de alucinacion, agravado en cuantizaciones de 1-2 bits (IQ1_S, IQ2_XXS), donde la degradacion de calidad es notable.
- La licencia no esta declarada en el repositorio: aunque el base Qwen2.5 es Apache 2.0, la variante abliterada no confirma terminos, lo que impide garantizar su uso comercial. Debe consultarse con el autor antes de un despliegue en produccion.
- Las cuantizaciones muy bajas (por debajo de Q3) pueden perder capacidades de razonamiento, seguir instrucciones y tool calling; no se recomiendan para tareas que requieran precision.
- El modelo no ha sido evaluado en benchmarks publicados para esta variante; no hay garantia de que mantenga el rendimiento del Qwen2.5-7B-Instruct original.
- Idiomas soportados no verificados en la model card: aunque el base es multilingue, la abliteracion podria afectar al comportamiento en idiomas distintos del ingles.
- Sin pipeline declarado ni descargas ni likes en el momento de la consulta: es un repositorio muy reciente y sin validacion comunitaria.
- Uso responsable: la ausencia de rechazos no exime del cumplimiento de la legislacion aplicable (RGPD, DSA, normativa sobre contenido ilicito) ni de las politicas de las plataformas donde se despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Modelo base del que deriva: https://huggingface.co/OBLITERATUS/Qwen2.5-7B-Instruct-OBLITERATED-BF16-v1
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Documentacion de Qwen2.5: https://qwen.readthedocs.io/
