# karwin7664/VX-P6-Uncensored-NL3-CNY256

## Resumen

VX-P6-Uncensored-NL3-CNY256 es una cuantizacion no lineal de 3 bits de un modelo MoE de gran tamano derivado de Qwen3.8-Flash-Next, publicada por el usuario karwin7664 bajo el paraguas del proyecto VoltaXceed. El modelo parte de la variante "uncensored" (abliterated) de orcarouter y se ha recuantizado desde cero a partir de la fuente Q8_0, con un esquema propietario de cuantizacion (NL3_32 / NL3_8, basado en Nystrom por columnas de rango 256 y block-LDLQ) que solo es decodificable por el motor VoltaXceed. No es, por tanto, un GGUF estandar utilizable en llama.cpp.

El modelo tiene 176.943.899.520 parametros totales (unos 177 mil millones) distribuidos en una arquitectura MoE de 48 capas con configuracion 512E-K10 (512 expertos, 10 activos por token), identificada internamente como "qwen4exp". El repositorio ocupa 86,2 GB y esta dividido en cuatro shards: tres de 55,5 GB con tensores densos y expertos enrutados, y un cuarto de 28,8 GB con la tabla PLE (probablemente "parallel layer experts" o similar) cuantizada en IQ4_NL y pensada para residir en RAM del host.

