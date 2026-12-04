# makai891124/HyperWorld-MultiSage-Council-v1.2

## Resumen

HyperWorld-MultiSage-Council-v1.2 es un sistema multiagente experimental publicado en Hugging Face por el usuario makai891124. No se trata de un modelo unico entrenado desde cero, sino de una orquestacion de tres modelos Qwen de 7B parametros (Qwen2.5-7B-Instruct, Qwen2.5-Coder-7B-Instruct y DeepSeek-R1-Distill-Qwen-7B) que actuan como "sabios" especializados con roles diferenciados: arquitecto generalista, sintetizador de codigo formal y critico matematico. El sistema se presenta como una propuesta de verificacion formal de razonamiento mediante Lean 4.36.0 y un mecanismo de certificacion cruzada 2-de-3.

La propuesta tecnica central es la residencia temporal en GPU ("time-slicing"): solo un modelo de 7B esta cargado en VRAM en cada instante, con un intercambio que el autor cifra entre 5,7 y 7,7 segundos, y un motor de reescritura de pesos en vivo implementado en Rust y CUDA. El sistema se valida, segun la model card, en una NVIDIA RTX 4070 Ti SUPER de 16 GB. La relevancia actual es limitada: el repositorio tiene cero descargas y cero likes, y la model card mezcla afirmaciones de ingenieria con terminologia propia de investigacion en AGI y seguridad.

Es importante senalar que la informacion disponible procede casi exclusivamente de la model card del autor. No hay benchmarks publicados, no hay paper revisado por pares y las afirmaciones de verificacion formal no son auditables desde esta ficha. Los datos de arquitectura, entrenamiento y rendimiento deben tratarse como declaraciones del autor, no como hechos verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Orquestacion multiagente de 3 transformers (Qwen2.5-7B-Instruct, Qwen2.5-Coder-7B-Instruct, DeepSeek-R1-Distill-Qwen-7B) con adaptadores TTT de rango 32 por sabio |
| Parametros totales | 3 x 7B = 21B en el conjunto; 7B activos por sabio en cada instante |
| Parametros activos | No es MoE; un unico sabio de 7B residente en CUDA a la vez |
| Longitud de contexto | No disponible de forma explicita; la model card menciona ventana deslizante W=4096 y StreamingLLM sinks |
| Tipos de cuantizacion | Q4_K_M GGUF (4,47 GB por modelo); adaptadores fast_weights en JSON (r=32) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) para los tres sabios; fast_weights.json para adaptadores TTT |

## Arquitectura y entrenamiento

El sistema no entrena un modelo base nuevo. Combina tres modelos Qwen de 7B ya existentes y les asigna roles: `architect` (Qwen2.5-7B-Instruct) descompone objetivos y arbitra; `coder` (Qwen2.5-Coder-7B-Instruct) sintetiza codigo Lean 4, Rust y Python; `reasoner` (DeepSeek-R1-Distill-Qwen-7B) actua como critico matematico y verificador de seguridad usando cadena de pensamiento. Cada sabio mantiene un adaptador de pesos rapidos de rango 32 independiente, descrito como mecanismo de test-time training (TTT) con aislamiento por sabio.

La innovacion declarada es doble. Por un lado, la residencia temporal en GPU: solo un modelo de 7B ocupa VRAM simultaneamente, con intercambio de 5,7 a 7,7 segundos, lo que permite ejecutar tres modelos de 7B en 16 GB. Por otro, un mecanismo de certificacion cruzada 2-de-3 combinado con una compuerta estricta en Lean 4.36.0 (sin `sorry`, sin `admit`, sin `native_decide`, sin axiomas personalizados). La model card afirma que estas propiedades estan demostradas en Lean 4, con nombres de teoremas como `MultiSageQuorumProofs.time_sliced_vram_strictly_less` y `MultiSageQuorumProofs.council_accepts_implies_verified`. No se especifican volumenes de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO sobre los modelos base.

## Capacidades

- Generacion de texto y razonamiento general mediante el sabio `architect` (Qwen2.5-7B-Instruct).
- Sintesis de codigo en Lean 4, Rust y Python mediante el sabio `coder` (Qwen2.5-Coder-7B-Instruct).
- Razonamiento matematico con cadena de pensamiento mediante el sabio `reasoner` (DeepSeek-R1-Distill-Qwen-7B).
- Verificacion formal de teoremas en Lean 4.36.0 con compuerta estricta de axiomas.
- Certificacion cruzada 2-de-3 entre sabios, con veto de Lean 4 si la verificacion falla.
- Reescritura de pesos en vivo (fast weights, r=32) por sabio, con aislamiento entre personalidades.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de orquestacion multi-paso mediante el rol de arbitraje del sabio `architect`.
- No se declara soporte de tool calling, function calling ni vision.

