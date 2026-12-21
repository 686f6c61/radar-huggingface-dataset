# anicka/ke-apertus-1.5-8b-cpt

## Resumen

`ke-apertus-1.5-8b-cpt` es un adaptador LoRA de preentrenamiento continuado (CPT) publicado por el usuario anicka sobre el modelo base `swiss-ai/Apertus-v1.5-8B-base`. Forma parte de la serie de alineamiento from-base del proyecto Karma Electric y constituye la fase 1 de un pipeline de adaptacion en dos etapas: este adaptador aporta el conocimiento de dominio y el posterior `ke-apertus-1.5-8b-sft-v0.4` anade la alineacion instruccional.

El adaptador se entreno sobre 3,97 millones de tokens repartidos en 3.366 documentos, con una mezcla que combina ensayos y ficcion contemplativa sintetica (1,79M tokens), replay general de matematicas, codigo y ciencia (1,59M tokens), replay de codigo Python tecnico (433k tokens) y textos budistas autenticos (150k tokens). El objetivo es inyectar conocimiento de filosofia contemplativa y etica budista en el modelo base sin degradar sus capacidades generales gracias a los datos de replay.

Es relevante porque ilustra un patron de adaptacion de bajo coste (LoRA, 0,4 GB de repo) sobre un modelo base abierto de 8B, con trazabilidad de licencias en la mezcla de datos y una publicacion deliberada como artefacto intermedio reutilizable. No es un modelo listo para uso directo: requiere fusionarse con el base antes de aplicar el adaptador SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `swiss-ai/Apertus-v1.5-8B-base`; arquitectura interna del base no disponible |
| Parametros totales | No disponible (adaptador LoRA; el base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la fusion se indica en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-SA-3.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, subcarpeta `adapter`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de preentrenamiento continuado, no un modelo completo. La arquitectura subyacente corresponde al transformer de `swiss-ai/Apertus-v1.5-8B-base`, cuyos detalles internos (numero de capas, dimensiones, atencion) no se detallan en la informacion disponible. El adaptador se distribuye en formato PEFT y debe fusionarse en `bfloat16` con el modelo base antes de cargar el adaptador SFT posterior.

El entrenamiento consumio 3,97M tokens en 3.366 documentos con cuatro bloques: 1.549 documentos (1,79M tokens) de ensayos, ficcion y texto en primera persona de tematica contemplativa generados sinteticamente con DeepSeek V4 y GLM-5.4; 1.358 documentos (1,59M tokens) de replay general y de matematicas, codigo y ciencia bajo licencia ODC-By-1.0; 349 documentos (433k tokens) de replay de codigo Python tecnico con licencias Apache-2.0, MIT y BSD; y 110 documentos (150k tokens) de textos budistas autenticos, de los cuales 71 son CC0-1.0 o dominio publico y 39 son CC-BY-SA-3.0. La inclusion de estos 39 documentos ShareAlike es la razon declarada de publicar el adaptador bajo CC-BY-SA-3.0. No se informa de uso de RLHF, DPO ni de tecnicas de decodificacion especulativa.

## Capacidades

- Preentrenamiento continuado de dominio: refuerza el conocimiento de filosofia contemplativa, etica budista y narrativa en primera persona.
- Preservacion de capacidades generales mediante datos de replay de matematicas, ciencia y codigo.
- Replay de codigo Python tecnico, orientado a mantener competencia en generacion y comprension de codigo.
- No es un modelo instruccional: no se ha alineado con instrucciones ni con preferencias humanas en esta fase.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Base para alineacion instruccional en dos etapas: fusionar este adaptador con `Apertus-v1.5-8B-base` en bfloat16 y despues aplicar `ke-apertus-1.5-8b-sft-v0.4` para obtener un modelo conversacional especializado en tematica contemplativa.
- Investigacion en adaptacion de bajo coste: sirve como referencia reproducible de un pipeline CPT con LoRA sobre un base de 8B, con mezcla de datos documentada y trazabilidad de licencias.
- Generacion de contenido de tematica contemplativa: tras la fusion y el SFT, el modelo puede redactar ensayos, ficcion y textos en primera persona con vocabulario y marcos conceptuales budistas.
- Replay como tecnica anti-olvido: el bloque de replay de matematicas, ciencia y codigo permite estudiar empiricamente cuanto conocimiento general se preserva al especializar un base de 8B con solo 3,97M tokens.
- Evaluacion de licencias en datasets: la mezcla separa explicitamente documentos CC0/PD de traducciones CC-BY-SA-3.0, lo que facilita auditar el impacto ShareAlike en el artefacto derivado.
- Punto de partida para adaptadores de dominio adicionales: al ser un adaptador intermedio publicado, otros equipos pueden reutilizarlo como base compartida antes de aplicar sus propios SFT o DPO.
- Estudio de datos sinteticos: el 45% de los tokens proviene de generacion sintetica con DeepSeek V4 y GLM-5.4, lo que permite analizar la calidad y los sesgos de ese tipo de corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el adaptador ocupa 0,4 GB y debe fusionarse con un modelo base de 8B, cuyo requisito en bfloat16 ronda los 16 GB de pesos (estimacion estandar para 8B en bf16, no confirmada en la informacion).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; un modelo de 8B en bf16 requiere aproximadamente 16 GB de VRAM, por lo que encajaria en GPUs de 24 GB o superiores, aunque este dato no se detalla en la informacion.
- Opciones de despliegue: carga mediante la libreria PEFT de Hugging Face; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el unico modelo relacionado explicitamente citado es el base `swiss-ai/Apertus-v1.5-8B-base` y los adaptadores de la misma serie (`ke-apertus-1.5-8b-sft-v0.4` y `ke-apertus-1.5-8b-r1`), sin cifras de rendimiento para comparar.

## Limitaciones y advertencias

- No es un modelo instruccional: no debe usarse directamente para conversacion o tareas de seguimiento de instrucciones sin aplicar el adaptador SFT posterior.
- Riesgo de alucinacion: no evaluado; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Sesgos: la mezcla incluye un 45% de datos sinteticos generados por DeepSeek V4 y GLM-5.4, con el sesgo y las limitaciones propias de esos generadores; no se documenta ninguna evaluacion de sesgo.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto efectiva ni los idiomas cubiertos.
- Restricciones de licencia: CC-BY-SA-3.0 obliga a atribucion y a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial de modelos fusionados o destilados.
- Caveat de produccion: el adaptador debe fusionarse en bfloat16 con el base antes de cargar el SFT; no debe fusionarse al cargar `ke-apertus-1.5-8b-r1`, que ya incorpora estos pesos CPT.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/anicka/ke-apertus-1.5-8b-cpt
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Adaptador SFT posterior: https://huggingface.co/anicka/ke-apertus-1.5-8b-sft-v0.4
- Adaptador R1 de la serie: https://huggingface.co/anicka/ke-apertus-1.5-8b-r1
- Repositorio del proyecto Karma Electric: https://github.com/anicka-net/karma-electric-project/tree/main/experiments/apertus-1.5-stage2
