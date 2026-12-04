# Daoze/FEK-Agent

## Resumen

FEK-Agent (Factorizing Environmental Knowledge for Continual Learning Agents) es un conjunto de pesos y artefactos de investigación publicado por Daoze que aborda el aprendizaje continuo de agentes interactivos que operan sobre APIs, bases de datos relacionales e interfaces de usuario sujetas a cambios de versión. El problema central que resuelve es el compromiso entre la transferencia negativa de conocimiento obsoleto cuando una API evoluciona (v1 a v2) y el olvido catastrófico cuando el agente debe volver a una versión antigua (v2 a v1). Para ello factoriza el conocimiento del entorno en tres almacenes ortogonales consolidados de abajo arriba a partir de trayectorias observadas.

El repositorio incluye pesos completos fusionados en BF16 sobre Qwen3.5-4B y Qwen3.5-9B, un adaptador LoRA PEFT sobre Qwen3-VL-8B-Instruct, adaptadores de componente, el benchmark FEK-Bench (1.080 episodios de test), trayectorias de entrenamiento, artefactos de auditoría mecanicista de caja blanca y el código fuente completo. La licencia es Apache 2.0 y el idioma declarado es inglés.

Es relevante ahora porque propone una metodología de entrenamiento (destilación factorizada con compuerta JSD, pérdida de margen de contrato contrafactual y fusión ortogonal de task vectors) junto con un controlador sin entrenamiento, FEK-Zero, que enruta el contexto de versión en tokens O(1) mediante una sonda de metadatos de solo lectura. El modelo base principal es Qwen3-VL-8B-Instruct para la variante multimodal, con variantes de texto sobre Qwen3.5-4B y Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, Qwen3.5-9B y Qwen3-VL-8B-Instruct) con memoria tri-factor y enrutador CoW |
| Parametros totales | 4B, 9B y 8B segun la variante de pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 y adaptadores LoRA) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 completo y adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

FEK-Agent se construye sobre backbones Qwen3.5 y Qwen3-VL y añade una memoria tri-factor: (1) un kernel de affordances invariante entre versiones (`K_inv`), protegido por una comprobación de verbos invariantes; (2) un bosque de contratos versionado con copy-on-write (`K_env^(m)`), con nodos inmutables indexados por huellas de esquema y enrutados en O(1) tokens de prompt mediante una sonda de metadatos de solo lectura disparada por entropía (FEK-Zero); y (3) un búfer efímero de episodio con reinicio duro (`K_ep`) que se limpia en cada frontera de episodio.

Para las políticas entrenadas, el repositorio describe una combinación de compuerta de divergencia Jensen-Shannon (JSD) a nivel de token, una pérdida de margen de contrato contrafactual (`L_flip`), supresión de entidades obsoletas segura en prefijo (`L_ep`) y fusión ortogonal de task vectors entre especialistas invariantes, de contrato y conjuntos. El entrenamiento se realiza con un trainer de destilación factorizada con compuerta JSD que soporta CUDA, NPU y MLU. Los hiperparámetros y ratios de fusión se calibraron exclusivamente sobre el split `dev252_v2.jsonl` (252 episodios retenidos) y se evaluaron en un único disparo sobre `full6bench_v2.jsonl` (1.080 episodios). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de las trayectorias contrafactuales y de aprendizaje continuo incluidas en el repositorio.

## Capacidades

