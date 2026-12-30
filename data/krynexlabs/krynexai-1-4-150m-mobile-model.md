# KrynexLabs/KrynexAI-1.4-150M-Mobile-Model

## Resumen

KrynexAI 1.4 es un modelo de lenguaje compacto de aproximadamente 150 millones de parametros, desarrollado por KrynexLabs como un fine-tune del modelo base HuggingFaceTB/SmolLM2-135M. Su objetivo es la generacion de texto en entornos de recursos limitados: dispositivos moviles, edge computing y despliegues en CPU, con pesos en `bfloat16` y una ventana de contexto de 8.192 tokens.

La version actual de los pesos en `main` incorpora un fine-tune de instrucciones mediante LoRA (r=8, alpha=16), fusionado en `model.safetensors`, entrenado sobre un dataset sintetico propio de 1.848 ejemplos de conversacion en ingles y ruso. El adaptador LoRA se publica tambien por separado en formato PEFT.

Su relevancia radica en su tamano reducido (adecuado para inferencia on-device), la licencia Apache-2.0 permisiva y la compatibilidad con el ecosistema `transformers` y `text-generation-inference`. No obstante, el autor no publica resultados de benchmarks del modelo tras el fine-tune, solo mediciones del modelo base previo, y el repositorio ocupa 3,9 GB pese al reducido numero de parametros, lo que conviene verificar antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder basado en Llama (causal LM) |
| Parametros totales | ~150M (modelo base: 135M; LoRA entrenable: 921.600, ~0.61%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`; el autor retiro los artefactos GGUF y ONNX previos al fine-tune) |
| Idiomas soportados | en (metadatos); la model card declara en, fr, zh, ru; el dataset de instruct es en/ru |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (PyTorch/transformers); adaptador LoRA en formato PEFT (`adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer decoder causal de tipo Llama. Segun la model card, fue entrenado sobre una mezcla de contenido web, codigo y datos educativos que el autor describe como de varios billones de tokens (multi-trillion token mix), aunque no se detalla la composicion ni el numero exacto de tokens. El modelo base subyacente es SmolLM2-135M de Hugging Face, sobre el que se ha realizado un fine-tune de instrucciones.

El fine-tune de instruct se hizo con LoRA (rango 8, alpha 16, escala 2.0) sobre los modulos `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 30 capas, con 921.600 parametros entrenables y fusionado despues en los pesos principales. El entrenamiento se realizo con un entrenador LoRA implementado en NumPy puro sobre CPU, en 389 pasos de optimizacion, con 778 ejemplos y 71.855 tokens, alcanzando una perdida de validacion final de 1,90 sobre 8 ejemplos reservados (aproximadamente 1,5 horas). El dataset de instrucciones es completamente sintetico (generado con `dataset/generator.py`, semilla 20261229) y no usa datos externos. La plantilla de chat emplea etiquetas `im_start`/`im_end` (stop en `im_end`, id 2). No se documenta el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional (chat) mediante plantilla de chat propia.
- Fine-tune de instrucciones para respuestas concisas y seguimiento de roles system/user/assistant.
- Capacidades multilingues declaradas: ingles, frances, chino y ruso (metadatos); el instruct fine-tune solo cubre ingles y ruso.
- Razonamiento basico y tareas de conocimiento de escala 135-150M, con rendimiento limitado segun los benchmarks del base.
- No se declara soporte de tool calling, function calling ni uso como agente.
- No se declara soporte multimodal (vision, audio), ni modo de razonamiento extendido ni etiquetas think.
- Compatible con inferencia en `transformers`, `text-generation-inference` y endpoints compatibles.

## Casos de uso

- Aplicaciones moviles de chat ligero: con 150M de parametros en `bfloat16` y una ventana de 8.192 tokens, el modelo puede ejecutarse en CPU o GPU integrada de smartphones para respuestas cortas sin conexion a la nube.
- Proteccion de privacidad en edge: procesamiento local de texto (clasificacion de mensajes, resumenes breves) sin enviar datos a servidores externos, aprovechando la licencia Apache-2.0 para distribucion embebida.
- Prototipado rapido de asistentes conversacionales: el chat template integrado (`im_start`/`im_end`) permite integrar el modelo en demos y pruebas de concepto con el pipeline de `transformers` en pocas lineas.
- Educacion e investigacion: modelo de 150M ideal como banco de pruebas para estudiar LoRA, PEFT y entrenamiento en hardware modesto, ya que el propio autor publica el flujo de entrenamiento en NumPy.
- Generacion de texto de bajo coste en IoT o dispositivos sin GPU: el tamano reducido permite despliegue en Raspberry Pi y similares (sin latencias publicadas).
- Soporte multilingue basico en ingles y ruso: tareas simples de respuesta a preguntas y generacion de texto en esos idiomas tras el fine-tune.
- Filtrado y autocompletado de texto en herramientas ofimaticas embebidas: dado que el modelo es muy pequeno, puede usarse para continuaciones cortas y plantillas locales.

## Benchmarks y rendimiento

Las cifras publicadas corresponden al modelo base, antes del fine-tune de instrucciones:

| Metrica | KrynexAI 1.4 |
|---|---|
| HellaSwag | 42,1 |
| ARC (promedio) | 43,9 |
| PIQA | 68,4 |
| MMLU (cloze) | 31,5 |
| CommonsenseQA | 33,9 |
| OpenBookQA | 34,6 |

No se han publicado resultados de benchmarks tras el fine-tune de instruct, ni comparativas directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3-0,6 GB en `float32`/`bfloat16` para 150M de parametros (calculado a partir del numero declarado, no de los pesos publicados; el repo ocupa 3,9 GB, posiblemente por artefactos adicionales a verificar).
- GPU recomendadas: no requiere GPU; funciona en CPU y en GPU integradas. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede alojarlo con holgura.
- Cabe en GPU consumer y en dispositivos moviles/edge; tambien en CPU sin GPU.
- Opciones de despliegue: `transformers` (PyTorch), `text-generation-inference` y endpoints compatibles; adaptador PEFT para LoRA. El autor retiro los artefactos GGUF/ONNX previos al fine-tune, por lo que no hay exportaciones cuantizadas publicadas.
- Latencia y throughput estimados: no disponible (no se publican mediciones de rendimiento tras el fine-tune).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KrynexAI 1.4 (150M) | ~150M (base 135M) | 8.192 | Apache-2.0 | Hugging Face | Fine-tune LoRA de SmolLM2-135M, dataset sintetico en/ru |
| SmolLM2-135M (HuggingFaceTB) | 135M | 8.192 (segun el modelo base) | Apache-2.0 | Hugging Face | Modelo base de KrynexAI 1.4; referente oficial, con datos y benchmarks publicados |
| Alternativas de ~100-200M (por ejemplo, modelos tipo Qwen3-0.6B/0.5B) | mayor | variable | variable | Hugging Face | No disponemos de datos verificados en la informacion proporcionada |

No se dispone de comparativas de rendimiento detalladas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento con datos web y sinteticos puede heredar sesgos de la fuente y del generador sintetico.
- Riesgo de alucinacion: alto en un modelo de 150M; los benchmarks base (MMLU cloze 31,5) indican conocimiento factual muy limitado.
- Limitaciones de contexto e idioma: contexto declarado de 8.192 tokens, pero la calidad real a distancias largas no esta verificada; el fine-tune de instrucciones solo cubre ingles y ruso pese a que los metadatos declaran cuatro idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones; no hay restricciones conocidas de uso, aunque conviene conservar los avisos de licencia y atribucion.
- Caveats para produccion: el entrenamiento del instruct es muy pequeno (778 ejemplos, perdida de validacion 1,90 en 8 ejemplos), lo que sugiere riesgo de sobreajuste; no hay benchmarks posteriores al fine-tune; el tamano del repositorio (3,9 GB) es desproporcionado frente al numero de parametros declarado y debe verificarse antes de desplegar; no hay pesos cuantizados publicados.
- La etiqueta de parametros es "sin verificar" segun el recuento de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.4-150M-Mobile-Model
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- No se han encontrado otros enlaces (paper, blog, repo o demo) en la informacion disponible.