Su relevancia es doble: por un lado demuestra una tecnica agresiva de compresion (3 bits no lineales) para llevar un modelo de 177B a un entorno de 64 GB de VRAM en cuatro V100-16GB; por otro, incluye un drafter MTP (`mtp.vxd`, 1,89 GB) que acelera la decodificacion especulativa hasta 2,58x con verificacion exacta y cero discrepancias. Es un artefacto muy especializado, ligado a hardware Volta y a un motor concreto, y no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador interno "qwen4exp"), 48 capas, 512 expertos con K=10 activos por token |
| Parametros totales | 176.943.899.520 (~177B) |
| Parametros activos | no disponible (K=10 de 512 expertos, sin cifra oficial de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NL3_32 y NL3_8 (3 bits no lineales, Nystrom por columnas rango 256, block-LDLQ) para expertos; IQ4_NL para tabla PLE; Q8_0 como fuente |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF multi-shard (4 archivos), con tipos de tensor personalizados 51/53 no estandar; drafter en `.vxd` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 48 capas con 512 expertos y 10 activos por token, heredada de Qwen3.8-Flash-Next. Sobre esa base, orcarouter publico una variante "uncensored" (abliterated, es decir, con direcciones de rechazo eliminadas), y karwin7664 la ha recuantizado integramente desde el checkpoint Q8_0 de esa variante. No hay informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la model card.

La innovacion tecnica principal es el esquema de cuantizacion. Los expertos enrutados se comprimen a 3 bits mediante una transformacion no lineal basada en Nystrom por columnas (rango 256) combinada con block-LDLQ, calibrada con una imatrix de 300.000 tokens. Los tensores densos y de atencion tambien se recuantizan desde cero, y la tabla PLE se guarda en IQ4_NL para poder mapearse desde la cache de paginas del host. El modelo incluye ademas un drafter MTP de una capa (`mtp.vxd`) para decodificacion especulativa, con vocabulario compacto de 64K y verificacion exacta por el modelo objetivo.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo, segun los benchmarks internos que separan prosa, codigo y estructuras en coreano e ingles.
- Capacidades multilingues limitadas a ingles, coreano y chino.
- Modo "uncensored": la variante abliterated elimina los mecanismos de rechazo del modelo base, lo que cambia el comportamiento en prompts sensibles.
- Decodificacion especulativa mediante MTP de una capa y, opcionalmente, drafter DFlash2 con block_size=16.
- Soporte de servidor HTTP compatible con la API de OpenAI a traves de VoltaXceed (`vx serve`).
- No se documenta soporte explicito de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Investigacion sobre cuantizacion extrema: el modelo sirve como banco de pruebas para evaluar el impacto de 3 bits no lineales en un MoE de 177B, comparando perplejidad y calidad frente al Q8_0 de origen.
- Despliegue en infraestructura Volta heredada: organizaciones con nodos de 4x V100-16GB pueden ejecutar un modelo de 177B en 64 GB de VRAM gracias a la residencia completa de los shards 1-3 y al mapeo del PLE desde RAM.
- Servicio de chat compatible con OpenAI: mediante `vx serve` se puede exponer un endpoint HTTP para integrarlo en aplicaciones existentes que ya consuman la API de OpenAI.
- Generacion de codigo en coreano e ingles: los benchmarks internos muestran throughput alto en tareas de codigo (hasta 291,4 tok/s en coreano y 378,8 tok/s en ingles con el drafter gen3), lo que lo hace apto para autocompletado o generacion asistida en esos idiomas.
- Experimentacion con decodificacion especulativa: el par `mtp.vxd` + DFlash2 permite medir tecnicas de drafting y verificacion exacta en produccion con latencias documentadas.
- Estudio de alineacion y seguridad: al ser una variante abliterated, es util para investigar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo en dominios sensibles.
- Benchmarking de motores de inferencia: comparar VoltaXceed frente a otras soluciones en hardware Volta usando las recetas de cuantizacion incluidas.

## Benchmarks y rendimiento

Los unicos datos publicados son de throughput en `4x Tesla V100-SXM2-16GB NVLink 2.0 @ 1.053 MHz`, con 12 prompts de 512 tokens, KV en f16 y relax 0.30. No hay resultados de MMLU, HumanEval, GSM8K ni similares.

| Configuracion del drafter | Global (tok/s) | Aceleracion | Aceptados (tau) | Coreano medio | Ingles medio |
|---|---:|---:|---:|---:|---:|
| Sin MTP | 115,22 | 1,00x | 1,000 | 114,9 | 115,6 |
| + mtp.vxd heredado (referencia) | 292,47 | 2,54x | 4,197 | 275,5 | 311,7 |
| + mtp.vxd universal incluido (4 GPU) | 297,48 | 2,58x | 4,270 | 276,5 | 321,9 |
| + mtp.vxd + incoai-dflash2 (B=16, 4+1) | 304,77 | 2,65x | 4,529 | 271,4 | 347,5 |
| + mtp.vxd + vx-p6-ko-dflash2-gen3 (4+1) | 315,47 | 2,74x | 4,621 | 288,0 | 348,7 |

## Requisitos de hardware

- VRAM: 55,5 GB para los shards 1-3 (residentes en VRAM) mas 28,8 GB de PLE mapeados desde RAM del host; en total se recomienda un nodo con 64 GB de VRAM y RAM suficiente para el PLE.
- GPU recomendadas: 4x Tesla V100-SXM2-16GB con NVLink 2.0, que es la configuracion verificada. No se documenta soporte en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU consumer individual; el modelo esta disenado para Volta multi-GPU.
- Motor de despliegue: exclusivamente VoltaXceed >= v0.1.1 (recomendado >= v0.1.2 para el drafter gen3). llama.cpp estandar no soporta los tipos NL3_*.
- Throughput: 115,22 tok/s sin MTP y hasta 315,47 tok/s con `mtp.vxd` + DFlash2 gen3 en la configuracion 4+1.
- Latencia del drafter: aproximadamente 1,7 ms para generar 1-7 tokens candidatos, con unos 0,48 GB por GPU en TP-4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-NL3-CNY256 | ~177B (MoE 512E-K10) | no disponible | NL3 (3 bits no lineales), solo VoltaXceed | qwen-community-1.0 | Hugging Face, 344 descargas |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors originales | qwen-community-1.0 | Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | Q8_0 y otros | no disponible | Hugging Face |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF estandar | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor NL3_32 y NL3_8 (51 y 53) solo los decodifica VoltaXceed; no funcionan en llama.cpp, Ollama, vLLM ni TGI.
- Hardware especifico: disenado y verificado unicamente en V100-16GB con NVLink; no hay garantias en arquitecturas Ampere, Hopper o Ada.
- Modelo "uncensored": la abliteration elimina los rechazos, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal sin filtros; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de benchmarks de conocimiento; el proceso de cuantizacion a 3 bits puede degradar la calidad respecto al Q8_0 de origen.
- Idiomas limitados: solo ingles, coreano y chino; el castellano no esta soportado oficialmente.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que impide planificar cargas de contexto largo.
- Licencia qwen-community-1.0: conviene revisar sus terminos antes de uso comercial, ya que puede imponer restricciones adicionales a las de una licencia permisiva.
- Trazabilidad: el autor es un usuario individual (karwin7664) y el modelo depende de un ecosistema propio (VoltaXceed); no hay garantias de mantenimiento a largo plazo.
- Falta de datos de calidad: sin MMLU, HumanEval ni GSM8K publicados, la evaluacion del modelo se limita al throughput.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
