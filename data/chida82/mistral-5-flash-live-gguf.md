# chida82/mistral-5-flash-live-gguf

## Resumen

Mistral 5 Flash Live GGUF es una version podada del checkpoint `NemoChonk-Flash-422B-A24B-Preview-Q8_0-MXFP4.gguf` publicado por antirez, del que se han eliminado los pesos de expertos enrutados que no pueden alterar el resultado de la inferencia. El modelo procede de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo de arquitectura Mixture-of-Experts (MoE) con 422B parametros totales y 24B activos, segun nomenclatura del propio checkpoint. La poda afecta a 4.697 de los 18.944 expertos enrutados, cuyas matrices `down` tienen al menos una cuarta parte de columnas nulas; para esos expertos se conservan solo las filas utiles de `up` y una matriz `down` empaquetada. El resultado reduce el fichero de 243,0 GB (226,3 GiB) a 212,0 GB (197,4 GiB) sin recuantizar: cada peso conservado mantiene sus bits originales y el autor afirma salida identica bit a bit. El fichero incluye el modelo de lenguaje, la capa MTP y el codificador de vision BF16. Es relevante porque habilita la inferencia con streaming desde SSD en Apple Silicon (M5 Max con 128 GB), un escenario donde el ahorro de 31 GB de pesos y el mayor numero de expertos en cache (7.378 frente a 6.425 con el mismo espacio) se traducen en un aumento de throughput medido de unas 19 a 23 tokens/s. Advertencia critica: solo lo lee `sf-m5` (Apple Metal con `--ssd-streaming`); llama.cpp, DwarfStar y otros lectores GGUF requieren el fichero original de antirez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capa MTP adicional y codificador de vision BF16 (denominacion del checkpoint base: 422B-A24B) |
| Parametros totales | 422B segun el nombre del checkpoint base `mistralai/NemoChonk-Flash-422B-A24B-Preview` (valor no detallado en la ficha) |
| Parametros activos | 24B segun nomenclatura A24B del checkpoint base |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Combinacion Q8_0 y MXFP4 en el nombre del fichero (`Q8_0-MXFP4`); esta version no recuantiza, conserva los bits originales tras la poda de expertos |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (exige licencia comercial separada a ciertas empresas) |
| Formato de pesos | GGUF (`NemoChonk-Flash-422B-A24B-Preview-Q8_0-MXFP4-live.gguf`), 212,0 GB (197,4 GiB); tensor extra `live.experts` con los expertos empaquetados |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts con 422.000 millones de parametros totales y 24.000 millones activos por token, complementado con una capa MTP (multi-token prediction) y un codificador de vision en BF16. La ficha no documenta la longitud de contexto, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; los datos de entrenamiento no estan disponibles. Esta variante concreta es una poda estructural, no un reentrenamiento ni una recuantizacion: de 18.944 expertos enrutados, 4.697 presentan al menos un 25 % de columnas a cero en su matriz `down` (en los bloques 5, 9 y 11 son los 512 expertos), y para ellos el fichero guarda solo las filas relevantes de `up` y un `down` empaquetado, mientras los expertos completos se mantienen intactos. El procedimiento de generacion se documenta con dos pasos: `sf-m5 --write-live-experts` empaqueta los expertos y compara cada peso con el original, y `mistral5_single_file.py` escribe el GGUF con los expertos completos en los bancos y los empaquetados en el tensor final `live.experts`, validando byte a byte frente a sus dos fuentes.

## Capacidades

- Generacion de texto y razonamiento en modelo de lenguaje de gran escala (422B totales, 24B activos).
- Capacidades multimodales de entrada: pipeline `image-text-to-text`, con codificador de vision BF16 incluido en el fichero.
- Decodificacion con capa MTP (multi-token prediction) cuando se activa `--mtp` en `sf-m5`.
- Inferencia con streaming desde SSD (`--ssd-streaming`) y cache de expertos configurable (`--ssd-streaming-cache-experts`, minimo 24 GB).
- Salida bit a bit equivalente al fichero original de antirez para los pesos conservados.
- No se documentan tool calling, function calling, modo agente ni capacidades multilingues especificas; no disponible.
- No se documenta modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Ejecucion local de un MoE de 422B en un Mac de 128 GB: con cache de expertos en RAM (70 GB en la prueba) y streaming desde SSD, el modelo permite consultas de generacion de 400 tokens a unas 23 tokens/s, un escenario inviable en memoria unificada sin la poda.
- Prototipado de razonamiento de gran escala en estacion de trabajo Apple Silicon: el desarrollador puede mantener el motor `sf-m5` y el GGUF podado para tareas de preguntas y explicaciones tecnicas (el ejemplo oficial es "Explain a radix tree").
- Reduccion de huella en disco y memoria de un modelo de 400B+: frente a los 243,0 GB del fichero original, 212,0 GB liberan 31 GB que permiten meter mas expertos en la misma cache (7.378 frente a 6.425 en 70 GB), util para servicios con presupuesto de RAM ajustado.
- Investigacion sobre poda de expertos muertos en MoE: el procedimiento documentado (`--write-live-experts` mas `mistral5_single_file.py`) sirve como referencia reproducible para medir cuantos expertos tienen columnas nulas en un checkpoint y empaquetarlos sin recuantizar.
- Experimentacion multimodal en local: al incluir el codificador de vision BF16, el fichero cubre tareas image-text-to-text en el pipeline declarado, aunque las herramientas capaces de leerlo estan restringidas a `sf-m5`.
- Validacion de equivalencia numerica: el autor compara byte a byte el resultado con sus dos fuentes, por lo que el fichero puede usarse en pruebas de regresion de motores de inferencia que quieran verificar salidas identicas con pesos podados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los unicos datos numericos de rendimiento son mediciones de inferencia del autor en un M5 Max de 128 GB con 70 GB de cache de expertos y `--mtp`, respuestas de 400 tokens: unos 23 tokens/s con el fichero podado y unos 19 tokens/s con el original de antirez.

