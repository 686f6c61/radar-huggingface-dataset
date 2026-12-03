# jakublvndsky/Slayer1B-1.10-Finance-Econ-Instruct

## Resumen

Slayer1B 1.10 Finance & Economics Instruct es un ajuste fino supervisado (SFT) de parametros completos del modelo base SlayerLab/Slayer1B-1.10-checkpoints (concretamente el checkpoint `step-15490`), desarrollado por el usuario jakublvndsky. Se trata de un modelo de lenguaje de aproximadamente 1.074 millones de parametros (unos 1,07 B) orientado a conversacion bilingue ingles/polaco en el dominio de finanzas y economia, empaquetado en formato ChatML.

El modelo resuelve el problema de adaptar un modelo base pequeno a un dominio especializado (finanzas y economia) manteniendo un formato de chat instructivo, con un enfoque explicito en datos de entrenamiento "commercial-safe" (sin datos con licencia no comercial). El ajuste se realizo sobre datos generados por modelos docentes de mayor tamano: Qwen3-8B para ingles y Bielik-11B-v2.3-Instruct para polaco.

Es relevante por su tamano reducido (apto para despliegue en hardware modesto), su licencia Apache 2.0 y su caracter bilingue, aunque las mejoras medidas frente al modelo base son marginales segun la propia evaluacion del autor. La informacion publica disponible es escasa: no se detallan arquitectura interna, longitud de contexto ni composicion exacta del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SlayerLab/Slayer1B-1.10-checkpoints; tipo transformer segun convencion, sin confirmar) |
| Parametros totales | 1.073.912.832 (~1,07 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | ingles (en), polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base SlayerLab/Slayer1B-1.10-checkpoints en la documentacion proporcionada. El ajuste realizado es un fine-tune de parametros completos (no LoRA) sobre el checkpoint `step-15490`, con perdida calculada solo sobre los turnos del asistente (assistant-only loss) y formato de chat ChatML.

El conjunto de entrenamiento combina pares de pregunta-respuesta de finanzas generados de forma segura para uso comercial junto con datos de replay de conversacion abierta, sin incluir datos de entrenamiento con licencia no comercial (NC). Los modelos docentes empleados para generar los datos fueron Qwen3-8B para el ingles y speakleash/Bielik-11B-v2.3-Instruct para el polaco. La ejecucion de entrenamiento se identifica como `sft_v3_commercial_safe_step15490`. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato ChatML (instruct/chat).
- Razonamiento y respuesta sobre tematica de finanzas y economia.
- Soporte bilingue: ingles y polaco.
- Capacidad de mantener conversaciones multi-turno (segun el formato de chat entrenado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision, audio ni modo "thinking".
- No se documenta capacidad de generacion de codigo ni matematicas como objetivo especifico.

## Casos de uso

- Asistente de consultas financieras basicas en ingles: el modelo puede responder preguntas frecuentes sobre conceptos economicos y financieros en un formato conversacional, aprovechando el ajuste SFT sobre datos de dominio.
- Atencion al cliente en polaco para entidades financieras: permite gestionar conversaciones multi-turno en polaco sobre productos y conceptos economicos, con la ventaja de su tamano reducido para despliegue en infraestructura modesta.
- Clasificacion y analisis de sentimiento financiero: el autor reporta una mejora significativa en Financial PhraseBank (macro-F1 de 15,39% a 18,37%), por lo que puede emplearse como componente en pipelines de analisis de sentimiento de noticias financieras, aunque con precision limitada.
- Prototipado rapido de chatbots de dominio: al ser un modelo de ~1 B con licencia Apache 2.0, es adecuado para validar ideas de producto de chat financiero antes de escalar a modelos mayores.
- Educacion financiera bilingue: puede servir como base para asistentes que expliquen conceptos economicos a usuarios en ingles o polaco, con supervision humana dado su tamano.
- Investigacion sobre ajuste fino de modelos pequenos: sirve como caso de estudio reproducible de SFT de parametros completos con datos generados por modelos docentes y criterios de licencia comercial.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluacion emparejada frente al modelo base, prompt plano):

| Benchmark | Base | Instruct | Delta |
|---|---:|---:|---:|
| MMLU econ/finance EN (`acc_norm`) | 34,29% | 35,11% | +0,82 pp |
| MMLU econ/finance PL (`acc`) | 29,36% | 29,09% | −0,27 pp |
| BoolQ | 63,58% | 64,16% | +0,58 pp |
| ARC-Easy PL | 53,45% | 53,87% | +0,42 pp |
| Financial PhraseBank (`macro-F1`) | 15,39% | 18,37% | +2,98 pp (significativo) |

Segun el autor, el formato de chat mejoro mientras que el conocimiento de opcion multiple se mantuvo practicamente plano. No se han publicado resultados adicionales de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 2,1 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1,1-1,5 GB; en 4 bits: en torno a 0,7-1,0 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090; tambien en A100/H100 para despliegues por lotes.
- Si cabe en GPU de consumo: si, dado su tamano de ~1 B de parametros.
- Opciones de despliegue: al distribuirse solo en safetensors, requiere frameworks como Transformers, vLLM o TGI; para llama.cpp/Ollama seria necesaria una conversion a GGUF no publicada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Slayer1B-1.10-Finance-Econ-Instruct | ~1,07 B | no disponible | Apache 2.0 | en, pl | SFT de dominio financiero sobre base Slayer1B |
| SlayerLab/Slayer1B-1.10-checkpoints (base) | ~1,07 B | no disponible | no disponible | no disponible | Modelo base sin ajuste instructivo |
| Qwen3-8B | 8 B | no disponible | no disponible | multilingue | Usado como docente para datos en ingles; mayor capacidad |
| speakleash/Bielik-11B-v2.3-Instruct | 11 B | no disponible | no disponible | pl (principalmente) | Usado como docente para datos en polaco |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Las mejoras frente al modelo base son marginales: en MMLU econ/finance en polaco el rendimiento empeora ligeramente (−0,27 pp) y el resto de mejoras son inferiores a 1 pp salvo en Financial PhraseBank.
- El rendimiento absoluto en Financial PhraseBank (macro-F1 de 18,37%) es bajo, lo que sugiere escasa fiabilidad para tareas de clasificacion de sentimiento en produccion.
- Riesgo de alucinacion elevado por el tamano reducido del modelo (~1 B) y por tratarse de un dominio factual sensible como finanzas y economia.
- Cobertura limitada a dos idiomas (ingles y polaco); no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos largos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; el autor no publica analisis de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye solo en safetensors y sin garantias; el autor no ofrece informacion sobre el proceso de filtrado de datos mas alla de la ausencia de datos NC.
- El campo `ckpt_sha256` del modelo base aparece vacio en la model card, lo que limita la trazabilidad completa del checkpoint de origen.

## Enlaces

- Hugging Face: https://huggingface.co/jakublvndsky/Slayer1B-1.10-Finance-Econ-Instruct
- Modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints
- Modelo docente EN (Qwen3-8B): https://huggingface.co/Qwen/Qwen3-8B
- Modelo docente PL (Bielik-11B-v2.3-Instruct): https://huggingface.co/speakleash/Bielik-11B-v2.3-Instruct
