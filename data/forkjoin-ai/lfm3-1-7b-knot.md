# forkjoin-ai/lfm3-1.7b-knot

## Resumen

`forkjoin-ai/lfm3-1.7b-knot` es una redistribución de los pesos del modelo base LiquidAI/LFM3-1.7B empaquetados en el contenedor propietario KNOT, un formato binario definido por el autor (forkjoin-ai) para su propio kernel de inferencia escrito en Rust, `distributed-inference`. No se trata de un fine-tune ni de un modelo nuevo: es una conversión de formato de los pesos originales de LiquidAI, realizada íntegramente en Rust mediante la herramienta `ken-knot-pack`, sin dependencia de `transformers` ni de Python.

El propósito declarado es operativo: el runtime que el autor emplea para verificar demostraciones formales está escrito en Rust, y un checkpoint que solo pueda ejecutarse bajo `transformers` no es servible por ese runtime. Por eso los pesos se convierten una vez y se validan contra el kernel que los consume. El repositorio incluye además etiquetas relacionadas con Lean 4 y demostración de teoremas, aunque el modelo en sí es el LFM3-1.7B de propósito general.

La relevancia es acotada: el modelo base LFM3-1.7B es un modelo pequeño de LiquidAI, pero esta ficha describe la conversión de formato, no el modelo original. El interés práctico reside en el contenedor KNOT y en el kernel Rust, no en capacidades nuevas de modelado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 3,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LiquidAI/LFM3-1.7B; el repositorio solo documenta el contenedor) |
| Parametros totales | 1,7B (según el nombre del modelo base) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (fp16) en este repositorio; se menciona una variante Q8_0 del mismo modelo en la model card |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license (licencia del modelo base LiquidAI/LFM3-1.7B) |
| Formato de pesos | contenedor KNOT propietario, payload F16, 286 tensores, 3.457.603.072 bytes de payload |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo subyacente más allá de remitir a LiquidAI/LFM3-1.7B. Lo que sí se describe con detalle es el proceso de empaquetado: los pesos originales en safetensors (3.457.635.448 bytes) se convierten a F16 desde BF16 y se escriben en el contenedor KNOT, cuya estructura es cabecera mágica, versión, metadatos JSON alineados a 4 bytes, byte de códec y payload. El offset del payload se calcula como `((10 + metadata_length + 3) & ~3) + 1`. La diferencia de 32.376 bytes respecto al safetensors original corresponde a la cabecera de ese formato.

El mapeo de nombres de tensores sigue el contrato del kernel (`model_lfm3.rs`): `feed_forward.w1` pasa a `ffn_gate`, `w3` a `ffn_up`, `w2` a `ffn_down`, `operator_norm` a `attn_norm`, `embedding_norm` a `output_norm`, con layout de convolución channel-major y `attn_output` transpuesto. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, porque no se ha entrenado nada: es una conversión de formato.

La model card documenta tres defectos encontrados y corregidos durante la construcción del empaquetador, todos ellos productores de ficheros que aún parseaban correctamente: escrituras duplicadas de tensores (salida de 6,6 GB), un payload con búfer que requería el doble de disco y un mapeo de nombres adivinado que solo cubría 178 de los 286 tensores y generaba un knot silenciosamente truncado de 1,19 GB.

## Capacidades

- Generación de texto: la verificación incluida en la model card muestra generación coherente a partir del prompt "The capital of France is", produciendo " Paris.\n\nThe capital of Japan is Tokyo".
- Inferencia servida por kernel Rust propio (`distributed-inference`), con sonda de validación `lfm3-probe`.
- El repositorio está etiquetado con `lean4` y `theorem-proving`, lo que sugiere su uso previsto en flujos de verificación de demostraciones formales, aunque no se documenta ninguna capacidad específica de Lean 4 en la model card.
- No se documentan tool calling, function calling, capacidades de agente, multilingüismo, visión, audio ni modo de razonamiento explícito.
- No se documentan capacidades de código ni matemáticas más allá de la etiqueta de demostración de teoremas.

## Casos de uso

