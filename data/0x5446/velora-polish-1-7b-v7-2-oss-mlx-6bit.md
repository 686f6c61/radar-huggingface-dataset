# 0x5446/Velora-Polish-1.7B-v7.2-OSS-mlx-6bit

## Resumen

Velora-Polish-1.7B-v7.2-OSS-mlx-6bit es una cuantizacion MLX de 6 bits del modelo Velora-Polish-1.7B-v7.2-OSS, un fine-tuning de Qwen/Qwen3-1.7B desarrollado por 0x5446 para la aplicacion Velora 2.0 en Apple Silicon. El modelo resuelve una tarea muy concreta: pulir transcripciones de voz dictadas, traducir en dos pasos y ejecutar comandos de voz mediante reescrituras in situ, todo con un contrato XML multitarea unificado (`velora_format.txt = v7.2`) y `enable_thinking=False`.

El objetivo de esta variante de 6 bits es la inferencia en el dispositivo en Macs con 8-16 GB de memoria unificada, con un peso en disco de 1,3 GB y decodificacion especulativa auto-generada que el autor cifra en torno a 0,3 s. Es relevante porque ofrece una alternativa Apache-2.0, privada y local, a las APIs de dictado en la nube, con soporte principal de ingles y chino (incluido code-switching ZH-EN) y soporte secundario de japones, coreano, frances, aleman y espanol heredado de Qwen3.

La arquitectura subyacente es la de Qwen3-1.7B (transformer denso) con un adaptador LoRA fusionado en el modelo de referencia BF16 y posteriormente cuantizado a MLX 6-bit con `group_size=64`. El contexto y el numero exacto de parametros activos no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) con fine-tuning LoRA; cuantizacion MLX (`q_bits=6`, `group_size=64`) |
| Parametros totales | Heredados de Qwen3-1.7B; el recuento exacto no esta verificado en la ficha del repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit (esta variante); el repo de referencia BF16 usa safetensors |
| Idiomas soportados | Ingles, chino, japones y coreano (declarados); soporte secundario de frances, aleman y espanol heredado de Qwen3 segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (6-bit); repo de referencia en safetensors BF16 + adaptador LoRA en `adapter/` |
| Tamano del repo | 1,4 GB (peso en disco verificado de 1,3 GB) |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3-1.7B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de generacion de texto, y se especializa mediante un fine-tuning LoRA sobre un contrato multitarea XML etiquetado (`velora_format.txt = v7.2`) compartido con el modelo hermano de 4B (`Velora-Polish-4B-v7.2-OSS-mlx-6bit`). Las tareas se seleccionan con etiquetas como `<mode>dictate</mode>`, `<mode>translate</mode>` y `<mode>command</mode>`, y la inferencia se ejecuta con `enable_thinking=False` y temperatura 0,0 en las evaluaciones publicadas. La variante de 6 bits se cuantiza desde el modelo BF16 de referencia (`0x5446/Velora-Polish-1.7B-v7.2-OSS`) con `q_bits=6` y `group_size=64`.

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. La model card si indica que todas las particiones publicas de fine-tuning se filtraron con dos pasadas de eliminacion de PII y entidades internas, y se auditaron para comprobar que no hubiera solapamiento entre entrenamiento y evaluacion. La innovacion tecnica destacada por el autor es la decodificacion especulativa auto-generada ("Speculative Self-Drafting") para reducir la latencia en Apple Silicon de 8 y 16 GB. Todas las etiquetas de razonamiento tipo think se suprimen (0 fugas registradas en las pruebas de paridad).

## Capacidades

- Pulido de transcripciones de voz: limpieza de muletillas, tartamudeos y autocorrecciones habladas en modo `dictate`.
- Estructuracion de texto: parrafos conscientes del tema y listas numeradas `1. / 2. / 3.`, con proteccion contra listas espurias en prosa (90,0% en `E_struct_v72`, 100% de precision en negativos).
- Condicionamiento por terminos (`<terms>`): recuperacion de errores foneticos de ASR e ignorado de terminos distractores no pronunciados (95,8% en `E2`, 0,0% de alucinacion de distractores en `E_en_dev_v72`).
- Traduccion en dos pasos con streaming: principal en EN↔ZH y code-switching ZH-EN; secundaria en JA, KO, FR, DE y ES.
- Comandos de voz con reescritura in situ: `<delivery>` con acciones `insert`, `notify` y `replace` (100% en `E7`, 60/60).
- Normalizacion de texto hablado a numeros y formatos (ITN al 100% en `E3`).
- Conciencia de categoria de aplicacion: `chat|code|doc|email|search|general`.
- Generacion de texto conversacional en cuatro idiomas declarados (en, zh, ja, ko).
- No se documentan capacidades de vision, audio nativo ni tool calling generico; el control se realiza mediante el contrato XML propietario.

## Casos de uso

- Dictado en el escritorio de macOS: el modelo se integra en Velora 2.0 y pulsa dictados largos en tiempo real en Macs de 8-16 GB, eliminando muletillas y respetando la categoria de la app activa (correo, codigo, chat).
- Traduccion bilingue EN-ZH en reuniones o mensajeria: el modo `translate` en dos pasos preserva listas (100%) y estructura de parrafos (91,7%), adecuado para notas de reunion traducidas al instante.
- Comandos de voz sin manos: las acciones `insert`, `notify` y `replace` con 100% de acierto en `E7` sirven para dictar correos, enviar notificaciones o reescribir selecciones en el editor.
- Limpieza de transcripciones de reuniones: `E4` registra 100% sin fuga de respuestas y 97,4% de similitud media de edicion, util para pasar de transcripcion bruta a actas legibles.
- Correccion de errores foneticos de ASR: el condicionamiento con `<terms>` recupera nombres propios y terminos tecnicos mal transcritos, aportando fiabilidad en dictados de dominios especificos.
- Privacidad en entornos regulados: al ejecutarse localmente con Apache-2.0 y sin llamadas a la nube, encaja en flujos con datos personales o internos que no pueden salir del dispositivo.
- Edicion asistida en pipelines de documentacion: la salida estructurada (listas 1-2-3, parrafos) permite alimentar generadores de documentacion o notas tecnicas.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo BF16 de referencia, evaluado de forma determinista (`temp=0.0`, `enable_thinking=False`) en NVIDIA A10G sobre 386 items retenidos. Los datos de paridad y latencia de la variante MLX 6-bit en Apple Silicon no se incluyen en la informacion disponible.

