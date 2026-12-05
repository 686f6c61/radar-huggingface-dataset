# fiore-lab/GLM-5.3-EXL3-Base

## Resumen

GLM-5.3-EXL3-Base es un checkpoint parcial del modelo GLM-5.3 de Z.AI, redistribuido por fiore-lab para su uso con un motor de inferencia especifico. No se trata de un modelo independiente, sino de una particion de los pesos del GLM-5.3 original (755B parametros, arquitectura `glm_moe_dsa`) que excluye los expertos enrutados de las capas 3 a 77. El repositorio contiene unicamente los tensores no-expertos cuantizados a 5 bits con EXL3 (codebook mul1), los tensores en BF16 sin cuantizar, la capa MTP (layer 78) como drafter por defecto y los ficheros oficiales de configuracion y tokenizer.

La relevancia de este repositorio es operativa: forma parte de una receta de despliegue distribuido pensada para NVIDIA DGX Spark. Cada nodo necesita este repositorio junto con el banco de expertos de 3 bits `fiore-lab/GLM-5.3-EXL3-Experts-3bit`, sumando 299,1 GB de disco por nodo, tanto en configuraciones de cuatro como de ocho nodos. El motor del recipe (ExpertAtlas-GLM5.3, release r3.3-102 o posterior) es el unico que puede interpretar este layout; desde r3.3.3-102 admite salida estructurada (JSON y JSON Schema).

El checkpoint base declarado es `zai-org/GLM-5.3` y los pesos se derivaron del checkpoint de cuatro nodos mediante la herramienta `assemble.py base` del recipe, sin recuantizar nada. El modelo es de noviembre de 2026, cuenta con 95 descargas y 0 likes en Hugging Face, y su licencia es la GLM-5.3 License de Z.AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (MoE con attention dispersa, segun tag del repo); transformer MoE |
| Parametros totales | 10.597.330.304 en este repositorio (checkpoint parcial); el modelo base GLM-5.3 declara 755B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5 bits (codebook mul1) para lineales no-expertos; BF16 para embeddings, lm_head, norms, router, kv_b_proj, indexer y norm final; MTP layer 78: expertos enrutados 4 bits mcg, lineales 5 bits mul1, eh_proj y otros en BF16 |
| Idiomas soportados | no disponible |
| Licencia | GLM-5.3 License (license_name: glm-5.3), Copyright (c) 2026 Z.AI |
| Formato de pesos | safetensors (5 ficheros), mas config.json, tokenizer, chat_template y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 emplea la arquitectura `glm_moe_dsa`, una variante de transformer con mezcla de expertos (MoE) y atencion dispersa. Este repositorio no contiene los expertos enrutados de las capas 3 a 77: esos pesos residen en el banco separado `fiore-lab/GLM-5.3-EXL3-Experts-3bit` y el motor los lee en tiempo de inferencia, eligiendo el ancho de cuantizacion experto por experto. Los tensores restantes se organizan en dos ficheros: `nonexperts-5bit.safetensors` (proyecciones de atencion, expertos compartidos, MLP denso de las capas 0 a 2 y `wq_b` del indexer, en EXL3 de 5 bits) y `unquantized-bf16.safetensors` (embeddings, `lm_head`, norms, router, `kv_b_proj`, `wk`/`weights_proj`/`k_norm` del indexer y norm final, identicos byte a byte al checkpoint oficial).

La capa MTP (layer 78) se incluye como drafter por defecto para decodificacion especulativa, con sus expertos enrutados a 4 bits mcg y sus lineales a 5 bits mul1. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La construccion de este repositorio es puramente de empaquetado: se genero con `assemble.py base` a partir del checkpoint de cuatro nodos, sin recuantizacion, y puede reproducirse desde `zai-org/GLM-5.3-BF16` (revision 9d2398f) con las herramientas del recipe.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del GLM-5.3 base, aunque este repositorio por si solo no es ejecutable sin el banco de expertos.
- Codigo y matematicas: no hay datos especificos en la informacion disponible; se asume paridad con el modelo base.
- Salida estructurada: el motor del recipe, desde la release r3.3.3-102, puede forzar respuestas en JSON o validarlas contra un JSON Schema.
- Decodificacion especulativa: incluye la capa MTP (layer 78) como drafter por defecto.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repo no declara idiomas.
- Vision o audio: no disponible; no se mencionan modulos multimodales.

