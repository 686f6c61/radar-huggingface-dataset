# Aitherium/AitherApex-552B-PTQ1_0-Pruned192

## Resumen

AitherApex-552B-PTQ1_0-Pruned192 es una cuantizacion y poda del modelo base deepseek-ai/DeepSeek-V4.1-Flash, publicada por Aitherium. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa con 552.000 millones de parametros nominales, en el que se han podado de forma conjunta 192 de los 384 expertos por capa (pruning Frobenius G x U x D) y se ha aplicado una cuantizacion ternaria de 1 bit (PTQ1_0, almacenada en GGUF tipo 150) para reducir el espacio de memoria activo.

El objetivo declarado es que el modelo activo quepa en una unica maquina de 128 GB de memoria unificada (por ejemplo, un NVIDIA DGX Spark GB10 o un Mac Studio de 128 GB), mientras que las tablas de memoria Engram (194,561 GiB en Q8_0) se transmiten desde NVMe a un coste de 8,07 ms por token. El autor reporta 18,17 tok/s en un GB10 en reposo.

Su relevancia radica en la combinacion de tecnicas agresivas de compresion (poda de expertos mas cuantizacion ternaria sub-2 bits) con un esquema de memoria externa compartida entre builds, lo que permite ejecutar un modelo de escala 552B en hardware de escritorio en lugar de clusters multi-GPU. La licencia es MIT y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) dispersa, derivada de DeepSeek-V4.1-Flash; poda conjunta G x U x D de expertos (192/384 por capa) |
| Parametros totales | 552B (nominal, antes de poda y cuantizacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario de 1 bit (GGUF type 150); tablas Engram en Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria gguf) |
| Tamano del repositorio | 274,6 GB |
| Huella GPU reportada | 61,201 GiB GPU + 194,561 GiB NVMe Engram compartido |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash, un transformer MoE disperso. Sobre esa base, Aitherium aplica dos transformaciones principales. Primero, una poda conjunta de expertos mediante descomposicion Frobenius G x U x D, que elimina 192 de los 384 expertos alineados en cada capa, reduciendo el numero de expertos activos disponibles a la mitad. Segundo, una cuantizacion post-entrenamiento ternaria de 1 bit (PTQ1_0) con ventana deslizante y sin staging, almacenada en el tipo GGUF 150 para el kernel awzeal_deepseek_v4.cu.

El autor distingue explicitamente este tipo 150 del tipo 143 usado en AitherZeal-35B y del tipo 150 sub-1-bit LB2. Ademas, el modelo depende de un mecanismo Engram: unas tablas de memoria inmutables de 194,561 GiB en Q8_0 que se comparten con la build sin poda Full384 y que se transmiten desde NVMe a 8,07 ms por token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y respuesta a instrucciones heredados del modelo base DeepSeek-V4.1-Flash (no se detallan capacidades especificas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun los metadatos.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.
- Memoria externa Engram mediante tablas Q8_0 transmitidas desde NVMe.

## Casos de uso

- Inferencia local de un modelo de escala 552B en una unica maquina de 128 GB de memoria unificada: el modelo activo ocupa 61,201 GiB en GPU y las tablas Engram se transmiten desde NVMe, lo que permite ejecutar un MoE de gran escala en un DGX Spark GB10 o un Mac Studio de 128 GB sin cluster multi-GPU.
- Despliegue en estaciones de trabajo con memoria unificada: al requerir solo 128 GB de memoria compartida entre CPU y GPU, encaja en equipos de escritorio de gama alta con GPU integrada de gran capacidad, evitando la compra de accelerators de datacenter.
- Experimentacion en investigacion sobre compresion extrema: la combinacion de poda de expertos y cuantizacion ternaria de 1 bit sirve como banco de pruebas para estudiar el impacto de la poda 192/384 en la calidad del modelo frente a la build Full384.
- Servicio de generacion de texto en ingles y chino: el modelo esta etiquetado para text-generation y soporta ambos idiomas, por lo que puede emplearse en pipelines de generacion de contenido o resumen en esos dos idiomas.
- Reutilizacion de tablas Engram compartidas: al compartir las tablas Q8_0 de 194,561 GiB con AitherApex-552B-PTQ1_0-Full384, un mismo host puede servir ambas builds sin duplicar el almacenamiento NVMe.
- Evaluacion de latencia con memoria externa: el coste reportado de 8,07 ms por token para la transmision NVMe permite medir el impacto del streaming de Engram en cargas interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento reportado por el autor es 18,17 tok/s en un GB10 en reposo, junto con el coste de 8,07 ms por token para la transmision de las tablas Engram desde NVMe.

## Requisitos de hardware

- VRAM estimada: 61,201 GiB en GPU para el modelo activo, mas 194,561 GiB de tablas Engram en NVMe (no residentes en GPU).
- Memoria total del sistema: 128 GB de memoria unificada (GPU + CPU compartida) segun el diseno del autor.
- GPU recomendadas: NVIDIA DGX Spark GB10 (reportado por el autor) y Mac Studio de 128 GB; no se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: no, el modelo activo de 61,201 GiB excede la VRAM de cualquier GPU de consumo individual; requiere memoria unificada de 128 GB o un entorno multi-GPU no detallado.
- Opciones de despliegue: formato GGUF con kernel awzeal_deepseek_v4.cu (tipo 150); no se detallan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 18,17 tok/s en GB10 en reposo; 8,07 ms por token de transmision NVMe para Engram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherApex-552B-PTQ1_0-Pruned192 | 552B (192/384 expertos podados) | no disponible | 18,17 tok/s en GB10 | MIT | GGUF en Hugging Face |
| AitherApex-552B-PTQ1_0-Full384 | 552B (sin poda) | no disponible | no disponible | MIT | GGUF en Hugging Face |
| AitherApex-552B-1214-PTQ1_0-Full384 | 552B (flagship 2x H100) | no disponible | no disponible | MIT | GGUF en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

La comparativa se limita a builds de la misma familia AitherApex y al modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de 192 de 384 expertos por capa puede degradar la calidad respecto a la build Full384; no se publican benchmarks que cuantifiquen esa perdida.
- La cuantizacion ternaria de 1 bit (PTQ1_0) introduce una perdida de precision significativa frente a pesos de mayor bit-depth.
- El modelo depende de tablas Engram externas en NVMe; sin esas tablas o sin el kernel awzeal_deepseek_v4.cu compatible con GGUF tipo 150, el modelo no es funcional.
- El rendimiento de 18,17 tok/s esta medido en un GB10 en reposo; no se reportan cifras bajo carga concurrente ni con contextos largos.
- Idiomas soportados limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero el modelo base DeepSeek-V4.1-Flash puede tener condiciones propias que no se detallan en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se especifican parametros activos ni longitud de contexto, datos criticos para planificar el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Pruned192
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Build sin poda Full384: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Build flagship 1214: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
- Flagship de estacion de trabajo: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Repositorio aitherkvcache: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Aither Model Forge: https://app.aitherium.com/forge/models
- Aither Pool: https://aitherium.com/pool
