# Marino4k/Qwen4-35B-A3B-Uncensored-Lockstep-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-Lockstep-MLX-8bit es una variante afinada mediante LoRA de capas superiores del modelo mlx-community/Qwen4-35B-A3B-Uncensored-v2-MLX-8bit, publicada por el usuario Marino4k el 17 de diciembre de 2026. Se trata de una build en formato MLX cuantizada a 8 bits, pensada para ejecutarse en Apple Silicon a través de MLX y oMLX, con un pipeline declarado de image-text-to-text (multimodal imagen-texto a texto).

El modelo parte de una arquitectura MoE (mixture of experts) de Qwen4 con 35B de parámetros nominales y 3B activos, según el nombre del identificador, y añade un ajuste quirúrgico de solo 1,67 millones de parámetros en las capas 32 a 39. El objetivo declarado del autor es mejorar la fidelidad literal (fechas, rutas, cadenas exactas), reducir el consumo de tokens de razonamiento con etiquetas think y mantener intacto el borrador de decodificación especulativa MTP incluido (mtp.safetensors), de forma que la aceptación de drafts siga siendo alta.

Su relevancia práctica es doble: por un lado, ofrece una receta reproducible de ajuste muy ligero (LoRA de 1,67M de parámetros) que mejora el cumplimiento de instrucciones sin degradar el razonamiento; por otro, demuestra la combinación de MoE cuantizado a 8 bits con decodificación especulativa MTP en MLX, alcanzando según el autor 175,4 tok/s en una ejecución de código de 1.024 tokens sobre un Mac con M5 Max y 128 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) Qwen4; `qwen4_moe` con decodificacion especulativa MTP |
| Parametros totales | 35B segun el identificador del modelo; el recuento no esta verificado por la plataforma |
| Parametros activos | 3B segun el identificador (modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX), unica variante publicada |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`mtp.safetensors` para el drafter MTP incluido) |

Otros datos de la ficha: tamano del repositorio de 61,6 GB, 505 descargas y 4 me gusta en el momento de la consulta, creado el 17 de diciembre de 2026 con ultima actualizacion el 30 de diciembre de 2026. Modelo base: mlx-community/Qwen4-35B-A3B-Uncensored-v2-MLX-8bit.

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia Qwen4 (etiqueta `qwen4_moe`), distribuido en formato MLX cuantizado a 8 bits y con un drafter MTP (Multi-Token Prediction) empaquetado en `mtp.safetensors`, que habilita decodificacion especulativa. Sobre el modelo base se aplico un ajuste LoRA denominado Lockstep: segun la model card, solo 1,67 millones de parametros en las ocho capas superiores (32 a 39) fueron modificados mediante una fusion de dos shards, mientras que los pesos del drafter MTP quedaron intactos bit a bit.

La model card no detalla el volumen de tokens ni la composicion del dataset de entrenamiento del modelo base, ni si hubo fases de RLHF o DPO; esa informacion no esta disponible. La parte especifica de esta release es el ajuste LoRA mencionado, orientado a dos objetivos: reducir reescrituras silenciosas de cadenas literales (fechas, rutas, literales) y recortar razonamiento superfluo con etiquetas think, preservando el comportamiento del modelo base. Ademas, se parchearon las plantillas de chat (`chat_template.jinja` en la raiz y en `tokenizer-compat/`, y `encoding_qwen4.py`) para admitir alias de `reasoning_effort` (por ejemplo, `medium` a `high`, `none` a `off`, `minimal` a `low`) y resolver conflictos entre `enable_thinking=true` y `reasoning_effort="off"` sin devolver un error HTTP 400. Segun el autor, las plantillas permanecen identicas byte a byte a las originales en los valores `high` y `off`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidad multimodal de entrada imagen y texto (`image-text-to-text`), aunque la model card no detalla el alcance (resolucion, tareas de vision soportadas).
- Modo de razonamiento configurable mediante `reasoning_effort` (`off`, `low`, `high` y alias como `none`, `minimal`, `medium`, `xhigh`).
- Cumplimiento mejorado de instrucciones literales: el autor reporta 95,0 % de fidelidad literal con razonamiento desactivado frente a 80,0 % del modelo base.
- Soporte de tool calling / function calling nativo: la validacion en oMLX produce JSON `tool_call` limpio (por ejemplo, `get_weather({"city": "Seattle"})`).
- Decodificacion especulativa mediante MTP incluido, con una tasa de aceptacion de drafts reportada del 85,4 % (637 de 746) y 2,73 tokens por ciclo.
- Modo "uncensored": el autor indica que se preserva el cumplimiento sin censura del modelo base, sin detallar que filtros concretos se retiran.
- Servidor compatible con OpenAI HTTP a traves de oMLX 0.8.6rc2.

