# hraj266/memo-beta

## Resumen

MeMo Beta es un adaptador PEFT (no un modelo completo) publicado por Harish Raj (usuario `hraj266`) sobre el backbone congelado Qwen2.5-3B-Instruct. Su objetivo es el recuerdo de memoria parametrica en modo closed-book y zero-RAG: el modelo debe responder preguntas multi-hop sobre conocimiento inyectado exclusivamente en los pesos del adaptador, sin inyeccion de contexto, sin recuperacion y sin herramientas externas. La propuesta tecnica es un ensemble paralelo de cinco adaptadores heterogeneos (LoRA, DoRA, rsLoRA, rsLoRA de alto rango y LoRA+ de alto alpha) cuyas salidas se agregan mediante consenso de log-probabilidad media por token.

El modelo resuelve un problema concreto de ingenieria: sustituir el sondeo secuencial de memoria en varias etapas por una unica pasada paralela sobre el mismo backbone, reduciendo latencia y coste de sintesis offline. Frente a una linea base secuencial de tres etapas, el autor reporta una aceleracion de 2,12x con precision del 100% en un conjunto de 80 consultas sinteticas multi-hop, medido en una unica GPU NVIDIA T4.

Es relevante ahora como demostracion de investigacion sobre memorizacion parametrica controlada y calibracion de confianza, no como sustituto de RAG. El repositorio es pequeno (0,2 GB), la licencia es Apache-2.0, solo declara ingles y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5-3B-Instruct congelado) con ensemble de 5 adaptadores PEFT en paralelo |
| Parametros totales | No disponible (adaptadores sobre backbone de 3B; el repo pesa 0,2 GB) |
| Parametros activos | No es MoE; los 5 adaptadores se ejecutan en paralelo sobre el mismo backbone |
| Longitud de contexto | No disponible (heredada del backbone Qwen2.5-3B-Instruct; no especificada en la model card) |
| Tipos de cuantizacion | FP16 (~6,2 GB VRAM) y 4-bit NF4 via bitsandbytes (~3,2 GB VRAM); fallback automatico a FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT); requiere `inference.py` del repo para el motor de ensemble |
| Geometrias PEFT | LoRA r=16/α=32, DoRA r=16/α=32, rsLoRA r=16/α=32, rsLoRA alto rango r=32/α=64, LoRA+ alto alpha r=32/α=128 |
| Agregacion | Consenso por log-probabilidad media de tokens, sin juez LLM secundario |
| Hardware de referencia | 1x NVIDIA T4 |

## Arquitectura y entrenamiento

MeMo Beta no entrena un modelo nuevo: congela Qwen2.5-3B-Instruct y entrena cinco adaptadores PEFT con geometrias distintas, cada uno con un rol asignado. `hetero_entity` (LoRA r=16, α=32) hace extraccion directa de entidades; `hetero_temporal` (DoRA r=16, α=32) rastrea relaciones temporales; `hetero_bridge` (rsLoRA r=16, α=32) enlaza informacion entre documentos; `hetero_multihop` (rsLoRA de alto rango, r=32, α=64) sintetiza cadenas multi-hop; y `hetero_verifier` (LoRA+ de alto alpha, r=32, α=128) actua como verificador factual. Todos los adaptadores se ejecutan en paralelo sobre el mismo backbone congelado, de modo que la latencia no crece linealmente con el numero de etapas como en el sondeo secuencial.

En inferencia, cada arista devuelve una respuesta y su log-probabilidad media por token; el sistema agrega los votos y selecciona la mayor confianza. El autor reporta que los recuerdos correctos puntuan aproximadamente 0,96-0,99 y las generaciones no soportadas alrededor de 0,12, lo que permite rechazar alucinaciones sin un modelo juez adicional. No se especifican en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el conocimiento inyectado es sintetico (por ejemplo, la cadena Project-Apollo -> Dr. Aris Thorne -> Zurich Research Hub), entidades que no existen en los datos de preentrenamiento y que sirven para demostrar que el recuerdo proviene exclusivamente de los pesos del adaptador.

## Capacidades

