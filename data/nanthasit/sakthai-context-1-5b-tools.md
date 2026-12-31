# Nanthasit/sakthai-context-1.5b-tools

## Resumen

SakThai Context 1.5B Tools es un adaptador PEFT LoRA entrenado sobre Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario Nanthasit dentro de la coleccion SakThai Model Family. Su proposito es ensenar al modelo base a emitir llamadas a herramientas estructuradas —seleccion de funcion y argumentos en JSON— en lugar de responder en texto libre cuando existe una herramienta adecuada. El adaptador ocupa solo 8,75 MB (unos 8,6 M de parametros entrenables, el 0,56 % del modelo base) y esta pensado para fusionarse con el modelo base, no para inferencia independiente.

El modelo es relevante para despliegues de agentes en entornos con recursos muy limitados: al partir de un transformer de 1,54 B de parametros, puede ejecutarse en GPU de consumo e incluso en hardware de gama baja, con fines de enrutamiento de herramientas en pipelines conversacionales. La model card marca explicitamente este checkpoint como depreciado (v1) y recomienda migrar a `Nanthasit/sakthai-context-1.5b-tools-sft-v7`, por lo que su interes actual es principalmente documental o como base de comparacion.

El soporte linguistico declarado es unicamente ingles. La licencia Apache-2.0 facilita su uso comercial y su modificacion, siempre que se cumplan las condiciones de atribucion del modelo base y del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador PEFT LoRA (r=16, alpha=32, dropout=0,1; targets: q_proj, k_proj, v_proj, o_proj) |
| Parametros totales | 1,54 B (modelo base); adaptador de ~8,6 M de parametros entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el adaptador (se heredarian las cuantizaciones compatibles con Qwen2.5-1.5B-Instruct, como bfloat16 o GGUF, al fusionar) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`adapter_model.safetensors`, PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se anade sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54 B de parametros. Se entreno mediante SFT con enmascaramiento de prompt (*prompt-masked SFT*) usando PEFT LoRA con rango 16, alpha 32 y dropout 0,1, aplicado a las proyecciones de atencion q_proj, k_proj, v_proj y o_proj. La model card no detalla el numero de tokens de entrenamiento, el esquema de optimizacion ni las hiperparametros de la SFT.

