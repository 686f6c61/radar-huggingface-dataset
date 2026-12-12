# atdev-company/Qwen3.8-27B-atdev-c32

## Resumen

Qwen3.8-27B-atdev-c32 es un conjunto de pesos auxiliares (sidecar) de cuantización de 4 bits en formato W4A4 con rotación Hadamard, publicado por atdev-company para su motor de inferencia atdev-serve. No es un modelo autónomo: se carga junto al modelo objetivo INT4 (RedHatAI/Qwen3.8-27B-INT4) sobre vLLM 0.31.0 sin modificar, y aporta las proyecciones rotadas que habilitan la ruta W4A4 optimizada del motor. El modelo base subyacente es Qwen/Qwen3.8-27B, de la familia Qwen3.8, con licencia Apache 2.0.

El repositorio contiene un único fichero safetensors de 12,54 GB con 400 proyecciones INT4 empaquetadas (800 tensores entre pesos empaquetados y escalas BF16), cuantización de grupo 128, rotación Hadamard128 en bloque diagonal sobre la dimensión K y GPTQ con act-order y damp 0,1. Está calibrado específicamente para cargas de 32 clientes concurrentes, en dos perfiles: c32m (multi-turno, con caché de prefijo) y c32s (single-turn, peticiones independientes).

La relevancia del artefacto es de rendimiento de servicio: según la model card, el perfil c32m alcanza 386,3 tokens/s agregados de salida frente a 71,0 del modelo bf16 original en vLLM estándar (5,44x) en una traza de 32 sesiones por 7 turnos, y 857,3 frente a 543,5 tokens/s (1,58x) frente al mejor ajuste INT4 estándar con max_tokens 512. El perfil c32s llega a 2.688,1 tokens/s agregados con 32 peticiones concurrentes. Todo el stack está orientado a una única A100 de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8); el sidecar contiene proyecciones lineales cuantizadas con rotación Hadamard |
| Parametros totales | no disponible (el modelo base es de 27B; el sidecar no declara recuento propio) |
| Parametros activos | no aplica (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A4 (pesos y activaciones a 4 bits), GPTQ con act-order, damp 0,1, grupo 128, rotación Hadamard128 en bloque diagonal sobre K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (INT4 empaquetado + escalas BF16) |
| Tamano del repositorio | 12,5 GB |
| Motor de inferencia | vLLM 0.31.0 + atdev-serve |
| Hardware objetivo | NVIDIA A100 80 GB (sm80), CUDA 13.0 |
| Perfiles | c32m (32 clientes, multi-turno) y c32s (32 clientes, single-turn) |
| Head MTP | Sí, se conserva el head MTP integrado del modelo objetivo; no se añade drafter externo |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: produce una representación rotada de las proyecciones del modelo Qwen3.8-27B para permitir cuantización W4A4 (4 bits en pesos y activaciones) sin degradar la precisión más allá de la clase INT4 estándar. La rotación Hadamard128 se aplica en bloques diagonales sobre la dimensión K, una técnica que redistribuye valores atípicos antes de cuantizar y reduce el error de las activaciones a 4 bits. La cuantización usa GPTQ con act-order, que ordena las columnas por importancia de activación, y un factor de damping de 0,1.

La calibración es específica por perfil: la model card indica que la procedencia de los datos de calibración para C1 y C32 está documentada por separado en `DATA_AND_LICENSES.md`, e incluye los datasets HuggingFaceH4/ultrachat_200k, openai/gsm8k, HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb-edu. El repositorio solo publica la ruta Hadamard W4A4; no incluye W4A4 sin rotación ni restauración W4A8 en down-projection. La aceleración adicional proviene del head MTP (multi-token prediction) integrado del modelo objetivo, que actúa como mecanismo de decodificación especulativa sin drafter externo.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen3.8-27B.
- Servicio multi-turno con caché de prefijo, optimizado para sesiones que crecen de 2k a 10,5k tokens.
- Servicio single-turn de alta concurrencia para APIs de peticiones independientes.
- Decodificación especulativa mediante el head MTP del modelo objetivo.
- Compatibilidad con la API OpenAI a través de atdev-serve sobre vLLM.
- Capacidades de código, matemáticas, tool calling y multilingüismo: no disponibles en la información proporcionada para este sidecar; dependen del modelo base.

## Casos de uso

- Asistente de equipo con sesiones largas: el perfil c32m mantiene 32 conversaciones concurrentes con caché de prefijo y un rendimiento medido de 386,3 tokens/s agregados en trazas de 7 turnos, adecuado para un asistente interno con historial creciente.
- Flota de agentes: 32 clientes simultáneos con contexto multi-turno encajan con orquestadores de agentes que mantienen estado conversacional y reutilizan prefijos entre pasos.
- API de peticiones independientes: el perfil c32s alcanza 2.688,1 tokens/s agregados con 32 peticiones concurrentes, apropiado para endpoints de generación sin estado.
- Procesamiento por lotes: trabajos de clasificación, resumen o extracción sobre grandes volúmenes de documentos se benefician del modo single-turn y de la reducción de energía por token (0,35 J frente a 0,54 J en el perfil multi-turno a max_tokens 2048).
- Sustitución de un despliegue INT4 estándar: al cargarse junto al objetivo RedHatAI/Qwen3.8-27B-INT4 sobre vLLM 0.31.0 sin modificar, permite migrar un servicio existente a la ruta W4A4 manteniendo la API compatible con OpenAI.
- Evaluación de eficiencia energética: la métrica de julios por token de salida publicada permite comparar el coste energético de distintas configuraciones de servicio en una A100 antes de escalar el despliegue.

## Benchmarks y rendimiento

Datos publicados en la model card (A100 80 GB, vLLM 0.31.0, mediana de 3 ejecuciones en frío para c32m):

| Escenario | Configuracion | Tokens/s agregados de salida | Notas |
|---|---|---|---|
| c32m, max_tokens 128 | bf16 en vLLM estándar | 71,0 | Ejecución única; tasa de acierto de caché de prefijo del 0 % |
| c32m, max_tokens 128 | atdev-serve c32m | 386,3 | 5,44x; tiempo total 73,4 s frente a 399,8 s |
| c32m, max_tokens 512 | Mejor ajuste INT4 estándar | 543,5 | Tiempo total 184,3 s |
| c32m, max_tokens 512 | atdev-serve c32m | 857,3 | 1,58x; tiempo total 117,6 s |
| c32m, max_tokens 2048 | bf16 en vLLM estándar | 293,5 | — |
| c32m, max_tokens 2048 | Mejor ajuste INT4 estándar | 719,2 | — |
| c32m, max_tokens 2048 | atdev-serve c32m | 1.096,1 | 1,52x frente a INT4 estándar; 3,7x frente a bf16 |
| c32s, 32 peticiones concurrentes | atdev-serve c32s | 2.688,1 | 1,53x frente al mejor ajuste vLLM; ~4,0x frente a bf16; ejecución única |

Consumo energético en c32m a max_tokens 2048: 76,5 kJ frente a 121,4 kJ de vLLM estándar (0,35 frente a 0,54 J por token de salida). La model card indica que la precisión es de la clase INT4 estándar en los benchmarks amplios, con resultados medidos en `accuracy_results.json`, pero no se incluyen cifras concretas de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- GPU: NVIDIA A100 de 80 GB (sm80) es el objetivo de los perfiles publicados; no se documentan otros tamaños.
- Entorno: CUDA 13.0 con toolkit `nvcc` y acceso a Hugging Face.
- VRAM: el sidecar ocupa 12,5 GB en disco; la VRAM total depende del modelo objetivo INT4 y de la caché KV, no disponible en la información proporcionada.
- GPU de consumo: no disponible; no se documenta soporte para RTX 4090 u otras GPU consumer.
- Despliegue: vLLM 0.31.0 sin modificar más atdev-serve; instalación mediante `install.sh` y arranque con `./serve.sh c32m` o `./serve.sh c32s`.
- Throughput medido: hasta 2.688,1 tokens/s agregados en c32s y 1.096,1 tokens/s en c32m a max_tokens 2048.
- Latencia: no disponible de forma desagregada; los tiempos totales de traza se recogen en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| atdev-company/Qwen3.8-27B-atdev-c32 | 27B (base) | no disponible | W4A4 Hadamard GPTQ | Apache 2.0 | Sidecar de servicio para 32 clientes concurrentes en A100 |
| RedHatAI/Qwen3.8-27B-INT4 | 27B | no disponible | INT4 | no disponible | Modelo objetivo INT4 estándar sobre el que se carga el sidecar |
| Qwen/Qwen3.8-27B | 27B | no disponible | bf16 | Apache 2.0 | Modelo base sin cuantizar |
| atdev-company/Qwen3.8-27B-atdev-c1 | 27B (base) | no disponible | W4A4 Hadamard GPTQ | Apache 2.0 | Perfiles c1m y c1s para 1 cliente; incluye el resultado de hasta 14,2x en c1s |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo INT4 y el motor atdev-serve sobre vLLM 0.31.0; no puede cargarse con llama.cpp, Ollama, TGI u otros runners.
- Solo publica la ruta Hadamard W4A4; no incluye W4A4 sin rotación ni restauración W4A8 en down-projection.
- La aceleración de 5,44x frente a bf16 se midió con una única ejecución de bf16 cuya caché KV más pequeña produjo un 0 % de acierto de caché de prefijo, lo que infla la diferencia; la comparación frente al mejor ajuste INT4 (1,58x) es más representativa.
- El resultado de hasta 14,2x pertenece al perfil c1s del repositorio hermano, no a este.
- Los perfiles están calibrados para 32 clientes concurrentes; el rendimiento con otras cargas no está documentado.
- El perfil c32s se midió en una única ejecución, sin mediana.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas: no disponibles para este sidecar; dependen del modelo base Qwen3.8-27B.
- La licencia Apache 2.0 se declara en el repositorio, pero la model card remite a `DATA_AND_LICENSES.md` para la procedencia exacta de los datos de calibración; conviene revisarlo antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/atdev-company/Qwen3.8-27B-atdev-c32
- Repositorio hermano c1: https://huggingface.co/atdev-company/Qwen3.8-27B-atdev-c1
- Motor atdev-serve: https://github.com/atdev-company/atdev-serve
- Guía de instalación asistida por agente: https://github.com/atdev-company/atdev-serve/blob/main/AI_SETUP.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo objetivo INT4: https://huggingface.co/RedHatAI/Qwen3.8-27B-INT4
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