- Verificación de demostraciones en Lean 4: el autor declara que el runtime que juzga sus pruebas está en Rust y que este contenedor existe precisamente para que los pesos puedan ser servidos por ese runtime sin pasar por `transformers`. Se usaría como generador de tácticas o candidatos de prueba dentro de un pipeline de verificación formal.
- Inferencia embebida en servicios Rust: al cargarse con el kernel `distributed-inference`, el modelo puede integrarse en un binario o servicio Rust sin cadena de dependencias Python, lo que simplifica el despliegue en entornos con esa restricción.
- Validación de pipelines de conversión de pesos: el repositorio documenta el contrato de nombres de tensores y la estructura del contenedor, por lo que sirve como referencia para quien necesite escribir conversores safetensors a KNOT.
- Pruebas de humo de kernels de inferencia: la sonda `lfm3-probe` con el prompt de la capital de Francia y top-3 de logits es un test reproducible para comprobar que un kernel carga y ejecuta correctamente los pesos.
- Reproducción de la comparación F16 frente a Q8_0: la model card señala que el logit top-1 difiere entre niveles de cuantización (16,129 en F16 frente a 15,856 en Q8_0) manteniendo el mismo token, lo que permite estudiar el impacto de la cuantización en la salida.
- Archivado de pesos en un formato único y verificado: al eliminar la cabecera safetensors y fijar un payload de tamaño conocido, el contenedor facilita la distribución y verificación byte a byte en flotas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única medición incluida es la sonda de verificación del kernel: prefill de 5 tokens en 4,13 s y los tres tokens más probables tras "The capital of France is" (4741 " Paris" con logit 16,129; 278 " the" con 13,576; 41176 "Paris" con 12,120). No son benchmarks de calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload F16 ocupa 3.457.603.072 bytes (unos 3,22 GiB), por lo que se necesita al menos esa cantidad de memoria para los pesos, más overhead de activaciones y contexto.
- GPU recomendadas: no disponible; la model card no especifica hardware. Por tamaño, cualquier GPU con 8 GB o más de VRAM debería poder alojar los pesos F16 con margen para contexto.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090), aunque no hay confirmación del autor.
- Opciones de despliegue: el único runtime documentado es `distributed-inference` con la sonda `lfm3-probe`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato KNOT no es compatible con ellos sin conversión.
- Latencia y throughput: solo se conoce el prefill de 5 tokens en 4,13 s reportado en la sonda; no hay datos de decodificación ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forkjoin-ai/lfm3-1.7b-knot | 1,7B | no disponible | KNOT (F16) | lfm-open-license | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | safetensors (BF16) | lfm-open-license | Hugging Face (modelo base) |
| Variante Q8_0 del mismo modelo | 1,7B | no disponible | KNOT (Q8_0) | lfm-open-license | Mencionada en la model card, sin enlace |

La comparación relevante es frente al modelo base: mismos pesos, distinto contenedor y distinta precisión (BF16 original frente a F16 en KNOT). No se dispone de datos para comparar con modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: cualquier limitación del LFM3-1.7B original se hereda íntegramente, incluidos sesgos y riesgo de alucinación, que no se documentan en este repositorio.
- El formato KNOT es propietario y solo lo consume el kernel `distributed-inference` del autor; no hay soporte en ecosistemas estándar como llama.cpp, vLLM u Ollama sin conversión previa.
- La licencia es `lfm-open-license`, heredada del modelo base; las condiciones de uso comercial deben consultarse en la model card de LiquidAI/LFM3-1.7B, no en este repositorio.
- La conversión a F16 desde BF16 puede introducir diferencias numéricas menores; el propio autor documenta que los logits difieren entre niveles de cuantización.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (11 de diciembre de 2026), lo que indica ausencia de validación por parte de la comunidad.
- La model card documenta tres defectos graves corregidos en el empaquetador, lo que sugiere que versiones previas del contenedor podían ser silenciosamente incorrectas; conviene verificar cualquier artefacto derivado contra la sonda incluida.
- No hay información sobre idiomas soportados, longitud de contexto ni comportamiento multilingüe.
- El uso previsto en demostración de teoremas (Lean 4) no está respaldado por ninguna evaluación publicada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/forkjoin-ai/lfm3-1.7b-knot
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Kernel de inferencia (organización del autor): https://github.com/forkjoin-ai
