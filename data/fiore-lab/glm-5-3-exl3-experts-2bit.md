# fiore-lab/GLM-5.3-EXL3-Experts-2bit

## Resumen

GLM-5.3-EXL3-Experts-2bit es un banco de pesos cuantizados de los expertos enrutados (routed experts) del modelo zai-org/GLM-5.3, un transformer de mezcla de expertos (MoE) de 755.000 millones de parametros con arquitectura `glm_moe_dsa`. Lo desarrolla fiore-lab, un laboratorio independiente, no Z.AI, y no es un modelo autonomo: contiene unicamente los expertos enrutados de las capas 3 a 77, cuantizados a 2 bits con el formato EXL3 y codebook `mcg`, mientras que la atencion, los expertos compartidos, los embeddings y la capa MTP deben tomarse del checkpoint base del mismo autor (fiore-lab/GLM-5.3-EXL3-Base).

El repositorio forma parte de un sistema llamado Expert Atlas, con cuatro bancos (2, 3, 4 y 5 bits) desde los que una receta de despliegue carga cada experto con la anchura elegida. El objetivo es permitir ejecutar un modelo de 755B en hardware modesto en terminos relativos: cuatro u ocho DGX Spark, con los expertos ya cortados en ocho particiones de paralelismo tensorial por baldosas completas, sin recuantizacion.

