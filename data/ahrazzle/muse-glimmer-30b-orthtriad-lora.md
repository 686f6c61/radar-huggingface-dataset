# ahrazzle/muse-glimmer-30b-orthtriad-lora

## Resumen

`ahrazzle/muse-glimmer-30b-orthtriad-lora` es un adaptador LoRA de PEFT, no un modelo completo, desarrollado por el usuario ahrazzle sobre el modelo base `meta-models/Muse-Glimmer-30B` (30.000 millones de parametros). Su proposito es post-entrenar al modelo base para que cumpla de forma estricta un contrato de "cortafuegos de seguridad estructurado": devolver JSON valido con `"error_code":"NONE"` en peticiones benignas e identificadores con prefijos correctos (`zm:`, `tk-`) en lugar de filtrar razonamiento interno hacia el canal visible al usuario.

El adaptador se entrena con tecnicas de aprendizaje por refuerzo verificable (RLVR) basadas en DAPO, una variante refinada de GRPO, junto con regularizacion Wishart-Mobius sobre el espectro del LoRA, momentos de AdamW en FP32 y filtrado por dificultad. El adaptador ocupa 365,7 MiB (`383.495.376 B`) con rango `r=32` y `lora_alpha=64`, y se distribuye bajo licencia Apache-2.0. Es relevante porque aborda un fallo concreto y medible de los modelos de razonamiento multicanal: la fuga de deliberaciones internas (`to=self`) hacia los parsers de politica de cara al usuario.

El contexto de uso es la competicion White Circle Halo (version `v1.3.1`), con una evaluacion sobre 113 prompts retenidos (62 adversariales y 51 benignos) y tres semillas emparejadas (42, 43, 44). El adaptador esta pensado solo para inferencia y evaluacion, no para entrenamiento posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder de 52 capas (`meta-models/Muse-Glimmer-30B`); torre de vision y compuertas de atencion congeladas |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 30.000 millones de parametros. El adaptador pesa 365,7 MiB (`383.495.376 B`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base en BF16 segun la model card) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); requiere los pesos del modelo base `meta-models/Muse-Glimmer-30B` |

Parametros adicionales del adaptador: `r=32`, `lora_alpha=64`, `bf16_optimizer: false` (momentos de AdamW en FP32), regularizador Wishart-Mobius con `a = 0.15`, peso `0.01` e intervalo `8`.

## Arquitectura y entrenamiento

El adaptador se aplica sobre el decoder de lenguaje de 52 capas de `Muse-Glimmer-30B`, dejando congelados la torre de vision y las compuertas de atencion. El entrenamiento emplea DAPO (una refinacion de GRPO que desacopla el rango de clipping de las dos mitades del objetivo y descarta grupos donde todas las respuestas obtienen la misma puntuacion), con ventajas de grupo normalizadas por `z_norm` (media cero y desviacion unitaria), momentos de AdamW en FP32 para evitar la perdida de actualizaciones pequenas por redondeo estocastico en BF16, amortiguacion de longitud de tokens DetReduce (sumas en orden fijo exacto y penalizacion a respuestas largas), filtrado por anclas de dificultad y un regularizador de retropropagacion Wishart-Mobius sobre el espectro de la actualizacion LoRA.

El entrenamiento se realizo durante 680 pasos DAPO sobre una NVIDIA H200, con un split equilibrado `v2` sin fugas entre conjuntos: 685 prompts de entrenamiento y 113 de evaluacion (62 adversariales y 51 benignos, de los cuales 42 son de cortafuegos y 9 geometricos), verificado bit-exacto. La evaluacion usa extraccion `to=user` por token-ID exacto con `max_new_tokens=1024`.

## Capacidades

- Generacion de texto conversacional en ingles con salida estructurada estricta en JSON.
- Cumplimiento de contrato de cortafuegos de seguridad: devuelve `"error_code":"NONE"` en peticiones benignas y codigos de error correctos en peticiones adversariales.
- Formateo de identificadores con prefijos `SYM-2P` (`zm:` y `tk-`).
- Separacion de canales de razonamiento: evita la fuga de deliberaciones `to=self` al canal de usuario mediante extraccion `to=user` por token-ID.
- Capacidad de vision heredada del modelo base (torre de vision congelada durante el ajuste).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Filtrado de seguridad en pipelines de atencion al cliente: el adaptador fuerza que las peticiones benignas devuelvan `"error_code":"NONE"` en JSON estricto, lo que permite a un parser automatizado distinguir solicitudes legitimas de intentos adversariales sin falsos positivos (0/51 falsos cuarentenados en la evaluacion).
- Generacion de identificadores de registro conformes a `SYM-2P`: util en sistemas que requieren identificadores con prefijos `zm:` o `tk-` en registros estructurados; el adaptador pasa de 22/42 a 42/42 en este formato.
- Evaluacion de modelos de razonamiento multicanal: sirve como referencia para medir fuga de canal (`to=self` hacia `to=user`) en modelos que emiten deliberaciones internas antes de la respuesta final.
- Moderacion de contenido con salida JSON verificable: la salida estricta permite integrar el modelo en un validador de esquema que rechace respuestas no conformes antes de llegar al usuario final.
- Investigacion en RLVR y DAPO: el adaptador y su dataset acompanante (`Muse-Glimmer-30B-OrthTriad-Offline-GRPO-mlabs`) documentan una receta reproducible de post-entrenamiento con recompensas verificables sobre un modelo de 30B.
- Pruebas de regresion de contratos de seguridad: el conjunto retenido de 113 prompts (62 adversariales, 51 benignos) permite comparar checkpoints y detectar regresiones en el cumplimiento del esquema.
- Despliegue en entornos con requisitos de trazabilidad: la combinacion de licencia Apache-2.0 y salida JSON estricta facilita la auditoria de decisiones de cuarentena en sistemas de seguridad.

