# agbalu/Jugurtha-4B-GGUF

## Resumen

Jugurtha-4B-GGUF es la distribucion en formato GGUF de Jugurtha-4B, un modelo de lenguaje causal de 4.326.350.848 parametros (~4,3 mil millones) desarrollado por agbalu y presentado como el primer modelo fundacional ajustado a instrucciones para cabileño (taqbaylit, codigo `kab`, escritura latina) con razonamiento nativo en cadena de pensamiento. El modelo parte de una base no disponible en esta ficha (el repositorio principal es `agbalu/Jugurtha-4B`) y se publica en tres cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0) pensadas para hardware de consumo, dispositivos edge, LM Studio y Ollama.

La relevancia del modelo reside en su enfoque de "soberania linguistica": cubre una lengua amazigh de bajos recursos con soporte de razonamiento explicito en taqbaylit, ademas de ingles y frances. La model card documenta el uso de etiquetas think para activar o desactivar el modo de razonamiento, con un rendimiento declarado de 40-70 tokens por segundo en Apple Silicon y CUDA con offload completo a GPU.

La licencia es la Agbalu Community Model License 1.0, que restringe el uso comercial a un acuerdo de pago separado con el autor, lo que condiciona su adopcion en entornos empresariales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Cabileño (kab, taqbaylit), ingles (en), frances (fr) |
| Licencia | Agbalu Community Model License 1.0 (uso comercial bajo acuerdo separado) |
| Formato de pesos | GGUF (repo de 21,1 GB con las tres cuantizaciones) |
| Modelo base | agbalu/Jugurtha-4B |
| Pipeline | text-generation |
| Descargas / likes | 463 / 2 |
| Fecha de creacion / actualizacion | 2026-10-18 / 2026-12-18 |

## Arquitectura y entrenamiento

La informacion disponible indica que Jugurtha-4B es un modelo de lenguaje causal (causal-lm) con capacidad de razonamiento en cadena de pensamiento nativo en taqbaylit, con etiquetas think que permiten activar o desactivar el modo de razonamiento. La model card remite al repositorio principal `agbalu/Jugurtha-4B` para la receta de entrenamiento completa, la arquitectura detallada y los benchmarks; ninguno de esos datos esta incluido en la informacion proporcionada.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). El modelo esta etiquetado como "sovereign-ai" y "reasoning", y el autor indica que el modo de razonamiento se activa mediante las etiquetas think, que en la practica se insertan en el prompt de conversacion para forzar o suprimir la cadena de pensamiento.

## Capacidades

- Generacion de texto conversacional en cabileño (taqbaylit, escritura latina), ingles y frances.
- Razonamiento en cadena de pensamiento (modo thinking) activable y desactivable, con razonamiento interno en taqbaylit.
- Modo de respuesta directa sin razonamiento para respuestas concisas e inmediatas.
- Formato de conversacion compatible con plantillas tipo chat (`<|im_start|>` / `<|im_end|>`), integrable en Ollama y LM Studio.
- Capacidad de ejecucion local en hardware de consumo gracias a las cuantizaciones GGUF.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni otras modalidades.

## Casos de uso

