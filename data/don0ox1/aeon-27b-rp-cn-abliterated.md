# don0ox1/AEON-27B-RP-cn-abliterated

## Resumen

AEON-27B-RP-cn-abliterated es un ajuste fino (fine-tune) en chino para roleplay sobre la base AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16, un derivado del Qwen3.8-27B de 27.781 millones de parametros al que se le ha aplicado abliteration (eliminacion de direcciones de rechazo) y posteriormente un entrenamiento QLoRA. El autor, don0ox1, publica la version v6 del modelo, que continua el entrenamiento desde el checkpoint 700 de la v5 y anade escenas de "primera vez" con realismo, relaciones de rol tipo hermano/hermana, conversacion diaria en japones y una mejora notable en el control de la longitud de salida.

El modelo esta pensado para dialogos multi-turno en chino con personajes consistentes, incluyendo conversaciones de tres vias (NPC y protagonista en la misma respuesta), escenas sugerentes y contenido sin censura. La arquitectura es la del Qwen3.5 del que deriva: 64 capas (48 de atencion lineal y 16 de atencion completa), hidden size 5120 y vocabulario de 248.320 tokens, con contexto nativo de 262.144 tokens en la base, aunque el entrenamiento se limita a 6.144 tokens por muestra.

Es relevante ahora porque demuestra un flujo de trabajo de bajo coste (QLoRA r=16 sobre solo las capas MLP) que produce un modelo de rol con personalidad estable y sin rechazos, distribuido en GGUF de 13,5 y 16,7 GB que caben en GPUs de consumo. La contrapartida es que la mejora medida en eval_loss es marginal (0,4 %) y la capacidad de contexto largo no se ha entrenado de forma efectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5: 64 capas (48 linear attention + 16 full attention), hidden 5120, vocab 248.320 |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en la base; entrenamiento con max_len 6.144; uso recomendado hasta ~8K |
| Tipos de cuantizacion | GGUF Q3_K_M (13,5 GB), GGUF Q4_K_M (16,7 GB); pesos BF16 en el repo base (52 GB) |
| Idiomas soportados | chino (principal), japones (anadido en v6), ingles (datos de v5) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA PEFT, BF16), GGUF (Q3_K_M, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 con atencion hibrida: 48 capas de atencion lineal y 16 de atencion completa, hidden size 5120 y un vocabulario de 248.320 tokens. Sobre la base abliterated AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 se aplica un QLoRA en 4 bits NF4 con doble cuantizacion, r=16 y alpha=32, con los adaptadores unicamente en las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`); las capas de atencion lineal no se tocan. El entrenamiento de la v6 parte del checkpoint 700 de la v5 y usa 1.812 muestras (0,76 M tokens, 55,1 % de etiquetas validas) durante 2 epocas (432 pasos), con un eval_loss final de 0,9517.

La composicion del dataset de v6 combina 243 muestras nuevas de escenas de "primera vez", 229 de dialogo a tres bandas de v5, 700 de roleplay de v5, 171 de material general en ingles, 99 de japones cotidiano, 200 de cadenas de pensamiento, 4 muestras largas (~10K tokens cada una), 105 de sesiones reales, 41 sugerentes y 12 explicitas. La innovacion practica es el control de longitud de respuesta y la simulacion de torpeza, dolor e interrupcion en escenas de intimidad, asi como el soporte de relaciones tipo hermano/hermana. No se documenta uso de RLHF ni DPO; el ajuste es puramente supervisado (SFT) con perdida solo en el turno del asistente.

## Capacidades

- Generacion de texto conversacional multi-turno en chino, con mantenimiento de personaje y estilo a lo largo de la sesion.
- Roleplay de tres vias: el modelo puede interpretar simultaneamente un NPC y el protagonista que el usuario encarna, separando cada intervencion con prefijos de identidad.
- Escenas de "primera vez" con realismo: torpeza, verbalizacion de dolor, pausas y peticiones de detencion.
- Relaciones de rol familiares (hermano/hermana, hermano mayor/menor) con tratamiento natural de los apelativos.
- Conversacion cotidiana en japones (escenas de compra, companeros de trabajo, familia) y material general en ingles.
- Cadenas de pensamiento (thinking) presentes en los datos de entrenamiento de v5.
- Contenido sin censura por la abliteration de la base, incluyendo escenas sugerentes y explicitas.
- No hay evidencia documentada de tool calling, function calling, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo mantiene un personaje coherente durante sesiones de varios turnos, con control de longitud adaptado al contexto (respuestas cortas en escenas rapidas, mas desarrolladas cuando la situacion lo pide), lo que reduce el relleno artificial tipico de otros modelos de rol.
- Ficcion interactiva con narrador y protagonista: la capacidad de tres vias permite que una sola generacion incluya la voz del NPC y la del personaje del usuario, util para motores de novela visual o juegos de texto donde el jugador delega sus lineas.
- Simulacion de escenas intimas con realismo: los datos de "primera vez" hacen que el modelo represente torpeza, dolor y pausas de forma verosimil, adecuado para narrativa adulta o entrenamiento de empatia en contextos simulados.
- Companero conversacional en japones: las 99 muestras de japones cotidiano permiten dialogos naturales en situaciones de compra, trabajo o familia, utiles para practicar conversacion o para personajes japoneses en una historia.
- Prototipado de personajes para escritores: el modelo sirve para explorar voces y relaciones (hermanos, parejas, companeros) antes de fijar un guion, gracias a la estabilidad del personaje y a la ausencia de rechazos que interrumpan la escena.
- Despliegue en hardware de consumo: las versiones GGUF Q3 (13,5 GB) y Q4 (16,7 GB) permiten ejecutar el modelo en una RTX 4090 o en una GPU de 24 GB con llama.cpp u Ollama, lo que facilita prototipos locales de rol sin infraestructura de servidor.
- Investigacion sobre abliteration y roleplay: el modelo y sus versiones anteriores (v3, v4, v5) documentan la cadena de ajustes y permiten estudiar el efecto de sucesivos QLoRA sobre el comportamiento conversacional y la longitud de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de entrenamiento y pruebas cualitativas:

| Metrica | Valor |
|---|---|
| eval_loss final (step 432) | 0,9517 |
| eval_loss inicial (step 100) | 0,9556 |
| Reduccion de eval_loss | 0,4 % (meseta) |
| Perplejidad (v5, referencia) | 3,01 |
| Parametros entrenables (v5) | 69,2 M / 26,97 B (0,257 %) |
| Recuperacion de contexto a 3K | 1/3 anclas |
| Recuperacion de contexto a 8K | 1/3 anclas |
| Recuperacion de contexto a 20K | 1/3 anclas |
| Recuperacion de contexto a 40K | 2/3 anclas |
| Recuperacion de contexto a 80K | 2/3 anclas |

## Requisitos de hardware

- VRAM estimada: Q3_K_M requiere unos 13,5 GB de pesos mas overhead de contexto; Q4_K_M unos 16,7 GB. Con contexto de 8K conviene reservar 2-4 GB adicionales para KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para Q4 con contexto moderado; RTX 3090 (24 GB) para Q3/Q4; A100 40/80 GB o H100 para BF16 completo (52 GB) y contextos largos.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas de 24 GB con Q3 o Q4; en 16 GB solo con cuantizaciones mas agresivas no publicadas por el autor.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI para el adaptador PEFT sobre la base BF16; el repo incluye ademas un adaptador LoRA en formato GGUF (138 MB) para aplicar sobre la base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| AEON-27B-RP-cn-abliterated (v6) | 27,78 B | 262.144 nativo, uso recomendado ~8K | apache-2.0 | Roleplay chino sin censura, tres vias | GGUF Q3/Q4, LoRA PEFT |
| AEON-27B-RP-cn v5 (mismo autor) | 27,78 B | 262.144 nativo | apache-2.0 | Roleplay chino, tres vias | GGUF Q3/Q4, LoRA |
| Qwen3-8B-Roleplay-CN-v7 (mismo autor) | ~8 B | no disponible | no disponible | Roleplay chino para baja VRAM | no disponible |
| AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16 (base) | 27,78 B | 262.144 | apache-2.0 | Base abliterated sin ajuste de rol | BF16 safetensors |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo entre estas variantes; la comparacion es estructural y de licencia.

## Limitaciones y advertencias

- La mejora de eval_loss en v6 es de solo 0,4 %, lo que indica una meseta: el 81 % de los datos ya estaba aprendido en v5 y el modelo aprende poco nuevo.
- El contexto largo no esta entrenado: con solo 4 muestras largas y max_len 6.144, la recuperacion de detalles a 8K o mas es deficiente (1/3 anclas a 8K y 20K). Se recomienda limitar las sesiones a 8K tokens.
- Riesgo de alucinacion en detalles de la historia o del personaje cuando la conversacion supera la ventana entrenada; los anclajes lejanos pueden perderse.
- Sesgos: el dataset esta dominado por escenas de rol en chino con relaciones heteronormativas y familiares; el modelo puede reproducir estereotipos de genero o de relacion presentes en los datos.
- Contenido sin censura: la abliteration elimina los rechazos, por lo que el modelo puede generar material explicito o inapropiado sin filtro; requiere moderacion externa en produccion.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material adulto; la responsabilidad recae en el desplegador.
- El japones solo se ha entrenado con 99 muestras, por lo que su calidad es limitada frente al chino.
- El modelo no documenta soporte de tool calling ni de agentes; no debe usarse en pipelines que dependan de function calling.
- El repo ocupa 160,2 GB por incluir todas las versiones historicas (v3, v4, v5, v6); conviene descargar solo los archivos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/don0ox1/AEON-27B-RP-cn-abliterated
- Modelo base: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-BF16
- Version 8B del mismo autor: https://huggingface.co/don0ox1/Qwen3-8B-Roleplay-CN-v7
- Repositorio de Qwen: https://huggingface.co/Qwen (referencia de la familia Qwen3.8-27B)
