# hsilvosa/hsc-wuxia-gemma-3-27b

## Resumen

`hsilvosa/hsc-wuxia-gemma-3-27b` es un adaptador LoRA entrenado sobre el modelo base `google/gemma-3-27b-it` para la traduccion chino-ingles de literatura wuxia y xianxia. Lo desarrolla el autor hsilvosa como parte de su Trabajo de Fin de Grado (TFG) en Ingenieria de Datos (Universidade da Coruna), titulado "Enfoques de traduccion automatica con modelos de lenguaje en obras wuxia".

El adaptador resuelve un problema muy concreto: la traduccion de novelas web chinas de genero wuxia/xianxia, un dominio con terminologia propia (tecnicas marciales, titulos, conceptos taoistas) donde los modelos generalistas rinden de forma limitada. Con solo 0,5 GB de pesos LoRA, mejora de forma sustancial las metricas de traduccion respecto al modelo base, lo que lo convierte en un caso practico de fine-tuning PEFT de bajo coste sobre un modelo de 27.000 millones de parametros.

Es relevante como ejemplo reproducible de QLoRA aplicado a un dominio literario especializado, con hiperparametros, pipeline de evaluacion y repositorio de codigo publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA acoplado |
| Parametros totales | 27.000 millones (modelo base); adaptador LoRA de rango 16 (0,5 GB en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Gemma 3 27B) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4 con computo BF16; inferencia en BF16 segun el ejemplo publicado |
| Idiomas soportados | Chino (entrada) e ingles (salida) para el dominio wuxia/xianxia; no se declaran otros idiomas |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `google/gemma-3-27b-it`, un transformer decoder-only de 27.000 millones de parametros. El fine-tuning se realizo mediante QLoRA: cuantizacion 4-bit NF4 con computo en BF16, optimizador Paged AdamW de 32 bits, rango LoRA r=16, alpha=32, dropout 0,05 y modulos objetivo en todas las capas lineales de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Se entreno durante 1 epoca con tasa de aprendizaje 2e-4, batch por dispositivo de 4, 16 pasos de acumulacion de gradiente (batch efectivo 64) y longitud maxima de secuencia de 512 tokens.

El dataset de entrenamiento es un corpus paralelo chino-ingles de wuxia/xianxia desarrollado para la tesis y no distribuido publicamente por restricciones de derechos de autor literarios. No se especifica el numero de tokens ni la composicion exacta del dataset. El entrenamiento se llevo a cabo con acceso al supercomputador FinisTerrae III del Centro de Supercomputacion de Galicia (CESGA).

## Capacidades

- Traduccion chino-ingles de narrativa wuxia y xianxia, con terminologia especializada del genero.
- Generacion de texto en ingles a partir de prompts en chino dentro del dominio literario.
- Capacidades heredadas del modelo base Gemma 3 27B-IT (razonamiento, codigo, matematicas, vision), aunque el adaptador esta orientado exclusivamente a traduccion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Multilingue limitado al par chino-ingles en el dominio entrenado.

## Casos de uso

- Traduccion de novelas web wuxia/xianxia: el adaptador traduce fragmentos chinos a ingles manteniendo terminologia del genero, con mejoras de +15,64 SacreBLEU y +7,09 COMET frente al modelo base en el conjunto de test de la tesis.
- Localizacion editorial de ficcion china: editoriales o plataformas de lectura que necesiten una primera pasada de traduccion de capitulos antes de la revision humana, reduciendo el coste frente a traductores generalistas.
- Post-edicion asistida: generar borradores de traduccion que un traductor profesional corrige, aprovechando que el adaptador ya conoce nombres de tecnicas y titulos habituales del genero.
- Investigacion en traduccion automatica de dominio: servir de linea base reproducible para comparar tecnicas de PEFT (LoRA vs. full fine-tuning, distintos rangos, prompts) en un dominio literario concreto.
- Construccion de corpus paralelos: generar traducciones candidatas de textos chinos para ampliar datasets de entrenamiento o evaluacion, con filtrado posterior.
- Sistemas de lectura bilingue: integrar el adaptador en una aplicacion de lectura que muestre la traduccion inglesa al vuelo de parrafos chinos seleccionados.
- Evaluacion academica de metricas: usar el pipeline publicado (SacreBLEU, chrF2, ROUGE-L, METEOR, COMET) como referencia metodologica en trabajos de TFG o tesis sobre traduccion automatica.

## Benchmarks y rendimiento

Evaluacion en el conjunto de test paralelo wuxia de la tesis (chino a ingles), configuracion Prompt 0 (`baseprompt`), 0-shot:

| Metrica | Modelo base (`gemma-3-27b-it`) | Adaptador (`hsc-wuxia-gemma-3-27b`) | Delta |
|---|---|---|---|
| SacreBLEU | 10,64 | 26,28 | +15,64 |
| chrF2 | 36,46 | 48,47 | +12,01 |
| ROUGE-L (F1) | 40,29 | 54,54 | +14,25 |
| METEOR | 39,41 | 54,64 | +15,23 |
| COMET | 71,50 | 78,59 | +7,09 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 27B en BF16 requiere aproximadamente 54 GB de VRAM; el adaptador LoRA anade unos 0,5 GB. Con cuantizacion 4-bit del modelo base, la huella baja a unos 14-16 GB, aunque no se documenta oficialmente en la model card.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16; para cuantizacion 4-bit, GPUs de 24 GB como RTX 4090 o A6000 pueden ser suficientes segun el backend.
- Cabe en consumer GPU: si, con cuantizacion 4-bit en GPUs de 24 GB (RTX 3090, RTX 4090); en BF16 no cabe en consumer.
- Opciones de despliegue: `transformers` + `peft` (ejemplo oficial publicado); vLLM, llama.cpp, Ollama o TGI no se documentan para este adaptador, aunque el modelo base Gemma 3 27B tiene soporte en varios de ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hsilvosa/hsc-wuxia-gemma-3-27b` | 27B (base) + LoRA r=16 | No disponible (heredado de Gemma 3) | Traduccion chino-ingles wuxia/xianxia | Gemma | Publico en Hugging Face (14 descargas) |
| `google/gemma-3-27b-it` | 27B | No disponible en la informacion | Modelo generalista multilingue | Gemma | Publico |
| Adaptadores LoRA de traduccion chino-ingles genericos | Variable | Variable | Traduccion general | Variable | No disponible comparativa concreta |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas especificas de traduccion wuxia.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en traduccion chino-ingles de wuxia/xianxia; fuera de ese dominio su rendimiento puede degradarse respecto al modelo base.
- El dataset de entrenamiento es privado y no verificable publicamente, lo que limita la reproducibilidad exacta y la auditoria de sesgos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en nombres propios, terminos inventados o pasajes ambiguos.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia de Google Gemma, que incluyen restricciones y obligaciones de atribucion.
- El modelo base Gemma 3 27B tiene una ventana de contexto amplia, pero el adaptador se entreno con secuencias de 512 tokens, por lo que textos muy largos pueden requerir troceado.
- No se documentan evaluaciones humanas ni comparaciones con sistemas de traduccion comerciales.
- El numero de descargas (14) y likes (0) indica un uso muy limitado y poca validacion por parte de la comunidad.
- El aviso de la model card y la fecha de actualizacion (2026) deben verificarse antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/hsc-wuxia-gemma-3-27b
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Repositorio GitHub del proyecto: https://github.com/hsilvosa/hsc-mtl-wuxia
