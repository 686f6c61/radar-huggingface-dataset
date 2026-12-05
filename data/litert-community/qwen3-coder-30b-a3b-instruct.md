# litert-community/Qwen3-Coder-30B-A3B-Instruct

## Resumen

Qwen3-Coder-30B-A3B-Instruct es un modelo de generacion de codigo desarrollado por Qwen (Alibaba) y publicado bajo licencia Apache 2.0. Se trata de un transformer de tipo mezcla de expertos (MoE) con 30.500 millones de parametros totales, de los cuales solo 3.300 millones se activan por token, lo que lo hace especialmente eficiente en inferencia. Este repositorio concreto, mantenido por la comunidad litert-community, no contiene los pesos originales en safetensors, sino dos artefactos empaquetados en formato LiteRT-LM (.litertlm) para su ejecucion con el runtime LiteRT-LM de Google AI Edge.

El modelo resuelve tareas de generacion de codigo, razonamiento sobre repositorios y llamada a herramientas (tool calling). Su interes actual radica en que demuestra la viabilidad de ejecutar un modelo MoE de 30B en hardware de consumo (por ejemplo, un Apple M4 Max) mediante cuantizacion mixta int4/int8 y kernels especificos para GPU WebGPU, alcanzando velocidades de decodificacion de hasta 101,57 tokens/s.

La relevancia de esta ficha esta en que documenta no solo el modelo base, sino el proceso de conversion a LiteRT-LM, los artefactos disponibles con sus cuantizaciones y contextos, y las limitaciones practicas del despliegue en este formato (dependencia de versiones concretas del runtime, contexto reducido a 2.048 o 4.096 tokens, y ausencia de modo thinking).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 128 expertos por capa, top-8 activos) |
| Parametros totales | 30,5 mil millones (30.5B) |
| Parametros activos | 3,3 mil millones (3.3B) por token |
| Longitud de contexto | 2.048 o 4.096 tokens segun artefacto (modelo base original: no disponible en esta informacion) |
| Tipos de cuantizacion | Expertos int4 blockwise (bloque 32, escalas fp32); atencion q/k/v/o y lm_head int4 blockwise (bloque 32, escalas fp16) en el archivo de 2.048 tokens, o int8 per channel en el de 4.096 tokens; router, norms y tabla de tokens en fp32; KV cache fp32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm), dos artefactos empaquetados con litert-lm-builder 0.19.0 |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-30B-A3B-Instruct es un transformer de mezcla de expertos con 48 capas, cada una con 128 expertos, de los cuales se activan 8 por token. Esta configuracion da 30,5B parametros totales y 3,3B activos, lo que reduce drasticamente el coste computacional por token frente a un modelo denso del mismo tamano. Segun la model card, el modelo solo soporta modo no-thinking: sus respuestas no incluyen etiquetas think ni razonamiento explicito. Esta orientado a generacion de codigo y soporta tool calling.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se proporciona informacion en la documentacion disponible de este repositorio. La model card de litert-community se centra en el proceso de conversion y empaquetado, no en el entrenamiento original.

La innovacion tecnica destacable de este repositorio es el proceso de conversion a LiteRT-LM. Los pesos se empaquetan con litert-lm-builder 0.19.0 en dos archivos de 20,65 GB cada uno. El grafo se reescribe para GPU: RMSNorm, la normalizacion q/k con RoPE, la escritura en KV cache y las matmuls de atencion se convierten en operaciones compuestas `odml.*` (que conservan las operaciones originales para CPU), y el router aplica softmax solo sobre los 8 logits superiores. Ademas, cada capa agrupa las proyecciones q, k y v en una sola operacion fully connected que alimenta un `odml.qkv_norm_rope`, y el nucleo de atencion (dos matmuls, mascara y softmax) se fusiona en un `odml.sdpa_transposed`. Los expertos de cada capa se empaquetan como una operacion custom `moe` con activacion SiLU. El archivo de 2.048 tokens declara activaciones fp16 y el de 4.096 tokens activaciones fp32.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion (el modelo base esta especializado en codigo).
- Razonamiento sobre codigo y explicacion de fragmentos.
- Tool calling / function calling: la model card confirma soporte de llamada a herramientas, con prompts de prueba especificos para tool calls.
- Conversaciones multi-turno: se han validado conversaciones de 3 turnos en las pruebas de precision.
- Modo no-thinking exclusivamente: no genera cadenas de razonamiento internas ni etiquetas think.
- Capacidades multilingues limitadas: el repositorio declara solo ingles (en).
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de codigo en editores: el modelo puede autocompletar y explicar fragmentos de codigo en local, sin depender de la nube, gracias a su tamano activo de 3,3B y a los artefactos LiteRT-LM optimizados para GPU de consumo.
- Generacion de codigo con llamada a herramientas: integrado en un agente que consulta APIs o ejecuta funciones, el modelo puede emitir tool calls estructurados, validado con prompts especificos en la model card.
- Prototipado en portatiles Apple Silicon: con 20,65 GB de pesos y decodificacion de hasta 101,57 tokens/s en un M4 Max con WebGPU, es adecuado para desarrollo offline en equipos de gama alta.
- Automatizacion de tareas de refactorizacion: conversaciones multi-turno de hasta 3 turnos validadas permiten iterar sobre cambios de codigo con contexto acotado.
- Educacion y formacion en programacion: el modelo puede explicar conceptos y resolver ejercicios en ingles, con latencia baja en hardware local.
- Evaluacion de pipelines de inferencia en el borde: util para investigadores que quieran medir el rendimiento de LiteRT-LM frente a otros runtimes (llama.cpp, vLLM) en el mismo hardware.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con LiteRT-LM, el codigo no sale del dispositivo, lo que encaja en auditorias o desarrollo con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo reporta metricas de velocidad de inferencia medidas en un Apple M4 Max con WebGPU:

| Metrica | Archivo 2.048 tokens | Archivo 4.096 tokens |
|---|---|---|
| Decodificacion (WebGPU, M4 Max) | 101,57 tokens/s | 80,33 tokens/s |
| Prefill (CPU, referencia) | no disponible | 55,41 tokens/s (frente a 59,03 del archivo anterior) |
| Mejora de decodificacion tras reescritura GPU (2026-11-12) | +35,7 % | +55,6 % |
| Mejora de decodificacion tras cambio a int4 en atencion (2026-11-14) | +23,3 % | no aplica (sin cambios) |

Las pruebas de precision consisten en 12 preguntas, una conversacion de 3 turnos y dos prompts de tool calling, superadas por ambos archivos en WebGPU y por el de 4.096 tokens en CPU (modo greedy).

## Requisitos de hardware

- VRAM/almacenamiento: cada artefacto ocupa 20,65 GB en disco; el repositorio completo son 103,3 GB.
- GPU recomendadas: Apple M4 Max con WebGPU (medido); no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en equipos con al menos 24 GB de memoria unificada o VRAM (por ejemplo, Apple Silicon de gama alta); no se confirma compatibilidad con RTX 4090 en esta informacion.
- Runtime: LiteRT-LM 0.20.1 desde PyPI (la version 0.19.2 no ejecuta estos archivos). Se recomienda compilar el runtime desde el codigo fuente para reproducir las velocidades reportadas.
- Opciones de despliegue: LiteRT-LM (CLI y API); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: decodificacion de 101,57 tokens/s (2.048 tokens de contexto, WebGPU) y 80,33 tokens/s (4.096 tokens, WebGPU) en M4 Max; prefill en CPU de 55,41 tokens/s para el archivo de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct (este repo, LiteRT-LM) | 30,5B / 3,3B | 2.048 o 4.096 tokens | Apache 2.0 | .litertlm / LiteRT-LM | Optimizado para GPU WebGPU en Apple Silicon; solo ingles; sin modo thinking |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (original) | 30,5B / 3,3B | no disponible en esta informacion | Apache 2.0 | safetensors / transformers, vLLM, etc. | Modelo base sin cuantizar; contexto original no confirmado aqui |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos en la informacion disponible |

## Limitaciones y advertencias

- Contexto muy reducido: los artefactos LiteRT-LM limitan la ventana a 2.048 o 4.096 tokens, muy por debajo de lo habitual en modelos de codigo; no apto para repositorios grandes o conversaciones largas.
- Solo ingles: el repositorio declara unicamente el idioma ingles, lo que limita su uso en entornos en castellano.
- Sin modo thinking: el modelo no genera razonamiento explicito, lo que puede reducir su precision en tareas de logica compleja frente a variantes con thinking.
- Dependencia estricta de versiones: requiere LiteRT-LM 0.20.1 o superior; la 0.19.2 falla con error de activacion SiLU en la operacion moe. Ademas, las velocidades reportadas se obtuvieron con un runtime compilado desde fuente, no con el binario de PyPI.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes o codigo sintacticamente valido pero incorrecto; se recomienda validacion automatica en produccion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse principalmente con codigo, puede reflejar sesgos de los repositorios publicos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los artefactos derivados deben conservar los avisos de licencia correspondientes.
- Formato propietario de Google AI Edge: .litertlm no es portable a otros runtimes sin reconversion; el ecosistema de herramientas es mas limitado que el de GGUF o safetensors.
- Madurez: el repositorio tiene 869 descargas y 0 likes, con actualizaciones frecuentes (ultima el 2026-12-05); conviene fijar versiones concretas por sha256 para reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3-Coder-30B-A3B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct/blob/main/LICENSE
- Mediciones: https://huggingface.co/litert-community/Qwen3-Coder-30B-A3B-Instruct/blob/main/MEASUREMENTS.md
- Script de cuantizacion int4 de atencion: https://github.com/john-rocky/hf-to-litertlm/blob/main/qwen3_30b_a3b_work/int4_attention.py
- Script de reescritura del grafo de decodificacion: https://github.com/john-rocky/hf-to-litertlm/blob/main/qwen3_30b_a3b_work/decode_rewrite.py
- Script de declaracion de tipo de activacion: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/set_activation_type_inplace.py
- Pull request de soporte SiLU en LiteRT: https://github.com/google-ai-edge/LiteRT/pull/11192
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
