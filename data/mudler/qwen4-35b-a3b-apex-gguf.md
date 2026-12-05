# mudler/Qwen4-35B-A3B-APEX-GGUF

## Resumen

Qwen4-35B-A3B-APEX-GGUF es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Qwen (Alibaba) que acepta entrada de imagen y texto y que incorpora un bloque de predicción multi-token (MTP) como drafter especulativo. La publicación corre a cargo de mudler, responsable del equipo LocalAI y del proyecto APEX, un esquema de cuantización que asigna precisión por rol de tensor y por capa en lugar de aplicar un único formato a todos los pesos.

El modelo base declara 35B de parámetros con 3B activos por token (según la nomenclatura A3B), aunque el inventario real de safetensors del repositorio suma 56.376.690.560 parámetros totales, un dato a tener en cuenta al planificar memoria. La relevancia de esta ficha está en que permite ejecutar un MoE multimodal de esta escala en hardware de consumo o en una única GPU profesional, con ocho niveles de cuantización que van de 23,64 GB a 38,01 GB.

Se trata de una preview no evaluada: los ficheros han pasado pruebas de humo (smoke test) pero no benchmarks de perplejidad, divergencia KL ni calidad de tarea. Los nombres de los niveles (Balanced, Quality, Compact) no son rankings de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con visión y bloque MTP (predicción multi-token) |
| Parametros totales | 56.376.690.560 (según safetensors del repo); el nombre comercial indica 35B |
| Parametros activos | 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q5_K, IQ4_XS, Q3_K, IQ2_S, IQ2_XXS, Q8_0 (pins), F16 (proyector y `ple_conv1d`); variantes con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo de lenguaje) + `mmproj-Qwen4-35B-A3B-F16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con enrutamiento por expertos y una torre de visión que permite entrada image-text-to-text. Incluye un bloque de predicción multi-token (MTP) en `blk.40`, con seis tensores `nextn`, que actúa como drafter para decodificación especulativa en llama.cpp mediante `--spec-type draft-mtp`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación de esta publicación es el esquema APEX: en lugar de forzar todos los pesos a un mismo formato, asigna precisión por rol de tensor y por capa. Por ejemplo, el nivel Balanced (38,01 GB) es más grande que Quality (35,43 GB) porque sus expertos enrutados intermedios usan Q5_K en vez de IQ4_XS. Las variantes con prefijo `I-` usan estadísticas de calibración (imatrix) cuando están disponibles. El bloque MTP no tuvo cobertura de imatrix, por lo que los ocho niveles conservan los seis tensores `nextn` y fijan las proyecciones `eh_proj`, `hc_head_down` y `hc_head_up` a Q8_0; salvo en I-Nano, se añaden pins Q8_0 explícitos para matrices de atención, expertos y mezcla del bloque 40. Las builds `I-` excluyen `blk.1.ple_conv1d.weight` del uso de imatrix (no del GGUF), y su forma de cuatro columnas cae a F16.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Entrada multimodal imagen-texto: descripción de imágenes y razonamiento sobre contenido visual mediante el proyector F16.
- Razonamiento y respuesta a prompts de conocimiento general (verificado con una pregunta sobre dispersión atmosférica).
- Decodificación especulativa con el drafter MTP integrado, que acelera la generación en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- Soporte de plantilla de chat Jinja (`--jinja`).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en una estación de trabajo: con el nivel I-Nano (23,64 GB) o I-Mini (26,22 GB) el modelo cabe en GPUs de 24 GB o en sistemas con memoria unificada, permitiendo ejecutar un MoE de 56B totales sin infraestructura de centro de datos.
- Asistente conversacional con contexto largo: el pipeline conversacional y la plantilla Jinja permiten desplegar un chatbot multi-turno con `llama-server`; útil para prototipos y demos internas.
- Descripción y análisis de imágenes: usando `llama-mtmd-cli` con el proyector F16 se pueden construir pipelines de alt-text, moderación de imágenes o extracción de información visual en local.
- Generación de texto con latencia reducida: el drafter MTP activado con `--spec-type draft-mtp` permite decodificación especulativa; en la prueba de humo del nivel Compact se aceptaron 97 de 249 tokens draft en una petición, lo que sugiere margen de aceleración (no medido formalmente).
- Investigación en cuantización: los ocho niveles con y sin imatrix permiten estudiar el impacto de la precisión por rol de tensor en calidad y memoria, comparando Balanced frente a Quality y las variantes `I-`.
- Despliegue en entornos con restricciones de memoria: el nivel Compact (29,28 GB) o I-Nano permiten servir el modelo en una RTX 5090 o en un DGX Spark con 122 GB de memoria unificada, dejando espacio para contexto y buffers.
- Integración con LocalAI: al estar publicado por el equipo de LocalAI y ser compatible con endpoints, se puede enchufar como backend en instalaciones existentes de LocalAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los ficheros son una preview no evaluada, sin resultados de perplejidad, divergencia KL, calidad de tarea ni velocidad comparativa. Las únicas comprobaciones realizadas son de humo: respuesta coherente a un prompt determinista en cada nivel, verificación del SHA-256 del nivel Balanced y una prueba de visión con el nivel Compact que describió correctamente un cuadrado rojo y un círculo azul.

## Requisitos de hardware

- VRAM estimada según nivel (tamaños decimales de fichero; la memoria en ejecución añade contexto y buffers):
  - I-Nano: 23,64 GB.
  - I-Mini: 26,22 GB.
  - Compact / I-Compact: 29,28 GB.
  - Quality / I-Quality: 35,43 GB.
  - Balanced / I-Balanced: 38,01 GB.
  - Proyector de visión: 0,90 GB adicionales.
- GPU recomendadas: H100 o H200 para los niveles mayores con contexto amplio; A100 80 GB para cualquiera de los niveles; RTX 5090 (32 GB) o RTX 4090 (24 GB) para I-Nano e I-Mini, con cuidado en el contexto.
- Hardware del autor: NVIDIA DGX Spark con 122 GB de memoria unificada, suficiente para MoEs de 30-50B.
- Cabe en GPU de consumo: sí, en los niveles I-Nano (23,64 GB) e I-Mini (26,22 GB) sobre GPUs de 24 GB o más; Compact requiere 32 GB.
- Opciones de despliegue: llama.cpp (revisión `59b716523` verificada), `llama-cli`, `llama-server` con `--jinja`, `llama-mtmd-cli` para visión; compatible con endpoints y con LocalAI.
- Latencia y throughput: no disponible; no se han publicado mediciones. La prueba de humo con MTP en Compact aceptó 97 de 249 tokens draft, pero no se establece una aceleración general.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-APEX-GGUF (este) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF cuantizado | Preview no evaluada, 8 niveles, visión + MTP |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo original sin cuantizar |
| prithivMLmods/Qwen4-35B-A3B-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF BF16 | Conversión BF16 usada como fuente por APEX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Preview no evaluada: no hay benchmarks de calidad, perplejidad ni velocidad; el uso en producción requiere evaluación propia.
- Los nombres de nivel (Balanced, Quality, Compact) no implican ranking de calidad; Balanced es de mayor tamaño que Quality por la elección de tipos en los expertos intermedios.
- El bloque MTP (`blk.40`) no tuvo cobertura de imatrix, lo que puede afectar a la calidad de la decodificación especulativa en los niveles con calibración.
- El nivel I-Nano no fuerza Q8_0 en todo el bloque 40; conserva tipos específicos del nivel (por ejemplo, Q3_K en expertos enrutados), lo que puede degradar la calidad del drafter.
- La comprobación de visión se limita a una imagen de prueba; no se establece precisión visual general.
- Sesgos conocidos: no disponible en la información proporcionada; al heredar del modelo base, es previsible que arrastre sus sesgos, pero no se documentan.
- Riesgo de alucinación: no cuantificado; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la conversión BF16 de origen.
- Requiere una revisión concreta de llama.cpp (`59b716523`) para reproducir las pruebas; builds anteriores no están verificadas.
- El tamaño del repo es de 256,2 GB, lo que implica una descarga considerable aunque solo se use un nivel.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mudler/Qwen4-35B-A3B-APEX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversión BF16 de origen: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- llama.cpp (revisión verificada): https://github.com/ggml-org/llama.cpp/commit/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
