# FabrykaAI/Wrobel-Cwir-1.7B-v0.6-GGUF

## Resumen

Wrobel-Cwir-1.7B-v0.6-GGUF es la conversión a formato GGUF del checkpoint de investigación FabrykaAI/Wrobel-Cwir-1.7B-v0.6, un ajuste por RLVR (aprendizaje por refuerzo con recompensas verificables) sobre LiquidAI/LFM3-1.7B Instruct en modo no-thinking. Lo desarrolla Arkadiusz Słota bajo el sello Fabryka AI / SlayerLab, y su objetivo es mejorar el seguimiento de instrucciones en polaco manteniendo intactas las capacidades de tool calling, conocimiento general y generación de código del modelo base.

El modelo cuenta con 1.728.801.600 parámetros (1,7B) y se publica exclusivamente en cuantización Q8_0 dentro de este repositorio, con un tamaño de 1.846.243.296 bytes. El resultado principal reportado es una mejora de IFEVAL-PL 675 de 55,41 a 60,74 puntos frente al LFM3-1.7B Instruct sin thinking, aunque el propio autor lo etiqueta como checkpoint en desarrollo (WIP) con una única semilla de entrenamiento y una regla de publicación pre-registrada que quedó INCONCLUSIVE.

Es relevante para desarrolladores que necesiten un modelo pequeño (1,7B) desplegable en local con llama.cpp o LM Studio, con soporte para polaco e inglés, y dispuesto a asumir que se trata de un artefacto experimental con licencia LFM Open License v1.0 y restricciones de uso comercial por volumen de facturación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: LiquidAI/LFM3-1.7B Instruct, familia LFM3 de Liquid AI; detalles de arquitectura interna no especificados en la información disponible) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en el comando llama-server con `-c 32768`; no se confirma como máximo oficial en la información disponible) |
| Tipos de cuantizacion | Q8_0 (único fichero publicado en este repositorio) |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | LFM Open License v1.0 (etiqueta Hub: `other`, `license_name: lfm1.0`); uso comercial permitido solo a usuarios o entidades con ingresos anuales inferiores a 10 millones de USD |
| Formato de pesos | GGUF (generado con llama.cpp release b13561, vía `convert_hf_to_gguf.py` → f16 → `llama-quantize`) |

## Arquitectura y entrenamiento

Este repositorio contiene únicamente la cuantización GGUF del checkpoint FabrykaAI/Wrobel-Cwir-1.7B-v0.6, cuyo modelo base es SlayerLab/Wrobel-Cwir-1.7B-v0.6, a su vez derivado de LiquidAI/LFM3-1.7B Instruct (variante no-thinking). No se detallan en la información disponible los detalles internos de la arquitectura (tipo de atención, capas, cabezas o innovaciones como decodificación especulativa). La conversión se realizó con `llama.cpp` release b13561 y el fichero Q8_0 resultante es byte-idéntico al evaluado en el espacio SlayerLab/agent-arena (fila Wrobel-Cwir-1.7B-v0.6, brazo v0.6b); solo se renombró. La plantilla de chat embebida es la del modelo base, sin cambios.

El entrenamiento consistió en RLVR (Reforzamiento con Recompensas Verificables) sobre el LFM3-1.7B Instruct, con datos de prompt procedentes de datasets públicos bajo Apache-2.0 y CC-BY-4.0 (atribución recogida en `THIRD_PARTY_DATA_ATTRIBUTION.md`). Se empleó una sola semilla de entrenamiento y una regla de publicación pre-registrada que resultó INCONCLUSIVE, por lo que el propio autor lo clasifica como checkpoint de investigación WIP. Las mejoras observadas se concentran en IFEVAL-PL (55,41 → 60,74), mientras que IFBench se mantuvo en 34,22 frente a 34,78 del base, Multi-IF subió a 66,81 desde 65,96, BFCL V4 se mantuvo prácticamente igual (42,16 frente a 42,44 en overall) y GPQA Diamond / LiveCodeBench v6 quedaron en 45,71 / 28,00 frente a 45,58 / 26,29 del base.

## Capacidades

- Generación de texto conversacional en polaco e inglés, con plantilla de chat embebida.
- Seguimiento de instrucciones en polaco mejorado respecto al modelo base (IFEVAL-PL 53,41 → 60,74; Multi-IF 65,96 → 66,81).
- Tool calling / function calling: BFCL V4 Overall 42,16 y Multi-Turn 41,25, en línea con el base (42,44 / 41,38).
- Razonamiento científico y de conocimiento: GPQA Diamond 45,71.
- Generación de código: LiveCodeBench v6 28,00 (ligera mejora respecto al base 26,29).
- Modo thinking: el modelo fue entrenado y evaluado exclusivamente con `enable_thinking=false`; la plantilla embebida activa el modo thinking por defecto, por lo que debe pasarse explícitamente el flag para reproducir el comportamiento evaluado.
- Capacidades multilingües limitadas a pl y en según los metadatos.

## Casos de uso

