# mxxm-t/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo multimodal de tipo mixture-of-experts (MoE) publicado por Mistral el 17 de diciembre de 2026 bajo la denominación comercial "Mistral 5 Flash (Preview)". Con 433.775.134.547 parámetros totales en los pesos (422B en el nombre comercial, 24B activos por token segun el sufijo A24B), esta pensado para cargas de trabajo de imagen-texto-a-texto con una ventana de contexto de 1.048.576 tokens.

La ficha que nos ocupa no es el checkpoint original, sino la conversion a GGUF realizada por el usuario mxxm-t para el runtime llmx (CPU, Vulkan y ROCm). El repositorio ocupa 258,5 GB y se reparte en seis ficheros de shard de 237,6 GiB en total (modelo de texto con su bloque MTP embebido de 6,1 GiB) mas un fichero mmproj de 3,19 GiB con el codificador de vision en BF16.

Su relevancia practica es limitada pero concreta: permite ejecutar un MoE de mas de 400.000 millones de parámetros en CPU con cuantizacion nativa MXFP4 en los expertos enrutados sin recuantizar nada, eso si, con soporte experimental de llmx (solo probado en CPU y sin vision funcional todavia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), con bloque MTP (multi-token prediction) integrado y codificador de vision separado |
| Parametros totales | 433.775.134.547 (metadatos del Hub; 422B en la nomenclatura comercial) |
| Parametros activos | 24B (sufijo A24B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 en expertos enrutados + BF16 en el resto de matrices (sin recuantizar); F32 en router, convoluciones cortas, proyeccion del indexer y todos los vectores |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada con clausula comercial) |
| Formato de pesos | GGUF (6 shards de texto + 1 fichero mmproj de vision) |

Datos adicionales del repositorio: tamano del repo 258,5 GB; ficheros de texto `NemoChonk-Flash-422B-A24B-Preview-MXFP4_BF16-00001-of-00006.gguf` a `-00006-of-00006.gguf` (237,6 GiB), `mmproj-NemoChonk-Flash-422B-A24B-Preview-BF16.gguf` (3,19 GiB) y `SHA256SUMS` (980 bytes). El codificador de vision va en BF16 con primera capa, capa de fusion y vectores en F32.

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de tipo mixture-of-experts: los expertos enrutados conservan los valores MXFP4 de 4 bits del checkpoint original, mientras que el router, las convoluciones cortas, la proyeccion del indexer y los vectores se almacenan en F32. El modelo incluye un bloque MTP (multi-token prediction) embebido en el propio fichero GGUF (6,1 GiB) que se carga solo durante el borrador o drafting. El nombre del checkpoint y las etiquetas del repo mencionan tambien un indexer y decaimientos (decay rates), lo que apunta a componentes de atencion selectiva o hibrida, aunque la model card no detalla el mecanismo.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otro ajuste por preferencias. La conversion a GGUF no modifica pesos: se ejecuta con `tools/nemochonk_convert.py` de llmx y se verifico con un programa independiente que compara tensor a tensor con el checkpoint original, sin diferencias. Tambien se contrasto la implementacion de llmx en CPU en f32 contra una implementacion PyTorch de referencia de las matematicas publicadas por Mistral: coincidencia de token mas probable en 709 de 709 posiciones y diferencia maxima de log-loss de 9,5e-07.

## Capacidades

- Generacion de texto conversacional multilingue (idiomas no detallados por el autor).
- Razonamiento y modo thinking segun la model card original; el runtime llmx todavia no separa el razonamiento de la respuesta.
- Tool calling / function calling soportado por el modelo base, aunque llmx serve rechaza peticiones con herramientas para este modelo.
- Capacidad multimodal imagen-texto-a-texto declarada en el pipeline (`image-text-to-text`), con codificador de vision en BF16.
- Decodificacion especulativa mediante el bloque MTP embebido (opcion `--drafter embedded` de llmx).
- Ventana de contexto de 1.048.576 tokens, apta para documentos largos.
- Generacion de codigo y matematicas: no disponible como dato explicito en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en CPU: con 1.048.576 tokens de contexto y cuantizacion MXFP4 que reduce el peso a 237,6 GiB, se pueden procesar contratos o expedientes completos en un servidor sin GPU de gran memoria.
- Investigacion sobre inferencia MoE en CPU: el repositorio es un banco de pruebas para evaluar enrutado de expertos de 4 bits y el bloque MTP en hardware sin acelerador, con verificacion tensor a tensor frente al checkpoint original.
- Conversacion multi-turno con prompts largos: 32.768 tokens de KV cache consumen unos 0,5 GiB con `--kv-tokens 32k`, lo que permite mantener sesiones largas con presupuesto de memoria acotado.
- Despliegue soberano en infraestructura propia: al ejecutarse en CPU con llmx y no requerir GPU, encaja en entornos con requisitos de localizacion de datos donde no se admite salida a la nube.
- Validacion de cuantizaciones nativas MXFP4: util como referencia para comprobar que la preservacion de los valores del checkpoint evita perdida de calidad frente a recuantizaciones reempaquetadas.
- Borrador especulativo con MTP: aunque solo comprobado en modelos de prueba pequenos, el bloque de 6,1 GiB esta disenado para acelerar la generacion mediante drafting en el propio fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la velocidad no se ha medido.