## Requisitos de hardware

- Almacenamiento: fichero GGUF de 212,0 GB (197,4 GiB); requiere unidad con al menos esa capacidad libre para el streaming desde SSD.
- Memoria: cache de expertos de minimo 24 GB (`--ssd-streaming-cache-experts`); la prueba documentada usa 70 GB de expertos en RAM sobre un M5 Max con 128 GB.
- GPU soportada: Apple Silicon con Metal via `sf-m5`; no se documentan requisitos para CUDA ni ROCm.
- No cabe en GPU consumer convencional (ni en RTX 4090 ni en A100 de 80 GB) con todos los pesos en memoria; el modo de uso previsto es streaming SSD mas cache parcial en memoria unificada.
- Motores de despliegue: unicamente `sf-m5` (https://github.com/Chida82/sf-m5) con `--ssd-streaming`; llama.cpp, DwarfStar (ds4) y el resto de lectores GGUF no pueden usarlo y necesitan el fichero de antirez.
- Latencia y throughput: aproximadamente 23 tokens/s en M5 Max de 128 GB con 70 GB de cache, `--mtp` y 400 tokens de salida; no se reportan tiempos de arranque ni latencias de primera token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chida82/mistral-5-flash-live-gguf | 422B totales / 24B activos (checkpoint base) | No disponible | ~23 tok/s en M5 Max 128 GB, 70 GB de cache, `--mtp` | Mistral 5 Ecosystem Open-Weight License | Solo `sf-m5` |
| antirez/mistral-5-flash-gguf (`NemoChonk-Flash-422B-A24B-Preview-Q8_0-MXFP4.gguf`) | 422B totales / 24B activos | No disponible | ~19 tok/s en las mismas condiciones; 243,0 GB | Mistral 5 Ecosystem Open-Weight License | `sf-m5`, llama.cpp y otros lectores GGUF |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Checkpoint base en Mistral AI |

## Limitaciones y advertencias

- Compatibilidad restringida: solo `sf-m5` lee este GGUF; llama.cpp, DwarfStar y otros lectores requieren el fichero original de antirez.
- Licencia: Mistral 5 Ecosystem Open-Weight License, que exige licencia comercial separada a determinadas empresas; revisar antes de uso en produccion.
- Es una poda estructural del checkpoint base, no un modelo nuevo: cualquier cambio de comportamiento frente al original no esta documentado y las afirmaciones de equivalencia bit a bit son responsabilidad del autor.
- Requiere al menos 24 GB de cache de expertos y un Mac de memoria unificada suficiente (la unica configuracion probada es un M5 Max de 128 GB).
- Flujo de uso poco convencional (streaming desde SSD): el rendimiento depende de la velocidad del disco y del tamano de la cache; el throughput medido (~23 tok/s) no extrapolable a otros equipos.
- No hay datos publicados sobre contexto maximo, idiomas, sesgos ni tasas de alucinacion.
- No esta claro si el pipeline `image-text-to-text` es plenamente funcional en `sf-m5`; la ficha solo documenta pruebas de generacion de texto.
- Uso de benchmark y rendimiento limitado: no hay resultados de MMLU, HumanEval ni similares.
- Cantidad de parametros, activos y licencia provienen del nombre del checkpoint base y de las etiquetas de la ficha, no de una verificacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chida82/mistral-5-flash-live-gguf
- Modelo base GGUF de antirez: https://huggingface.co/antirez/mistral-5-flash-gguf
- Checkpoint base de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor sf-m5: https://github.com/Chida82/sf-m5
- Licencia: LICENSE.md en el repositorio del modelo
