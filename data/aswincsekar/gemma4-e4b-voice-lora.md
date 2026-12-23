# aswincsekar/gemma4-e4b-voice-lora

## Resumen

`aswincsekar/gemma4-e4b-voice-lora` es un adaptador LoRA para el modelo base `google/gemma-4-E4B-it`, orientado a agentes de voz conversacionales en modo full-duplex (conversacion telefonica simultanea) y a la emision de llamadas a herramientas durante el flujo de dialogo. Lo publica el desarrollador aswincsekar como complemento del proyecto `gemma4-duplex-voice` (versiones v10 a v12), y ensena al modelo base a producir respuestas habladas naturales en ingles, hindi coloquial y tamil coloquial, sin formato Markdown ni plantillas enciclopedicas.

El adaptador no modifica el conocimiento del modelo base: ajusta el estilo de respuesta (cadencia de llamada telefonica, frases cortas de una o dos oraciones), la fidelidad de idioma y la sintaxis de emision de herramientas. Se distribuye en dos formatos, uno para MLX en Apple Silicon y otro en PEFT para CUDA, con rango 16 en ambos casos. Su relevancia actual radica en que reduce el prompt de sistema necesario hasta unos 420 tokens (un 65 % menos que sin adaptar), lo que permite tiempos de primer token de entre 85 y 200 ms en Apple Silicon.

El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only (modelo base Gemma 4 E4B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no se incluye en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en bf16/fp16) |
| Idiomas soportados | Ingles (en), hindi (hi), tamil (ta) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX LoRA: `adapters.safetensors` + `adapter_config.json`; PEFT LoRA: `peft/adapter_model.safetensors` + `peft/adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con dropout 0,05 sobre las proyecciones de atencion y MLP del modelo base (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). En el formato MLX se usa `rank=16` y `scale=1.1` en bf16/fp16 (67 MB); en el formato PEFT se usa `rank=16` y `alpha=32` (133 MB). El repositorio no incluye los pesos del modelo base, solo los del adaptador.

El entrenamiento se realizo sobre un conjunto curado de dialogos telefonicos y de uso de herramientas multi-turno en ingles, hindi y tamil, con mas de 600 turnos y entidades estrictamente disjuntas respecto al conjunto de evaluacion. La perdida de validacion paso de 1,9504 a 0,0508 en 150 pasos con tamano de lote efectivo 8. No se documenta en la informacion disponible si hubo RLHF, DPO u otras etapas de alineacion adicionales.

## Capacidades

- Generacion de texto conversacional con cadencia de llamada telefonica: frases de una o dos oraciones, sin Markdown, sin vinetas y sin repetir la pregunta del usuario.
- Emision de llamadas a herramientas con sintaxis `<TOOL name="..." args='{...}' />`, con argumentos normalizados en ingles y como maximo una senal breve de espera en el idioma del usuario.
- Supresion de llamadas a herramientas espurias al sintetizar respuestas a partir de resultados de herramientas (`[TOOL_RESULT]`).
- Fidelidad de idioma: el ingles con acento indio que menciona ciudades, estados o lideres indios permanece en ingles hablado; los turnos en hindi y tamil permanecen en hindi y tamil coloquiales.
- Soporte de modo full-duplex (conversacion simultanea) a traves del proyecto `gemma4-duplex-voice`.
- Multilingue limitado a ingles, hindi y tamil.
- No se documentan capacidades de vision, audio nativo ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al cliente telefonica automatizada: el adaptador produce respuestas habladas cortas y naturales en ingles, hindi y tamil, adecuadas para un agente de voz que gestiona llamadas multi-turno sin salidas con formato Markdown que rompan la sintesis de voz.
- Agente de voz full-duplex en tiempo real: integrado en `gemma4-duplex-voice`, permite conversacion simultanea con tiempos de primer token de 85 a 200 ms en Apple Silicon gracias al prompt reducido a unos 420 tokens.
- Reserva de citas y gestion de agenda por voz: la emision de llamadas a herramientas con argumentos normalizados en ingles permite invocar APIs de calendario mientras el usuario habla en hindi o tamil.
- Asistente de voz para consultas de informacion con herramientas: el adaptador evita llamadas a herramientas repetidas al sintetizar los resultados, lo que reduce latencia y coste en pipelines de consulta.
- Prototipado local en Apple Silicon: el formato MLX (67 MB) se ejecuta con `mlx-vlm` o `mlx-lm` sin GPU dedicada, adecuado para desarrollo y pruebas en portatiles Mac.
- Despliegue en Cloud Run con GPU L4: el formato PEFT (133 MB) se carga con `transformers` y `peft` en CUDA, pensado para servicios de voz en produccion con menor requisito de VRAM que el modelo base completo.
- Evaluacion de tecnicas de adaptacion LoRA para dialogos hablados multilingues: el repositorio documenta hiperparametros y curva de perdida, util como referencia para experimentos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida de validacion del entrenamiento (de 1,9504 a 0,0508 en 150 pasos) y el rango estimado de tiempo de primer token (85-200 ms en Apple Silicon con el prompt reducido).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador MLX ocupa 67 MB y el PEFT 133 MB, pero el modelo base Gemma 4 E4B debe cargarse aparte y su huella no se detalla en la informacion disponible.
- GPU recomendadas: Apple Silicon (MLX) para el formato `adapters.safetensors`; GPU CUDA como Cloud Run L4 para el formato PEFT.
- Cabe en consumer GPU: no disponible; el formato MLX esta pensado para Apple Silicon, no para GPU NVIDIA de consumo.
- Opciones de despliegue: `mlx-vlm` / `mlx-lm` (Apple Silicon), `transformers` + `peft` (CUDA), y el CLI `voice-agent` del proyecto `gemma4-duplex-voice` con perfiles `assistant` y opcion `--no-lora`.
- Latencia y throughput estimados: tiempo de primer token de 85 a 200 ms en Apple Silicon con el prompt reducido a unos 420 tokens; no se documenta throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base `google/gemma-4-E4B-it` sin adaptar, frente al cual el adaptador reduce el prompt de sistema en un 65 % (hasta unos 420 tokens) y anade las capacidades de dialogo telefonico y emision de herramientas descritas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aswincsekar/gemma4-e4b-voice-lora | Adaptador LoRA r=16 (67 MB MLX / 133 MB PEFT) | No disponible | Sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador no incluye el modelo base: es necesario descargar `google/gemma-4-E4B-it` por separado y verificar que su licencia sea compatible con el uso previsto.
- Cobertura linguistica limitada a ingles, hindi y tamil; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- El conjunto de entrenamiento tiene mas de 600 turnos, un volumen reducido que puede provocar sobreajuste a los estilos y entidades del conjunto curado.
- Riesgo de alucinacion heredado del modelo base; el adaptador no incorpora mecanismos de verificacion factual.
- La sintaxis de llamadas a herramientas (`<TOOL name="..." args='{...}' />`) es especifica de este adaptador y del proyecto `gemma4-duplex-voice`; no es un formato estandar y requiere un parser compatible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (23 de diciembre de 2026), por lo que no existe validacion de la comunidad.
- No se documentan resultados de benchmarks ni evaluaciones independientes de calidad o seguridad.
- La licencia apache-2.0 del adaptador no exime de cumplir las condiciones de uso del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aswincsekar/gemma4-e4b-voice-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Proyecto `gemma4-duplex-voice`: https://github.com/aswincsekar/gemma4-duplex-voice