- Razonamiento multi-paso y uso de herramientas en entornos interactivos con APIs, bases de datos relacionales e interfaces de usuario.
- Aprendizaje continuo entre versiones de un entorno, con manejo explícito de deriva (v1 a v2) y revisitas a versiones antiguas (v2 a v1).
- Uso de herramientas y function calling en flujos de agente ReAct y variantes con sonda de metadatos.
- Capacidades multimodales en la variante Qwen3-VL-8B-LoRA, con capturas de pantalla móviles reales (80 imágenes) para el suite EmbodiedCL-MM.
- Enrutamiento de contexto de versión en O(1) tokens de prompt mediante sonda de metadatos de solo lectura (FEK-Zero).
- Supresión de entidades obsoletas y prevención de transferencia negativa de conocimiento caducado.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Atención al cliente sobre APIs versionadas: el agente puede gestionar conversaciones multi-turno y cambiar entre versiones de una API sin arrastrar conocimiento obsoleto, gracias a la memoria de contratos versionada y al enrutamiento O(1).
- Automatización de bases de datos relacionales: el suite CL-DB del benchmark evalúa operaciones sobre esquemas que cambian de versión; el modelo alcanza 95,6% en la variante 4B, lo que lo hace adecuado para pipelines de migración y consultas adaptativas.
- Agentes de escritorio y móvil: la variante multimodal sobre Qwen3-VL-8B-Instruct permite interpretar capturas de pantalla reales (suite EmbodiedCL-MM) para automatizar tareas en interfaces gráficas.
- Integración en pipelines CI/CD con tool calling: el soporte de function calling y el bucle ReAct permiten orquestar pasos de despliegue, validación de esquemas y comprobaciones de compatibilidad entre versiones.
- Asistentes de soporte técnico con conocimiento de versiones: el bosque de contratos con copy-on-write permite responder consultas específicas de una release sin mezclar contratos de otras versiones.
- Investigación en aprendizaje continuo: el repositorio incluye trayectorias de entrenamiento, generador de datos contrafactuales y arneses de evaluación que permiten reproducir experimentos de olvido catastrófico y transferencia negativa.
- Auditoría mecanicista de agentes: los artefactos de caja blanca (Pilares 1-6) permiten estudiar selectividad JSD, escalado, entropía, geometría y bootstrap en políticas entrenadas.

## Benchmarks y rendimiento

Resultados sobre el benchmark zero-shortcut FEK-Bench (N = 1.080), calibrados en `dev252_v2.jsonl` y evaluados en un único disparo sobre `full6bench_v2.jsonl`. Se muestran las filas principales de la tabla publicada.

| Backbone | Metodo | Macro-6 | CL-DB | AppWorld | ALFWorld | SciWorld | Emb-MM | FEK-Diag | v2-Drift | Rev-0V | BwT | Viols |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-397B-A17B | Zero-Shot ReAct | 46,20 | 13,3 | 62,8 | 32,2 | 67,2 | 21,1 | 80,6 | 49,2 | 8,3 | -5,5 | 3,77 |
| Qwen3.5-397B-A17B | AWM+Probe | 55,19 | 21,1 | 77,2 | 66,1 | 73,9 | 17,2 | 75,6 | 57,8 | 51,1 | +21,4 | 3,23 |
| Qwen3.5-397B-A17B | WebSync | 59,53 | 13,3 | 92,2 | 73,3 | 56,7 | 42,2 | 79,4 | 62,8 | 0,0 | -10,6 | 3,23 |
| Qwen3.5-397B-A17B | FEK-Zero | 67,87 | 23,9 | 87,8 | 87,2 | 80,6 | 32,2 | 95,6 | 69,7 | 57,8 | +7,2 | 2,56 |
| Qwen3.5-4B | Zero-Shot ReAct | 26,11 | 0,6 | 25,0 | 8,3 | 51,7 | 0,0 | 71,1 | 20,6 | 1,7 | -0,8 | 4,91 |
| Qwen3.5-4B | CoMAP+WebSync+Probe | 47,59 | 62,8 | 57,8 | 45,0 | 49,4 | 3,9 | 66,7 | 22,8 | 11,7 | -47,5 | 4,33 |
| Qwen3.5-4B | FEK-Zero | 56,67 | 17,2 | 75,0 | 48,9 | 96,1 | 8,9 | 93,9 | 49,4 | 53,3 | +10,0 | 3,26 |
| Qwen3.5-4B | FEK-Agent Full | 92,22 | 95,6 | 100,0 | 100,0 | 99,4 | 58,3 | 100,0 | 91,9 | 92,8 | +3,6 | 0,78 |
| Qwen3.5-9B | Zero-Shot ReAct | 30,65 | 3,3 | 37,8 | 3,3 | 88,9 | 0,6 | 50,0 | 20,3 | 9,4 | -1,7 | 5,47 |
| Qwen3.5-9B | CoMAP+WebSync+Probe | 53,43 | 48,9 | 76,7 | 58,9 | 60,6 | 5,0 | 70,6 | 45,0 | 3,3 | -51,1 | 3,64 |
| Qwen3.5-9B | FEK-Zero | 53,89 | 12,8 | 70,6 | 53,3 | 88,3 | 12,2 | 86,1 | 43,3 | 31,7 | +8,1 | 3,67 |
| Qwen3.5-9B | FEK-Agent Full | 82,96 | 92,8 | 100,0 | 98,3 | 99,4 | 7,2 | 100,0 | 79,7 | 86,1 | +1,9 | 1,42 |

