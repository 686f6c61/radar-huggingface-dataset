# iamaakar/qwen3-4b-asl-lingo-grpo

## Resumen

`iamaakar/qwen3-4b-asl-lingo-grpo` es un ajuste fino del modelo `Qwen/Qwen3-4B-Instruct-2507` orientado a la traduccion de frases en ingles a programas linguisticos de Lengua de Signos Americana (ASL). Lo desarrolla el usuario de Hugging Face `iamaakar` en el marco de la competicion de post-entrenamiento White Circle Halo (`ft-hf` track), y se ha entrenado con GRPO offline sobre un dataset propio (`iamaakar/asl-lingo-grpo-qwen3-4b-v1`).

El modelo no genera video ni movimiento: su funcion es producir una representacion intermedia estructurada compuesta por glosas ASL (etiquetas `gloss`) y marcadores no manuales (etiquetas `nmm`), que despues consume un segundo modelo congelado (`ASLFlowPoseGenerator v2`, un DiT-1D de flujo rectificado de 57M de parametros) para renderizar movimiento articulado de 123 puntos a 60 FPS.

Con 4.022.468.096 parametros y licencia Apache 2.0, es un checkpoint muy especializado: hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507 y su ventana de contexto, pero su utilidad practica queda circunscrita al pipeline de dos etapas descrito. No hay datos publicados de benchmarks ni de idiomas soportados mas alla del ingles de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en ingles segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre esa base se ha aplicado un post-entrenamiento con GRPO offline (Group Relative Policy Optimization) usando la herramienta White Circle Halo 1.3.0 (`halo launch grpo/offline`) sobre Hugging Face Jobs, con una GPU H200 y un tiempo de ejecucion declarado de 3423,4 segundos (unos 57 minutos). El dataset de entrenamiento es `iamaakar/asl-lingo-grpo-qwen3-4b-v1`.

La innovacion no esta en la arquitectura del lenguaje, sino en el formato de salida y en su integracion en un sistema de dos etapas. El modelo aprende a emitir programas linguisticos ASL concisos: glosas entre etiquetas `gloss` y marcadores no manuales entre etiquetas `nmm`. Esa salida se pasa a un renderizador neuronal congelado (`ASLFlowPoseGenerator v2`: DiT-1D de flujo rectificado de 57M de parametros mas un decodificador WholeBody `fsq_v9_clean` con 0% de glitches declarado) que produce movimiento de 123 puntos articulados a 60 FPS en aproximadamente 16 ms por clip. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Traduccion de frases y conceptos en ingles a programas linguisticos ASL estructurados con glosas y marcadores no manuales.
- Generacion de salida en formato etiquetado (`gloss` y `nmm`) apta para consumo directo por un renderizador descendente.
- Razonamiento linguistico orientado a la sintaxis y estructura de ASL, no solo traduccion literal.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (generacion de texto, instrucciones), aunque el ajuste esta especializado y puede degradarlas.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico multi-paso.
- No se documenta soporte multilingue; la model card solo menciona entrada en ingles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Generacion de animacion de lengua de signos: el modelo traduce una frase en ingles a glosas ASL y marcadores no manuales, que el renderizador `ASLFlowPoseGenerator v2` convierte en movimiento de 123 puntos a 60 FPS; es su proposito principal y el unico documentado de forma explicita.
- Investigacion en traduccion a lengua de signos: sirve como componente linguistico aislado para estudiar la calidad de la glosa y de los marcadores no manuales sin la variabilidad del renderizador.
- Prototipado de avatares signantes en tiempo casi real: con ~16 ms por clip en la etapa de render, permite experimentar con pipelines interactivos de subtitulado a signos.
- Evaluacion de post-entrenamiento con GRPO offline: el checkpoint es un ejemplo reproducible de ajuste con Halo sobre un modelo Qwen3-4B, util para comparar metodologias de RL.
- Docencia y demostraciones de arquitecturas en dos etapas: separa claramente el componente linguistico (LLM) del componente de sintesis de movimiento (DiT), lo que facilita explicar el flujo completo.
- Generacion de datos sinteticos de glosas ASL: puede emplearse para producir pares frase-glosas que alimenten otros modelos o revisiones humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) los 4.022 millones de parametros ocupan aproximadamente 8 GB de pesos; con overhead de activaciones y cache KV conviene reservar 10-12 GB. En cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: el autor entreno con 1x H200; para inferencia son suficientes A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) sin problema y en GPUs de 8-12 GB con cuantizacion; no verificado por el autor.
- Opciones de despliegue: al ser un transformer denso con pesos safetensors, es compatible con vLLM, TGI, llama.cpp (previa conversion a GGUF) y Ollama (previa conversion). No se documenta ninguna integracion oficial.
- Latencia y throughput: no disponibles para el LLM. El renderizador asociado declara ~16 ms por clip a 60 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iamaakar/qwen3-4b-asl-lingo-grpo | 4,02B | no disponible | Traduccion a glosas ASL | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |
| Modelos de traduccion a lengua de signos | no disponible | no disponible | Generacion de signos | variable | no disponible |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma tarea.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera del pipeline de glosas ASL su rendimiento como asistente general puede ser inferior al del modelo base.
- No hay benchmarks publicados, por lo que la calidad real de la traduccion a ASL no esta cuantificada.
- Riesgo de alucinacion en la generacion de glosas y marcadores no manuales; no se documenta validacion humana del dataset.
- Solo se declara entrada en ingles; no hay soporte multilingue documentado.
- Longitud de contexto no confirmada para este checkpoint (heredada del base, pero sin dato explicito).
- Dependencia de un segundo modelo propietario del mismo autor (`ASLFlowPoseGenerator v2`) para obtener movimiento; sin el, la salida queda en texto estructurado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/iamaakar/qwen3-4b-asl-lingo-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/iamaakar/asl-lingo-grpo-qwen3-4b-v1