Es relevante ahora porque demuestra una via practica de despliegue de MoE masivos mediante cuantizacion extrema selectiva (solo expertos a 2 bits, resto a mayor precision) y porque publica una metrica de fidelidad honesta: divergencia KL de 0,0517 frente a las distribuciones del modelo original en BF16, frente a 0,0203 a 3 bits y 0,0127 a 4 bits. El repositorio ocupa 187,3 GB (174,4 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm_moe_dsa`), expertos enrutados cuantizados en EXL3 |
| Parametros totales | 755 000 millones (modelo base GLM-5.3) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2 bits (codebook `mcg`) para expertos enrutados; bancos alternativos a 3, 4 y 5 bits |
| Idiomas soportados | no disponible (calibracion en ingles, chino y japones) |
| Licencia | GLM-5.3 License (Copyright 2026 Z.AI); codigo de la receta Apache-2.0 |
| Formato de pesos | safetensors (75 archivos `experts-layer-003` a `077.safetensors`) mas manifiesto JSON con sha256 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion dispersa (la etiqueta `glm_moe_dsa` sugiere DeepSeek Sparse Attention, aunque la model card no lo detalla). Este repositorio no entrena nada: es un artefacto de cuantizacion post-entrenamiento. Se genero con exllamav3 1.6.1 a partir de zai-org/GLM-5.3-BF16 en la revision 9d2398f, aplicando 2 bits con codebook `mcg` a los expertos enrutados y cortando despues cada experto en ocho particiones de paralelismo tensorial por baldosas completas, sin recuantizar.

La calibracion uso las filas por defecto de exllamav3 (ingles y chino) mas texto japones y sesiones de agente y codigo, con 320 filas de 2048 tokens. La model card documenta que un banco generado por el usuario con la guia oficial diferira en bytes y en datos de calibracion, porque la cuantizacion corre en GPU y la guia usa solo los datos por defecto. No se indica el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base GLM-5.3 (no verificables en este repositorio, que solo contiene expertos).
- Generacion de codigo: la calibracion incluye sesiones de codigo y la evaluacion KL usa dos textos de codigo.
- Uso en agentes y sesiones multi-paso: la calibracion incorpora sesiones de agente.
- Capacidad multilingue parcial en la calibracion (ingles, chino, japones); la cobertura real del modelo base no esta documentada aqui.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Mezcla de anchuras por experto en tiempo de carga mediante el plan de Expert Atlas.

## Casos de uso

- Despliegue de un MoE de 755B en cuatro u ocho DGX Spark: el banco esta pre-cortado en ocho particiones tensoriales, de modo que el operador solo descarga, verifica con `tf-glm53 verify-banks 2` y arranca desde el panel de control, sin partir pesos a mano.
- Investigacion sobre cuantizacion extrema de expertos: sirve para reproducir la curva KL frente a anchura (2, 3, 4 y 5 bits) y medir el coste real de bajar a 2 bits en lugar de 3 o 4.
- Presupuesto de memoria ajustado: con 187,3 GB para los expertos a 2 bits, permite reservar el resto del presupuesto de VRAM para atencion, expertos compartidos y cache KV a mayor precision.
- Servicio de inferencia de codigo en un cluster pequeno: la calibracion incluye sesiones de codigo y la validacion KL usa textos de codigo, por lo que es adecuado para asistentes de programacion en entornos con hardware limitado.
- Evaluacion comparativa de recetas de despliegue: al existir bancos de 2 a 5 bits con el mismo layout, se puede medir latencia, throughput y calidad cambiando solo la anchura de los expertos.
- Reproducibilidad y auditoria: el manifiesto incluye tamano, cabecera y sha256 de cada archivo, lo que facilita verificar integridad en nodos distribuidos antes de cargar una capa.
- Generacion de bancos propios: la guia `glm53/weights` permite fabricar el banco desde el BF16 original sin descargar este repositorio, util para ajustar la calibracion a un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es la divergencia KL frente a las distribuciones del modelo original en BF16 ejecutado con transformers en FP32, sobre cuatro textos de 8192 tokens (dos en ingles, dos de codigo), posiciones 6144 a 8190:

| Anchura de expertos enrutados | Divergencia KL |
|---|---|
| Todos a 2 bits | 0,0517 |
| Todos a 3 bits | 0,0203 |
| Todos a 4 bits | 0,0127 |
| Todos a 5 bits (ocho DGX Spark) | 0,0114 |

Como referencia, los pesos BF16 oficiales calculados en BF16 en lugar de FP32 se desvian unas 0,009 del mismo referencia. La model card anade que, a igual memoria, una mezcla con expertos a 2 bits quedo entre un 13 % y un 30 % mas lejos de la referencia que una sin ellos, y que subir algunos expertos a 5 bits bajando otros a 3 bits no aporto mejora medible.

## Requisitos de hardware

- VRAM estimada: 187,3 GB (174,4 GiB) solo para este banco de expertos; hay que sumar el checkpoint base (atencion, expertos compartidos, embeddings y capa MTP) para el total del sistema.
- Hardware objetivo: cuatro u ocho NVIDIA DGX Spark, con los expertos ya divididos en ocho particiones tensoriales.
- GPU consumer: no cabe en una sola GPU consumer; el diseno esta pensado para agregar memoria entre varios nodos.
- Despliegue: receta Expert Atlas (`tf-glm53 deploy`, `tf-glm53 verify-banks`), panel de control propio y exllamav3 1.6.1 para generar bancos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota operativa: desde la release r3.3-102, cada arranque exige tambien el banco de 3 bits; este banco de 2 bits es opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-EXL3-Experts-2bit (este) | 755B (solo expertos) | no disponible | EXL3 2 bits | GLM-5.3 License | Hugging Face, 0 descargas |
| fiore-lab/GLM-5.3-EXL3-Experts-3bit | 755B (solo expertos) | no disponible | EXL3 3 bits | GLM-5.3 License | Hugging Face |
| fiore-lab/GLM-5.3-EXL3-Experts-4bit | 755B (solo expertos) | no disponible | EXL3 4 bits | GLM-5.3 License | Hugging Face |
| fiore-lab/GLM-5.3-EXL3-Experts-5bit | 755B (solo expertos) | no disponible | EXL3 5 bits | GLM-5.3 License | Hugging Face |
| zai-org/GLM-5.3-BF16 | 755B | no disponible | BF16 | GLM-5.3 License | Hugging Face |

No se dispone de datos para comparar con alternativas de otros autores de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el checkpoint base (fiore-lab/GLM-5.3-EXL3-Base o un checkpoint completo de 4 u 8 DGX Spark) no produce inferencia.
- La divergencia KL de 0,0517 a 2 bits es aproximadamente 5,7 veces la de los pesos BF16 en BF16 (0,009); es una perdida de fidelidad medible que puede afectar a tareas sensibles.
- Mezclar anchuras con expertos a 2 bits empeora la fidelidad entre un 13 % y un 30 % a igual memoria, segun el autor.
- El banco depende de la receta Expert Atlas y de su manifiesto; un cambio de directorio exige editar `expert-plan/banks.json`.
- Desde r3.3-102 el arranque requiere el banco de 3 bits ademas de este, lo que incrementa el espacio en disco por nodo.
- La calibracion cubre ingles, chino y japones; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia GLM-5.3 License (propietaria, "other"): hay que revisar `LICENSE` antes de cualquier uso comercial; el codigo de la receta es Apache-2.0 y se licencia por separado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero aplican los del modelo base.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; conviene verificar los sha256 del manifiesto antes de confiar en los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Experts-2bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Pesos BF16 del modelo base (revision 9d2398f): https://huggingface.co/zai-org/GLM-5.3-BF16
- Checkpoint base de la receta: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Base
- Checkpoint completo para 8 DGX Spark: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-8x-DGX-Sparks
- Checkpoint completo para 4 DGX Spark: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-4x-DGX-Sparks
- Banco de 3 bits: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Experts-3bit
- Repositorio de la receta Expert Atlas: https://github.com/fiore-labo/ExpertAtlas-GLM5.3
- Guia para generar bancos propios: https://github.com/fiore-labo/ExpertAtlas-GLM5.3/blob/main/glm53/weights/README.md
