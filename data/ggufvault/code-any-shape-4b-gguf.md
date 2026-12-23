# ggufvault/code-any-shape-4b-GGUF

## Resumen

`code-any-shape-4b-GGUF` es la distribucion cuantizada en formato GGUF del modelo multimodal `Dyfcalid/code-any-shape-4b`, publicada por el usuario `ggufvault`. El modelo base deriva de la linea `Qwen/Qwen3.5-4B` y esta especializado en generacion de codigo a partir de imagenes, con enfasis declarado en tareas de image-to-3D, CAD y sintesis de programas. Con 4.205.751.296 parametros (~4,54B segun la model card), arquitectura `Qwen3_5ForConditionalGeneration` y licencia Apache 2.0, se posiciona como una opcion compacta para entornos con recursos limitados que necesitan capacidades de vision-lenguaje combinadas con generacion de codigo.

La relevancia de esta publicacion radica en que ofrece pesos listos para ejecutar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI mediante cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M), lo que reduce la barrera de entrada para probar el modelo en GPU de consumo. El repositorio ocupa 10,1 GB e incluye ficheros `mmproj` para el codificador visual, lo que permite el pipeline `image-text-to-text` completo en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, base Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4,54B segun model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repo separado `-i1-GGUF` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros `mmproj` para vision) |
| Pipeline | `image-text-to-text` |
| Dataset de entrenamiento | `Dyfcalid/CAS-600K` (segun metadatos del modelo base) |
| Chat template | ChatML (Qwen / Thinking-Ready), compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, una variante multimodal de la familia Qwen3.5 que combina un backbone de lenguaje con un codificador visual, gestionado mediante ficheros `mmproj` en el ecosistema GGUF. La plantilla de chat Jinja2 embebida incluye manejo explicito de imagenes y videos mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), lo que confirma el soporte nativo de entradas visuales. El modelo base se entreno sobre el dataset `Dyfcalid/CAS-600K`, orientado segun los tags a tareas de image-to-3D, CAD y sintesis de programas.

La cuantizacion la realiza `ggufvault` mediante conversion estatica K-Quant con llama.cpp, calibrada con el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)". La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, buscando una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion detallada del dataset `CAS-600K` ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo a partir de imagenes: el pipeline `image-text-to-text` permite producir codigo (incluido codigo para CAD o reconstruccion 3D) a partir de capturas, esquemas o fotografias.
- Razonamiento multimodal: soporte de imagenes y videos en la plantilla de chat, con conteo y etiquetado opcional de elementos visuales (`add_vision_id`).
- Tool calling / function calling: la plantilla Jinja incluye bloque `<tools>` y formato `<tool_call>` con argumentos JSON.
- Modo thinking: la plantilla se declara "Thinking-Ready" y el modelo base pertenece a la familia Qwen3.5, que emplea etiquetas think para razonamiento explicito.
- Conversacion multi-turno con formato ChatML y tokens EOS especificos.
- Capacidades multilingues: limitadas a ingles segun los metadatos (`language: en`).
- Compatibilidad con endpoints: el repo incluye el tag `endpoints_compatible`.
- No se documentan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Generacion de codigo CAD desde bocetos: el modelo puede recibir una imagen de un diseno o esquema y producir codigo parametrizado (por ejemplo, scripts de OpenSCAD o FreeCAD) gracias a su entrenamiento declarado en image-to-3D y CAD.
- Reconstruccion 3D asistida por codigo: a partir de fotografias de objetos, generar scripts que reconstruyan geometria aproximada, util en prototipado rapido y educacion.
- Asistentes de programacion con contexto visual: integrado en IDEs o herramientas de chat que aceptan capturas de pantalla de errores, diagramas de arquitectura o interfaces para generar o corregir codigo.
- Pipelines de sintesis de programas en local: al ejecutarse via llama.cpp u Ollama con cuantizacion Q4_K_M, permite desplegar generacion de codigo en estaciones de trabajo sin GPU de datacenter.
- Automatizacion de documentacion tecnica: a partir de diagramas o capturas de esquemas electricos/mecanicos, generar descripciones y codigo de apoyo.
- Agentes con tool calling: el soporte de `<tools>` y `<tool_call>` permite construir agentes que consulten APIs o ejecuten funciones a partir de instrucciones visuales y textuales.
- Prototipado educativo en vision-lenguaje: modelo de ~4,5B ejecutable en GPU de consumo para experimentar con tareas image-to-text y code generation sin infraestructura cloud.

