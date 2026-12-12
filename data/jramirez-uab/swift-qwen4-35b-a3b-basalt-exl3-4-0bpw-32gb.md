# JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-32GB

## Resumen

Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-32GB es un pack de cuantización no oficial de la comunidad, publicado por JRamirez-UAB, sobre el modelo ukisai/Swift-Qwen4-35B-A3B. Se distribuye en formato Basalt (una librería de inferencia específica para GPUs Blackwell) y empaqueta los expertos enrutados del modelo en EXL3 a 4.0 bits por peso, mientras que las proyecciones densas se guardan en Q8_0 y la cabeza, las hiperconexiones, el drafter DFlash2 y la torre de visión provienen de un pack NVFP4 del mismo modelo base.

El modelo subyacente sigue la arquitectura Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y una tabla de embeddings n-gram por capa (PLE), con una ventana de contexto nativa de 1.048.576 tokens. El pack está pensado para un caso de uso muy concreto: un agente local de administración de sistemas Linux (opencode con tool calling) en castellano, para un departamento de TI universitario. De ahí que las trazas de calibración incluyan conversaciones reales de sysadmin en español.

El pack ocupa 20,8 GiB y está diseñado para caber en GPUs Blackwell de 32 GB (una sesión de 524k tokens) o de 96 GB (ocho sesiones a contexto nativo de 1M). La tabla n-gram de 41 GB no se incluye: se sirve externamente mediante el servicio service-ple. Es un artefacto experimental, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla de embeddings n-gram por capa (PLE), visión y drafter MTP (DFlash2) |
| Parámetros totales | 35B (según nomenclatura del modelo base, no confirmado en la información disponible) |
| Parámetros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos; 524.288 por sesión en configuración de 32 GB |
| Tipos de cuantización | Expertos EXL3 4.0 bpw; proyecciones densas Q8_0; cabeza INT8; hiperconexiones FP8; KV cache int8 |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack `.basalt` (Basalt 0.7.3), 22.323.877.531 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4-35B-A3B, que incorpora una tabla de embeddings n-gram por capa (PLE) servida de forma externa, una torre de visión para entrada image-text-to-text y un drafter de decodificación especulativa DFlash2 (MTP con 8 tokens). El pack cuantiza cada experto enrutado a EXL3 4.0 bpw con receta plana (exllamav3 1.7.2), mantiene las proyecciones densas en Q8_0 y reutiliza la cabeza INT8, las hiperconexiones FP8, el drafter y la torre de visión de un pack NVFP4 del mismo modelo para que toda la familia comparta una única ruta de cabeza.

No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset del modelo base, ni si hubo RLHF o DPO. La calibración de la cuantización sí se documenta: 417 conversaciones retenidas de una suite de calidad BF16, con trazas reales de sysadmin y agente en español. La tabla n-gram (41 GB) se sirve fuera del pack mediante service-ple, y el pack requiere un parche específico sobre Basalt 0.7.3 (`basalt-073-ple.diff`) que añade la ruta de tabla externa y la aceptación de un pack base sin tabla en `convert.py`.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) y una mediana de 113,5 tokens de razonamiento en la batería de pruebas.
- Tool calling y function calling: supera la petición real de opencode en 30 de 30 casos.
- Visión image-text-to-text con resolución dinámica: 13 de 15 en la batería de visión.
- Contexto largo extremo: recuperación de agujas a 64k, 128k, 256k, 512k y 965k tokens, con 8 de 8 aciertos en cada nivel.
- Decodificación especulativa MTP con 8 tokens mediante DFlash2.
- Capacidades multilingües limitadas a español e inglés.
- Adecuado para tareas de administración de sistemas Linux y agentes de terminal (opencode).

## Casos de uso

