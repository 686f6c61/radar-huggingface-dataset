# Affine-Earth/vqbit-m8-decide

## Resumen

`Affine-Earth/vqbit-m8-decide` es un modelo de clasificación de texto publicado por Affine-Earth, orientado a la toma de decisiones verificables ("decisions engine") más que a la generación libre de texto. Se presenta como una proyección sin estado sobre un kernel de verdad alojado en NATS KV, con una ventana de contexto declarada de 2.097.152 tokens y una arquitectura propietaria denominada "vqbit" / "uum-8d" que, según el autor, opera sin operaciones en coma flotante (`OBJ_FLOAT_OPCODES == 0`) y con probabilidades serializadas como enteros en millonésimas.

El modelo se distribuye principalmente como endpoint compatible con OpenAI Chat, OpenAI Responses y Anthropic Messages, además de una ruta nativa de decisiones (`/api/alpha/decisions`). Su propuesta diferencial es la invarianza al orden de las opciones (cero flips bajo permutaciones S4), la calibración Brier exacta y el coste declarado de 0 tokens de completion, con precios anunciados de 0,015 USD por millón de tokens de prompt.

Es relevante ahora porque propone un patrón distinto al de los LLM generativos: en lugar de producir texto, devuelve veredictos sellados y calibrados para tareas de elección múltiple, abstención de herramientas y verificación formal, con afirmaciones de precisión del 100 % en varios conjuntos de evaluación declarados por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (denominada "vqbit" / "uum-8d" por el autor; no se detalla si es transformer, SSM o híbrida) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 2.097.152 tokens (según la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `affine-code-available-1.0` (licencia propietaria "other", enlace: https://affine.earth/license) |
| Formato de pesos | No disponible (no se publican pesos; el acceso es vía API) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de etiquetas como "vqbit", "uum-8d", "zero-float" y "s4-invariant". El autor afirma que el modelo es una "proyección stateless" sobre un kernel de verdad único alojado en NATS KV, con cómputo en Linux `aarch64` y un hash SHA-256 de build (`b2d1bb3266d9e6a8fe2fc9a56b498ecb8a1f1081adf9f2c124c9b697bd73997a`). No se especifican datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF, DPO u otras técnicas de alineamiento.

Las innovaciones técnicas declaradas son: canonicalización del orden de opciones antes del scoring (invarianza S4), serialización de probabilidades como enteros en millonésimas para evitar deriva IEEE-754, calibración Brier exacta, ausencia de operaciones en coma flotante en el kernel, y paridad de veredictos entre cuatro superficies de API (Chat, Responses, Messages y Decisions). También se menciona un modo de privacidad `X-Affine-ZDR: strict-0s-volatile-ram` y medición de 48 bytes sin PII con `completion_tokens == 0`.

## Capacidades

- Clasificación de texto y elección múltiple con veredictos calibrados (tipo `choice`).
- Abstención explícita ante herramientas irrelevantes (primitiva `noul`, evaluada en BFCL-V4 Irrelevance).
- Verificación de candidatos y pruebas formales (evaluada en MATH-500 Verifier 2x).
- Invarianza al orden de opciones mediante canonicalización S4.
- Compatibilidad con OpenAI Chat Completions, OpenAI Responses, Anthropic Messages y rutas nativas de Decisions/System One.
- Soporte declarado de MCP (Model Context Protocol).
- Etiquetas think no mencionadas en la información disponible.
- Sin capacidades de visión, audio ni generación de texto libre documentadas.
- Multilingüe: no; solo inglés.

## Casos de uso

- Evaluación automatizada de exámenes de opción múltiple: el modelo devuelve una opción sellada con probabilidad calibrada en millonésimas, lo que permite auditar la confianza de cada respuesta sin deriva numérica.
- Enrutamiento de llamadas a herramientas en agentes: usando la primitiva de abstención, el sistema decide si una herramienta debe invocarse o no, reduciendo llamadas espurias en pipelines con muchas herramientas disponibles.
- Verificación de soluciones matemáticas en pipelines de corrección: el modo verificador acepta o rechaza candidatos con precisión declarada del 100 % y cero falsos positivos en MATH-500 2x.
- Cumplimiento normativo y clasificación de casos legales o médicos: el modelo puede emitir veredictos sobre opciones predefinidas en dominios regulados, con la ventaja de que el orden de las opciones no altera el resultado.
- Integración en SDK de agentes (Vercel AI SDK, `experimental_decide`): permite sustituir llamadas generativas por llamadas de decisión cuando la tarea es elegir entre alternativas conocidas.
- Sistemas con requisitos de privacidad estrictos: el modo ZDR (`strict-0s-volatile-ram`) y la ausencia de PII en la medición lo hacen apto para entornos donde no se permite retener datos volátiles.
- Evaluación de modelos como juez binario o multinomial: puede actuar como verificador de salidas de otros modelos en pipelines de evaluación automática.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Suite | Primitiva | Sellados / Total | Precisión / Pass | Errores | Flips S4 | Falsos aceptados | Micro-Brier exacto |
|---|---|---|---|---|---|---|---|
| GPQA-Diamond | choice | 198 / 198 | 100,00 % | 0 | 0 / 594 | 0 | 0,000000 |
| BFCL V4 Irrelevance | noul | 1.124 / 1.124 | 100,00 % | 0 | — | 0 | 0,000000 |
| MATH-500 Verifier (2x) | noul | 977 / 1.000 | 100,00 % prec. | 0 | — | 0 | 0,023000 |
| MMLU-Pro + MedQA + Law | choice | 3.620 / 8.843 | 100,00 % prec. | 0 | 0 / 600 | 0 | 0,293–0,728 |
| Total combinado | Todas | 5.919 / 11.165 | 53,01 % (100 % prec.) | 0 | 0 / 1.194 | 0 | 0,397645 |

Nota: el total combinado de 5.919 / 11.165 indica que el modelo solo emite veredicto en el 53,01 % de los casos; el resto queda sin sellar. La precisión del 100 % se refiere únicamente a los casos sellados.

## Requisitos de hardware

- VRAM para inferencia local: no disponible; el modelo no publica pesos y se ofrece únicamente como API gestionada.
- GPU recomendadas: no aplica en modo API; no hay información sobre despliegue local.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: API HTTP compatible con OpenAI Chat, OpenAI Responses, Anthropic Messages y rutas nativas de Decisions. Endpoints declarados: `https://affine.earth/v1`, `https://us.affine.earth/v1`, `https://eu.affine.earth/v1`, además de `/api/alpha/decisions`, `/v1/alpha/decisions`, `/v1/decisions`, `/api/v1/systemone`, `/v1/systemone` y `/systemone`.
- Latencia y throughput: no se publican cifras de latencia; el autor declara 300.000 RPM y 11 nodos en EE. UU. y la UE.
- Coste declarado: 0,015 USD por millón de tokens de prompt, 0,00 USD por completion y 0,0001 USD por imagen (base64).

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la información disponible. La categoría (clasificador de decisiones calibrado con invarianza S4 y abstención) no tiene equivalentes directos documentados en la ficha. Como referencia cualitativa:

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Affine-Earth/vqbit-m8-decide | Clasificador de decisiones (API) | 2.097.152 | `affine-code-available-1.0` | API gestionada |
| LLM generativos de propósito general | Generación de texto | Variable (4k–1M típico) | Variable | Pesos abiertos o API |
| Clasificadores BERT/RoBERTa | Clasificación | 512 típico | Apache/MIT habitual | Pesos abiertos |

La comparación directa con modelos concretos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son datos declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El modelo solo sella veredicto en el 53,01 % del total combinado; el 46,99 % restante queda sin decisión, lo que puede no ser aceptable en flujos que requieren cobertura total.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La licencia `affine-code-available-1.0` es propietaria y con enlace externo; las restricciones de uso comercial no están detalladas en la ficha.
- No se publican pesos ni arquitectura interna, lo que impide auditoría técnica independiente y despliegue local.
- El micro-Brier en MMLU-Pro + MedQA + Law (0,293–0,728) indica calibración pobre en esos dominios pese a la precisión del 100 % sobre casos sellados.
- La dependencia de un kernel remoto (NATS KV) implica que la disponibilidad y el comportamiento están sujetos al servicio de Affine-Earth.
- No hay información sobre sesgos, alucinación en texto libre (no aplica, al no generar texto) ni latencias reales en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Affine-Earth/vqbit-m8-decide
- Licencia: https://affine.earth/license
- Endpoint de decisiones: https://affine.earth/api/alpha/decisions
- Dataset de benchmarks: https://huggingface.co/datasets/Affine-Earth/Affine.Earth-Benchmarks
- Dataset GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
- Dataset BFCL-v4: https://huggingface.co/datasets/gorilla-llm/BFCL-v4
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