Los unicos datos numericos de validacion disponibles son de correccion, no de rendimiento: coincidencia del token mas probable en 709 de 709 posiciones frente a la implementacion PyTorch de referencia y diferencia de log-loss maxima de 9,5e-07 (con umbral permitido de 0,02).

## Requisitos de hardware

- Memoria de sistema: 237,6 GiB para los ficheros del modelo; el bloque MTP (6,1 GiB) se carga solo para drafting.
- KV cache: unos 15 KiB por token. Con `--kv-tokens 32k` se reservan aproximadamente 0,5 GiB; sin ese parametro llmx reserva espacio para los 1.048.576 tokens completos, unos 15 GiB.
- GPU: no disponible. La conversion esta probada solo en CPU; ROCm, Vulkan y CUDA no han sido testeados.
- Cabe en GPU de consumo: no disponible como dato; el unico entorno probado es CPU.
- Opciones de despliegue: llmx (runtime de mxxm-t para CPU, Vulkan y ROCm), con `llmx pull`, `llmx generate` y `llmx chat`. Se requiere la build nightly del 2026-12-24 (commit e0b9b4593) o posterior; la release 0.3.0 no ejecuta este modelo.
- Produccion: `llmx serve` no ha sido probado con estos ficheros.
- Latencia y throughput: no medidos.
- Parámetros de muestreo recomendados por Mistral en la model card: `--temp 1.0 --top-k 0 --top-p 1.0 --min-p 0.005`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Vision | Formato | Licencia | Estado de soporte |
|---|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-GGUF (esta ficha) | 433,8B / 24B | 1.048.576 | mmproj BF16, no operativo en llmx | GGUF MXFP4+BF16 | Mistral 5 Ecosystem Open-Weight | Solo CPU probado con llmx nightly |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 433,8B / 24B | 1.048.576 | Si, checkpoint original | no disponible en la informacion | Mistral 5 Ecosystem Open-Weight | Modelo base oficial |
| Otros MoE de la categoria "Flash" | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de los datos cuantitativos de otros modelos comparables (parametros, benchmarks o precios) para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La probabilidad de alucinacion no ha sido evaluada y no hay resultados de benchmarks publicados en esta ficha.
- Se desconocen los sesgos del modelo y su cobertura linguistica real: el campo de idiomas figura como no disponible.
- Vision no soportada todavia: llmx rechaza imagenes con este modelo, aunque el codificador de vision va incluido en el mmproj.
- Contexto por encima de 2304 tokens no probado en el entorno validado.
- Tool calls y separacion del razonamiento no soportados todavia; `llmx serve` los rechaza.
- Composicion de datos de entrenamiento y metodologia de alineacion (RLHF/DPO) no disponibles, lo que impide auditar el origen de los datos.
- La licencia Mistral 5 Ecosystem Open-Weight License, derivada de MIT, incluye una clausula comercial (seccion 2): se necesita una licencia comercial separada de Mistral antes de cualquier uso del modelo o de estos ficheros si el usuario o un afiliado ejecuta el modelo en determinadas condiciones. Es imprescindible revisar LICENSE.md antes de un despliegue productivo.
- Requiere la build nightly de llmx del 2026-12-24 o posterior; la version estable 0.3.0 no funciona.
- Este repositorio es una conversion no oficial: no esta hecho ni avalado por Mistral, solo por el usuario mxxm-t.
- Compatibilidad con llama.cpp u otros runtimes: no probada con estos ficheros.

## Enlaces

- Repositorio GGUF (Hugging Face): https://huggingface.co/mxxm-t/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview (commit 5941d164)
- Runtime llmx: https://github.com/mxxm-t/llmx
- Build nightly de llmx: https://github.com/mxxm-t/llmx/releases/tag/nightly
- Script de conversion: https://github.com/mxxm-t/llmx/blob/main/tools/nemochonk_convert.py
- Licencia: https://huggingface.co/mxxm-t/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/LICENSE.md
