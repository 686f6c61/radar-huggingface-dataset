# kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4

## Resumen

ERNIE-5.5-Flash-Preview en formato exlr8 (K2/K3/K4, codebook mul1) es una cuantización multi-ancho del checkpoint BF16 original de Baidu, publicada por el usuario kindlingai. No se trata de un modelo nuevo, sino de una redistribución de los pesos del modelo base `baidu/ERNIE-5.5-Flash-Preview-BF16` (revisión `33a9925b17506c5ff57accac2b31a6520c951c4e`) en el formato de trellis exlr8, un esquema de compresión propietario del ecosistema kindlingai que codifica los expertos enmarañados (routed experts) y los expertos compartidos en tres anchos de trellis seleccionables en tiempo de carga.

El modelo subyacente es un transformer híbrido de atención con MoE latente de 43 capas: una capa densa inicial (L0, MLP con tamaño intermedio de 14.336) y 42 capas MoE (L1-L42) con 512 expertos enrutados por capa, enrutamiento top-10 y un experto compartido adicional por capa. Los expertos operan en un espacio latente de 2.048 dimensiones, mientras que el experto compartido lo hace en el espacio completo de 4.096. El checkpoint cuantizado ocupa 326,4 GB en el repositorio y requiere un cargador específico que decodifique los estados trellis con el codebook mul1 (identificador `0x83DCD12D`) y aplique redondeo FP8 E4M3 antes de la transformada de Hadamard y los vectores laterales.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de despliegue comprimida del modelo ERNIE-5.5-Flash de Baidu, que de otro modo exigiría el checkpoint BF16 completo; por otro, ilustra un formato de cuantización poco convencional (trellis multi-ancho con auditoría matemática exhaustiva de los 21.546 slots de experto) que no es compatible con los runners habituales (llama.cpp, vLLM, Ollama) sin un loader específico de la librería `trellis`. Los pesos no expertos se preservan verbatim en BF16/F32 bajo el directorio `dense/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención con MoE latente (`Ernie5_5_MoeForCausalLM`); 43 capas (L0 densa + L1-L42 MoE) |
| Parametros totales | no disponible (el repositorio no declara el recuento total; solo se documentan 21.546 slots de experto) |
| Parametros activos | no disponible (enrutamiento top-10 sobre 512 expertos por capa, pero sin recuento de parámetros activos publicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis exlr8 multi-ancho K2, K3 y K4 (seleccionable en carga); requiere redondeo FP8 E4M3 y codebook `mul1` (`0x83DCD12D`) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (trellis `mul1` alineado a 64 KiB + índices; pesos densos en BF16/F32) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 43 capas con atención híbrida y MoE latente. La capa L0 contiene un MLP denso con tamaño intermedio de 14.336; las capas L1 a L42 son MoE con 512 expertos enrutados (top-10) más un experto compartido por capa. Los expertos enrutados operan en un espacio latente de `moe_latent_size = 2048` (proyecciones gate/up de 2048→2048 y down de 2048→2048, con 16 unidades de 128 canales y 16 bloques del lado oculto), mientras que el experto compartido trabaja en el espacio completo de `hidden_size = 4096` (gate/up de 4096→2048, down de 2048→4096, 32 bloques del lado oculto). Los signos de capa se almacenan en `signs.in`/`signs.out` (I8 [2048]) para los enrutados y en `shared.signs.in`/`shared.signs.out` (I8 [4096]) para el compartido.

No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí se detalla es el proceso de cuantización: los 21.546 slots de experto (42 capas × 513 expertos) se cuantizaron con `exlr8enc` (commit fijado `87f05617cc97746633c568b6cc6c1895638d709c`), con codebook `mul1`, rotación de Hadamard por bloques de 128, contracción de Hessiano `tau = 8000` en L5-L42 y Hessianos de calibración `ernie55-calib-v1`. Cada pieza se decodificó de vuelta a FP32 y se auditó contra los pesos BF16 de referencia: 0 fallos duros, 0 inversiones de monotonicidad (K4 < K3 < K2) en las 21.546 piezas y las 3 proyecciones, y un error de Hessiano regularizado almacenado frente a recalculado con p50 de 1,24e-09 y máximo global de 1,34e-06. Las capas MTP se omiten porque el `config.json` upstream fija `num_nextn_predict_layers: 0`.

## Capacidades

- Generación de texto en inglés y chino; el pipeline declarado es `text-generation`.
- Razonamiento y conversación multi-turno heredados del modelo base ERNIE-5.5-Flash-Preview (no se detallan capacidades específicas en la model card de la cuantización).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a en y zh según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Selección del ancho de cuantización (K2, K3 o K4) en tiempo de carga mediante manifiesto, lo que permite intercambiar fidelidad por tamaño/velocidad.

## Casos de uso

- Despliegue de ERNIE-5.5-Flash en entornos con restricciones de memoria: el formato trellis multi-ancho permite cargar la variante K2 (menor fidelidad, menor huella) o K4 (mayor fidelidad) según la VRAM disponible, usando los manifiestos `exlr8-manifest-{k2,k3,k4}.json` y los índices pre-sliced para TP 1-4.
- Servicio de generación de texto bilingüe en/zh: adecuado para asistentes conversacionales y resumen de documentos en inglés y chino, los dos idiomas declarados.
- Investigación sobre cuantización extrema: el repositorio incluye auditoría matemática completa (error de Frobenius, error de Hessiano, checksums xxhash64 por unidad), lo que lo convierte en un banco de pruebas para estudiar el impacto de distintos anchos de trellis en un MoE de 512 expertos.
- Despliegue con tensor parallelism: los índices `index-slices/tp{1,2,3,4}/k{2,3,4}/rank{r}.safetensors` permiten repartir el modelo en 1 a 4 GPUs sin rebanar manualmente los pesos.
- Integración en pipelines de inferencia propios: requiere un loader que implemente la decodificación trellis con codebook `mul1` y redondeo FP8 E4M3; útil para equipos que ya trabajan con la librería `trellis` o el repositorio `kindlingai/exlr8`.
- Verificación de integridad en producción: el comando `sha256sum -c hashes/SHA256SUMS` y los sidecars `.sha256` permiten validar la descarga de 326,4 GB antes de servir el modelo.
- Evaluación comparativa de fidelidad K2/K3/K4: al conservar los pesos densos en BF16/F32 y ofrecer tres anchos de trellis, se pueden medir degradaciones de calidad atribuibles solo a los expertos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad de pesos (error de Frobenius relativo y error de Hessiano regularizado), no evaluaciones de tareas:

| Grupo de experto | Ancho | Error Frobenius relativo (min / p50 / p95 / max) | Error Hessiano regularizado (p50 / p95 / max) |
|---|---:|---|---|
| Routed (21.504) | K2 | 0,2361 / 0,2862 / 0,3283 / 0,3652 | 0,03793 / 0,04918 / 0,05987 |
| Routed (21.504) | K3 | 0,1171 / 0,1448 / 0,1660 / 0,1848 | 0,00950 / 0,01239 / 0,01517 |
| Routed (21.504) | K4 | 0,0592 / 0,0735 / 0,0843 / 0,0939 | 0,00244 / 0,00318 / 0,00390 |
| Shared (42) | K2 | 0,2854 / 0,2933 / 0,3192 / 0,3219 | 0,01616 / 0,02504 / 0,02582 |
| Shared (42) | K3 | 0,1442 / 0,1484 / 0,1616 / 0,1628 | 0,00405 / 0,00627 / 0,00649 |
| Shared (42) | K4 | 0,0732 / 0,0754 / 0,0820 / 0,0826 | 0,00104 / 0,00161 / 0,00167 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 326,4 GB en disco, pero el tamaño en VRAM depende del ancho de trellis seleccionado (K2, K3 o K4) y del número de GPUs usadas en tensor parallelism (1 a 4 según los índices pre-sliced).
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del checkpoint, se requiere un despliegue multi-GPU de clase datacenter (A100/H100 o superior) salvo que el ancho K2 con TP=4 reduzca la huella por GPU a un rango manejable.
- ¿Cabe en GPU consumer? No disponible; no se documenta ninguna configuración para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa; requiere un loader que implemente el formato exlr8 (decodificación trellis con codebook `mul1`, redondeo FP8 E4M3, transformada de Hadamard y vectores laterales) y la librería `trellis`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4 (esta ficha) | no disponible (MoE 512 expertos, 43 capas) | no disponible | Apache 2.0 | safetensors trellis exlr8 | Hugging Face, 8.248 descargas |
| baidu/ERNIE-5.5-Flash-Preview-BF16 (modelo base) | no disponible | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | Apache 2.0 | no disponible | no disponible |

No se dispone de datos de benchmarks ni de parámetros totales/activos del modelo base en la información proporcionada, por lo que no es posible una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo autónomo: es una cuantización del checkpoint de Baidu y requiere el modelo base como referencia para validación y para los tensores MTP omitidos.
- Compatibilidad restringida: necesita un loader específico del formato exlr8 con codebook `mul1` (`0x83DCD12D`) y redondeo FP8 E4M3; no funciona con runners estándar (vLLM, llama.cpp, Ollama, TGI) sin implementación propia.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otras lenguas.
- Los expertos están cuantizados (error de Frobenius relativo p50 de 0,2862 en K2 y 0,0735 en K4 para los enrutados), por lo que la calidad puede degradarse respecto al BF16, especialmente en el ancho K2.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Longitud de contexto no declarada, lo que impide planificar despliegues con ventanas largas sin consultar el `config.json` upstream.
- El repositorio tiene 0 likes y fue creado el 2026-11-25, con actualización el 2026-12-09; la madurez y el mantenimiento del formato exlr8 no están garantizados a largo plazo.
- Licencia Apache 2.0 heredada: permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base de Baidu.
- El tamaño de 326,4 GB exige almacenamiento y ancho de banda considerables; la verificación de integridad con `sha256sum -c hashes/SHA256SUMS` es recomendable antes de servir el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Especificación del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Repositorio exlr8: https://github.com/kindlingai/exlr8
