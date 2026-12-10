# m97j/aw-qwen3-8b-v1

## Resumen

aw-qwen3-8b-v1 es un ajuste fino por LoRA del modelo base Qwen3-8B-Base, publicado por el autor independiente m97j como artefacto de investigación del protocolo Axiom-World v1. No se trata de un asistente de propósito general, sino del campeón de una comparación pre-registrada de recetas de post-entrenamiento para planificación fundamentada en reglas dentro de un mundo sintético y totalmente verificable denominado PlayWorld. La receta ganadora es de dos etapas: un SFT de razonamiento general (GSM8K y álgebra de MATH) seguido de un SFT específico sobre episodios de PlayWorld.

El modelo conserva la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros totales y licencia Apache-2.0. La innovación metodológica destacable es el contrato de adaptador v2, que incluye `lm_head` y `embed_tokens` en `modules_to_save`; sin esta decisión, el LoRA limitado a atención y MLP no emite de forma fiable el token terminal `<|im_end|>` de la plantilla de chat, lo que provoca truncamiento del 100 % de las salidas.

Su relevancia actual es acotada pero clara: documenta de forma reproducible qué receta de post-entrenamiento transfiere mejor a tareas de planificación con verificación automática, con tres semillas de entrenamiento y quince comparaciones suite×semilla con deltas positivos. El repositorio incluye el export FP32 autónomo, el adaptador PEFT original y un manifiesto de procedencia con revisiones fijadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), export FP32 con atención SDPA |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se han validado; el autor advierte que cuantizar rompe el contrato de ejecución verificado y exige evaluación separada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (pesos); código Axiom-World bajo MIT |
| Formato de pesos | Safetensors (FP32, fragmentos de 5 GB máximo) y adaptador PEFT en `adapter/` |
| Modelo base | Qwen/Qwen3-8B-Base, revision `49e3418fbbbca6ecbdf9608b4d22e5a407081db4` |
| Metodo de ajuste | LoRA en proyecciones de atención y MLP, con `modules_to_save: [lm_head, embed_tokens]` |
| Precision de export | FP32 (los intentos en BF16 fallaron la comparación de ingeniería) |
| Tamano del repo | 35,4 GB |
| Descargas / likes | 8 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Base, un transformer denso decoder-only, y se ajusta mediante LoRA sobre las proyecciones de atención y MLP. El entrenamiento se organiza en dos fases: una fase 1 de SFT de razonamiento general con 8.000 registros compuestos al 60 % por GSM8K y al 40 % por álgebra de MATH (padre `b1-general-sft-v2--s42--e6e83b`, fijado por hash), y una fase 2 de SFT sobre 2.000 episodios de PlayWorld derivados de oráculo, con huella `sha256:54fcb1d3…`. El adaptador final tiene sha256 `d4fcacddf21f758cdab904845ebdfee1eefde309c0edb6205bac64d5f07c76c8`.

La decisión técnica más relevante es el contrato de adaptador v2: incluir `lm_head` y `embed_tokens` en `modules_to_save`. El autor documenta que un LoRA restringido a atención y MLP sobre este modelo base no consigue emitir el token terminal de la plantilla de chat, con truncamiento total de la salida. El export promueve base y adaptador de BF16 a FP32 antes de la fusión y mantiene FP32 durante el guardado y la recarga autónoma. No se documentan en la información disponible detalles sobre volumen total de tokens, composición completa del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de planes estructurados en JSON para episodios de PlayWorld, renderizados con la plantilla de chat incluida.
- Razonamiento aritmético y algebraico heredado de la fase 1 (GSM8K y MATH-álgebra).
- Planificación multi-paso en un entorno con reglas verificables.
- Evitación de trampas en entornos adversariales (suite de trap avoidance).
- Generalización a variantes de plantilla, composicionales y de reglas fuera de distribución.
- Generación de texto conversacional básica a través de la plantilla de chat de Qwen3.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación sobre recetas de post-entrenamiento: replicar la comparación entre SFT de dos etapas y ajuste directo sobre la misma base y los mismos datos congelados, usando las tres semillas publicadas y los artefactos de `m97j/aw-runs-seeds`.
- Evaluación de planificación verificable: ejecutar las suites congeladas de PlayWorld (300 episodios, decodificación greedy) para medir tasas de éxito por categoría con un protocolo reproducible.
- Estudio de contratos de adaptadores LoRA: analizar el fallo de terminación descrito en `adapter_contract_termination.md` y comparar el comportamiento con y sin `modules_to_save` en `lm_head` y `embed_tokens`.
- Generación de trazas de planificación para análisis de errores: producir planes JSON en episodios sintéticos y clasificar los fallos por tipo de regla incumplida.
- Baseline para agentes en entornos de juguete: usar el modelo como referencia de partida antes de escalar a entornos más complejos, dado que la transferencia a tareas reales no está probada.
- Auditoría de procedencia y reproducibilidad: verificar la cadena de revisiones fijadas, digests de adaptador y resultados de verificación numérica recogidos en `provenance/manifest.json`.
- Docencia sobre post-entrenamiento: ilustrar con un caso completo y pre-registrado la diferencia entre ajuste directo a la tarea y ajuste precedido de SFT general.