## Benchmarks y rendimiento

La model card no incluye resultados numericos de benchmarks propios. Remite a una figura externa de la pagina de `Qwen/Qwen3.5-4B` (imagen alojada en `qianwen-res.oss-accelerate-overseas.aliyuncs.com`) sin tabular valores. No se han publicado resultados de benchmarks en la informacion disponible para el modelo cuantizado ni para el modelo base `Dyfcalid/code-any-shape-4b`.

## Requisitos de hardware

- VRAM estimada para inferencia (4,54B parametros, solo pesos):
  - Q8_0: ~4,8-5,0 GB
  - Q6_K: ~3,7-3,9 GB
  - Q5_K_M: ~3,2-3,4 GB
  - Q4_K_M: ~2,7-2,9 GB
  - Adicionalmente, el `mmproj` para vision anade entre varios cientos de MB y ~1 GB segun resolucion de imagen.
- GPU recomendadas: cualquier GPU con >=6 GB de VRAM para Q4_K_M con vision; RTX 3060 12 GB, RTX 4070, RTX 4090 para margen amplio; A100/H100 no son necesarias pero soportan el modelo con holgura.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en GPUs de 8 GB con Q4_K_M y resolucion de imagen moderada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo declara compatibilidad con `endpoints_compatible`.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/code-any-shape-4b-GGUF` | ~4,54B | No disponible | Imagen + texto -> texto/codigo | Apache 2.0 | GGUF en HF |
| `Qwen/Qwen3.5-4B` (upstream) | ~4B | No disponible | Texto (y variantes multimodales) | Apache 2.0 | HF |
| `Dyfcalid/code-any-shape-4b` (base) | ~4,54B | No disponible | Imagen + texto -> texto/codigo | Apache 2.0 | HF |
| `ggufvault/code-any-shape-4b-i1-GGUF` | ~4,54B | No disponible | Imagen + texto -> texto/codigo | Apache 2.0 | GGUF iMatrix en HF |

La comparativa con modelos de otras familias (por ejemplo, Llama 3.2 Vision 11B o PaliGemma) no se incluye porque no hay datos de rendimiento publicados en la informacion disponible que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; en tareas de generacion de codigo CAD/3D el riesgo de geometria incorrecta o codigo no ejecutable es relevante.
- Longitud de contexto no documentada: no se puede garantizar el manejo de entradas largas ni de multiples imagenes de alta resolucion.
- Calidad de cuantizacion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision; para tareas de codigo sensible conviene usar Q6_K o Q8_0.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento (`Dyfcalid/CAS-600K`) deben verificarse por separado para confirmar que no imponen restricciones adicionales.
- Modelo de nicho: la especializacion en image-to-3D/CAD puede degradar el rendimiento en tareas generales de chat o codigo no visual respecto al Qwen3.5-4B original.
- Repositorio con 0 likes y fecha de creacion muy reciente: no hay validacion comunitaria ni evaluaciones independientes disponibles.
- El pipeline `image-text-to-text` requiere cargar el `mmproj`; un uso solo texto sin el proyector visual puede no reproducir el comportamiento esperado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/code-any-shape-4b-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Repositorio iMatrix alternativo: https://huggingface.co/ggufvault/code-any-shape-4b-i1-GGUF
- Upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Dyfcalid/CAS-600K
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
