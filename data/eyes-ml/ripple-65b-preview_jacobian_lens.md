# eyes-ml/Ripple-65B-Preview_jacobian_lens

## Resumen

Ripple-65B-Preview_jacobian_lens no es un modelo de lenguaje, sino un artefacto de interpretabilidad: una lente jacobiana ajustada sobre el modelo base ricursiveAI/Ripple-65B-Preview, un transformer de 65 mil millones de parametros y 80 bloques residuales de dimension 5120. La lente consiste en una matriz de 5120 × 5120 por capa que proyecta el estado del flujo residual tras cada bloque (capas 0 a 78) al estado tras el ultimo bloque (capa 79), de modo que un estado de capa intermedia puede leerse como tokens a traves de la cabeza de desembebido del modelo.

El artefacto lo publica el usuario eyes-ml bajo licencia Apache 2.0 y esta pensado para investigadores que necesitan inspeccionar que "piensa" el modelo en capas intermedias, algo que la logit lens clasica solo consigue con precision aceptable en las capas finales. Segun la model card, la lente lee de forma fiable la mitad superior del modelo (a partir de la capa 48 de 80) y no debe usarse por debajo de la capa 40.

La relevancia es practica: permite auditar el comportamiento interno de un modelo conversacional de gran tamano sin acceso a los pesos de entrenamiento ni a herramientas propietarias, con un formato de pesos PyTorch (`.pt`) y un manifiesto de procedencia que documenta digests del modelo, tokenizador y codigo, hashes de prompts y ruido por capa. El repositorio ocupa 8,3 GB y se actualizo por ultima vez el 22 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente jacobiana (matrices de proyeccion lineal por capa) sobre transformer denso de 80 bloques; no es un modelo generativo |
| Parametros totales | No disponible para la lente; el modelo base Ripple-65B-Preview tiene 65B (segun nombre) |
| Parametros activos | No aplica (modelo base denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos de la lente en float32) |
| Idiomas soportados | Ingles (ajuste principal), chino (medias de anclaje), Python (medias de anclaje); el modelo base se describe como chat multilingue sin detalle |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (float32), JSON de manifiesto, JSONL y CSV de diarios de ajuste |

## Arquitectura y entrenamiento

La lente se compone de una matriz `J[layer]` de forma [5120, 5120] en float32 para cada capa `l` de 0 a 78, con capa objetivo fija en 79. La lectura se realiza proyectando el estado residual de la capa `l` mediante `J[layer]` y aplicandole la normalizacion final y la cabeza `lm_head` del modelo base. La variante "anclada" resta la media del estado de la capa de origen y suma la media del estado de la capa 79, ambas precalculadas por registro linguistico (prosa inglesa, prosa china y Python) y almacenadas en `Ripple-65B-Preview_anchor_means.pt` como tensores [80, 5120].

El ajuste se realizo sobre texto enciclopedico en ingles en la forma tokenizada de wikitext-103 (espacios alrededor de puntuacion, `@-@` para guiones) y detras del token `<|endoftext|>`. La model card advierte explicitamente que el modelo base es conversacional pero la lente no se ajusto sobre conversaciones. El manifiesto documenta digests del modelo, tokenizador y codigo, hashes de cada prompt, ruido por capa, diarios por prompt (`_layers.jsonl`), curva de convergencia (`_convergence.csv`) y tiempos (`_timings.jsonl`). No se especifican numero de tokens de entrenamiento ni composicion exacta del dataset mas alla de wikitext-103.

## Capacidades

- Proyeccion de estados residuales de capas intermedias (0 a 78) al espacio de tokens del modelo base.
- Lectura anclada por idioma: prosa inglesa, prosa china y codigo Python, con medias precalculadas para cada registro.
- Comparacion directa con la logit lens clasica sobre el mismo estado.
- Soporte de lectura sin anclaje (estado crudo proyectado) para diagnostico.
- Trazabilidad completa del ajuste mediante manifiesto con hashes y digests.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales: es exclusivamente una herramienta de analisis.

## Casos de uso