- Atención al cliente en polaco: el modelo mantiene conversaciones multi-turno con la plantilla de chat del LFM3-1.7B y un contexto de hasta 32.768 tokens en la configuración de ejemplo; su tamaño permite desplegarlo en una sola GPU de consumo o incluso en CPU con llama.cpp.
- Asistentes de instrucciones y agentes en polaco: la mejora específica en IFEVAL-PL (55,41 → 60,74) y Multi-IF (65,96 → 66,81) lo hace adecuado para tareas donde el usuario exige seguir instrucciones complejas en polaco con formato estricto.
- Integración de tool calling en flujos internos: BFCL V4 Overall 42,16 y Multi-Turn 41,25 lo sitúan a la altura del base LFM3-1.7B; útil para prototipos de agentes que invocan funciones sobre APIs internas.
- Generación de código asistida en entornos con restricciones de cómputo: LiveCodeBench v6 28,00 permite usar el modelo como autocompletado o generador de snippets en herramientas de desarrollo, siempre en modo no-thinking.
- Evaluación e investigación en RLVR: al ser un checkpoint WIP con una sola semilla y regla pre-registrada INCONCLUSIVE, sirve como caso de estudio para investigar el efecto del RLVR sobre modelos pequeños y en un idioma distinto del inglés.
- Despliegue local con LM Studio o llama-server en estaciones de trabajo: tamaño de 1,8 GB (Q8_0) y soporte nativo GGUF facilitan la ejecución sin infraestructura GPU dedicada.
- Generación de respuestas de conocimiento general: GPQA Diamond 45,71 lo hace viable para tareas de QA científicas de dificultad media en un pipeline local.

## Benchmarks y rendimiento

Datos reportados por el autor (Q8_0, non-thinking, mismo instrumento y sampling por benchmark que la línea base):

| Benchmark | LFM3-1.7B Instruct (no-think) | Wrobel-Cwir-1.7B-v0.6 |
|---|---:|---:|
| IFEVAL-PL 675 | 55,41 | 60,74 |
| IFBench (×3) | 34,78 | 34,22 |
| Multi-IF | 65,96 | 66,81 |
| BFCL V4 Overall / Multi-Turn | 42,44 / 41,38 | 42,16 / 41,25 |
| GPQA Diamond / LiveCodeBench v6 | 45,58 / 26,29 | 45,71 / 28,00 |

## Requisitos de hardware

- VRAM estimada para inferencia con Q8_0: aproximadamente 1,85 GB de pesos más overhead de contexto KV; con contexto de 32.768 tokens el consumo total puede superar los 2-3 GB según backend.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1660, RTX 3050/3060, RTX 4060/4090) es suficiente; en A100/H100 queda muy sobredimensionado.
- Cabe en GPU de consumo: sí, en todas las RTX/GTX recientes con 4 GB o más; también en Apple Silicon vía Metal y en CPU sola con llama.cpp (más lento).
- Opciones de despliegue: llama.cpp (llama-server con `--jinja --chat-template-kwargs '{"enable_thinking": false}'`), LM Studio (añadiendo `enable_thinking: false` en `chat_template_kwargs`), y cualquier runtime que soporte GGUF con plantilla de chat compatible. TGI y vLLM no están confirmados como soportados en la información disponible.
- Latencia y throughput: no disponible. Se recomienda sampling con temperatura 0,6 y top-p 0,95, según los ajustes usados en los benchmarks de instrucciones y conocimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.6-GGUF (este) | 1,73B | No confirmado (ejemplo 32.768) | IFEVAL-PL 60,74; IFBench 34,22; Multi-IF 66,81; BFCL V4 42,16/41,25; GPQA-D 45,71; LCB v6 28,00 | LFM Open License v1.0 (límite 10M USD) | Hugging Face (solo Q8_0, WIP) |
| LiquidAI/LFM3-1.7B Instruct (base) | ~1,7B | No disponible | IFEVAL-PL 55,41; IFBench 34,78; Multi-IF 65,96; BFCL V4 42,44/41,38; GPQA-D 45,58; LCB v6 26,29 | LFM Open License v1.0 (presumible) | Hugging Face |
| SlayerLab/Wrobel-Cwir-1.7B-v0.6 (checkpoint original bf16) | 1,73B | No disponible | Mismos resultados bajo igual instrumento | LFM Open License v1.0 | Hugging Face |
| Otros modelos ~1,7B (p. ej. Qwen2.5-1.5B, SmolLM2-1.7B) | ~1,5-1,7B | 32.768 (típico) | No disponible en la información proporcionada | Apache-2.0 (típico, no confirmado aquí) | No disponible en la información proporcionada |

La comparativa se limita a las variantes directamente relacionadas publicadas por los autores; no hay datos de benchmarks para modelos de terceros en la información disponible.

## Limitaciones y advertencias

- Checkpoint WIP de investigación: una sola semilla de entrenamiento y regla de publicación pre-registrada INCONCLUSIVE; el autor lo califica explícitamente como experimental, no destinado a producción sin validación adicional.
- Modo thinking: el modelo fue entrenado solo con `enable_thinking=false`; la plantilla embebida activa thinking por defecto, por lo que un uso sin el flag producirá comportamiento distinto al evaluado.
- Licencia restrictiva: LFM Open License v1.0 solo autoriza uso comercial a usuarios o entidades con ingresos anuales inferiores a 10 millones de USD; por encima se requiere licencia adicional.
- Idiomas: los metadatos solo declaran pl y en; no se garantiza comportamiento en otros idiomas.
- Datos de prompts procedentes de datasets públicos bajo Apache-2.0 y CC-BY-4.0; las obligaciones de atribución aplican a quien utilice el modelo.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual o negativa a responder en la información disponible.
- Sesgos: no se documentan en la información disponible.
- Contexto: la longitud máxima de contexto no está confirmada oficialmente; el valor 32.768 aparece solo en el comando de ejemplo del autor.
- Distribución: este repositorio solo contiene Q8_0; no hay cuantizaciones más pequeñas (Q4_K_M, Q5, etc.) publicadas aquí.
- Rendimiento: BFCL V4 y IFBench muestran ligeros retrocesos frente al base (42,16 vs 42,44; 34,22 vs 34,78); no es una mejora universal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FabrykaAI/Wrobel-Cwir-1.7B-v0.6-GGUF
- Modelo base (bf16): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.6
- Modelo base original LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Espacio de evaluación agent-arena: https://huggingface.co/spaces/SlayerLab/agent-arena
