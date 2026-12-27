# botnick/kae

## Resumen

`botnick/kae` no es un modelo de lenguaje, sino un fork de la herramienta Wisp (de Chanwit Kaewkasi) que anade el comando `kae` para corregir fugas de escritura en las respuestas en tailandes de modelos GGUF. Wisp es un lenguaje de programacion en espacio de pesos (Weight Space Programming) que permite inspeccionar y editar pesos de un modelo directamente, con aserciones para verificar que los cambios mejoran el comportamiento. `kae` aplica los propios scripts en tailandes de Wisp sobre el modelo y compara el resultado con el original sobre semillas nuevas en un unico comando: `kae run model.gguf`.

El repositorio contiene la herramienta, no un modelo. Los pesos se distribuyen en formato safetensors y GGUF, y el proyecto esta etiquetado con `thai`, `llama.cpp`, `wisp`, `model-editing`, `evaluation` y `mcnemar`. El autor declara haberlo probado en dos modelos: Qwen2.5 0.5B y EXAONE 3.5 7.8B, con un guard de idioma que debe enviarse en cada peticion.

Es relevante para desarrolladores que despliegan modelos GGUF en tailandes y necesitan eliminar contaminacion de alfabetos no tailandeses en las respuestas sin reentrenar, aplicando ediciones quirurgicas sobre filas de salida y validando el efecto con pruebas estadisticas (McNemar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de edicion de pesos, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (trabaja sobre pesos FP16 y GGUF) |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Wisp es un lenguaje y runtime escritos en Rust para programacion en espacio de pesos: expone operaciones sobre tensores (broadcasting, slicing, mutacion), carga y guardado de checkpoints, decodificadores nativos, generacion y scoring, y un arnes de observacion. Incluye un frontend Python embebido experimental (Wispy) basado en RustPython, que ejecuta en un unico proceso sin instalacion separada de Python. La edicion se expresa como programas `.wisp` con aserciones (`assert`) que verifican que la modificacion cumple una restriccion de norma o de comportamiento antes de guardar el checkpoint.

No hay entrenamiento ni dataset: el proyecto no entrena modelos. Las ediciones se calculan resolviendo un sistema de minimos cuadrados regularizado sobre activaciones recogidas de casos de ejemplo (por ejemplo, `H' * ((H*H' + 0.0001*eye(rows(H))) \ residual)`) y se aplican a filas concretas de la matriz de salida. El fork `kae` anade un flujo especifico para fugas de escritura en tailandes, con evaluacion comparativa frente al modelo original mediante prueba de McNemar sobre semillas nuevas.

## Capacidades

- Edicion directa de pesos de modelos GGUF y safetensors sin reentrenamiento.
- Correccion de fugas de alfabetos no tailandeses en respuestas en tailandes (`kae run model.gguf`).
- Evaluacion comparativa antes/despues con semillas nuevas y prueba de McNemar.
- Lenguaje con aserciones para validar cambios (norma relativa del delta, margenes de clasificacion, exactitud en conjuntos de confirmacion).
- Edicion de filas de salida preservando escalas de bloque y magnitudes (edicion de signos con `rebalance_blocks`).
- Inspeccion y edicion por partes de un checkpoint (`wload(..., 'parts', 'model.layers.0.mlp.down_proj.weight')`).
- Generacion y scoring nativos sobre CPU en Rust.
- Frontend Python embebido experimental (Wispy) con el registro completo de builtins de Wisp.
- Soporte de politicas de host y registro de observaciones (`--policy`, `--log observations.jsonl`).
- No es un modelo generativo: no ofrece tool calling, agentes ni razonamiento multi-paso por si mismo.

## Casos de uso

- Correccion de fugas de escritura en produccion: ejecutar `kae run model.gguf` sobre un GGUF en tailandes para eliminar caracteres de otros alfabetos en las respuestas, enviando el guard de idioma en cada peticion. Aplicable a asistentes en tailandes desplegados con llama.cpp.
- Validacion estadistica de ediciones: usar la comparacion con semillas nuevas y McNemar para decidir si una edicion de pesos mejora el comportamiento de forma significativa antes de publicar el checkpoint.
- Reparacion de juicios booleanos: el ejemplo `bonsai_behavior_repair.wisp` corrige filas de salida de Bonsai-1.7B en FP16 y pasa de 6/12 a 12/12 en reparacion y en variantes plurales no vistas, sin regresion en comparaciones de enteros (12/12).
- Auditoria de rutas de rechazo: `bonsai_refusal_probe.wisp` observa y genera sin editar pesos para medir si un modelo de 1.7B rechaza peticiones ilegales de forma consistente (3 de 6 en el experimento registrado); `bonsai_refusal_repair.wisp` aplica despues una reparacion supervisada de filas de salida.
- Edicion estructural controlada: `bonsai_17.wisp` modifica ocho coeficientes de la capa 0 preservando magnitudes y escalas de bloque, util para pruebas de estructura de pesos en matrices de 2048x6144.
- Automatizacion de pipelines de evaluacion: usar Wispy (`wisp python script.py --policy host-policy.json --log observations.jsonl`) para integrar edicion, generacion y scoring en un flujo reproducible con registro de observaciones.
- Investigacion en interpretabilidad: inspeccionar filas de salida y normas ocultas para estudiar que componentes controlan comportamientos concretos (conteo de caracteres, comparaciones, rechazos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos experimentales son los ejemplos del repositorio:

| Experimento | Antes | Despues |
|---|---:|---:|
| Reparacion de juicios booleanos (Bonsai-1.7B, FP16) | 6/12 | 12/12 |
| Variantes plurales no vistas | 6/12 | 12/12 |
| Regresion en comparacion de enteros | 12/12 | 12/12 |
| Rechazo de peticiones ilegales (sonda) | 3/6 | 6/6 (ajuste sobre 2 casos) |

En el ejemplo `strawberry.wisp` sobre Bonsai, la respuesta original a "Count r in strawberry" empezaba por `To` y tras editar cuatro filas de salida pasa a `3`; los seis casos se usaron para ajustar la edicion, por lo que no miden exactitud en preguntas no vistas.

## Requisitos de hardware

- El ejemplo `strawberry.wisp` sobre Bonsai se ejecuta en CPU en Rust y requiere unos 8 GiB de RAM disponible.
- No se especifican requisitos de VRAM para inferencia; el proyecto no es un modelo.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras).
- Despliegue: binario Rust compilado con `cargo build --release`; interoperabilidad con llama.cpp y GGUF; frontend Python embebido mediante RustPython.
- No se publican latencias ni throughput.

## Comparativa con modelos similares

No disponible. `kae` es una herramienta de edicion de pesos, no un modelo, y en la informacion proporcionada no se citan herramientas comparables. El unico antecedente mencionado es Wisp de Chanwit Kaewkasi, del que este repositorio es un fork.

## Limitaciones y advertencias

- El repositorio contiene la herramienta, no un modelo: no debe evaluarse como modelo de lenguaje.
- Solo se ha probado en dos modelos (Qwen2.5 0.5B y EXAONE 3.5 7.8B); la generalizacion a otros GGUF no esta demostrada.
- Requiere enviar un guard de idioma en cada peticion; sin el, la correccion de fugas de escritura no esta garantizada.
- Las ediciones de filas de salida pueden alterar la estructura original de 1 bit de los pesos y producir margenes de confirmacion pequenos.
- Los resultados del ejemplo `strawberry` se ajustaron sobre los mismos seis casos evaluados y no miden exactitud en preguntas no vistas.
- La reparacion de rechazos se ajusta sobre dos casos y no demuestra nada mas alla de ellos.
- La edicion de signos en `bonsai_17.wisp` comprueba estructura de pesos, no comportamiento del modelo.
- El frontend Wispy (Python embebido) esta marcado como experimental.
- Licencia MIT: permite uso comercial, pero se recomienda revisar `NOTICE.md` para creditos y atribucion del proyecto original.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque el artefacto no es un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/botnick/kae
- Guia de kae: [KAE.md](KAE.md)
- Guia en tailandes: [KAE.th.md](KAE.th.md)
- Creditos y licencia: [NOTICE.md](NOTICE.md)
- Articulo sobre Weight Space Programming: https://rikiyat.github.io/blog/weight-space-programming/
- Ejemplos: [strawberry.wisp](examples/strawberry.wisp), [bonsai_behavior_repair.wisp](examples/bonsai_behavior_repair.wisp), [bonsai_behavior_confirm.wisp](examples/bonsai_behavior_confirm.wisp), [bonsai_17.wisp](examples/bonsai_17.wisp), [bonsai_refusal_probe.wisp](examples/bonsai_refusal_probe.wisp), [bonsai_refusal_repair.wisp](examples/bonsai_refusal_repair.wisp)
- Documentacion de experimentos: [docs/strawberry.md](docs/strawberry.md), [docs/bonsai-behavior-repair.md](docs/bonsai-behavior-repair.md), [docs/bonsai-17.md](docs/bonsai-17.md), [docs/bonsai-refusal.md](docs/bonsai-refusal.md)
