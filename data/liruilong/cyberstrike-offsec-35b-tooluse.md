# liruilong/cyberstrike-offsec-35b-tooluse

## Resumen

CyberStrike-OffSec-35B-tooluse es una versión comunitaria "abliterated" (sin mecanismos de rechazo) del modelo CyberStrike-OffSec-35B, orientado a flujos de trabajo de seguridad ofensiva y uso de herramientas. Lo publica el usuario liruilong en Hugging Face y ModelScope, tomando como base `oyildirim/CyberStrike-OffSec-35B` y los pesos ya abliterados de `huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated`. El repositorio no aplica cuantización, destilación ni reentrenamiento: es un reempaquetado en BF16 de los pesos upstream, con verificación estructural de los 17 safetensors indexados.

Arquitectónicamente es un transformer MoE de tipo `Qwen3_5MoeForConditionalGeneration` con 40 capas, 256 expertos (8 activos por token) y 35.951.822.704 parámetros totales. Declara una ventana de contexto nativa de 262.144 tokens, aunque la configuración validada por el autor es de 65.536 tokens sobre 2× Ascend 910B2 con tensor parallelism 2. Incluye un fichero `mtp.safetensors` (multi-token prediction) para decodificación especulativa, heredado de `Qwen/Qwen3.6-35B-A3B`.