- Agente de administración de sistemas Linux: el modelo está calibrado con trazas reales de sysadmin en español y soporta tool calling, por lo que puede ejecutar comandos, interpretar salidas y encadenar pasos en un flujo opencode con contexto de hasta 1M tokens.
- Asistencia en terminal para diagnóstico de incidencias: con 524k tokens por sesión en una GPU de 32 GB, puede mantener el historial completo de una sesión de depuración larga sin truncar logs ni salidas de comandos.
- Análisis de documentación técnica extensa: la ventana nativa de 1M tokens permite ingerir manuales, RFCs o repositorios completos y responder preguntas con recuperación verificada a 965k.
- Automatización de tareas de despliegue: integrado en pipelines, el tool calling permite invocar scripts, validar configuraciones y revertir cambios con razonamiento multi-paso.
- Procesamiento de capturas y diagramas de infraestructura: la torre de visión permite interpretar imágenes de terminal, diagramas de red o capturas de paneles y convertirlas en acciones o documentación.
- Servicio multiusuario en un departamento de TI: con 8 sesiones paralelas de 30k tokens y 11.620 tok/s de prefill agregado en una RTX PRO 6000 de 96 GB, puede atender a varios administradores simultáneamente.
- Generación de documentación técnica en español: el modelo está orientado a español y mantiene respuestas largas (hasta 12.113 tokens en las pruebas de humo) sin fugas de CJK.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| KLD media frente a BF16 (417 conversaciones, top-256) | 0,051236 ± 0,002737 |
| KLD mediana / p90 / p95 / p99 | 0,000350 / 0,116866 / 0,254551 / 0,840613 |
| Mismo token superior que BF16 | 94,57 % |
| Ratio de perplejidad frente a BF16 | 1,028× |
| Agujas 64k / 128k / 256k / 512k / 965k | 8/8 en cada nivel |
| Decodificación 8.192 tokens, 1 / 2 / 4 / 8 peticiones | 380 / 583 / 761 / 936 tok/s agregados |
| Batería: tools / reasoning / vision | 30/30 · 18/18 · 13/15 |
| 8 sesiones × 30k tokens | 8/8, 11.620 tok/s de prefill agregado |
| Prueba de humo: 4 respuestas largas | Correctas, hasta 12.113 tokens, sin fugas CJK |

Como referencia en el mismo conjunto, los packs Basalt de ThinkingCap midieron KLD de 0,0733 (NVFP4) y 0,0580 (EXL3 4 bpw).

## Requisitos de hardware

- VRAM estimada: 20,8 GiB de pack; aproximadamente 23,3 GiB en régimen estable con pool KV y activaciones en la RTX PRO 6000 de 96 GB.
- GPU de 32 GB Blackwell (sm_120): una sesión de 524.288 tokens con pool KV int8 de unos 8 GB; el autor indica que debería funcionar pero no lo ha probado en esa configuración.
- GPU de 96 GB Blackwell (RTX PRO 6000 Server Edition): configuración probada con 8 sesiones a contexto nativo de 1M, KV int8 y MTP 8.
- No cabe en GPUs consumer convencionales por el requisito de arquitectura Blackwell y el tamaño del pack; no hay datos de despliegue en RTX 4090.
- Motor de despliegue: Basalt 0.7.3 con el parche `basalt-073-ple.diff`, CUDA 13.2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- La tabla n-gram de 41 GB debe servirse aparte mediante service-ple (servidor central más proxy local).
- Throughput: 936 tok/s agregados con 8 peticiones concurrentes; 11.620 tok/s de prefill agregado con 8 sesiones de 30k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-32GB | 35B (A3B) | 1.048.576 | EXL3 4.0 bpw + Q8_0 | Apache-2.0 | Hugging Face, pack Basalt |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B (A3B) | 1.048.576 | BF16 | Apache-2.0 | Hugging Face |
| Pack NVFP4 del mismo modelo (referencia del autor) | 35B (A3B) | 1.048.576 | NVFP4 | Apache-2.0 | No disponible en esta información |
| ThinkingCap Basalt packs (referencia de KLD) | No disponible | No disponible | NVFP4 / EXL3 4 bpw | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto experimental y no oficial: no es un lanzamiento de ukisai, Qwen ni RadixArk.
- Solo funciona en GPUs Blackwell; requiere Basalt 0.7.3 con un parche específico y no se ha probado en la configuración de 32 GB.
- Depende de un servicio externo (service-ple) para la tabla n-gram de 41 GB; sin él el modelo no opera en su configuración prevista.
- Los resultados de calidad y velocidad se han medido únicamente en un caso de uso (agente sysadmin en español) y pueden diferir en otros dominios o idiomas.
- Idiomas soportados limitados a español e inglés.
- Riesgo de alucinación y sesgos no evaluados en la información disponible; la batería de razonamiento y herramientas no cubre sesgos sociales.
- La licencia Apache-2.0 permite uso comercial, pero al ser un pack comunitario conviene verificar la cadena de licencias del modelo base y del drafter.
- El rendimiento en visión es imperfecto (13/15), por lo que no es fiable para tareas visuales críticas sin validación humana.
- La configuración de muestreo recomendada (temperatura 1.0, top_p 0.95, top_k 20) debe respetarse para evitar bucles de repetición.

## Enlaces

- Hugging Face: https://huggingface.co/JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-32GB
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Servicio service-ple: https://github.com/jramirez-uab/service-ple
