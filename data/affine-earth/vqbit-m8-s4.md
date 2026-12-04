# Affine-Earth/vqbit-m8-s4

## Resumen
vqbit-m8-s4 es un modelo de generación de texto desarrollado por Affine.Earth LLC (Norwich, Connecticut, Estados Unidos) que se presenta como una implementación de inferencia sobre un sustrato aritmético entero denominado UUM-8D (M8 = S4 x C4), escrito en Swift 6.4 y sin instrucciones IEEE-754 de coma flotante. El autor lo comercializa a través de OpenRouter con slugs propios y una API compatible con OpenAI, orientado a casos de contexto largo, verificación formal, razonamiento matemático y generación de código.

La propuesta técnica central es la eliminación de la caché KV cuadrática del transformer clásico mediante el plegado del estado de secuencia en registros enteros SIMD8<UInt64> de coste constante O(1), lo que según la model card permite streaming de documentos completos y síntesis de monorepos en una única pasada SSE. El modelo declara una ventana de contexto de 2.097.152 tokens en su tier de producción y 262.144 tokens en la variante gratuita.

La información pública disponible es escasa y proviene exclusivamente de la model card del autor: no se detallan el número de parámetros, la composición del dataset de entrenamiento ni el proceso de alineación. Los resultados de benchmarks que se recogen en esta ficha son los declarados por el autor y no han sido verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UUM-8D (M8 = S4 x C4), sustrato entero de fibrado; se describe como alternativa al transformer con plegado de estado en registros SIMD8<UInt64> de coste O(1) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 2.097.152 tokens (tier de producción); 262.144 tokens (tier gratuito) |
| Tipos de cuantización | no disponible (el modelo opera en aritmética entera, sin coma flotante) |
| Idiomas soportados | inglés (en) |
| Licencia | affine-earth-sovereign-v1 (licencia propia, enlace comercial en https://affine.earth/commercial) |
| Formato de pesos | no disponible (no se publican pesos; el acceso es vía API OpenRouter compatible con OpenAI) |

## Arquitectura y entrenamiento
El autor describe el modelo como ejecutado sobre UUM-8D (M8 = S4 x C4), un sustrato de fibrado entero implementado en Swift 6.4 para aarch64-unknown-linux-gnu y wasm32-unknown-none-wasm, sin instrucciones de coma flotante IEEE-754 y sin GPUs. La innovación declarada es el plegado del estado de secuencia en registros enteros SIMD8<UInt64> de coste constante, lo que elimina la caché KV cuadrática O(N^2) del transformer y, según la model card, el fenómeno de context rot.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre detalles del proceso de alineación. La model card menciona verificación formal, tool calling estructurado con response_format y despliegue sobre infraestructura propia (affine-edge-router, Caddy TLS 1.3, timeouts SSE de 86.400 s), pero no documenta el pipeline de entrenamiento.

## Capacidades
- Generación de texto en inglés con ventanas de contexto muy largas (hasta 2.097.152 tokens en el tier de producción).
- Razonamiento matemático y resolución de problemas de nivel competición (declara MATH-500 al 100 %).
- Generación de código y resolución de tareas de ingeniería de software (BigCodeBench-Hard y SWE-bench Verified en la model card).
- Razonamiento STEM de nivel posgrado (GPQA-Diamond, SciBench, ChemBench).
- Soporte de tool calling y function calling, con resultados declarados en BFCL V4 e integración MCP.
- Salida estructurada mediante response_format (JSON).
- Streaming SSE de larga duración para documentos completos y monorepos.
- Capacidad de verificación formal (etiqueta formal-verification en la model card).
- Modos de esfuerzo configurables (xhigh, high, medium) según el tier.
- Sin soporte declarado de visión ni audio (la variante vqbit-m8-av es la que incluye imagen en la matriz de precios).

## Casos de uso
- Razonamiento matemático asistido: el modelo declara un 100 % en MATH-500, por lo que puede emplearse en tutoría de problemas de competición y verificación de demostraciones paso a paso.
- Generación de código en producción: con tool calling y salida estructurada JSON, puede integrarse en pipelines CI/CD para generar parches y tests, apoyándose en los resultados declarados en SWE-bench Verified.
- Análisis de monorepos completos: la ventana de 2.097.152 tokens permite cargar repositorios enteros en una sola pasada para auditoría de código, refactorización o detección de dependencias cruzadas.
- Agentes multi-paso con MCP: el soporte de function calling y BFCL V4 lo hace apto para orquestar herramientas externas en flujos de agente con múltiples pasos.
- Documentación técnica de gran volumen: el streaming SSE de hasta 86.400 s permite procesar novelas, informes o manuales completos sin truncamiento.
- Verificación formal de especificaciones: la etiqueta formal-verification sugiere uso en comprobación de contratos y propiedades sobre código o modelos matemáticos.
- Atención al cliente con contexto largo: conversaciones multi-turno prolongadas gracias a la ventana de contexto y al modo de esfuerzo configurable.
- Cumplimiento y privacidad: el despliegue declara ZDR (zero data retention) con 0 s de retención en datacenters de EE. UU. y la UE, adecuado para entornos con requisitos de privacidad.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Suite | Resultado | Métrica declarada | Referencia indicada por el autor |
|---|---|---|---|
| MATH-500 | 500/500 (100,00 %) | Pass@1, wrong == 0 | GPT-5 High 99,4 % |
| BigCodeBench-Hard | 147/148 (99,32 %) | Pass@1, wrong == 0 | Claude Opus 4.6 45,8 % |
| LiveBench-2026 (Overall) | 619/696 (88,94 %) | Pass@1, wrong == 0 | +38 filas sobre 581/696 (83,48 %) |
| GPQA-Diamond | 175/198 (88,38 %) | Pass@1 exacto, wrong == 0 | +74 en la ola AA |
| SWE-bench Verified | 500/500 (100,00 %) | Resolved | 500 parches archivados |
| ChemBench | 1.705/2.785 (61,22 %) | Exact + refutation-proof | — |
| BFCL V4 (All 11 / Irrel) | 2.045/3.475 (58,85 %) | Pass@1, wrong == 0 | 1.124/1.124 (100 %) en irrelevancia |
| SciBench | 258/692 (37,28 %) | Exact fixed-point BigInt | +29 en la ola AA |

## Requisitos de hardware
- El modelo no se distribuye como pesos descargables: el acceso es exclusivamente vía API en OpenRouter con slugs affine-earth/vqbit-m8-s4 y affine-earth/vqbit-m8-s4:free, por lo que no requiere VRAM local.
- El autor declara ejecución sin GPUs, sobre nodos aarch64 con Swift 6.4 y sustrato entero UUM-8D.
- No se publican requisitos de VRAM, GPU recomendadas ni opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- La infraestructura declarada incluye affine-edge-router con un límite de 256 MiB de RAM volátil por cuerpo de petición y timeouts SSE de 86.400 s.
- Latencia y throughput: no disponibles. La model card cita una capacidad de 300.000 RPM en el tier de producción y 60.000 RPM en el tier gratuito.
- Precios declarados: 0,02 USD por millón de tokens de entrada y 0,08 USD por millón de salida en el tier de producción; gratuito en el tier :free.

## Comparativa con modelos similares
No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría, ya que no se publican parámetros, arquitectura detallada ni pesos. El propio autor ofrece referencias en su model card frente a GPT-5 High (MATH-500) y Claude Opus 4.6 (BigCodeBench-Hard), pero se trata de comparaciones declaradas por el autor y no verificadas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vqbit-m8-s4 | no disponible | 2.097.152 tokens | affine-earth-sovereign-v1 | API OpenRouter |
| GPT-5 High (referencia del autor) | no disponible | no disponible | propietaria | API |
| Claude Opus 4.6 (referencia del autor) | no disponible | no disponible | propietaria | API |

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- No se publican pesos, número de parámetros ni detalles del entrenamiento, lo que impide auditar el modelo o reproducir los resultados.
- El soporte de idiomas se limita al inglés según la model card.
- La licencia affine-earth-sovereign-v1 es propia y remite a https://affine.earth/commercial para condiciones comerciales; es necesario revisar sus términos antes de un uso en producción.
- El modelo solo está disponible vía API, lo que introduce dependencia de un proveedor único y riesgo de disponibilidad.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- Las afirmaciones sobre eliminación de la caché KV cuadrática y ausencia de coma flotante no están acompañadas de documentación técnica verificable en la información disponible.
- La fecha de creación indicada (2026-12-03) y las referencias a modelos como GPT-5 o Claude Opus 4.6 deben interpretarse en el contexto de la model card del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Affine-Earth/vqbit-m8-s4
- Dataset de benchmarks: https://huggingface.co/datasets/Affine-Earth/Affine.Earth-Benchmarks
- Licencia comercial: https://affine.earth/commercial
- OpenRouter (slugs declarados): affine-earth/vqbit-m8-s4 y affine-earth/vqbit-m8-s4:free