- Atencion al ciudadano en taqbaylit: el modelo puede gestionar conversaciones multi-turno en cabileño, una lengua con escaso soporte en modelos generalistas, y responder con o sin razonamiento segun la necesidad del caso (respuestas directas para consultas simples, modo thinking para consultas complejas).
- Educacion y preservacion linguistica: generacion de material didactico, ejercicios y explicaciones en taqbaylit para escuelas y comunidades, aprovechando el razonamiento en la propia lengua.
- Asistentes locales en dispositivos de consumo: con la cuantizacion Q4_K_M (2,6 GB) el modelo cabe en portatiles con 8 GB de RAM/VRAM y puede desplegarse via Ollama o LM Studio para uso personal o comunitario sin conexion.
- Investigacion en lenguas de bajos recursos: punto de partida para experimentos de ajuste fino, evaluacion de razonamiento multilingue y estudios de transferencia entre kab, en y fr.
- Traduccion y adaptacion kab-en/fr: generacion de borradores de traduccion y adaptacion de contenido entre cabileño y las dos lenguas de soporte, siempre con revision humana por el riesgo de alucinacion.
- Prototipado de aplicaciones soberanas: desarrollo de asistentes y demos en entornos donde se prioriza el control local de los datos y la independencia de proveedores externos, con la cuantizacion Q5_K_M o Q8_0 para tareas de razonamiento mas exigentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal `agbalu/Jugurtha-4B` para los benchmarks completos, pero no incluye cifras en esta ficha. El unico dato de rendimiento declarado es la velocidad de inferencia en LM Studio con GPU Offload al maximo: 40-70 tokens por segundo en Apple Silicon y CUDA.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q4_K_M ~2,6 GB de pesos (mas overhead de contexto y KV cache), Q5_K_M ~3,0 GB, Q8_0 ~4,3 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor indica Apple Silicon y CUDA con offload completo a GPU.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M en portatiles de 8 GB o superiores; Q5_K_M recomendada para sistemas con 16 GB o mas en tareas de razonamiento complejo; Q8_0 para sistemas con al menos 6-8 GB libres de VRAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/agbalu/Jugurtha-4B-GGUF`), LM Studio, llama.cpp (`llama-cli -ngl 99 -t 8`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: 40-70 tokens por segundo en Apple Silicon / CUDA con GPU Offload al maximo (dato declarado por el autor para LM Studio).

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. A nivel de categoria, los modelos comparables serian modelos causales de ~4B parametros con soporte de razonamiento y distribucion GGUF (por ejemplo, variantes de 4B de la familia Qwen o Llama), pero no hay cifras publicadas en esta ficha para establecer una comparacion cuantitativa. La diferenciacion principal de Jugurtha-4B es el soporte nativo de cabileño (kab) con razonamiento en taqbaylit, una capacidad que los modelos generalistas no ofrecen.

| Aspecto | Jugurtha-4B-GGUF | Modelos generalistas ~4B (referencia) |
|---|---|---|
| Parametros | ~4,3 B | ~3-4 B |
| Contexto | No disponible | Variable segun modelo |
| Idiomas | kab, en, fr | Generalmente multilingues sin kab |
| Razonamiento | Modo thinking en taqbaylit | Variable |
| Licencia | Comunitaria, comercial bajo acuerdo | Variable (MIT, Apache, etc.) |
| Formato | GGUF | GGUF, safetensors |

## Limitaciones y advertencias

- Licencia restrictiva: la Agbalu Community Model License 1.0 permite uso personal, educativo, de investigacion y comunitario no comercial; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago con el autor.
- Riesgo de alucinacion: como modelo de 4,3 B parametros, es esperable que genere contenido incorrecto o inventado, especialmente en tareas de conocimiento factual y en lenguas de bajos recursos con menos datos de entrenamiento.
- Cobertura linguistica limitada a kab, en y fr; no se documenta soporte de otras lenguas, incluidas otras variedades amaziges.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas sin verificacion previa en el repositorio principal.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento en una lengua de bajos recursos puede reflejar sesgos de los datos disponibles.
- Caveat de produccion: el modo de razonamiento (etiquetas think) debe gestionarse explicitamente en el prompt; el comportamiento por defecto y la calidad del razonamiento en taqbaylit no estan verificados con benchmarks en esta ficha.
- Uso comercial: verificar los terminos del modelo base y del acuerdo comercial antes de desplegar en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/agbalu/Jugurtha-4B-GGUF
- Repositorio principal del modelo: https://huggingface.co/agbalu/Jugurtha-4B
- Licencia: https://huggingface.co/agbalu/Jugurtha-4B-GGUF/resolve/main/LICENSE-MODEL
- Contacto comercial: abderahmane.ainouche.ai@gmail.com
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