- Auditoria de sesgos internos: inspeccionar que tokens activa el modelo en capas 48 a 64 ante prompts sensibles, usando la lectura anclada con medias de prosa inglesa para identificar asociaciones latentes antes de que se materialicen en la salida final.
- Investigacion de mecanismos de razonamiento: comparar la trayectoria de un concepto a traves de las capas 40, 48, 56, 64 y 72 para estudiar como se forma una respuesta en un modelo de 65B, con la ventaja de que la lente anclada acierta el token superior del modelo el 48% de las veces en la capa 64 frente al 27% de la logit lens.
- Depuracion de respuestas erroneas: ante una alucinacion del modelo base, leer el estado en la capa 64 con la lente anclada para determinar si el modelo "sabia" la respuesta correcta en capas intermedias y la perdio, o si nunca la represento.
- Analisis multilingue: usar las medias de prosa china para leer respuestas en chino, donde la lente anclada alcanza 0,56 en la capa 72 frente a 0,31 con medias inglesas, evitando el error grave de aplicar medias inglesas a texto chino (0,00-0,04 en capas 48-64).
- Docencia y divulgacion: ilustrar con el ejemplo de la torre Eiffel como un estado intermedio se decodifica a " Paris" en la capa 64 tanto con la lente anclada como con la logit lens, material didactico reproducible con el codigo de la model card.
- Validacion de implementaciones de servicio: la model card reporta que una implementacion bf16 en sglang y la version HuggingFace coinciden con el calculo float32 con la misma frecuencia, util para verificar que un despliegue en produccion no altera la representacion interna del modelo.
- Investigacion de codigo: leer estados del modelo sobre Python con medias de Python, aunque la model card advierte que en codigo ninguna lectura supera claramente a la logit lens (0,18/0,26/0,43/0,60 para logit lens frente a 0,19/0,32/0,44/0,60 con lente anclada en capas 48/56/64/72).

## Benchmarks y rendimiento

La model card reporta la proporcion de posiciones en las que el token superior de la lectura coincide con el token superior del propio modelo, sobre texto enciclopedico ingles retenido (64 fragmentos de hasta 128 tokens, posiciones desde la 16, 6.999 posiciones, `<|endoftext|>` primero):

| Capa | 40 | 48 | 56 | 64 | 72 | 78 |
|---|---|---|---|---|---|---|
| Logit lens | 0,05 | 0,11 | 0,18 | 0,27 | 0,49 | 0,85 |
| Lente sobre estado crudo | 0,07 | 0,13 | 0,19 | 0,31 | 0,51 | 0,82 |
| Lente anclada | 0,19 | 0,28 | 0,40 | 0,48 | 0,63 | 0,88 |

Otros registros (capas 48/56/64/72):

| Registro | Logit lens | Lente anclada (medias del idioma) | Lente anclada (medias inglesas) |
|---|---|---|---|
| Prosa china (7.168 posiciones) | 0,04 / 0,05 / 0,11 / 0,37 | 0,14 / 0,20 / 0,28 / 0,48 | 0,00 / 0,00 / 0,02 / 0,24 |
| Python (4.427 posiciones) | 0,18 / 0,26 / 0,43 / 0,60 | 0,19 / 0,32 / 0,44 / 0,60 | 0,16 / 0,29 / 0,40 / 0,56 |
| Chat ingles (1.447 posiciones) | 0,21 / 0,29 / 0,40 / 0,61 | 0,32 / 0,48 / 0,54 / 0,70 | No disponible |
| Chat chino (1.378 posiciones) | No disponible | 0,16 / 0,22 / 0,30 / 0,56 | 0,01 / 0,01 / 0,04 / 0,31 |
| Chat de codigo (579 posiciones) | Mejor en capas 64 y 72 | No disponible | No disponible |

Las mediciones se realizaron el 22 de noviembre de 2026 sobre una implementacion bf16 en sglang; un forward bf16 se aleja un 1-2% de float32 en el flujo residual y el token superior difiere en un 0-4% de posiciones en estas capas. En tokens raros (nombres, terminaciones de palabra) la logit lens supera a la lente anclada, como ilustra el ejemplo de la capa 72 donde la lente anclada imprime `' ______'` frente a `' Paris'`.

## Requisitos de hardware

