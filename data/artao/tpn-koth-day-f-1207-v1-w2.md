# artao/tpn-koth-day-f-1207-v1-w2

## Resumen

`artao/tpn-koth-day-f-1207-v1-w2` es un modelo de generacion de texto derivado de `HuggingFaceTB/SmolLM2-135M-Instruct`, publicado por el usuario artao dentro de la competicion "King of the TPN" (koth-day-f-1207, version 1) organizada por True Performance Network. No es un modelo entrenado desde cero: se trata de una variante cuantizada y evaluada del SmolLM2-135M-Instruct original, distribuida en formato GGUF y orientada a medir fidelidad (KL divergence) frente al modelo base y rendimiento en el banco de pruebas de la red.

Con 134.515.008 parametros totales y un repositorio de apenas 0,1 GB, es un modelo de escala muy reducida, pensado para inferencia en entornos con recursos limitados (CPU, GPUs de gama baja, dispositivos embebidos). Su interes practico no esta en capacidades de razonamiento avanzado, sino en servir como referencia de cuantizacion: la model card reporta una fidelidad del 94,4 % respecto al original (KL medio de 0,0573 nats) y un uso de memoria GPU medido de 550.912 KB.

La relevancia actual es acotada: se trata de un artefacto de competicion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Debe evaluarse como lo que es: un checkpoint pequeno, cuantizado y verificado por fidelidad, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (archivo `model.gguf`); nivel de cuantizacion exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros. La model card no documenta el proceso de entrenamiento propio: no se indica numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. El artefacto publicado es el resultado de un proceso de cuantizacion (GGUF) sobre el modelo base, verificado mediante comparacion de fidelidad token a token contra `HuggingFaceTB/SmolLM2-135M-Instruct` en el commit `12fd25f`.

La innovacion tecnica destacable no esta en la arquitectura sino en la metodologia de evaluacion: True Performance Network mide la divergencia KL media por capa entre el candidato y el modelo de control en F16, reportando un KL medio de 0,0573 nats (equivalente a retener el 94,4 % de las predicciones del original) y un incremento de perplexity del 4,6 %. Tambien se reporta un KL de 0,309 nats en el percentil 99 sobre el corpus privado de la competicion (puntuacion KL 0,7342). No se documentan tecnicas como decodificacion especulativa ni attention linear.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Conversacion multi-turno basica, heredada del ajuste instructivo de SmolLM2-135M-Instruct.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras tipo Hugging Face Inference Endpoints.
- Capacidad de razonamiento, codigo y matematicas: no disponible en la informacion proporcionada; por escala (135M) se espera muy limitada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Pruebas de fidelidad de cuantizacion: el modelo sirve como referencia para validar pipelines de cuantizacion GGUF midiendo KL frente al original; su model card ya incluye estas metricas y permite reproducir la comparacion.
- Inferencia en CPU y dispositivos de borde: con 134M parametros y un peso de repositorio de 0,1 GB, cabe en entornos con RAM muy limitada, lo que lo hace adecuado para demos locales y prototipos.
- Despliegue en endpoints compatibles: el tag `endpoints_compatible` permite integrarlo en flujos de Hugging Face Inference Endpoints para pruebas de latencia y throughput a bajo coste.
- Generacion de texto de relleno y tareas auxiliares: clasificacion simple, respuestas cortas y generacion de plantillas donde no se requiera alta calidad.
- Benchmarking comparativo de modelos pequenos: util como linea base en experimentos de evaluacion (lm-eval) junto a otros modelos de la red TPN.
- Educacion y experimentacion: modelo adecuado para aprender a cargar GGUF, medir perplexity y comparar divergencia por capa sin necesidad de GPU de gama alta.

## Benchmarks y rendimiento

Datos reportados en la model card (medidos con lm-eval y TPN Workbench):

| Benchmark | Puntuacion | ± stderr | Setting | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge | 8,5 | – | 0-shot | 2026-12-02 |

| Comprobacion de fidelidad | Comparado con | KL medio | Retiene | Perplexity | Fecha |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | 0,0573 | 94,4 % | +4,6 % | 2026-10-23 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card reporta 550.912 KB de memoria GPU medida (aproximadamente 538 MB) para el archivo GGUF evaluado.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre; tambien viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF), endpoints compatibles con Hugging Face, y potencialmente vLLM o TGI si se convierte el GGUF (no confirmado).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tpn-koth-day-f-1207-v1-w2 | 134,5 M | no disponible | GGUF | no disponible | Hugging Face (0 descargas) |
| SmolLM2-135M-Instruct | 135 M | no disponible en esta ficha | safetensors | no disponible en esta ficha | Hugging Face (modelo base) |
| SmolLM2-360M-Instruct | 360 M | no disponible en esta ficha | safetensors, GGUF | no disponible en esta ficha | Hugging Face |

La comparativa se limita a la familia SmolLM2 porque la informacion proporcionada no incluye otros modelos comparables con datos verificables. No se dispone de resultados de benchmarks cruzados entre estas variantes.

## Limitaciones y advertencias

- Modelo de 135M parametros: capacidad de razonamiento, conocimiento factual y coherencia muy limitadas en comparacion con modelos de mayor escala.
- Riesgo elevado de alucinacion en tareas que requieran conocimiento del mundo; no apto para produccion sin validacion humana.
- Licencia no declarada: no se puede confirmar el uso comercial; debe verificarse con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: no se garantiza soporte multilingue ni calidad en castellano.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones largas sin verificar el limite real.
- Artefacto de competicion con cero descargas y cero likes: sin comunidad que valide su comportamiento en produccion.
- La fidelidad del 94,4 % respecto al original implica que aproximadamente el 5,6 % de las predicciones difieren; en tareas sensibles esto puede traducirse en degradacion perceptible.
- No hay informacion sobre sesgos, filtros de seguridad ni alineamiento adicional mas alla del heredado del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/artao/tpn-koth-day-f-1207-v1-w2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo fuente citado en la model card: https://huggingface.co/artao/c43-d8be-a
- TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
