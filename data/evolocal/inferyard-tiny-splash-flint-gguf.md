# evolocal/inferyard-tiny-splash-flint-GGUF

## Resumen

`evolocal/inferyard-tiny-splash-flint-GGUF` es un paquete de artefactos GGUF y safetensors publicado por el usuario `evolocal` con el propósito declarado de servir como modelo de prueba estructural y de integración end-to-end para InferYard y la puerta de verificación `engine_gate` sobre `incoai/splash` 1.9.3 en Apple Silicon con Metal. Se compone de dos piezas: un modelo objetivo de arquitectura Flint en formato GGUF cuantizado a Q4_0 (8 expertos enrutados) y un modelo borrador `DFlash2DraftModel` de una capa en BF16 destinado a decodificación especulativa.

El modelo objetivo declara 3.094.810.400 parámetros según los metadatos del Hub, 49 capas (2 densas iniciales y 47 capas MoE), tamaño oculto de 2048, vocabulario de 150.144 tokens y 32 cabezas de atención con 4 cabezas KV y dimensión de cabeza 128. La model card advierte explícitamente que los pesos son sintéticos y que el modelo no está orientado a calidad real de chat, por lo que su interés para desarrolladores e investigadores es exclusivamente de infraestructura: validar cargadores, contratos de tokenizador, flujos de decodificación especulativa y rutas HTTP de servidores de inferencia.

Publicado con licencia Apache 2.0, con etiquetas de inglés y chino, el repositorio ocupa 1,9 GB e incluye un GGUF de 1.747.615.008 bytes y un borrador de 187.091.664 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flint (transformer con MoE enrutado); objetivo GGUF de 49 capas, 2 densas iniciales y 47 MoE; borrador DFlash2DraftModel de 1 capa |
| Parametros totales | 3.094.810.400 (metadatos del Hub) |
| Parametros activos | 6 expertos enrutados por token (`experts_per_tok=6`) sobre 8 expertos enrutados totales; 2 slices de experto compartido; numero exacto de parametros activos no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (GGUF objetivo); BF16 (modelo borrador en safetensors) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`flint-e8-q4_0.gguf`, 1.747.615.008 bytes) y safetensors (`draft/model.safetensors`, 187.091.664 bytes) mas `draft/config.json` |

## Arquitectura y entrenamiento

La arquitectura objetivo es Flint: 49 capas con `hidden_size=2048`, `vocab_size=150144`, 32 cabezas de atención, 4 cabezas clave-valor (GQA con ratio 8:1) y `head_dim=128`. Las dos primeras capas son densas y las 47 restantes son capas MoE podadas a 8 expertos enrutados, con `experts_per_tok=6` y dos slices de experto compartido. El tokenizador sigue el contrato `gpt2` / `flint` con tokens de control nativos en el rango 150001..150019, entre ellos `end_of_text`, `user`, `assistant`, `observation`, etiquetas think, `tool_call`, etiquetas de argumentos de GLM, `developer` y `MASK`.

El componente borrador es un `DFlash2DraftModel` de una sola capa, con `hidden_size=2048`, `intermediate_size=64`, 16 cabezas de atención, 2 cabezas clave-valor y `block_size=8`, pensado para decodificación especulativa junto al modelo objetivo. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO: la model card indica que los pesos son sintéticos y que el conjunto se destina a pruebas de integración estructural y de ejecución.

## Capacidades

- Generación de texto y rol conversacional, según la etiqueta `conversational` del repositorio, aunque con pesos sintéticos y sin calidad de chat garantizada.
- Contrato de tokenizador con tokens nativos para turnos de conversación (`user`, `assistant`, `observation`, `developer`) y para llamadas a herramientas (`tool_call` y etiquetas de argumentos de GLM).
- Soporte declarado de modo de razonamiento mediante etiquetas think en el vocabulario de control.
- Capacidad de decodificación especulativa al emparejarse con el borrador `DFlash2DraftModel`.
- Multilingüismo limitado a inglés y chino según las etiquetas del repositorio.
- No se documentan capacidades de visión, audio, ni resultados que respalden razonamiento o matemáticas de calidad.

## Casos de uso