Los datos proceden de tres conjuntos publicados por el autor: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement`, este ultimo orientado a ensenar al modelo a no emitir llamadas cuando ninguna herramienta es pertinente. El entrenamiento inculca un formato de salida basado en un bloque con etiquetas tools que contiene el nombre de la funcion y un objeto de argumentos en JSON. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de llamadas a herramientas estructuradas en JSON, con seleccion de funcion y argumentos.
- Comprension de bloques de definicion de herramientas con etiquetas tools inyectados en el prompt.
- Comportamiento de no-llamada ante consultas irrelevantes, reforzado con el conjunto `sakthai-irrelevance-supplement`.
- Conversacion multi-turno con formato de chat de Qwen2.5, incluyendo mensaje de sistema.
- Inferencia en modo texto; no se declaran capacidades de vision, audio ni modo de razonamiento explicito.
- Multilingue: no; solo ingles segun la model card.
- Peso minimo del adaptador, adecuado para superponerse al modelo base sin reentrenamiento.

## Casos de uso

- Enrutamiento de herramientas en asistentes conversacionales: el adaptador convierte una pregunta del usuario en una llamada al backend correcto (por ejemplo, `get_weather` con `location: "Tokyo"`), reduciendo el prompt del sistema al bloque de herramientas.
- Automatizacion de flujos de atencion al cliente: con un catalogo pequeno de funciones (consultar pedido, factura, estado de envio), el modelo selecciona la llamada y el resto del flujo lo resuelve el codigo del servidor.
- Agentes de bajo coste en hardware de consumo: al ser un adaptador de 1,5 B, puede desplegarse junto al modelo base en una GPU de 8 GB o menos, util para prototipos y entornos de desarrollo.
- Validacion como linea base de evaluacion: el propio autor lo usa en SakThai Bench v2 y BFCL v3 para comparar la familia; sirve para medir regresiones de nuevas versiones de adaptadores.
- Filtrado de consultas que no requieren herramienta: gracias al bloque de irrelevancia, puede evitar llamadas innecesarias en pipelines de function calling antes de invocar APIs externas.
- Laboratorio de ensenanza: al ser un LoRA pequeno sobre un modelo base conocido, es util para explicar como se inyecta formato de uso de herramientas mediante SFT y prompt masking.
- Extraccion estructurada en un formato conversacional: aunque no es su funcion principal, el modelo puede producir argumentos JSON a partir de texto libre, reutilizables como capa de parsing en integraciones ligeras.

## Benchmarks y rendimiento

Resultados declarados por el autor en SakThai Bench v2 (500 filas, scorer multiset-selection-v2). Ninguno de los valores esta verificado (`verified: false`).

| Metrica | Valor | Verificado |
|---|---|---|
| Selection Accuracy | 55,8 | No |
| Arguments Accuracy | 11,0 | No |
| Strict Accuracy | 11,0 | No |
| Held-Out Tool Accuracy | 31,7 | No |
| Degenerate Outputs | 0 | No |

La propia model card indica que la version recomendada `sakthai-context-1.5b-tools-sft-v7` obtiene 65,6 % en BFCL v3 Non-Live AST y 90,6 % en bench-v2 selection, muy por encima de los 55,8 puntos de seleccion de este adaptador v1. No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) publicados para este checkpoint.

## Requisitos de hardware

- Adaptador: 8,75 MB; requiere cargar siempre el modelo base Qwen2.5-1.5B-Instruct (1,54 B de parametros) y aplicar `PeftModel.from_pretrained`.
- VRAM estimada para el modelo base con el adaptador en bfloat16: aproximadamente 3 a 4 GB; cuantizado a 4 bits (GGUF o bitsandbytes), alrededor de 1,5 a 2 GB; a 8 bits, unos 2,5 GB.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar el modelo base; A100 o H100 solo serian necesarias para batched inference de gran volumen.
- Cabe sin problemas en GPU de consumo orientadas a prototipado y en portatiles con 8 GB de RAM si se usa cuantizacion y decodificacion en CPU.
- Opciones de despliegue: `transformers` con `peft` para usar el adaptador directo; vLLM o TGI tras fusionar el adaptador en pesos completos; llama.cpp u Ollama tras exportar el modelo fusionado a GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano y tipo | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-1.5b-tools (este) | 1,5 B, adaptador LoRA v1 (depreciado) | no disponible | 55,8 % selection, 11,0 % arguments en bench-v2 | Apache-2.0 | Hugging Face, requiere base Qwen2.5-1.5B-Instruct |
| sakthai-context-1.5b-tools-sft-v7 | 1,5 B, adaptador LoRA | no disponible | 65,6 % BFCL v3 AST, 90,6 % bench-v2 selection | Apache-2.0 (declarada en la familia) | Hugging Face |
| sakthai-context-3b-merged-v8.1 | 3 B, pesos completos | no disponible | 86,5 % BFCL v3 AST, 86,0 % bench-v2 selection | Apache-2.0 (declarada en la familia) | Hugging Face, con GGUF |
| sakthai-context-0.5b-merged-v8 | 0,5 B, pesos completos | no disponible | 47,6 % BFCL v3 AST, 84,4 % bench-v2 selection | Apache-2.0 (declarada en la familia) | Hugging Face, ~1 GB de memoria |

## Limitaciones y advertencias

- Checkpoint depreciado: la model card recomienda explicitamente usar `sakthai-context-1.5b-tools-sft-v7` para nuevos desarrollos; este adaptador v1 se mantiene solo por trazabilidad.
- Es un adaptador, no un modelo autonomo: no puede ejecutarse sin Qwen/Qwen2.5-1.5B-Instruct y el repositorio de la familia recomienda fusionarlo antes de exportar a GGUF o desplegar.
- Rendimiento bajo en argumentos y precision estricta: 11 % en Arguments Accuracy y Strict Accuracy segun el autor, por lo que no es fiable para invocar APIs con parametros criticos sin validacion posterior.
- Solo ingles: cualquier uso en castellano, tailandes u otros idiomas no esta cubierto por los datos de entrenamiento declarados.
- Riesgo de alucinacion en nombres de funciones y argumentos: al entrenarse en un conjunto limitado, puede inventar herramientas o campos no definidos en el bloque tools; conviene validar el JSON con un esquema.
- Benchmarks no verificados: los valores del model-index tienen `verified: false` y proceden del propio autor, por lo que deben tomarse como orientativos.
- Licencia: Apache-2.0 en el adaptador; el uso comercial hereda ademas las condiciones del modelo base Qwen2.5-1.5B-Instruct, que debe consultarse.
- Longitud de contexto: no disponible en la informacion proporcionada; si se necesita contexto largo, conviene verificar la ventana nativa del modelo base antes de uso en produccion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Version recomendada: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo fusionado: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
- Dataset SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Dataset sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset sakthai-irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