## Benchmarks y rendimiento

Tasa de acierto en suites congeladas de PlayWorld (300 episodios por suite, decodificación greedy), media ± desviación estándar sobre las semillas {42, 43, 44}. El control es ajuste directo a la tarea (A2v2) sobre los mismos datos congelados.

| Suite | Este modelo (dos etapas) | Control de ajuste directo |
|---|---|---|
| In-distribution | .393 ± .013 | .186 ± .002 |
| Template-OOD | .349 ± .005 | .207 ± .003 |
| Compositional-OOD | .329 ± .022 | .139 ± .004 |
| Rule-OOD | .302 ± .005 | .192 ± .005 |
| Adversarial (evitación de trampas) | .851 ± .002 | .651 ± .011 |

Los 15 deltas suite×semilla son positivos, con p ≤ 0,0004 en permutación emparejada. Advertencia del autor: estas puntuaciones corresponden a la campaña original del adaptador y no son mediciones del export FP32 publicado; no se ha establecido equivalencia completa con los benchmarks históricos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 33 GB solo para pesos, más overhead de activaciones y caché KV; se requiere al menos una GPU de 40 GB para contextos cortos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, o configuraciones multi-GPU con reparto de pesos. Una RTX 4090 de 24 GB no permite cargar el checkpoint en FP32 tal como se publica.
- El autor indica explícitamente que cargar en BF16 o cuantizar cambia el contrato de ejecución verificado y requiere una evaluación separada; cualquier cuantización a 8 o 4 bits para caber en GPU de consumo queda fuera de lo validado.
- Opciones de despliegue: `transformers` con `dtype="float32"` y `attn_implementation="sdpa"` es la vía documentada. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la información disponible, y la etiqueta `text-generation-inference` del repo no viene acompañada de instrucciones específicas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aw-qwen3-8b-v1 | 8,19 B | No disponible | Post-entrenamiento para planificación verificable en PlayWorld | Apache-2.0 | Hugging Face, 8 descargas |
| Qwen/Qwen3-8B-Base | 8,19 B | No disponible | Modelo base generalista | Apache-2.0 | Hugging Face, ampliamente distribuido |
| Qwen3-8B (instruct) | 8,19 B | No disponible | Asistente generalista con post-entrenamiento estándar | Apache-2.0 | Hugging Face |

La comparación relevante no es de capacidad general, sino metodológica: frente al ajuste directo a la tarea sobre la misma base y los mismos datos, la receta de dos etapas mejora entre 11 y 19 puntos absolutos según la suite. No se dispone de comparaciones con otros artefactos de investigación de planificación en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un asistente de propósito general; el propio autor lo declara así.
- Las tasas absolutas de éxito en las suites de construcción son bajas (.30–.39), por lo que no puede considerarse un planificador dominado.
- PlayWorld es un entorno sintético; la transferencia a tareas de agente reales no está evaluada.
- Solo soporta inglés según los metadatos del modelo.
- Las puntuaciones publicadas corresponden a la campaña del adaptador, no al export FP32; la equivalencia de benchmarks no está establecida.
- Cargar en BF16 o cuantizar invalida la verificación de ingeniería realizada y exige reevaluación.
- Riesgo de alucinación en planes fuera de la distribución de PlayWorld; la verificación por reglas del entorno es la que detecta los fallos, no el modelo.
- No se documentan evaluaciones de sesgo en la información disponible.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero el modelo no está diseñado ni validado para producción; el código Axiom-World es MIT.
- Los consumidores antiguos que cargaban el adaptador desde la raíz del repo deben fijar la revisión `f33d2d16125e89eb38d4b668a2c20a6929ad3784` o usar `subfolder="adapter"`.
- El repositorio es grande (35,4 GB) por incluir simultáneamente el export FP32 y el adaptador original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m97j/aw-qwen3-8b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Código y protocolo Axiom-World (tag v1.0.0): https://github.com/m97j/axiom-world
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.22052149
- Análisis del fallo de terminación del adaptador: https://github.com/m97j/axiom-world/blob/main/docs/experiments/v1/adapter_contract_termination.md
- Dataset PlayWorld: https://huggingface.co/datasets/m97j/aw-playworld
- Dataset de post-entrenamiento general: https://huggingface.co/datasets/m97j/axiom-general-posttrain
- Artefactos de la ejecución de referencia: https://huggingface.co/m97j/aw-runs-b4
- Réplicas con tres semillas: https://huggingface.co/m97j/aw-runs-seeds