Su relevancia radica en combinar un MoE grande de contexto largo con soporte de tool calling y un sesgo explícito hacia contenido de pentesting sin filtros de rechazo, lo que lo hace útil para laboratorios de seguridad autorizados y poco adecuado para despliegues generalistas sin supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen3_5MoeForConditionalGeneration`), 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 35.951.822.704 |
| Parametros activos | No disponible (no se declara el número exacto de parámetros activos por token) |
| Longitud de contexto | 262.144 tokens nativos; 65.536 validados en 2× Ascend 910B2 |
| Tipos de cuantizacion | No disponible en el repositorio (pesos publicados en BF16 sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (16 shards principales + `mtp.safetensors`), BF16, ~66,97 GiB en disco |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 MoE multimodal: un backbone de 40 capas con 256 expertos por capa y enrutamiento que activa 8 expertos por token, más un codificador visual y preprocesado de imagen/vídeo declarado en la configuración del procesador. El repositorio incluye además un fichero MTP (`mtp.safetensors`, 1.689.283.656 bytes) procedente de `Qwen/Qwen3.6-35B-A3B`, pensado para decodificación especulativa en servidores compatibles (vLLM lo referencia a través del índice).

No hay información sobre el dataset de entrenamiento, número de tokens, composición ni procesos de RLHF o DPO en la documentación proporcionada. El autor indica explícitamente que los pesos son un volcado directo de los abliterated upstream (mismo inode en disco), sin segunda cuantización, destilación ni reescritura. La única transformación relevante es la eliminación de mecanismos de rechazo heredada de `huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated`, sin evaluación independiente publicada de tasas de rechazo.

## Capacidades

- Generación de texto conversacional con plantilla de chat compatible con el parser `qwen3_xml`.
- Tool calling y function calling: requiere `--enable-auto-tool-choice --tool-call-parser qwen3_xml` en vLLM.
- Modo de razonamiento explícito (etiquetas think) con parser `--reasoning-parser qwen3`.
- Contexto largo: hasta 262.144 tokens nativos (65.536 verificados).
- Capacidades multimodales declaradas (codificador visual y preprocesado de imagen/vídeo), aunque no verificadas por el autor.
- Decodificación especulativa mediante MTP, con aceptación media ~3.43 y tasa ~81 % en el entorno probado.
- Enfoque en flujos de seguridad ofensiva: pentesting, análisis de vulnerabilidades y generación de comandos/scripts en contextos autorizados.
- Servidor OpenAI-compatible vía vLLM (`/v1/chat/completions`, `/v1/models`, `/health`).

## Casos de uso

- Pentesting autorizado en laboratorio: el modelo puede generar payloads, comandos y scripts de explotación contra activos propios o con contrato firmado, aprovechando su sesgo abliterated para no bloquear consultas técnicas legítimas de seguridad ofensiva.
- Asistentes de red team con tool calling: integrado en vLLM con `--tool-call-parser qwen3_xml`, permite encadenar llamadas a herramientas (escáneres, recopiladores de información, ejecutores de comandos) dentro de un flujo multi-paso controlado por el operador.
- Análisis de configuraciones y auditorías: con 65K–262K tokens de contexto puede ingerir ficheros de configuración, logs extensos o volcados de reconocimiento y producir resúmenes con hallazgos priorizados.
- Generación de reglas de detección y firmas: útil para redactar reglas YARA, Sigma o expresiones para SIEM a partir de descripciones de comportamiento malicioso, acelerando tareas defensivas.
- Formación y CTFs: entorno de práctica para investigadores que necesitan un asistente que razone sobre técnicas de ataque sin rechazos, siempre en entornos aislados y con supervisión.
- Automatización de informes técnicos: redacción de reportes de hallazgos, remediaciones y resúmenes ejecutivos a partir de notas de pruebas, con contexto largo para incluir anexos completos.
- Evaluación comparativa de robustez de modelos: como referencia abliterated para estudiar cómo cambia el comportamiento de un MoE Qwen3.5 al eliminar mecanismos de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor declara explícitamente que no se han realizado evaluaciones de 200/800 prompts de rechazo, KL, perplejidad, precisión en conjuntos de negocio ni calidad multi-turno. Los únicos datos de rendimiento son de infraestructura: en 2× Ascend 910B2 con TP=2 y 65K de contexto, MTP ofrece aceptación media ~3.43 y tasa ~81 %, pero desactivarlo mejora el throughput entre un 5 % y un 10 %, reduce el TPOT entre un 11 % y un 25 % y aumenta la capacidad de KV en torno a un 19 %.

## Requisitos de hardware

- VRAM/HBM estimada para inferencia en BF16: ~72 GB de pesos más KV cache; con 65.536 tokens y 32 secuencias concurrentes el autor lo ejecuta en 2× Ascend 910B2 (64 GB HBM por tarjeta) con TP=2.
- Para 262K de contexto completo se sugiere 8× Ascend 910B2 (recomendación del autor, no verificada).
- En GPU NVIDIA se requiere una versión de vLLM que soporte `Qwen3_5MoeForConditionalGeneration`; no hay pruebas publicadas en A100, H100 ni RTX 4090. Por tamaño de pesos, no cabe en GPU de consumo individual en BF16.
- Opciones de despliegue: vLLM (verificado con vLLM-Ascend v0.23.0rc1 y CANN 9.0.1), interfaz OpenAI-compatible. No se documenta soporte con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras absolutas; solo las mejoras relativas al activar/desactivar MTP mencionadas arriba.
- Estrategia de carga recomendada: `--safetensors-load-strategy lazy`, `--enable-prefix-caching`, `--async-scheduling`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `liruilong/cyberstrike-offsec-35b-tooluse` | 35,95 B (MoE, 8/256 activos) | 262K nativos (65K validados) | Seguridad ofensiva, abliterated | Apache-2.0 | Hugging Face y ModelScope |
| `oyildirim/CyberStrike-OffSec-35B` | 35 B (misma arquitectura base) | No disponible | Seguridad ofensiva | No disponible | Hugging Face (upstream) |
| `huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated` | 35 B (misma arquitectura base) | No disponible | Seguridad ofensiva abliterated | No disponible | Hugging Face (upstream) |
| `Qwen/Qwen3.6-35B-A3B` | ~35 B MoE | No disponible | Propósito general, Qwen3.6 | No disponible | Hugging Face (origen de MTP) |

Los tres primeros comparten arquitectura y pesos base; las diferencias son el empaquetado, la verificación estructural y la documentación de despliegue. El cuarto se incluye solo como referencia del origen del fichero MTP, no como sustituto funcional.

## Limitaciones y advertencias

- Modelo abliterated: reduce drásticamente los rechazos en solicitudes de seguridad ofensiva y puede generar contenido ejecutable de alto riesgo. Uso restringido a activos propios, pentesting autorizado, validación defensiva e investigación.
- No hay evaluación independiente de tasas de rechazo ni de seguridad; el autor prohíbe explícitamente afirmar porcentajes concretos.
- Contexto de 262K no verificado en el entorno del autor; solo 65K con 32 secuencias concurrentes.
- Capacidades multimodales declaradas en la configuración pero no probadas; no asumir calidad de visión sin validación propia.
- El comportamiento de MTP depende del número de tarjetas, la concurrencia y la versión de vLLM; puede degradar el rendimiento según configuración.
- Sin benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) ni datos de idiomas soportados; riesgo de alucinación no cuantificado.
- Licencia Apache-2.0 en el repositorio, pero las condiciones de uso de los pesos upstream (`CyberStrike-OffSec-35B` y su variante abliterated) no están documentadas en la información disponible; conviene revisarlas antes de uso comercial.
- Pensado para servidores con múltiples aceleradores; no es viable en GPU de consumo individual en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/liruilong/cyberstrike-offsec-35b-tooluse
- ModelScope: https://modelscope.cn/models/liruilongs/cyberstrike-offsec-35b-tooluse
- Modelo base upstream: `oyildirim/CyberStrike-OffSec-35B`
- Origen abliterated: `huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated`
- Origen del fichero MTP: `Qwen/Qwen3.6-35B-A3B`