- Recuerdo closed-book de conocimiento inyectado en los adaptadores, sin contexto, RAG, bases vectoriales ni APIs externas.
- Razonamiento multi-hop sobre cadenas de entidades sinteticas (entidad -> persona -> ubicacion).
- Seguimiento temporal y relacional mediante la arista DoRA.
- Enlazado de informacion entre documentos mediante la arista rsLoRA.
- Verificacion factual interna con la arista LoRA+ de alto alpha.
- Calibracion de confianza por consenso de log-probabilidad, con separacion empirica entre recuerdo correcto y generacion no soportada.
- Generacion de texto en ingles heredada del backbone Qwen2.5-3B-Instruct.
- No declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre memorizacion parametrica: permite estudiar cuanto conocimiento puede inyectarse en adaptadores PEFT y como se degrada, usando entidades sinteticas aisladas del preentrenamiento para evitar contaminacion.
- Evaluacion de calibracion y deteccion de alucinacion: el score de consenso (0,96-0,99 en aciertos frente a ~0,12 en rechazos) sirve como senal de abstención en pipelines que necesitan saber cuando el modelo no sabe.
- Despliegue en entornos con presupuesto de VRAM muy ajustado: con 4-bit NF4 ocupa aproximadamente 3,2 GB, por lo que cabe en GPUs de consumo y en instancias T4 economicas.
- Prototipado de asistentes offline sin red: al operar en closed-book estricto, puede funcionar en escenarios air-gapped donde no hay acceso a retrieval ni a APIs de busqueda.
- Benchmarking de estrategias PEFT heterogeneas: sirve como referencia reproducible para comparar LoRA, DoRA, rsLoRA y LoRA+ bajo un mismo backbone y protocolo de agregacion.
- Educacion y demos de arquitectura de ensembles: el codigo de `inference.py` y el formato JSON de salida (`answer`, `consensus_score`, `edge_proposals`) facilitan explicar como se combinan multiples adaptadores.
- Base para experimentos de memoria de dominio: con datos propios y el mismo esquema de cinco aristas, puede adaptarse a dominios cerrados y estables donde la frescura del conocimiento no sea critica.

## Benchmarks y rendimiento

Datos reportados por el autor en una unica NVIDIA T4, sobre 80 consultas sinteticas multi-hop de memoria:

| Metodo | Precision | Latencia | Aceleracion | Coste de sintesis offline |
|---|---|---|---|---|
| Baseline secuencial (Quek et al., 3 etapas) | 12,5% | 1,534 s | 1,00x | Alto |
| MeMo Beta (5x LoRA homogeneo) | 100,0% | 0,634 s | 2,42x | Bajo |
| MeMo Beta (PEFT heterogeneo + log-prob) | 100,0% | 0,723 s | 2,12x | Bajo |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La precision del 100% corresponde exclusivamente al conjunto sintetico controlado descrito y no debe extrapolarse a conocimiento general.

## Requisitos de hardware

- VRAM en FP16: aproximadamente 6,2 GB para el backbone mas los adaptadores.
- VRAM en 4-bit NF4: aproximadamente 3,2 GB, con `bitsandbytes>=0.46.1`; si no esta disponible, el motor cae automaticamente a FP16.
- GPU de referencia del benchmark: una NVIDIA T4 (16 GB), suficiente en ambos modos.
- Cabe en GPUs de consumo: si, en tarjetas con 8 GB o mas en FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en tarjetas de 6 GB en NF4.
- Despliegue: el repo esta pensado para cargarse via `huggingface_hub` + `inference.py` con `torch`, `transformers`, `peft` y `accelerate`; no se documenta integracion con vLLM, TGI, llama.cpp ni Ollama.
- Latencia reportada: 0,723 s por consulta con el ensemble heterogeneo en T4; no se publica throughput agregado ni latencia en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeMo Beta | Adaptadores sobre Qwen2.5-3B | No disponible | Ensemble PEFT closed-book, zero-RAG | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | LLM instruct generalista | Apache-2.0 | Hugging Face |
| Baseline secuencial Quek et al. | No disponible | No disponible | Sondeo de memoria en 3 etapas | No disponible | Referencia academica |
| Sistemas RAG sobre LLM pequeno | Variable | Depende del retriever | Recuperacion externa + generacion | Variable | Multiple |

La comparacion con modelos generalistas no es directa: MeMo Beta no compite en conocimiento general sino en recuerdo controlado de un corpus sintetico. Frente a RAG, su ventaja es la ausencia de infraestructura de recuperacion; su desventaja es que el conocimiento queda congelado en los pesos.

## Limitaciones y advertencias

- Evaluado unicamente en tareas sinteticas multi-hop de memoria; no hay validacion en dominios reales.
- Los resultados del benchmark provienen de un montaje experimental controlado y un conjunto de 80 consultas, sin protocolo independiente de replicacion.
- No sustituye a RAG cuando se requiere conocimiento fresco o actualizado; el propio autor lo advierte.
- Solo declara ingles; no hay evidencia de comportamiento multilingue.
- Riesgo de alucinacion fuera del conocimiento inyectado: el score de consenso ayuda a filtrar, pero el umbral (0,12 frente a 0,96-0,99) procede de un conjunto sintetico y puede no generalizar.
- El uso requiere cargar codigo Python arbitrario del repositorio (`inference.py`) mediante `importlib`; conviene auditar el script antes de ejecutarlo en produccion.
- Sin descargas ni likes en el momento de la consulta: no hay validacion de la comunidad ni issues documentados.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de benchmarks estandar impide estimar su calidad fuera del experimento descrito.
- No se documentan sesgos, composicion del dataset de entrenamiento ni procesos de alineacion adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hraj266/memo-beta
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Technical deep dive en Medium: enlazado desde la model card, URL no incluida en la informacion disponible
- Self-Versioning Φ (Deferrable Pre-Training via MeMo-Conditioned Expansion Rule Evolution): disponible en Hugging Face, URL no incluida en la informacion disponible
- LLM Inference MeMo Ablation Study: disponible en Hugging Face, URL no incluida en la informacion disponible