- La lente en si ocupa 8,3 GB en disco (matrices float32 de 79 capas de 5120 × 5120, aproximadamente 8,3 GB solo las matrices) y requiere VRAM equivalente para cargarla en GPU.
- Para ejecutar el modelo base Ripple-65B-Preview en bf16 se necesita un multiplo de GPUs de 80 GB (A100, H100); no cabe en GPU de consumo.
- Para solo cargar la lente y proyectar estados ya extraidos, basta una GPU con 16-24 GB (RTX 4090, A10G) o incluso CPU con suficiente RAM.
- Opciones de despliegue del modelo base: transformers con `trust_remote_code=True` y `device_map="cuda"` (segun la model card), sglang en bf16 (usado para las mediciones).
- Latencia y throughput: no disponibles; la model card solo menciona tiempos por prompt en `_timings.jsonl`.

## Comparativa con modelos similares

| Herramienta | Tipo | Parametros | Contexto | Precision (capa 64, ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ripple-65B-Preview_jacobian_lens | Lente jacobiana anclada | 79 matrices 5120×5120 | No aplica | 0,48 | Apache 2.0 | Hugging Face |
| Logit lens clasica | Proyeccion directa | Ninguno | No aplica | 0,27 | Tecnica publica | Implementacion propia |
| Lente jacobiana sin anclar | Proyeccion jacobiana | 79 matrices 5120×5120 | No aplica | 0,31 | Apache 2.0 | Hugging Face |
| Tuned lens (referencia general) | Lente afinada por capa | Variable | No aplica | No disponible para este modelo | Variable | Repositorios de interpretabilidad |

La comparativa se limita a tecnicas de lectura porque no existen lentes publicas equivalentes para este modelo base concreto; la model card solo compara contra la logit lens y la variante sin anclar.

## Limitaciones y advertencias

- La lente no debe usarse por debajo de la capa 40: la model card indica explicitamente que "no deberia leerse nada aqui abajo".
- En tokens raros (nombres propios, terminaciones de palabra) la logit lens supera a la lente anclada, como muestra el fallo en la capa 72 del ejemplo de la torre Eiffel.
- Aplicar medias inglesas a texto chino es peor que no anclar (0,00-0,04 frente a 0,04-0,37 de la logit lens en capas 48-64).
- En codigo Python ninguna lectura supera claramente a la logit lens; el uso de la lente aporta poco en ese registro.
- La lente se ajusto sobre wikitext-103, no sobre conversaciones; para chat debe usarse el anclaje con medias de prosa del idioma leido (las medias de chat dan resultados equivalentes dentro de 0,02, pero no se incluyen en el archivo).
- El modelo base es conversacional y la lente no fue entrenada para ese registro, lo que limita la fidelidad en respuestas de chat.
- Las mediciones provienen de una unica tirada de texto y de una implementacion bf16 en sglang; el token superior difiere del calculo float32 en un 0-4% de posiciones.
- El tokenizador debe cargarse desde `tokenizer.json` con `PreTrainedTokenizerFast`, no con `AutoTokenizer`, y no anade BOS: la lente y las medias se ajustaron detras de `<|endoftext|>`.
- Los estados deben capturarse con un hook sobre `model.model.layers[layer]`, no con `output_hidden_states`, cuya ultima entrada es posterior a la normalizacion final.
- Licencia Apache 2.0 permite uso comercial de la lente, pero el modelo base Ripple-65B-Preview puede tener condiciones propias no detalladas en esta informacion.
- No hay resultados publicados de benchmarks de capacidad del modelo base en la informacion disponible.

## Enlaces

- Repositorio de la lente: https://huggingface.co/eyes-ml/Ripple-65B-Preview_jacobian_lens
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Archivo de pesos de la lente: `Ripple-65B-Preview_jacobian_lens.pt` (en el repositorio)
- Medias de anclaje: `Ripple-65B-Preview_anchor_means.pt` (en el repositorio)
- Manifiesto de procedencia: `Ripple-65B-Preview_manifest.json` (en el repositorio)
- Diarios del ajuste: `…_layers.jsonl`, `…_convergence.csv`, `…_timings.jsonl` (en el repositorio)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
