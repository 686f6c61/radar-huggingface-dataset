# davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-reconstruction

## Resumen

NemoChonk-Nano-95B-A7B-Preview-reconstruction es un artefacto derivado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario davidflanagancomm. No es un modelo completo ni autonomo: es un fichero safetensors complementario que contiene 104 matrices de proyeccion cuantizadas (formato E4M3 con escalas de 4 bytes por grupo de 32 valores) destinadas al motor de inferencia Private Context COW (PCC). El fichero pesa 1,39 GB (1.387.288.872 bytes con cabecera) y sustituye a la expansion en BF16 que PCC realiza en tiempo de ejecucion, ahorrando un 43,75 % de espacio en esas proyecciones.

El modelo base del que deriva es un MoE de 95B parametros totales con 7B activos (segun el identificador A7B), de Mistral. La relevancia de este artefacto es acotada: solo sirve para reducir huella de almacenamiento en despliegues PCC sobre GPU Blackwell SM120 con la extension Strata y Humming 0.1.20, y requiere igualmente los cuatro shards originales, el indice, los parametros y el tokenizer del checkpoint base.

La licencia es mistral-5-ecosystem-open-weight-license, con requisitos de licencia comercial separados para determinados operadores. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base MoE segun nomenclatura A7B; artefacto complementario de matrices de proyeccion) |
| Parametros totales | 95B (modelo base, segun identificador NemoChonk-Nano-95B-A7B-Preview) |
| Parametros activos | 7B (modelo base, segun identificador A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | E4M3 con escala de 4 bytes por grupo de 32 valores (formato compacto de las 104 matrices); expansion a BF16 en PCC |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other" en metadatos) |
| Formato de pesos | safetensors (fichero reconstruction.safetensors, 1.387.288.872 bytes) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino un paquete de pesos derivado del checkpoint base. Contiene las 104 matrices de proyeccion escaladas que PCC utiliza en su ruta de ejecucion, almacenadas en formato compacto: cada grupo de 32 valores ocupa 32 bytes E4M3 mas una escala de 4 bytes procedente del checkpoint. En total, las matrices compactas ocupan 1.387.266.048 bytes frente a 2.466.250.752 bytes una vez expandidas a BF16, lo que supone un ahorro del 43,75 % en esas proyecciones.

Las 104 matrices expandidas coinciden byte a byte con los tensores BF16 producidos por el cargador GPU original de PCC; la comparacion se hizo contra la conversion en tiempo de ejecucion, no contra los bytes sin procesar del checkpoint. No se documenta en la informacion disponible ningun proceso de entrenamiento, dataset, RLHF/DPO ni innovacion de arquitectura propia; el modelo base emplea atencion y decodificacion especulativa multi-token (MTP) segun los datos de rendimiento de PCC. El artefacto incluye un kernel de decodificacion ordenado y un empaquetador (pack_reconstruction.py) en el codigo de PCC probado.

## Capacidades

- No es un modelo invocable de forma autonoma: no genera texto por si mismo, sino que aporta matrices a un checkpoint base que debe descargarse aparte.
- Reduce el espacio en disco de las 104 proyecciones escaladas en un 43,75 % respecto a la expansion BF16 en tiempo de ejecucion.
- Compatible con la decodificacion especulativa multi-token (MTP) de 3 tokens del motor PCC.
- Requiere GPU SM120 (Blackwell), extension Strata y Humming 0.1.20.
- Verifica la integridad mediante SHA-256 del fichero (c0d4205907d4d5dce54b6ba254dd322b7d682ef8d841d9a5da69b985cd431f11).
- No dispone de tool calling, agentes, vision, audio ni capacidades multilingues propias; dependen del checkpoint base, cuyas capacidades no se detallan en la informacion proporcionada.

## Casos de uso

- Despliegue de PCC en estaciones con GPU Blackwell SM120: el fichero permite cargar las 104 matrices sin expandirlas a BF16 en disco, ahorrando 1,08 GB de almacenamiento en esas proyecciones y acelerando la puesta en marcha del servidor con `server.py ... strata-humming`.
- Servidores de inferencia con almacenamiento limitado: en entornos donde el checkpoint base de 95B ya consume gran parte del disco, el ahorro del 43,75 % en las proyecciones reduce la huella total del despliegue.
- Reconstruccion reproducible de pesos: el script `pack_reconstruction.py` permite regenerar el fichero localmente a partir del checkpoint original, util para auditoria de integridad byte a byte frente al cargador GPU de PCC.
- Evaluacion de motores de inferencia: los datos de PCC (143,68 tokens/s con MTP de 3 tokens frente a 139,43 tokens/s de linea base, y 107,94 frente a 101,64 sin MTP, en una RTX PRO 6000 Blackwell Workstation) sirven para comparar rutas de carga y decodificacion.
- Migracion controlada entre versiones de PCC: el procedimiento documentado permite volver a la configuracion anterior desactivando `PCC_NANO_RECONSTRUCTION` y reiniciando con el store previo, lo que facilita pruebas A/B en produccion.
- Integracion en pipelines de CI para validacion de checkpoints: la comprobacion SHA-256 y la coincidencia byte a byte con la conversion en tiempo de ejecucion permiten usar el fichero como referencia de regresion.

## Benchmarks y rendimiento

Los unicos datos disponibles son mediciones del motor PCC en una RTX PRO 6000 Blackwell Workstation GPU, mediana de cinco pruebas en caliente sobre seis prompts de texto corto:

| Metrica | Linea base PCC | Con reconstruccion | Variacion |
|---|---|---|---|
| Tokens/s con MTP de 3 tokens | 139,43 | 143,68 | +3,0 % |
| Tokens/s sin MTP | 101,64 | 107,94 | +6,2 % |
| Procesamiento de prompt | no disponible | no disponible | menos del 0,3 % |

Los tokens generados coincidieron con la ruta PCC Humming anterior en los seis prompts, en ambos modos. Son mediciones de motor, no benchmarks academicos; no se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma directa; el artefacto aporta 1,39 GB en disco y las matrices expandidas ocupan 2,47 GB, pero la VRAM total depende del checkpoint base de 95B y de la cuantizacion empleada, dato no proporcionado.
- GPU recomendada: RTX PRO 6000 Blackwell Workstation (SM120) segun las pruebas del autor; requiere arquitectura Blackwell SM120 por la extension Strata.
- Compatibilidad con GPU de consumo: no disponible; el requisito SM120 excluye generaciones anteriores.
- Despliegue: motor Private Context COW (PCC) con extension Strata y Humming 0.1.20; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 143,68 tokens/s con MTP de 3 tokens y 107,94 tokens/s sin MTP en la GPU citada; el procesamiento de prompt cambia menos del 0,3 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-reconstruction | 95B totales / 7B activos (base) | no disponible | 143,68 tokens/s con MTP (RTX PRO 6000) | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas |
| NemoChonk-Nano-95B-A7B-Preview-FP8 | 95B totales / 7B activos (base) | no disponible | no disponible | no disponible | Hugging Face (representacion de expertos distinta, no intercambiable) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | linea base PCC: 139,43 tokens/s con MTP | mistral-5-ecosystem-open-weight-license | Hugging Face (checkpoint original en cuatro shards) |

No se dispone de datos de contexto, benchmarks academicos ni comparativas con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin los cuatro shards originales, el indice, los parametros y el tokenizer del checkpoint base no puede ejecutarse.
- Solo funciona con PCC, la extension Strata y Humming 0.1.20 sobre GPU SM120; no hay soporte documentado para otros motores.
- El fichero FP8 del mismo autor usa una representacion de expertos distinta y no es intercambiable con este artefacto.
- Distintos ordenes de acumulacion durante la inferencia pueden alterar logits o tokens generados; se recomienda un store nuevo y conservar el runtime anterior para sesiones guardadas.
- La comparacion byte a byte es frente a la conversion en tiempo de ejecucion de PCC, no frente a los bytes sin procesar del checkpoint.
- Licencia mistral-5-ecosystem-open-weight-license con requisitos de licencia comercial separados para ciertos operadores; revisar LICENSE.md antes de uso comercial.
- Repositorio sin descargas ni likes y creado en diciembre de 2026; no hay evidencia de uso en produccion por terceros.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-reconstruction
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint original (revision 8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Modelo FP8 del mismo autor: https://huggingface.co/davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-FP8
- Repositorio PCC: https://github.com/CC-David-CC/Private_Context_COW
- Instrucciones de compilacion PCC Nano: https://github.com/CC-David-CC/Private_Context_COW/blob/3f17c30f63a8b64837503e032aea990588e1e094/native/nemochonk/README.md#optional-nano-reconstruction-beta
- Codigo PCC probado (commit d271d9b217c7bad70b17d40a0a2c5830993ee8a7): https://github.com/CC-David-CC/Private_Context_COW/commit/d271d9b217c7bad70b17d40a0a2c5830993ee8a7
- Benchmark y limites de PCC: https://github.com/CC-David-CC/Private_Context_COW/blob/3f17c30f63a8b64837503e032aea990588e1e094/native/nemochonk/README.md#reproduce-the-comparison