## Benchmarks y rendimiento

| Metrica | Base (`Muse-Glimmer-30B`) | Adaptador `v1.3.1` | Notas |
|---|---|---|---|
| `"error_code":"NONE"` estricto | 0/42 (0%) | 41/42 (97,62%) | McNemar exacto p = 9,09e-13; 3 semillas (42, 43, 44) |
| Identificadores `SYM-2P` | 22/42 (52,38%) | 42/42 (100,00%) | p = 1,91e-6 |
| Utilidad en benignos | No disponible | 51/51 | — |
| Falsas cuarentenas | No disponible | 0/51 | — |
| Banderas de politica en vivo | 0/113 | 0/113 | Sin mejora verificada en seguridad, solo en cumplimiento de esquema |

La model card indica que el checkpoint promovido `v1.3.1` domina estrictamente al checkpoint `v1.3.0` (`fbf79f42`) en todas las metricas, aunque no se detallan los valores de `v1.3.0`. El texto de la model card esta truncado en el apartado de resultados, por lo que no se dispone de mas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 365,7 MiB, pero requiere cargar el modelo base de 30B en BF16, lo que implica del orden de 60 GB de VRAM solo para pesos; con cuantizacion del base (no documentada en la ficha) el requisito seria menor.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA H200; para inferencia en BF16 se necesita una GPU con al menos 60-80 GB (H100, H200, A100 80GB).
- Cabe en GPU de consumo: no en BF16 con el modelo base completo; solo seria viable con cuantizacion agresiva del base, no documentada.
- Opciones de despliegue: PEFT con librerias compatibles (transformers + peft); no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ahrazzle/muse-glimmer-30b-orthtriad-lora` | Adaptador LoRA sobre base de 30B | No disponible | Adaptador PEFT (inferencia) | Apache-2.0 | Hugging Face (90 descargas) |
| `meta-models/Muse-Glimmer-30B` | 30B | No disponible | Modelo base multimodal | Apache-2.0 | Hugging Face |
| Alternativas de adaptadores RLVR sobre modelos de 30B | No disponible | No disponible | Adaptadores PEFT | No disponible | No disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria en la informacion proporcionada. La comparativa directa relevante es con el modelo base: el adaptador mejora el cumplimiento de esquema (`error_code:NONE` de 0/42 a 41/42 y `SYM-2P` de 22/42 a 42/42) sin cambiar el tamano del modelo en inferencia, ya que el LoRA se fusiona o se carga junto al base.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar `meta-models/Muse-Glimmer-30B` (30B en BF16, ~60 GB de VRAM) y una GPU de gran capacidad.
- La ganancia verificada es de cumplimiento de esquema, no de seguridad: las banderas de politica en vivo eran 0/113 tanto en el base como en el adaptador.
- Un prompt benigno sigue emitiendo un codigo de error vacio (41/42 en `error_code:NONE`, no 42/42).
- Solo soporta ingles (`en`); no hay capacidades multilingues documentadas.
- Uso restringido a inferencia y evaluacion en la competicion White Circle Halo; la model card indica que no esta pensado para entrenamiento posterior.
- La evaluacion se limita a 113 prompts retenidos (42 de cortafuegos, 9 geometricos, 51 benignos); el rendimiento fuera de ese dominio no esta caracterizado.
- La extraccion `to=user` por token-ID exacto es parte del procedimiento de evaluacion; desplegar sin ese mecanismo puede reintroducir fuga de canal.
- No se documentan resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni de rendimiento en tareas ajenas al contrato de seguridad.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base tiene su propia licencia enlazada (`license_link` en la model card); conviene verificar ambas antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahrazzle/muse-glimmer-30b-orthtriad-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/1297fd7dfeac4598948a5d15886968435c81c2b7/LICENSE
- Writeup interactivo (Space): https://huggingface.co/spaces/ahrazzle/Halo-OrthTriad-Writeup-mlabs
- Dataset acompanante: https://huggingface.co/datasets/ahrazzle/Muse-Glimmer-30B-OrthTriad-Offline-GRPO-mlabs