## Casos de uso

- Edicion precisa de literales y plantillas: generacion de respuestas con fechas, rutas o identificadores que deben reproducirse exactamente (por ejemplo, `2026/12/09 :: [ALPHA_09]`), gracias a la fidelidad literal del 95 % con `effort=off` documentada por el autor.
- Automatizacion de agentes con tool calling sobre infraestructura OpenAI-compatible: integracion de llamadas a funciones JSON verificadas en oMLX mediante HTTP, util en orquestadores de agentes locales.
- Asistente de codigo de baja latencia en Mac: el rendimiento reportado de 175,4 tok/s en una generacion de 1.024 tokens y 145 tok/s con un prompt de 4,8k (prefill de 2.385 tok/s, TTFT de 0,41 s) lo hace adecuado para autocompletado y generacion asistida en local.
- Flujos con razonamiento controlado para reducir coste de tokens: el alias `reasoning_effort="none"` elimina los tokens think (0 tokens segun validacion) y el autor reporta una reduccion del 35 % en la mediana de tokens think con `effort=high`, util para tuberias con presupuesto de tokens.
- Analisis de imagen y texto en local: al declarar pipeline image-text-to-text, puede emplearse en tareas de descripcion o pregunta-respuesta sobre imagenes, aunque el autor no publica evaluaciones de calidad en vision.
- Investigacion sobre cuantizacion y decodificacion especulativa en MLX: el repo conserva el drafter MTP sin modificar y los cambios LoRA documentados (capas 32-39, 1,67M de parametros), lo que lo convierte en una referencia para reproducir tuning ligero sobre MoE cuantizado a 8 bits.
- Evaluacion comparativa de instrucciones (IFEval-100 Strict): el autor publica 76 % (off) y 80 % (high) frente a 71 % y 76 % del base, util como caso de validacion de adherencia a instrucciones formateadas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparados con el modelo base `mlx-community/Qwen4-35B-A3B-Uncensored-v2-MLX-8bit` bajo prompts y criterios de evaluacion identicos:

| Suite | Base | Lockstep | Notas |
|---|---|---|---|
| Fidelidad literal (`effort=off`) | 80,0 % | 95,0 % | +15,0 puntos |
| Fidelidad literal (`effort=high`) | 45,0 % | 70,0 % | +25,0 puntos |
| IFEval-100 Strict (`effort=off`) | 71,0 % | 76,0 % | +5,0 puntos |
| IFEval-100 Strict (`effort=high`) | 76,0 % | 80,0 % | +4,0 puntos; -35 % tokens think en mediana, -25 % truncaciones |
| IQ Suite (`effort=off`) | 100,0 % | 100,0 % | Paridad |
| IQ Suite (`effort=high`) | 93,3 % | 93,3 % | Paridad; -32 % tokens think en mediana |
| Hard Math (`effort=off`) | 94,0 % | 88,0 % bruto / 94,0 % auditado | El autor atribuye la diferencia a artefactos de extraccion de LaTeX |
| Hard Math (`effort=high`) | 94,0 % | 92,0 % bruto / 96,0 % auditado | Idem |

Metricas de ejecucion en vivo reportadas por el autor en oMLX 0.8.6rc2 sobre un Mac con M5 Max y 128 GB de memoria unificada:

| Prueba | Resultado | Telemetria |
|---|---|---|
| Alias de plantilla y conflictos | 4/4 HTTP 200 | `medium` a `high`, `minimal` a `low`, `none` a `off` (0 think) |
| Fidelidad literal en 2 turnos (`effort=none`, `temp=0.0`) | 2/2 exactos | Preserva la cadena literal y el JSON escapado |
| Tool calling en vivo (`effort=high`) | Correcto | JSON `<tool_call>` nativo |
| Decodificacion Lightning MTP (codigo, 1.024 tokens) | 175,4 tok/s | Aceptacion de drafts 85,4 % (637/746), 2,73 tok/ciclo |
| Chat con prompt de 4,8k (`effort=xhigh`, `temp=1.0`) | 145 tok/s | Prefill 2.385 tok/s, TTFT 0,41 s |