## Casos de uso

- Verificacion de teoremas matematicos en Lean 4: el sabio `coder` sintetiza y prueba lemas, el `reasoner` audita la cadena de razonamiento y el `architect` aplica la compuerta estricta antes de commitear el resultado a un fichero Lean. Adecuado para entornos de investigacion donde se requiere trazabilidad formal.
- Prototipado de pipelines de razonamiento multiagente: util como banco de pruebas para estudiar mecanismos de consenso, veto y certificacion cruzada entre modelos heterogeneos.
- Generacion de codigo Rust y Python con revision matematica: el `coder` produce codigo y el `reasoner` lo audita con CoT, lo que puede servir en tareas de refactorizacion con verificacion de correccion.
- Investigacion en seguridad de AGI: el sistema incorpora un rol explicito de "verificador de seguridad" y un mecanismo de veto, lo que lo hace util como objeto de estudio en alineamiento y control de agentes.
- Experimentacion con test-time training: los adaptadores de rango 32 por sabio permiten estudiar olvido catastrofico y aislamiento de conocimiento en entornos controlados.
- Demostracion de despliegue multi-modelo en GPU consumer: el time-slicing permite ejecutar tres modelos de 7B en una RTX 4070 Ti SUPER, util para laboratorios con hardware limitado.
- Educacion y divulgacion: el sistema sirve como ejemplo didactico de orquestacion de agentes con verificacion formal, aunque su madurez es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una verificacion PASS_MULTI_SAGE_COUNCIL_V12 en una RTX 4070 Ti SUPER, un teorema demostrado (`council_r1_a0_ex3`, identidad de polarizacion cuaternionica) y tiempos de compuerta Lean de 3,18 s, pero no incluye metricas comparables de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,2 GB para el sabio activo de 7B en Q4_K_M, con unos 10,8 GB de margen para atencion dinamica y memoria de evacuacion.
- VRAM total del sistema: validado en una NVIDIA RTX 4070 Ti SUPER de 16 GB.
- GPU recomendadas: RTX 4070 Ti SUPER (16 GB) segun la model card; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, al menos en una RTX 4070 Ti SUPER. No se confirma en GPUs de 8 o 12 GB.
- Opciones de despliegue: el autor proporciona un motor propio en Rust y CUDA con manifiesto `council_manifest.json`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: intercambio entre sabios de 5,7 a 7,7 segundos; compuerta Lean de 3,18 s en el caso documentado. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperWorld-MultiSage-Council-v1.2 | 3 x 7B (7B activos) | No disponible (W=4096 en ventana deslizante) | Orquestacion multiagente con verificacion Lean 4 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct | 7B | 32K tokens (hasta 128K en variantes) | Modelo generalista denso | Apache 2.0 | Ampliamente disponible |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 32K tokens | Razonamiento con CoT destilada | MIT | Ampliamente disponible |
| Qwen2.5-Coder-7B-Instruct | 7B | 32K tokens | Generacion de codigo | Apache 2.0 | Ampliamente disponible |

Los tres modelos base son componentes del sistema y estan ampliamente disponibles y documentados. El valor anadido del sistema es la orquestacion y la verificacion formal, no el rendimiento de los modelos individuales.

## Limitaciones y advertencias

- La informacion procede unicamente de la model card del autor; no hay paper, benchmarks ni auditoria externa.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta, lo que sugiere ausencia de validacion por la comunidad.
- Las afirmaciones de verificacion formal en Lean 4 no son verificables desde esta ficha; dependen del repositorio GitHub del autor.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- No se documenta soporte de tool calling, function calling ni vision.
- El time-slicing introduce latencia de intercambio de 5,7 a 7,7 segundos entre sabios, lo que limita su uso en aplicaciones interactivas.
- Riesgo de alucinacion: aunque el sistema declara veto por Lean 4, la eficacia real del mecanismo no esta validada de forma independiente.
- Sesgos conocidos: heredados de los modelos base Qwen y DeepSeek; no se documentan evaluaciones de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero la madurez del sistema y la ausencia de benchmarks desaconsejan su uso en produccion sin validacion propia.
- El repositorio GitHub referenciado esta en una rama de feature (`feature/quantum-macro-system`), lo que sugiere desarrollo activo no estabilizado.
- Terminologia de la model card (AGI, "quorum", "sages") mezcla afirmaciones de ingenieria con lenguaje especulativo; conviene tratarla con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makai891124/HyperWorld-MultiSage-Council-v1.2
- Repositorio GitHub (rama feature/quantum-macro-system): https://github.com/makai891124-prog/DAS-AGI/tree/feature/quantum-macro-system
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo base DeepSeek-R1-Distill-Qwen-7B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Lean 4: https://lean-lang.org/