## Casos de uso

- Despliegue distribuido en DGX Spark: el escenario principal del repositorio. Se monta junto con el banco de expertos de 3 bits en cuatro u ocho nodos, con 299,1 GB de disco por nodo, y el motor ExpertAtlas lee los expertos bajo demanda. Es adecuado porque el layout esta disenado especificamente para ese hardware y ese motor.
- Investigacion sobre cuantizacion MoE selectiva: permite estudiar como afecta el ancho variable por experto (3 bits en el banco, 4 bits en MTP, 5 bits en no-expertos) a la calidad, manteniendo los tensores criticos en BF16.
- Integracion con salida estructurada: usando el servidor del recipe en r3.3.3-102 o posterior, se pueden generar respuestas JSON validadas contra esquema para pipelines de extraccion de datos o APIs.
- Reproduccion de checkpoints: el repositorio documenta como regenerar el layout desde `zai-org/GLM-5.3-BF16` con `assemble.py base`, util para auditoria de pesos y verificacion de integridad mediante `SHA256SUMS`.
- Benchmarking de decodificacion especulativa: la capa MTP incluida permite medir la aceleracion del drafter en el motor del recipe frente a decodificacion autoregresiva estandar.
- Evaluacion de licencias para uso comercial: sirve como caso de estudio de la GLM-5.3 License, cuyo clausula 2 exige revision de seguridad de Z.AI si el licenciatario opera un negocio de Model as a Service con ingresos agregados superiores a 10.000 millones de dolares en 12 meses consecutivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 299,1 GB de disco por nodo al combinar este repositorio (21,2 GB) con el banco de expertos de 3 bits, tanto en cuatro como en ocho nodos.
- Hardware objetivo: NVIDIA DGX Spark, en configuraciones de cuatro u ocho nodos.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: DGX Spark segun el recipe; no se documentan alternativas (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: no disponible; el layout esta atado al motor ExpertAtlas.
- Opciones de despliegue: exclusivamente el servidor del recipe ExpertAtlas-GLM5.3 (release r3.3-102 o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-EXL3-Base (este) | 10,6B en este repo; base 755B | no disponible | EXL3 5 bits + BF16 + MTP 4 bits | GLM-5.3 License | Hugging Face, requiere banco de expertos |
| zai-org/GLM-5.3 | 755B | no disponible | BF16 (checkpoint completo) | GLM-5.3 License | Hugging Face |
| zai-org/GLM-5.3-BF16 | 755B | no disponible | BF16 | GLM-5.3 License | Hugging Face |
| fiore-lab/GLM-5.3-EXL3-8x-DGX-Sparks | 755B (incluye expertos) | no disponible | EXL3 | GLM-5.3 License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el banco `fiore-lab/GLM-5.3-EXL3-Experts-3bit` y el motor ExpertAtlas-GLM5.3 (r3.3-102+), los pesos no son utilizables.
- Dependencia de hardware y software muy especifica: solo DGX Spark y el motor del recipe; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponible; el repositorio no declara ventana de contexto ni idiomas.
- Licencia restrictiva: la GLM-5.3 License exige incluir aviso de copyright y permiso en copias sustanciales, y su clausula 2 obliga a pasar una revision de seguridad de Z.AI si el licenciatario o sus afiliados operan un negocio de Model as a Service con ingresos agregados superiores a 10.000 millones de dolares en 12 meses consecutivos.
- Integridad: verificar la descarga con `sha256sum -c SHA256SUMS` antes de desplegar.
- El codigo del recipe es Apache-2.0, pero se licencia por separado de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Base
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Checkpoint BF16 base: https://huggingface.co/zai-org/GLM-5.3-BF16
- Banco de expertos 3 bits: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-Experts-3bit
- Checkpoint completo 8 nodos: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-8x-DGX-Sparks
- Checkpoint completo 4 nodos: https://huggingface.co/fiore-lab/GLM-5.3-EXL3-4x-DGX-Sparks
- Recipe y motor: https://github.com/fiore-labo/ExpertAtlas-GLM5.3
- Herramientas de pesos: https://github.com/fiore-labo/ExpertAtlas-GLM5.3/blob/main/glm53/weights/README.md
- README en japones: README.ja.md (en el repositorio)
- README en chino simplificado: README.zh-CN.md (en el repositorio)