No hay resultados publicados de MMLU, HumanEval ni GSM8K en la informacion disponible; las cifras anteriores proceden unicamente de la model card del autor y no estan verificadas por un tercero.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon con MLX u oMLX; no se publican pesos GGUF ni safetensors para CUDA. La model card indica como no recomendado su uso con 48 GB o menos de memoria unificada.
- Tamano del checkpoint en disco: aproximadamente 57,4 GiB segun el autor; en memoria residente, aproximadamente 37 GiB con SSD N-gram Offload activado y aproximadamente 20,5 GB adicionales de tabla PLE/N-gram que se mantienen en memoria unificada si el offload se desactiva.
- Guia de memoria unificada por la model card: 128 GB o mas con offload desactivado (recomendado para rendimiento maximo); 96 GB con offload desactivado para un solo modelo y activo para contexto largo; 64 GB con offload obligatorio; 48 GB o menos no recomendado.
- Hardware de referencia en las pruebas del autor: Mac con M5 Max y 128 GB de memoria unificada, con un limite por defecto de GPU en macOS de aproximadamente 72 GB en ese equipo y aproximadamente 48 GB en equipos de 64 GB.
- Despliegue: MLX y el servidor oMLX 0.8.6rc2 con la API HTTP compatible con OpenAI; ajustes recomendados: Trust Remote Code activado (necesario para `tokenization_qwen4.py` / `encoding_qwen4.py`) y Lightning MTP activado para usar el drafter incluido.
- Latencia y throughput reportados: 175,4 tok/s en generacion de codigo de 1.024 tokens con MTP; 145 tok/s con 2.385 tok/s de prefill y 0,41 s de TTFT sobre un prompt de 4,8k tokens. El offload a SSD reduce la velocidad de decodificacion aproximadamente un 5 % segun el autor, sin perdida de calidad.
- No hay datos de VRAM, latencia ni throughput para GPU NVIDIA, AMD o para despliegue con vLLM, TGI, llama.cpp u Ollama; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Rendimiento / notas |
|---|---|---|---|---|---|
| Marino4k/Qwen4-35B-A3B-Uncensored-Lockstep-MLX-8bit | 35B totales, 3B activos (segun identificador) | no disponible | MLX safetensors 8-bit | Apache 2.0 | Fidelidad literal 95 % (off) / 70 % (high); 175,4 tok/s en M5 Max |
| mlx-community/Qwen4-35B-A3B-Uncensored-v2-MLX-8bit (modelo base) | 35B totales, 3B activos | no disponible | MLX safetensors 8-bit | no disponible en la informacion | Fidelidad literal 80 % (off) / 45 % (high); IFEval 71 % / 76 % |
| Otros modelos de 30-40B MoE o densos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa directa disponible se limita al modelo base; no se han encontrado en la informacion proporcionada datos de alternativas de la misma categoria para comparar parametros, contexto, rendimiento ni disponibilidad.

## Limitaciones y advertencias

- El aviso de transparencia del autor indica que con temperaturas altas de muestreo (`temp=1.0`, `effort=xhigh`) los sesgos profundos del preentrenamiento de Qwen4 pueden reaparecer en ediciones literales dificiles, como el formateo de fechas con barra a guion; la adherencia literal es mas fiable con `temp=0.0` o `reasoning_effort="none"`.
- El peso del modelo base es de Qwen4-35B-A3B-Uncensored: la etiqueta `uncensored` implica que el modelo no ha recibido un ajuste de alineamiento orientado a rechazar contenido, con el consiguiente riesgo de agujeros de seguridad para uso en produccion.
- Riesgo de alucinacion no evaluado en la model card; las unicas pruebas publicadas (IFEval, IQ Suite, Hard Math, fidelidad literal) provienen del autor y no estan verificadas por terceros.
- Idioma soportado: solo ingles declarado; no hay evaluacion en castellano ni garantia de calidad multilingue.
- Longitud de contexto no disponible: no puede planificarse su uso en tareas de contexto largo sin verificacion propia.
- Los resultados de Hard Math brutos caen del 94 % al 88 % (off) y del 92 % (high); el autor los atribuye a artefactos de extraccion de LaTeX y reporta una auditoria manual con paridad, pero no se publica el metodo de auditoria.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de cambios. No obstante, al tratarse de una obra derivada de un modelo base cuyos datos de entrenamiento y licencia original no se detallan en la informacion disponible, conviene revisar la licencia del modelo base antes de un despliegue comercial.
- Compatibilidad limitada a Apple Silicon y MLX; la ejecucion requiere activar Trust Remote Code, lo que implica ejecutar codigo Python del repositorio (tokenizer y encoding).
- En equipos de 64 GB o menos es obligatorio el SSD N-gram Offload, con aproximadamente un 5 % menos de velocidad; en equipos de 48 GB o menos el uso no esta recomendado.
- El modelo base esta cuantizado a 8 bits: la cuantizacion introduce perdida de precision no cuantificada en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Marino4k/Qwen4-35B-A3B-Uncensored-Lockstep-MLX-8bit
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-Uncensored-v2-MLX-8bit
- Paper, blog, repositorio de oMLX, demos: no disponibles en la informacion proporcionada (la model card referencia el logo `assets/lockstep-logo.png` y las versiones oMLX 0.8.6rc2, pero no se han facilitado URL).
