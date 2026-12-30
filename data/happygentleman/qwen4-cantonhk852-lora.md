# HappyGentleMan/qwen4-cantonhk852-lora

## Resumen
`HappyGentleMan/qwen4-cantonhk852-lora` es un adaptador LoRA (biblioteca PEFT) para `Qwen/Qwen4-35B-A3B`, publicado por el usuario HappyGentleMan. Su proposito es que el modelo base responda en cantonés de Hong Kong natural y escriba `zh-HK` en chino tradicional autentico, sin filtraciones de chino simplificado ni de jerga de China continental. Esta pensado para usuarios de Splash (Apple Silicon), `llama.cpp` (GGUF) y `peft` + `transformers`.

El adaptador ocupa 14,91 MB (14,21 MiB), con rango `r=16` en BF16 y pesos originales (el autor indica zero third-party weights). Se entrena sobre un conjunto DPO de 2.704 pares sintetizados mayoritariamente con Gemini, con un coste total declarado de 4,18 CU en una única GPU L4 de Colab.

Su relevancia ahora radica en que cubre una combinacion especifica (formulacion de frases de Hong Kong, no solo grafos) que los convertidores de caracteres como OpenCC `s2hk` no resuelven bien, y en que la card del autor proporciona una articulacion de evaluacion interna, aunque no dispone de evaluaciones independientes. El repo tiene 83 descargas y 0 likes a fecha de actualizacion (29-12-2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, BF16) sobre `Qwen/Qwen4-35B-A3B` (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | Adaptador: 14,91 MB; modelo base: 35B (segun el ID del base), tarjeta de parametros sin verificar |
| Parametros activos | A3B en el modelo base (3B activos, MoE segun la nomenclatura), no confirmado con ficha tecnica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en BF16 y GGUF para `llama.cpp` (exportacion verificada con 82 tensores, incluyendo `lm_head` -> `output.weight`) |
| Idiomas soportados | Cantonés (`yue`) y chino (`zh`, enfocado a `zh-HK` en chino tradicional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA de rango 16 en BF16 generado con PEFT, que se aplica al modelo base `Qwen4-35B-A3B`. El autor declara que el adaptador contiene exclusivamente pesos originales y no usa pesos de terceros. No se describe en la informacion proporcionada la arquitectura completa del modelo base (tipo de attention, layer norm, si es MoE o denso, etc.), salvo la denominacion `A3B` del ID, que en la nomenclatura habitual de la familia indica 3B parametros activos.

El entrenamiento se hizo con un dataset DPO de 2.704 pares, en su mayoria sintetizados con Gemini, en una unica GPU L4 de Colab, con un coste total declarado de 4,18 CU. El objetivo concreto es desplazar las preferencias del modelo base hacia: (a) formulacion y gramatica cantonés (por ejemplo `嘅` en lugar de `既`, `係` frente a `是`, `咩` frente a `甚麼`), (b) chino tradicional `zh-HK` sin formulaciones continentales, y (c) una heuristica de ortografia de doble uso que preserva caracteres legitimos en Hong Kong como `茶几`, `窗明几淨`, `東涌` o `周杰倫`, en lugar de convertirlos incorrectamente a `茶幾`, `東湧` o `周傑倫`. Los ejemplos publicados en la card son pares de entrenamiento (chosen/rejected), no salidas vivas del modelo, tal como aclara el propio autor.

## Capacidades
- Generacion de texto y conversacion en chat, orientada a un estilo de Hong Kong.
- Generacion en cantonés (`yue`) y escritura en chino tradicional `zh-HK`.
- Uso de construcciones propias de Hong Kong, incluyendo code-switching habitual en entorno laboral (por ejemplo `OT`, `emo`).
- Preservacion de nombres propios y caracteres de doble uso mediante filtro de ortografia dual.
- Capacidades heredadas del modelo base: codigo, ingles y needle-in-a-haystack. En la evaluacion interna se declara 2/2 en retencion general (coding / English / needle).
- Compatibilidad con tres rutas de despliegue: Splash (Apple Silicon), `llama.cpp` (GGUF) y `peft` + `transformers`.
- Inserccion en endpoints compatibles con OpenAI (Splash expone `http://127.0.0.1:8093/v1/chat/completions`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision o audio para el adaptador.

## Casos de uso
- Atencion al cliente en Hong Kong: el adaptador permite respuestas escritas en cantonés natural con `zh-HK`, util para equipos de soporte que necesitan evitar expresiones continentales y reducir retoques manuales.
- Aplicaciones de mensajeria y chat: el adaptador esta orientado a conversacion. Se puede desplegar en un endpoint compatible con OpenAI para aplicar una marca de estilo `zh-HK` a las respuestas generadas.
- Herramientas locales en Apple Silicon con Splash: al cargar el adaptador sobre `Qwen4-35B-A3B` mediante `--lora`, se puede ejecutar inferencia local manteniendo el estilo de Hong Kong.
- Despliegue con `llama.cpp`/GGUF: para entornos donde se sirve una cuantizacion del base (`unsloth/Qwen4-35B-A3B-GGUF`) con `llama-server`, se puede aplicar el GGUF del adaptador y evitar un pipeline de post-procesado.
- Prototipado e investigacion en `peft` + `transformers`: util para experimentos de preferencias lingüisticas en adaptadores pequenos (14,91 MB) con un coste de entrenamiento y almacenamiento bajo.
- Evaluacion de estilo y ortografia en productos editoriales de Hong Kong: por ejemplo, borradores de comunicados internos con terminologia local y caracteres `zh-HK`, donde el modelo debe evitar formulaciones continentales.
- Comparacion frente a OpenCC `s2hk` en pipelines existentes: se puede usar como alternativa o complemento en sistemas que hoy convierten caracteres en lugar de adaptar formulacion y gramatica.

## Benchmarks y rendimiento
El autor publica una comparativa interna a ciegas de cuatro vias (fecha 18-12-2026) entre versiones; **no se trata de evaluaciones independientes**, y el propio autor lo señala.

| Metrica | v2.2 | v3-mid | v3-final | v3-final-soft (v3.0) |
|---|---:|---:|---:|---:|
| Fallos reales (no artefacto) | 0 | 1 | 0 | 0 |
| Filtraciones de simplificado (`content`) | 0 | 0 | 0 | 0 |
| Filtraciones de jerga tech continental | 0 | 0 | 0 | 0 |
| Errores de `既` posesivo | 0 | 1 | 0 | 0 |
| Ocurrencias de `嘅` (fluidez cantonés) | 31 | 34 | 34 | 43 (+39%) |
| Preservacion de cadenas de simplificado en Playwright | — | — | — | 100% (`leaks=[]`) |
| Retencion general (coding / English / needle) | 2/2 | 2/2 | 2/2 | 2/2 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos de terceros.

## Requisitos de hardware
- VRAM: no disponible para el adaptador aislado, ya que depende del modelo base `Qwen4-35B-A3B` y de su cuantizacion. No se debe inferir del tamaño del repo ni del adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor indica que el entrenamiento se realizo en una unica L4 de Colab; no detalla hardware recomendado para inferencia.
- GPU de consumo: no disponible.
- Opciones de despliegue:
  - Splash (Apple Silicon): `splash serve --model local/Qwen4-35B-A3B --model-dir ... --lora ... --port 8093`.
  - `llama.cpp`: `llama-server -m Qwen4-35B-A3B-GGUF.gguf --lora qwen4-cantonhk852-lora-v3.0-bf16.gguf --port 8080`; se requiere una version reciente de `llama.cpp` con soporte para Qwen4.
  - `peft` + `transformers`: carga con `PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `HappyGentleMan/qwen4-cantonhk852-lora` | Adaptador 14,91 MB sobre base 35B (35B / A3B segun ID) | no disponible | Evaluacion interna del autor; sin benchmark independiente | Apache 2.0 | Hugging Face (83 descargas) |
| `Qwen/Qwen4-35B-A3B` (modelo base) | 35B / A3B segun ID | no disponible | Referencia del base; no se publican metricas en la card | no disponible en la informacion proporcionada | Hugging Face |
| `unsloth/Qwen4-35B-A3B-GGUF` (cuantizacion del base) | Derivado de 35B | no disponible | Depende de la cuantizacion | no disponible en la informacion proporcionada | Hugging Face, referenciado por el autor |

No se han identificado en la informacion disponible adaptadores de cantonés comparables, ni datos de rendimiento de terceros para estos modelos.

## Limitaciones y advertencias
- Los resultados y la mejora declarada del +39% en `嘅` provienen de las suites internas del autor (`data/v3_bench/`, `eval/`); no hay evaluacion independiente.
- Los ejemplos de la card son pares de entrenamiento (chosen/rejected), no salidas vivas del modelo, segun el propio autor.
- El adaptador depende completamente de `Qwen4-35B-A3B`. Los requisitos de VRAM, latencia y compatibilidad no estan documentados.
- El alcance linguistico se limita a `yue` y `zh` (orientado a `zh-HK`). No se documenta cobertura de otros idiomas ni de chino simplificado.
- La longitud de contexto del base no se declara, por lo que no se puede garantizar comportamiento en ventanas largas o en tareas de tipo needle a gran escala.
- El filtraje de carácter de doble uso evita errores tipicos de convertidores (por ejemplo `茶幾`, `東湧`), pero no se detalla el criterio completo ni su cobertura.
- La licencia declarada es Apache 2.0 para el adaptador; la licencia del modelo base no se detalla en la informacion proporcionada, por lo que conviene verificarla antes de uso comercial.
- El adaptador GGUF se verifico byte a byte para 82 tensores, incluyendo `lm_head` -> `output.weight`, pero no se documenta compatibilidad con todas las cuantizaciones aplicables del base.
- Los datos de entrenamiento estan mayoritariamente sintetizados con Gemini; posibles sesgos del generador pueden trasladarse al adaptador.
- El recuento de descargas (83) y de likes (0) y el tamaño del repo (0.0 GB) provienen del registro de Hugging Face; no se deben usar para inferir tamaño del modelo base.
- No se documenta soporte para tool calling, agentes o modos de razonamiento extendidos en la informacion proporcionada.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/HappyGentleMan/qwen4-cantonhk852-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF referenciadas: `unsloth/Qwen4-35B-A3B-GGUF` (referencia citada en la card del autor; URL no incluida en la informacion proporcionada)
- Guia de uso con PEFT/transformers y `llama.cpp`/Splash: incluida en la README del repositorio del adaptador
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
