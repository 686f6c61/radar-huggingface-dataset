# Ar5en1c/gemma4-e2b-eagle-w13b-v8k

## Resumen

El modelo `Ar5en1c/gemma4-e2b-eagle-w13b-v8k` es una cabeza de borrador (draft head) de estilo EAGLE para decodificación especulativa sobre Gemma 4 E2B. Lo desarrolla el usuario Ar5en1c y no es un modelo de lenguaje completo, sino un componente auxiliar entrenado para proponer tokens candidatos que luego se verifican contra el modelo objetivo `google/gemma-4-E2B-it-qat-mobile-transformers` en su checkpoint QAT móvil publicado por Google. Su función es acelerar la decodificación especulativa en el motor WebGPU `gemma4-webgpu-engine`.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de decodificación especulativa en el navegador con WebGPU, un terreno poco explorado. Por otro, el propio autor advierte de que el borrador todavía no aporta ganancias de velocidad en el motor actual: en una Apple M1 con Chrome 158 rinde entre 0,39x y 0,80x de la decodificación normal, porque el pase de verificación de 2 columnas cuesta unas 2,06 veces un paso normal y el de 4 columnas unas 3,47 veces. Se publica como material de investigación a la espera de un kernel de verificación más barato.

El artefacto pesa 21,14 MiB en formato propietario EAGL1, con vocabulario de borrador de 8.192 filas sobre un vocabulario objetivo de 262.144 tokens, ventana de 4 pasos de borrador y cuantización de grupo de 32 con escalas f16. La licencia es Apache-2.0, aunque el uso del modelo Gemma subyacente queda sujeto a los términos de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de borrador EAGLE (draft head) sobre estados ocultos final-norm de Gemma 4 E2B; MLP con SiLU, hidden 1536, intermediate 2048 |
| Parametros totales | no disponible (el artefacto pesa 22.171.328 bytes, 21,14 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventana de borrador de maximo 4 pasos |
| Tipos de cuantizacion | 4-bit con grupo de tamano 32 y escalas f16 (exportacion EAGL1) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (uso de Gemma sujeto a los terminos de Google) |
| Formato de pesos | `.eagl1` (formato propietario EAGL1, ver `src/neuralDraft.ts`) |

## Arquitectura y entrenamiento

El modelo es una cabeza de borrador EAGLE que opera sobre los estados ocultos de la capa final-norm del checkpoint QAT móvil de Gemma 4 E2B (commit `dd693ff40353f057ca5f07e945ad867f4afbf2ec`). Internamente usa un MLP con dimensión oculta 1536 e intermedia 2048, activación SiLU y un vocabulario de borrador reducido de 8.192 filas mapeadas sobre el vocabulario objetivo de 262.144 tokens; la fila 0 queda reservada para tokens fuera de vocabulario y se mapea a `<unk>` (id 3). El tamaño de grupo de cuantización es 32 con escalas en f16. Tras la carga en una M1 ocupa 24.627.200 bytes de VRAM.

El entrenamiento es de autodestilación desde el objetivo QAT sobre 2.016 prompts públicos (442.650 tokens) repartidos en 8 dominios, con pérdida de rollout K=1..4 que combina KL con softcap, 0,5 de entropía cruzada y 0,3 de similitud coseno. Se realizaron 41.616 pasos en unos 20 minutos en una A100. No se usaron datos privados ni de usuarios. El autor reporta paridad exacta entre WGSL y CPU en 12/12 cadenas (error relativo máximo en estados ocultos de 3,00e-6) y 84/84 ejecuciones en vivo que coinciden con la decodificación greedy normal por SHA-256 de los ids de token.

## Capacidades

- No genera texto de forma autónoma: propone tokens candidatos para verificación especulativa contra Gemma 4 E2B.
- Decodificación especulativa con hasta 4 pasos de borrador (K=1..4) y aceptación por columna.
- Mantiene la exactitud del objetivo: 84/84 ejecuciones en vivo coinciden con la decodificación greedy normal.
- Optimizado para el motor WebGPU `gemma4-webgpu-engine` en navegador.
- Rendimiento de aceptación variable por dominio: tau de 2,887 en json, 2,451 en code_gen, 2,183 en tools, 1,926 en markdown, 1,841 en math, 1,706 en code_edit, 1,661 en prose y 1,548 en qa.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento propios; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Investigación en decodificación especulativa sobre WebGPU: sirve como banco de pruebas para medir tasas de aceptación (alpha1 de 0,5738, tau de 2,048 a K=4) y coste del pase de verificación en el navegador.
- Desarrollo de kernels de verificación más baratos: el artefacto se publica precisamente para alimentar trabajo futuro sobre un kernel de verificación de menor coste en el motor `gemma4-webgpu-engine`.
- Inferencia de Gemma 4 E2B en el navegador con verificación exacta: el borrador mantiene la paridad con la decodificación greedy, útil cuando la corrección es más importante que la latencia.
- Evaluación por dominios: sus métricas desglosadas por dominio (json, código, herramientas, matemáticas) permiten estudiar dónde la decodificación especulativa acepta más tokens.
- Reproducción de experimentos: el hash SHA-256 del fichero y los scripts de verificación permiten reproducir los resultados en hardware Apple con Chrome.
- Integración como componente opcional en pipelines de investigación: al ser un fichero de 21,14 MiB, se puede versionar y distribuir junto al motor sin apenas coste de almacenamiento.

## Benchmarks y rendimiento

Reproducción greedy offline sobre 8 dominios reservados contra el objetivo QAT, comparada con un borrador anterior entrenado sobre features bf16:

| Borrador | alpha1 | tau a K=4 |
|---|---:|---:|
| Anterior bf16 (vocabulario 16K, 31,79 MiB) | 0,2002 | 1,252 |
| Este v8k (21,14 MiB) | 0,5738 | 2,048 |

Tau por dominio (K=4): json 2,887; code_gen 2,451; tools 2,183; markdown 1,926; math 1,841; code_edit 1,706; prose 1,661; qa 1,548. Mejora en los 8 dominios.

Rendimiento en vivo (Apple M1, Chrome 158): 0,39x a 0,80x de la decodificación normal. El pase de verificación de 2 columnas cuesta unas 2,06x un paso normal y el de 4 columnas unas 3,47x, por lo que incluso un tau de 2,472 no compensa el coste. Paridad WGSL-CPU 12/12 con error relativo máximo de 3,00e-6.

## Requisitos de hardware

- VRAM tras la carga en M1: 24.627.200 bytes (unos 23,5 MiB) para el borrador; el modelo objetivo Gemma 4 E2B requiere su propio presupuesto, no disponible en la información.
- GPU probada: Apple M1 con Chrome 158 (WebGPU). No se reportan pruebas en A100, H100 ni RTX 4090.
- Al ser un artefacto de 21,14 MiB, cabe sobradamente en cualquier GPU consumer, pero su utilidad depende del motor WebGPU y del modelo objetivo.
- Despliegue: exclusivamente a través de `gemma4-webgpu-engine`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en la configuración actual es más lento que la decodificación normal (0,39x-0,80x); no hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Este borrador v8k | Cabeza EAGLE 4-bit | 21,14 MiB | 4 pasos de borrador | Apache-2.0 | Publicado, sin ganancia de velocidad |
| Borrador bf16 anterior | Cabeza EAGLE bf16 | 31,79 MiB | no disponible | no disponible | Referencia interna, alpha1 0,2002, tau 1,252 |
| Gemma 4 E2B QAT móvil | Modelo objetivo | no disponible | no disponible | Términos de Gemma | Checkpoint base de Google |

No se dispone de comparación con otros borradores EAGLE públicos en la información proporcionada.

## Limitaciones y advertencias

- No acelera la decodificación en la ruta de verificación actual: rinde entre 0,39x y 0,80x de la decodificación normal en M1 con Chrome 158.
- No es un modelo de lenguaje: no responde a prompts por sí mismo; requiere el objetivo Gemma 4 E2B y el motor WebGPU.
- Formato propietario EAGL1, incompatible con runtimes estándar (vLLM, llama.cpp, TGI).
- Vocabulario de borrador reducido a 8.192 filas; los tokens fuera de vocabulario se mapean a `<unk>`, lo que puede limitar la aceptación en dominios con vocabulario muy específico.
- Solo se ha validado en Apple M1 con Chrome 158; el comportamiento en otras GPU o navegadores no está documentado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un borrador verificado, la exactitud recae en el objetivo.
- Restricciones de licencia: el código es Apache-2.0, pero el uso de Gemma queda sujeto a los términos de Google; conviene revisarlos antes de un uso comercial.
- Sin datos de idiomas soportados ni de contexto máximo del objetivo en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Ar5en1c/gemma4-e2b-eagle-w13b-v8k
- Repositorio y licencia: https://github.com/Ar5en1c/youxai-webgpu
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Detalles de investigación: `research/quant-drift/README.md` (en el repositorio del motor)
- Implementación del formato: `src/neuralDraft.ts` (en el repositorio del motor)
