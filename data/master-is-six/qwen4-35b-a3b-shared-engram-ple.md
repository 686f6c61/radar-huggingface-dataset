# master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE

## Resumen

Qwen4-35B-A3B-Shared-Engram-PLE es un repositorio de pesos GGUF publicado por el usuario master-is-six que contiene tablas de embedding de tokens por capa (Per-Layer Embedding, PLE) compartidas para los trunks "NoPLE" derivados del modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo entrenado desde cero, sino de un artefacto de empaquetado pensado para reducir el espacio en disco: en lugar de duplicar las tablas PLE en cada cuantizacion del trunk, se descargan una sola vez y se reutilizan con varios checkpoints compatibles.

El modelo base declarado es Qwen4-35B-A3B, una arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B). El repositorio incluye dos variantes de precision para la tabla PLE: IQ4_NL (10,73 GiB) y Q8_0 (20,27 GiB), con un total de repo de 33,3 GB. Los metadatos del Hub reportan 20.480.458.752 parametros en los pesos completos.

La relevancia de esta publicacion es practica: el autor documenta que reutilizar la PLE compartida ahorra entre 10,7 y 20,3 GiB por modelo, algo relevante para despliegues locales en llama.cpp con RAM de sistema limitada. El repositorio esta etiquetado con licencia Apache 2.0 y soporta ingles y chino. Conviene senalar que los trunks verificados que se enlazan pertenecen a una variante "RP-Uncensored" del autor, no al Qwen4-35B-A3B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) del modelo base Qwen4-35B-A3B; el repo contiene tablas PLE en GGUF |
| Parametros totales | 35B (modelo base); 20.480.458.752 en los pesos del repo segun metadatos del Hub |
| Parametros activos | ~3B (sufijo A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama-server de la model card (no confirmado como maximo del modelo base) |
| Tipos de cuantizacion | PLE: IQ4_NL (4-bit) y Q8_0 (8-bit); trunks compatibles: IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: distribuye tablas de embedding por capa (PLE) extraidas del modelo base Qwen4-35B-A3B y empaquetadas de forma compartida para los trunks "NoPLE". La innovacion tecnica del empaquetado consiste en separar la PLE del resto del trunk, de modo que un mismo fichero PLE sirve para varias cuantizaciones del trunk y se puede descargar una sola vez. El autor indica que requiere una build de llama.cpp con soporte de carga externa de PLE mediante el flag `--ple`.

El modelo base Qwen4-35B-A3B es una arquitectura MoE con unos 35.000 millones de parametros totales y unos 3.000 millones activos por token. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Tampoco se detalla si el modelo base incorpora innovaciones como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Capacidad multimodal declarada en el pipeline del Hub (image-text-to-text), aunque la model card no detalla el soporte de vision.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp, segun el ejemplo de la model card.
- Capacidades multilingues limitadas a ingles y chino segun el campo `language`.
- Compatibilidad con llama.cpp y llama-server para despliegue local.
- Carga externa de embeddings PLE mediante el flag `--ple` (requiere build especifica).
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue local con RAM limitada: descargar una sola PLE IQ4_NL (10,73 GiB) y emparejarla con distintos trunks NoPLE permite probar varias cuantizaciones sin duplicar la tabla de embeddings, ahorrando entre 10,7 y 20,3 GiB por modelo.
- Evaluacion comparativa de cuantizaciones: mantener un unico fichero PLE Q8_0 como referencia casi sin perdida y combinarlo con trunks IQ3_S, IQ4_XS, Q4_K_M o Q5_K_M para medir el impacto de la cuantizacion del trunk de forma aislada.
- Investigacion sobre embeddings por capa: al estar la PLE separada del trunk, facilita experimentos que sustituyan o analicen las tablas de embedding sin recompilar el modelo completo.
- Servicio de inferencia local con llama-server: el ejemplo de la model card arranca el servidor con `-ngl 99`, `-fa on` y contexto de 32.768 tokens, adecuado para prototipos de API local.
- Flujos creativos y de rol sin restricciones por defecto: los trunks verificados pertenecen a una variante RP-Uncensored, orientada a generacion creativa y roleplay en entornos de investigacion local.
- Experimentacion con arquitecturas MoE de ~3B activos: permite estudiar el comportamiento de un MoE de 35B totales con coste de computo por token relativamente bajo en hardware de consumo.
- Verificacion de integridad en pipelines: la model card incluye `SHA256SUMS.txt`, util para validar descargas en entornos automatizados antes de servir el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM de sistema: la PLE IQ4_NL (10,73 GiB) esta recomendada para hosts con 32 GB de RAM; la Q8_0 (20,27 GiB) para hosts con 64 GB.
- VRAM: depende del trunk elegido; los trunks NoPLE van de 14,39 GiB (IQ3_S) a 23,30 GiB (Q5_K_M). El ejemplo de la model card descarga la PLE a CPU con `-ot per_layer_token_embd=CPU`, de modo que la VRAM se reserva principalmente para el trunk.
- GPU: no se especifican modelos concretos; el flag `-ngl 99` sugiere offload completo de capas a GPU, viable en GPUs con 24 GB o mas para trunks pequenos, y en configuraciones multi-GPU para los mayores.
- GPU de consumo: los trunks IQ3_S e IQ4_XS podrian caber en GPUs de 16-24 GB si la PLE se mantiene en RAM de sistema; no hay confirmacion oficial.
- Despliegue: llama.cpp / llama-server con soporte de `--ple`; tambien existen GGUFs todo-en-uno en los repos enlazados para builds sin `--ple`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Shared-Engram-PLE (este repo) | 35B totales / ~3B activos | 32.768 en ejemplo | Apache 2.0 | GGUF con PLE externa | Ahorra 10,7-20,3 GiB por modelo |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (original) | Requiere conversion a GGUF para local |
| Qwen4-35B-A3B-RP-Uncensored-GGUF (trunk compatible) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF todo-en-uno | Sin PLE externa; mayor tamano en disco |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF todo-en-uno | Alternativa citada para builds sin `--ple` |

## Limitaciones y advertencias

- No es un modelo autonomo: sin un trunk NoPLE compatible, los ficheros PLE no son utilizables por si solos.
- Requiere una build de llama.cpp con soporte del flag `--ple`; las builds estandar no podran cargarlo.
- Los trunks verificados pertenecen a una variante RP-Uncensored que elimina el comportamiento de rechazo por defecto; el autor declara que no avala usos ilegales o daninos y traslada toda la responsabilidad legal y etica al usuario.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para este empaquetado.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin ajuste de seguridad, pueden persistir sesgos del preentrenamiento.
- El contexto de 32.768 tokens aparece solo como valor de ejemplo en el comando de arranque; no se confirma como maximo soportado.
- La licencia Apache 2.0 permite uso comercial, pero el caracter sin censura del trunk enlazado exige revision legal y de politicas antes de produccion.
- El repositorio tiene 0 likes y fue actualizado pocos dias despues de su creacion; la verificacion de compatibilidad con otros trunks es limitada a los cuatro listados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE
- Trunks NoPLE verificados: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF/tree/main/nople
- GGUFs todo-en-uno (RP-Uncensored): https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- GGUFs todo-en-uno (Jumping-Omni): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: README.zh-CN.md (en el propio repositorio)
