# geomslayer/zils-d3-lite-v2

## Resumen
`geomslayer/zils-d3-lite-v2` es un modelo de 0,8 mil millones de parametros derivado de `Qwen/Qwen3.5-0.8B` mediante un ajuste fino realizado en el contexto de Bittensor Subnet 127 (Zils, pool `d3-lite`). El autor lo publica como un "cuerpo de decisiones tipadas" (`Typed Decision Body`) conforme a los requisitos del validador de dicha subred, e incluye tanto el modulo de lenguaje (`language_model.*`) como el modulo visual (`visual.*`) del modelo base, todo en BF16.

El entrenamiento declarado utiliza `Mistake-Focused Soft-Target KL Anchoring` sobre un conjunto de datos doble: NLP general y resultados multilingues de `zils.current` no excluidos. Se trata de un "soup" (mezcla de pesos) con una caja SHA-256 publicada para verificacion y un cambio relativo de norma de Frobenius de 0,04432 frente a `Qwen/Qwen3.5-0.8B`, muy por debajo del limite de 0,15 exigido por el validador.

Su relevancia es reducida fuera de la subred de Bittensor: no tiene descargas ni "likes" en el Hub, no publica benchmarks y la información sobre contexto, idiomas y cuantizaciones es escasa o inexistente. Su interes es principalmente como artefacto verificable de un proceso de ajuste delegado en una red descentralizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (con modulo de lenguaje `language_model.*` y modulo visual `visual.*`) |
| Parametros totales | 852.985.920 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible (se menciona entrenamiento con resultados multilingues `zils.current`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-0.8B` y conserva su estructura completa, incluyendo el modulo visual. El autor documenta que es un "soup" obtenido sobre el punto de partida `d3-lite-2026-12-21`, con el brazo campeon `Arm2_Teacher8B_WeeklyW52_r64_a1.10`, un esquema de denominacion que sugiere coaching destilado desde un modelo profesor de 8B con rango 64 y factor alfa 1.10.

El ajuste se realizo con `Mistake-Focused Soft-Target KL Anchoring`, una tecnica de destilacion que ancla la salida del estudiante a las probabilidades del profesor con enfasis en las muestras donde el estudiante falla, usando distribuciones suaves (soft targets). El dataset combina NLP general con resultados de `zils.current` en varios idiomas no excluidos. Se publica la huella SHA-256 del cuerpo para validacion: `99931745f1a2c3cd83552701a69aa5f5b2b717398461c061d0138a9d85839733`.

## Capacidades
- Generacion de texto y modelado de lenguaje general, heredado de Qwen3.5-0.8B y ajustado sobre NLP general.
- Tareas de decision tipadas (`typed-decisions`) integradas en la subred Zils, orientadas a la validacion de respuestas del validador de SN127.
- Capacidad multimodal potencial derivada del modulo `visual.*` del modelo base, aunque no se documenta su funcionamiento tras el ajuste.
- Soporte multilingue parcial segun los datos `zils.current` usados en el entrenamiento.
- Sin soporte documentado de tool calling, agentes, modo pensamiento o razonamiento multi-paso.
- Sin documentacion de capacidades de audio o de function calling.

## Casos de uso
- Validacion de modelos dentro de Bittensor SN127: el modelo esta disenado para cumplir los requisitos del validador de la subred (cuerpo completo, BF16, caja SHA-256 y delta de norma de Frobenius acotado), por lo que su uso natural es como participante de la pool `d3-lite`.
- Destilacion como servicio local ligero: gracias a su tamano de 0,85B puede servir respuestas de texto en entornos aislados donde no se puede desplegar un modelo de mayor tamano.
- Experimentacion academica en tecnicas de "mistake-focused soft-target KL anchoring": el autor expone el factor `a1.10` y el rango `r64` del brazo campeon, utiles para reproducir experimentos.
- Prototipos rapido de clasificacion y decision tipada: el tag `typed-decisions` indica que las salidas estan pensadas para elegir entre opciones predefinidas, encajando con validadores de decisiones que no requieren texto libre.
- Modelo base para fine-tuning posterior en tareas concretas donde se quiera partir de un modelo ya ajustado con datos multilingues.
- Benchmark interno de eficacia de destilacion 8B -> 0.8B comparando el cuerpo "soup" con el `Qwen/Qwen3.5-0.8B` original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 1,7 GB para los pesos mas overhead de activaciones y KV cache; en FP16 igual.
- En cuantizacion 8 bits (int8) el modelo cabe en torno a 0,9 GB y en 4 bits alrededor de 0,5 GB, aunque el autor no publica cuantizaciones listas para usar.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050 6 GB, RTX 4060, RTX 4090) para BF16; en cuantizaciones de 4 bits puede ejecutarse en portatiles con 8 GB de RAM compartida.
- Despliegue: el repositorio es safetensors y el autor no proporciona pesos en GGUF ni plantillas para vLLM, TGI u Ollama. La via documentada es PyTorch o Transformers, cargando el checkpoint y ejecutando el tokenizador de Qwen3.5.
- Latencia y throughput: no disponibles.
- Requisito adicional: verificar la huella SHA-256 del cuerpo tras descargar, ya que es un artefacto de una red con incentivos economicos (Bittensor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `geomslayer/zils-d3-lite-v2` | 0,85B | No disponible | Apache 2.0 | Hub, sin descargas |
| `Qwen/Qwen3.5-0.8B` | 0,8B | No disponible | Apache 2.0 (heredada) | Hub publico |
| Otros cuerpos de la pool `d3-lite` de SN127 | No disponible | No disponible | No disponible | Hub no enlazado |

Frente a `Qwen/Qwen3.5-0.8B`, el presente modelo anade el ajuste por destilacion con KL anclada sobre datos de la subred, pero no publica mejoras cuantificadas. No hay datos para comparar con otros modelos de la pool `d3-lite` ni con modelos de tamano equivalente de otras familias (p. ej. TinyLlama, Gemma 2 2B, Phi-3 mini).

## Limitaciones y advertencias
- Es un modelo derivado de una subred con incentivos de mineria: no hay garantia independiente de que el ajuste no degrade capacidades generales.
- No publica resultados de benchmarks; el unico numero verificable es el delta de norma de Frobenius (0,04432), que indica cercania de pesos, no calidad.
- La longitud de contexto e idiomas no estan documentados en la ficha; hay que asumir los del modelo base o comprobarlos manualmente.
- No dispone de pesos cuantizados: el despliegue en entornos con poca memoria exige cuantizar manualmente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la pool `d3-lite` de Bittensor SN127 si se va a usar como cuerpo validado de la subred.
- La huella SHA-256 y la caja hacen del archivo un objeto verificable; usar siempre el commit exacto y no una rama en movimiento.
- Riesgo de alucinacion tipico de modelos por debajo de 1B de parametros, especialmente en tareas de razonamiento complejo.
- El sistema multimodal (`visual.*`) esta incluido pero no hay documentacion de que el ajuste haya preservado su calidad.
- Cero interaccion en el Hub: no hay comunidad que haya reportado incidencias ni aciertos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/geomslayer/zils-d3-lite-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Bittensor Subnet 127 (Zils): no se proporciona enlace directo en la informacion disponible.
- Paper, blog o demo: no disponibles.