La variante FEK-Agent-Qwen3.5-4B reporta Macro-6 de 92,22% y 5-Text de 99,00%; la variante 9B reporta Macro-6 de 82,96% y 5-Text de 98,11%; el adaptador LoRA sobre Qwen3-VL-8B reporta Macro-6 de 80,74%. Los datos completos de 103 ejecuciones están en `results/ALL_METRICS_full6bench_v2.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, pesos BF16 de 4B ocupan aproximadamente 8 GB, 8B aproximadamente 16 GB y 9B aproximadamente 18 GB, antes de overhead de contexto y memoria del enrutador.
- GPU recomendadas: no especificadas por el autor. Por tamaño, las variantes 4B y 8B/9B en BF16 requieren GPUs con al menos 16-24 GB de VRAM; para producción se recomiendan A100 o H100 por el contexto de agente y el bucle ReAct.
- Cabe en GPU de consumo: la variante 4B en BF16 es viable en GPUs de 24 GB (RTX 4090); las variantes 8B y 9B en BF16 requieren 24 GB o más, o cuantización adicional no documentada.
- Opciones de despliegue: el repositorio incluye `eval_api_flagship.py` para evaluación mediante API compatible con OpenAI, y `fek_eval.py` como arnés de evaluación de un único disparo. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparativa más directa la ofrece el propio benchmark frente a métodos de agente sobre los mismos backbones y frente a un modelo de mayor tamaño.

| Modelo / metodo | Parametros | Contexto | Macro-6 (FEK-Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FEK-Agent (Qwen3.5-4B) | 4B | no disponible | 92,22 | Apache 2.0 | Pesos en Hugging Face |
| FEK-Agent (Qwen3.5-9B) | 9B | no disponible | 82,96 | Apache 2.0 | Pesos en Hugging Face |
| FEK-Agent (Qwen3-VL-8B LoRA) | 8B | no disponible | 80,74 | Apache 2.0 | Adaptador LoRA en Hugging Face |
| Qwen3.5-397B-A17B + FEK-Zero | 397B (17B activos) | no disponible | 67,87 | no disponible | Referencia en benchmark |
| Qwen3.5-4B + CoMAP+WebSync+Probe | 4B | no disponible | 47,59 | no disponible | Referencia en benchmark |
| Qwen3.5-9B + CoMAP+WebSync+Probe | 9B | no disponible | 53,43 | no disponible | Referencia en benchmark |

## Limitaciones y advertencias

- El idioma declarado es únicamente inglés; no se documenta soporte multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa por la comunidad.
- El benchmark FEK-Bench es propio del autor; los resultados deben interpretarse como evaluación interna y no como comparación independiente.
- La model card no especifica la longitud de contexto, los tipos de cuantización ni los requisitos de hardware, lo que dificulta la planificación de despliegue en producción.
- El rendimiento de la variante multimodal (Emb-MM) es notablemente inferior al de las variantes de texto en varios backbones (por ejemplo, 7,2 en la variante 9B frente a 58,3 en la 4B), lo que sugiere fragilidad en tareas visuales.
- Riesgo de alucinación y sesgos: no documentados por el autor; deben asumirse los del backbone Qwen3.5/Qwen3-VL subyacente.
- La licencia Apache 2.0 permite uso comercial, pero los pesos derivan de modelos Qwen cuyas condiciones adicionales deben verificarse.
- El entrenamiento continuo y la memoria versionada dependen de la calidad de las trayectorias y de las huellas de esquema; cambios no capturados en la sonda de metadatos pueden degradar el enrutamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daoze/FEK-Agent
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
