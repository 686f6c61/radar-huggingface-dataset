# Aijuus/Relic-Y2K-20B-Chat-rad

## Resumen

Relic-Y2K-20B-Chat-rad es un contenedor `.rad` en formato bf16 del modelo GeneralReasoning/Relic-Y2K-20B-Chat, publicado por el usuario Aijuus. El contenedor ha sido generado con la herramienta `rad-convert` para el motor de inferencia radiance, y conserva de forma sin pérdida los pesos bf16 originales del checkpoint (37,92 GiB). No se trata de un modelo nuevo, sino de un empaquetado específico que permite servir el modelo en radiance mediante un plugin externo.

El modelo subyacente es un transformer de 20.355.973.120 parámetros con geometría tipo Qwen3 (50 capas, hidden 4480, FFN 22400, 64 cabezas de consulta y 8 de clave/valor, head_dim 128, vocabulario 131072 con `lm_head` no atado). Su particularidad es un calendario de atención híbrido: 40 capas de atención deslizante (ventana de 1024 tokens) con base RoPE 1e4 y 10 capas de atención completa (cada quinta capa) con base RoPE 1e6.

La relevancia de esta ficha radica en que el contenedor está marcado con el id de arquitectura `relic` en lugar de `qwen3`, porque el id `qwen3` ya está ocupado por un plugin de embeddings/reranking en radiance. Esto implica que solo puede servirse con el plugin J-Nova/radiance-relic-plugin y únicamente desde el archivo `.rad`, no desde el directorio crudo de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 con atención híbrida (sliding + full attention), id de arquitectura `relic` |
| Parametros totales | 20.355.973.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; ventana local de 1024 tokens en 40 capas y atención completa en 10 capas |
| Tipos de cuantizacion | bf16 únicamente; sin versión int8 ni IQ8R (incompatible con hidden_size 4480) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.rad` (radiance), 40.717.787.904 bytes (37,92 GiB), 503 tensores en bf16 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con 50 capas y un calendario de atención híbrido poco habitual. Cuarenta capas usan atención deslizante con ventana de 1024 tokens (token actual más 1023 previos) y base RoPE `rope_local_base_freq` de 1e4; las diez restantes (capas 4, 9, ..., 49, es decir, cada quinta) aplican atención completa sobre todo el prefijo con `rope_theta` de 1e6. El propio autor advierte que el código estándar de Qwen3 cargaría los pesos sin error pero produciría salidas incorrectas, porque aplica una única base RoPE a todas las capas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El contenedor incluye el `chat_template.jinja` del checkpoint original, que queda embebido en los metadatos. La conversión se realizó con `rad-convert` usando `--arch relic`, y no se aplicó ninguna cuantización: cada peso es el bf16 original del checkpoint, byte a byte.

## Capacidades

- Generación de texto y razonamiento conversacional (el nombre del modelo indica un ajuste orientado a chat).
- Atención híbrida que combina ventana local de 1024 tokens en 40 capas con atención completa en 10 capas, lo que reduce el coste del pool KV en secuencias largas.
- Soporte de plantilla de chat embebida (`chat_template.jinja`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat conversacional en producción con radiance: el contenedor está diseñado para ejecutarse con la imagen `juupp/radiance:2.10.1-relic` y el plugin `J-Nova/radiance-relic-plugin`, que declara la rotación RoPE correcta por capa a partir de los metadatos del contenedor.
- Despliegue con tensor parallelism en dos GPU: con pesos de 37,92 GiB, el reparto TP2 deja 18,96 GiB por rango en tarjetas de 31,86 GiB, con unos 12,9 GiB por tarjeta para el pool KV.
- Conversaciones de contexto largo con coste KV contenido: las 40 capas deslizantes reciclan sus grupos KV por debajo de la ventana de 1024 tokens, de modo que solo las 10 capas de atención completa crecen por token.
- Evaluación de motores de inferencia alternativos: este contenedor sirve para probar el ecosistema radiance y su sistema de plugins de arquitectura fuera del árbol principal.
- Integración en pipelines de investigación sobre atención híbrida: permite reproducir exactamente el comportamiento del checkpoint original sin cuantización, al conservar los pesos bf16 byte a byte.
- Base para fine-tuning o destilación sobre el checkpoint original: al ser una conversión sin pérdida, los pesos son idénticos a los de GeneralReasoning/Relic-Y2K-20B-Chat, por lo que puede usarse como referencia de fidelidad numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 37,92 GiB de pesos en bf16; en TP2, 18,96 GiB por rango más el pool KV (aproximadamente 12,9 GiB por tarjeta en tarjetas de 31,86 GiB).
- GPU recomendadas: el ejemplo de despliegue usa dispositivos `/dev/kfd` y `/dev/dri`, lo que apunta a GPU AMD con ROCm; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; 37,92 GiB en bf16 excede la VRAM de las GPU de consumo habituales, y no existe versión cuantizada.
- Opciones de despliegue: exclusivamente radiance mediante la imagen `juupp/radiance:2.10.1-relic` y el plugin `J-Nova/radiance-relic-plugin`; no se puede servir desde el directorio crudo de Hugging Face.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Relic-Y2K-20B-Chat-rad (este) | 20.355.973.120 | no disponible (ventana local 1024 en 40 capas, completa en 10) | Apache-2.0 | Contenedor `.rad` con plugin radiance |
| GeneralReasoning/Relic-Y2K-20B-Chat | 20.355.973.120 | no disponible | Apache-2.0 | Checkpoint original en Hugging Face |
| Modelos Qwen3 de tamaño comparable | no disponible | no disponible | no disponible | no disponible |

La única comparación fiable es con el checkpoint original, del que este contenedor es una conversión sin pérdida. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El contenedor solo puede servirse con el plugin `J-Nova/radiance-relic-plugin` y únicamente desde el archivo `.rad`; no funciona desde el directorio crudo de Hugging Face.
- El id de arquitectura es `relic`, no `qwen3`, para evitar colisiones con el plugin `qwen3_embed` de radiance; cargarlo con código Qwen3 estándar produce salidas incorrectas por la doble base RoPE.
- No hay versión cuantizada: no existe int8 ni IQ8R, porque `hidden_size` 4480 no es divisible por 256 y los kernels rechazan seis de los siete tipos lineales más el tronco de activaciones.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la plantilla de chat sigue siendo obra de General Reasoning.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Aijuus/Relic-Y2K-20B-Chat-rad
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin de arquitectura relic: https://github.com/J-Nova/radiance-relic-plugin