| Suite de evaluacion | Resultado | Notas |
|---|---:|---|
| `E2` Tech Code-Switch & AEC (72 casos) | 70,8% exacto en positivos / 8,3% falsa edicion en negativos (2/24) | Contexto 45,8%, `<terms>` 95,8% |
| `E3` Format Structure (64 casos) | 96,8% List F1 / 100% Para / 100% negativos sin lista | Retencion literal 96,6%, ITN 100% |
| `E4` Short Work Dictation (60 casos) | 100% sin fuga de respuesta / 96,6% literal | Similitud media de edicion 97,4% |
| `E6` Two-Step Translate (60 casos) | 100% script / 96,2% struct / 98,0% literal | 100% preservacion de listas, 91,7% de parrafos |
| `E7` Voice Command `<delivery>` (60 casos) | 100,0% (60/60) | insert 20/20, notify 20/20, replace 20/20 |
| `E_struct_v72` Hard Structure (40 casos) | 90,0% global / 100,0% precision en negativos | Parrafos multiples, listas 1-2-3 y prosa pura |
| `E_en_dev_v72` Pure EN Dev (30 casos) | 90,0% global / 0,0% alucinacion de distractores | 100% recall de hotwords foneticas (6/6), 100% prosa larga sin lista |

## Requisitos de hardware

- VRAM/memoria para esta cuantizacion 6-bit: 1,3 GB en disco; el autor indica Macs Apple Silicon con 8-16 GB de memoria unificada (perfil "Fast tier" de Velora 2.0).
- El modelo de referencia BF16 ocupa aproximadamente 3,5 GB.
- GPU recomendadas: Apple Silicon (M1 o superior) en memoria unificada; la evaluacion de calidad se ejecuto en NVIDIA A10G sobre la version BF16.
- Cabe en GPU de consumo: no hay datos para GPU NVIDIA/AMD de consumo; la cuantizacion 6-bit esta orientada a Apple Silicon via MLX.
- Verificacion registrada: `Apple M1 (Virtual)` con 7 GB de memoria unificada, 3/3 pruebas de paridad Metal deterministas superadas (`en_self_correct_list`, `en_distractor_zero_halluc`, `zh_en_codeswitch`, sin fugas de etiquetas think).
- Opciones de despliegue: libreria `mlx` (MLX) y la aplicacion Velora 2.0 (`brew install --cask 0x5446/velora/velora`); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput: el autor menciona decodificacion especulativa auto-generada en torno a 0,3 s en Macs de 8 y 16 GB; no se publican metricas detalladas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Velora-Polish-1.7B-v7.2-OSS-mlx-6bit | 1,7B (no verificado) | No disponible | Pulido de voz y comandos en Apple Silicon | Apache-2.0 | Variante MLX 6-bit; 1,3 GB en disco |
| Velora-Polish-4B-v7.2-OSS-mlx-6bit | 4B (hermano mayor) | No disponible | Mismo contrato v7.2 | Apache-2.0 | Pensado para Macs de 24 GB o mas |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en esta ficha | Generacion de texto general | Apache-2.0 | Modelo base; sin fine-tuning de dictado |
| Velora-Polish-1.7B-v7.2-OSS (BF16) | 1,7B | No disponible | Referencia BF16 + LoRA | Apache-2.0 | Ocupa aproximadamente 3,5 GB |

## Limitaciones y advertencias

- El rendimiento en la tarea de code-switching tecnico (`E2`) es el mas bajo publicado: 70,8% de exactitud en positivos y 8,3% de falsas ediciones en negativos.
- Los benchmarks corresponden al modelo BF16; no hay metricas de calidad publicadas para la cuantizacion MLX 6-bit en Apple Silicon.
- El contexto maximo no esta documentado en la informacion disponible, lo que impide planificar dictados extremadamente largos.
- El soporte principal es EN↔ZH; JA, KO, FR, DE y ES se heredan de Qwen3 con calidad no evaluada publicamente.
- Puede existir sesgo linguistico hacia el ingles y el chino derivado del modelo base y del dataset de dictado.
- Riesgo de alucinacion en terminos `<terms>` mitigado pero no eliminado (0,0% en el conjunto de desarrollo en ingles).
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales documentadas, pero se debe respetar la licencia del modelo base Qwen3-1.7B.
- El modelo depende del contrato XML v7.2 (`enable_thinking=False`); un uso fuera de ese contrato no esta garantizado.
- La variante MLX requiere Apple Silicon; no esta pensada para GPU CUDA sin reconversion.
- Repo con 0 descargas y 0 likes en el momento de la ficha; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.2-OSS-mlx-6bit
- Modelo base BF16: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.2-OSS
- Hermano 4B: https://huggingface.co/0x5446/Velora-Polish-4B-v7.2-OSS-mlx-6bit
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio web: https://velora.novabox.ai
- Repositorio de codigo: https://github.com/0x5446/velora
- Blog de arquitectura (decodificacion especulativa MLX): https://velora.novabox.ai/blog/speculative-mlx/