- Pruebas end-to-end de motores de inferencia: el paquete está pensado para validar el arranque en frío de `splash` 1.9.3 y la ruta `/v1/chat/completions` (HTTP 200 en 9,86 s, de los cuales 1,22 s de inferencia en un Apple M4 con Metal), sin necesidad de descargar pesos reales de gran tamaño.
- Verificación de puertas de integración (`engine_gate`): el modelo permite comprobar cargadores GGUF, parseo de metadatos de arquitectura Flint y compatibilidad de versiones en CI sin coste de ancho de banda ni de cómputo.
- Validación de decodificación especulativa: emparejar el GGUF Q4_0 con el borrador BF16 de una capa permite probar el flujo borrador-objetivo, el `block_size=8` y la correcta aceptación de tokens en implementaciones propias.
- Pruebas de conformidad del tokenizador: los tokens de control 150001..150019 permiten verificar el manejo de etiquetas de turno, etiquetas think, `tool_call` y `MASK` en pipelines de preprocesado y postprocesado.
- Integración en servidores compatibles con OpenAI: la etiqueta `endpoints_compatible` y la ruta chat completions verificada lo hacen útil como fixture en pruebas de gateways y proxies que reenvían peticiones a backends GGUF.
- Desarrollo de clientes y SDK: un modelo pequeño (1,9 GB de repositorio) reduce el tiempo de descarga y de arranque en entornos de desarrollo local con GPU de consumo o Apple Silicon, acelerando bucles de prueba de clientes conversacionales.
- Análisis de cuantización Q4_0: permite medir el tamaño efectivo (1,63 GiB) y el comportamiento de carga de un GGUF Q4_0 con arquitectura MoE de 8 expertos en herramientas como llama.cpp o servidores personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es la verificación funcional: arranque en frío mas petición `/v1/chat/completions` con HTTP 200 en 9,86 s totales (1,22 s de inferencia) sobre `splash 1.9.3` en `arm64-macos26` con Apple M4 Metal.

## Requisitos de hardware

- VRAM estimada para el objetivo en Q4_0: aproximadamente 1,7 GB de pesos (1.747.615.008 bytes) mas memoria de contexto y activaciones; cifra exacta de VRAM total no disponible.
- VRAM estimada para el borrador en BF16: 187.091.664 bytes de pesos mas activaciones; el borrador puede residir en la misma GPU.
- GPU recomendadas: no hay recomendaciones del autor. La única plataforma verificada es Apple Silicon Metal (Apple M4). En el resto de plataformas no hay datos de compatibilidad publicados.
- Cabe en GPU de consumo: sí, por el tamaño del GGUF (1,63 GiB) y del borrador (178 MiB) cabe holgadamente en tarjetas de 8 GB o superiores, siempre que la implementación soporte la arquitectura Flint; la compatibilidad concreta no está verificada.
- Opciones de despliegue: oficial `splash` 1.9.3 (Apple Silicon Metal) es la única ruta verificada. Para llama.cpp, Ollama, vLLM o TGI la compatibilidad con la arquitectura `flint` y con el borrador `DFlash2DraftModel` no está documentada.
- Latencia y throughput: 1,22 s de inferencia en la prueba de verificación en M4; no se publican tokens por segundo ni latencias por token.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El repositorio se describe como modelo de prueba end-to-end con pesos sintéticos, por lo que no existen alternativas equivalentes documentadas con las que comparar parámetros, contexto, rendimiento y disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evolocal/inferyard-tiny-splash-flint-GGUF | 3.094.810.400 | no disponible | no disponible (solo prueba E2E) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos son sintéticos: la model card indica explícitamente que el modelo se destina solo a pruebas estructurales y de integración, no a calidad real de chat. No debe usarse en producción para generar respuestas.
- Sesgos conocidos: no documentados; al no haber entrenamiento real, cualquier salida debe considerarse no fiable.
- Riesgo de alucinación: máximo por construcción; el modelo no ha sido entrenado ni evaluado con datos reales.
- Limitaciones de contexto: no se declara longitud máxima de contexto en la información disponible.
- Idiomas: solo se declaran inglés y chino; no hay evidencia de comportamiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución y avisos correspondientes, pero el uso comercial del modelo en sí carece de sentido dado su carácter de peso sintético de prueba.
- Compatibilidad: solo está verificada en `splash` 1.9.3 sobre Apple Silicon Metal (`arm64-macos26`, M4); el soporte de la arquitectura `flint` y del borrador `DFlash2DraftModel` en otros motores no está acreditado.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin pipeline de Hugging Face declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/evolocal/inferyard-tiny-splash-flint-GGUF
- Referencia al motor citado en la model card: `incoai/splash` (versión 1.9.3); no se proporciona URL en la información disponible.
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repositorios o demos) asociados a este modelo.
