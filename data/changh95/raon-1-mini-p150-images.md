# changh95/Raon-1-mini-p150-images

## Resumen

Raon-1-mini-p150-images es un repositorio de pesos de dispositivo (device weight images) generado por el usuario changh95 a partir del modelo KRAFTON/Raon-1-mini. No se trata de un modelo entrenado de forma independiente, sino de una conversion de terceros de los pesos originales a los formatos de coma flotante por bloques que utiliza el chip Tenstorrent Blackhole, empaquetados como imagenes DRAM listas para cargar directamente en las ocho canales GDDR6 de una tarjeta p150. El repositorio contiene 43,87 GiB repartidos en dos perfiles de servicio de 256K de contexto.

El modelo subyacente, Raon-1-mini, es un transformer de tipo mezcla de expertos (MoE) con atencion MLA y componentes RDA, desarrollado por KRAFTON. Segun la informacion disponible, la arquitectura consta de 25 capas, 24 capas MoE con 128 expertos enrutados cada una, 18 capas RDA y 7 capas MLA absorbidas, con una cabeza de salida de 259.840 x 2.560 y un vocabulario de 259.840 tokens. El contexto de servicio es de 256K tokens.

La relevancia de este repositorio es practica: elimina la necesidad de ejecutar la conversion en la maquina del usuario, ya que el paquete changh95/Raon-1-mini-p150 descarga la imagen correspondiente al perfil que arranca, la verifica contra SHA256SUMS y la carga directamente en la DRAM del dispositivo. Es material de despliegue para hardware Tenstorrent, no un modelo para uso general en GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA absorbida y capas RDA (modelo base Raon-1-mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (24 capas MoE x 128 expertos enrutados) |
| Longitud de contexto | 256K tokens (perfiles de servicio) |
| Tipos de cuantizacion | BFP8, BFP4, BF16 (formatos de bloque del chip Blackhole); origen en MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Imagenes DRAM binarias por canal (ch0.bin a ch7.bin), manifest.json, SHA256SUMS; no incluye safetensors |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo: es una conversion determinista de los pesos de KRAFTON/Raon-1-mini (commit cbb5887d8e04eb8f24b587f23e4947abb8f9bb9c) a los formatos nativos del chip Tenstorrent Blackhole. La arquitectura subyacente es un transformer MoE de 25 capas con 24 capas de mezcla de expertos (128 expertos enrutados por capa), 18 capas RDA, 7 capas MLA absorbidas, una capa MLP densa L0, expertos compartidos y una cabeza de salida de 259.840 x 2.560. Los expertos enrutados se almacenan con un estriado rotado entre canales para lograr un equilibrio de 0 bytes entre los ocho canales de memoria.

La innovacion tecnica del repositorio reside en el mapeo de precision: el perfil `default` (layout `raon1-v1-t120-d62-e61-h62`, 27,91 GiB) convierte cada experto enrutado de MXFP8 a BFP8 de 16 elementos con una fase de fidelidad; el perfil `fast` (layout `raon1-v1-t120-d62-e71-h62`, 15,96 GiB) almacena cada experto en BFP4. Las proyecciones densas, la cabeza de salida y los expertos compartidos usan BFP8 con dos fases de fidelidad, mientras que los routers, los selectores Raon-mHC de 4 flujos y las proyecciones de compuerta `b`/`w` de RDA se mantienen en BF16. No se requiere dataset de calibracion ni lista de permitidos por experto. La cache KV en dispositivo usa MLA NoPE absorbida en BF16 (1,97 GiB a 256K). Los detalles de entrenamiento del modelo original no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Raon-1-mini, aunque la informacion disponible no detalla capacidades especificas.
- Mezcla de expertos con 128 expertos enrutados por capa en 24 capas, lo que permite activacion dispersa.
- Contexto largo de 256K tokens en los dos perfiles de servicio incluidos.
- Componentes Raon-mHC de 4 flujos y atencion MLA absorbida, orientados a eficiencia de cache KV.
- Soporte de tool calling, function calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole p150: el repositorio proporciona las imagenes DRAM exactas que el servidor `tt-lab-raon` carga directamente, evitando conversion en la maquina del usuario y reduciendo el tiempo de arranque.
- Servicio de inferencia con contexto de 256K tokens: el perfil `default` (27,91 GiB) permite procesar documentos largos, historiales extensos o codigo de gran tamano en una sola ventana, adecuado para analisis de repositorios o contratos.
- Despliegue con restricciones de memoria: el perfil `fast` (15,96 GiB) reduce el espacio ocupado a costa de precision BFP4 en los expertos enrutados, util cuando la DRAM del dispositivo es limitada.
- Verificacion de integridad en pipelines de despliegue: los ficheros SHA256SUMS y manifest.json permiten automatizar la comprobacion de que la imagen cargada coincide con la esperada antes de servir trafico.
- Reproducibilidad de conversiones: el script `conversion/convert.sh` permite reconstruir las imagenes de forma determinista desde el checkpoint original y el binario `tt-lab-raon`, util para auditoria o para generar variantes de layout.
- Investigacion en cuantizacion de bloque: los mapeos BFP8/BFP4 con fases de fidelidad y el estriado de expertos entre canales sirven como referencia para estudiar el impacto de formatos de bloque en modelos MoE.
- Integracion en entornos de laboratorio Tenstorrent: el tag `tt-lab` y la estructura por layout key facilitan probar distintos perfiles de servicio sobre la misma tarjeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent Blackhole p150 con ocho canales GDDR6; las imagenes estan disenadas para cargarse directamente en su DRAM.
- Espacio en disco: 43,87 GiB para ambos perfiles; 27,91 GiB para el perfil `default` y 15,96 GiB para el perfil `fast`.
- Memoria en dispositivo: la cache KV en BF16 con MLA NoPE absorbida ocupa 1,97 GiB a 256K de contexto, adicional a los pesos.
- GPU convencionales (A100, H100, RTX 4090): no aplicable; el formato es especifico del chip Blackhole y no se carga en GPU.
- Opciones de despliegue: servidor `tt-lab-raon` del paquete changh95/Raon-1-mini-p150; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini-p150-images (este repo) | no disponible | 256K | Imagenes DRAM Blackhole | Apache 2.0 | Hugging Face, conversion de terceros |
| KRAFTON/Raon-1-mini (modelo base) | no disponible | no disponible | safetensors (original) | Apache 2.0 | Hugging Face, oficial |
| Otras conversiones para Tenstorrent p150 | no disponible | no disponible | Imagenes DRAM Blackhole | no disponible | no disponible |

La comparativa con modelos de la misma categoria en GPU convencionales no es posible porque el formato de pesos es exclusivo del hardware Tenstorrent Blackhole y no existe equivalencia directa con checkpoints en safetensors o GGUF.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base KRAFTON/Raon-1-mini para token embeddings, normas 1D, escalares, vectores de steering y tokenizer.
- Solo funciona en hardware Tenstorrent Blackhole p150; no es utilizable en GPU, CPU ni en pipelines convencionales.
- Conversion de terceros no afiliada ni respaldada por KRAFTON; la responsabilidad sobre el comportamiento del modelo recae en el usuario.
- El perfil `fast` usa BFP4 en los expertos enrutados, lo que puede degradar la calidad respecto al perfil `default` en BFP8; no se han publicado mediciones de esa degradacion.
- Idiomas soportados, sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 heredada de los pesos originales; el codigo de conversion es tt-lab-raon (Apache 2.0, Copyright 2026 Tenstorrent USA, Inc.).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- Las fechas de creacion y actualizacion (2026-12-14) deben tratarse con cautela segun la fuente.

## Enlaces

- Repositorio de imagenes: https://huggingface.co/changh95/Raon-1-mini-p150-images
- Paquete de servidor asociado: https://huggingface.co/changh95/Raon-1-mini-p150
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Commit del checkpoint original: cbb5887d8e04eb8f24b587f23e4947abb8f9bb9c
- Commit del motor tt-lab-raon: d1827157ff6f
- Papers, blogs y demos adicionales: no disponible
