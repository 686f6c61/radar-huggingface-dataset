# huaq99/mtrl-qwen25-3b-en-is-dapo-prefix-replay96

## Resumen

mtrl-qwen25-3b-en-is-dapo-prefix-replay96 es un adaptador LoRA (PEFT) para traduccion automatica ingles-islandes construido sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Lo publica el usuario huaq99 en Hugging Face y no es un modelo de proposito general, sino un artefacto de diagnostico: segun la model card, se trata de una "replay" offline de prefijos con 96 actualizaciones sobre candidatos historicos congelados, pensada para verificar la reproducibilidad de un entrenamiento previo (denominado P96).

El adaptador se limita a la direccion en→is y declara los idiomas en e is. Su relevancia es acotada y experimental: en los 64 elementos de desarrollo evaluados, las 64 traducciones coincidieron con las historicas de P96, pero no se midio una puntuacion WMT completa para este adaptador de replay. No hay descargas ni likes en el momento de la consulta y el repositorio ocupa 0,5 GB.

Al ser un adaptador sobre Qwen2.5-3B-Instruct, hereda la arquitectura, contexto y capacidades del modelo base, aunque su uso previsto es exclusivamente la traduccion en→is. La licencia declarada es qwen-research, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 3B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se publican en safetensors) |
| Idiomas soportados | en, is |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El entrenamiento documentado consiste en una replay offline de prefijos con 96 actualizaciones sobre candidatos historicos congelados, un procedimiento de diagnostico orientado a comprobar si el reentrenamiento reproduce el comportamiento de un checkpoint anterior (P96). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta fase.

La model card indica el SHA-256 de los pesos (`29d8e983cdf58fc4a16955ef2c5eb5670b18c1de1a6bae64299d24cb77ce8228`) y remite a `experiment_results.md` y `eval_results.json` para la evidencia numerica. No se describen innovaciones arquitectonicas propias; la unica particularidad es el esquema de replay de prefijos.

## Capacidades

- Traduccion automatica de ingles a islandes (direccion unica en→is).
- Reutilizacion de prefijos en decodificacion para el diagnostico de reproducibilidad.
- Hereda del modelo base Qwen2.5-3B-Instruct las capacidades generales de generacion de texto, aunque el adaptador no esta entrenado para ellas.
- Soporte de tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: limitadas a en e is segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Verificacion de reproducibilidad de entrenamientos: el adaptador sirve para comprobar que un reentrenamiento con replay de prefijos reproduce las salidas historicas de P96 sobre los mismos 64 elementos de desarrollo.
- Evaluacion de tecnicas de reutilizacion de prefijos: permite estudiar si la reutilizacion de prefijos en decodificacion altera la calidad de traduccion en un modelo de 3B.
- Traduccion en→is en entornos de investigacion: util para experimentos controlados de traduccion ingles-islandes donde se conoce el origen del checkpoint.
- Generacion de pares de traduccion para validacion de pipelines: se puede usar como referencia para contrastar otros sistemas de traduccion en→is en conjuntos pequenos.
- Diagnostico de degradacion tras fine-tuning: comparar las salidas del adaptador con las del modelo base permite detectar regresiones introducidas por el ajuste.
- Pruebas de integracion de PEFT: sirve como caso de prueba para cargar adaptadores LoRA con `PeftModel.from_pretrained` en pipelines de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia reportada es que, en los 64 elementos de desarrollo, las 64 traducciones coincidieron con las historicas de P96; no se midio una puntuacion WMT completa para el adaptador de replay.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el modelo base de 3B en precision completa requiere aproximadamente 6-7 GB y en cuantizacion de 4 bits alrededor de 2-3 GB (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, una GPU con 8-16 GB de VRAM seria suficiente en la mayoria de configuraciones.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base (3B), aunque no se confirma en la documentacion.
- Opciones de despliegue: carga mediante `transformers` y `peft` segun el ejemplo de la model card; otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mtrl-qwen25-3b-en-is-dapo-prefix-replay96 | 3B (base) + adaptador LoRA | no disponible | qwen-research | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | 3B | no disponible en la informacion | qwen-research | Hugging Face |
| Otros adaptadores de traduccion en→is sobre Qwen2.5-3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de diagnostico, no un modelo de traduccion listo para produccion; la propia model card lo describe como una replay offline.
- Solo cubre la direccion en→is; no se documenta calidad en otras direcciones ni idiomas.
- No se ha medido una puntuacion WMT completa para este adaptador, por lo que se desconoce su calidad absoluta de traduccion.
- La licencia qwen-research impone restricciones de uso comercial heredadas del modelo base; conviene revisar el enlace de licencia antes de cualquier despliegue.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este adaptador; hereda los del modelo base Qwen2.5-3B-Instruct.
- El repositorio no tiene descargas ni likes, lo que reduce la validacion externa de su comportamiento.
- La informacion sobre contexto, cuantizacion y rendimiento no esta disponible en la documentacion publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huaq99/mtrl-qwen25-3b-en-is-dapo-prefix-replay96
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Resultados del experimento (referenciado en la model card): experiment_results.md
- Evidencia numerica (referenciado en la model card): eval_results.json
