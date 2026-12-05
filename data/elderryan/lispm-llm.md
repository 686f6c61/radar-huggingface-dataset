# ElderRyan/lispm-llm

## Resumen

LispM LLM es un enrutador de comandos de vocabulario abierto para Emacs, desarrollado por ElderRyan. No es un modelo generativo de lenguaje en el sentido habitual: es un clasificador de intenciones que traduce peticiones en ingles natural a acciones concretas de Emacs y LispM, devolviendo una o dos operaciones por peticion. La pieza central es un bi-encoder de doble torre de 264.322 parametros que codifica tanto las clausulas del usuario como los descriptores de accion mediante un Transformer compartido de palabras y n-gramas de caracteres de 2.048 cubos, con alineamiento lexico-subpalabra invariante a escala.

El repositorio conserva ademas un clasificador cerrado de referencia de 48 acciones con 184.625 parametros (el checkpoint raiz, sin tocar por estabilidad de procedencia), junto con un checkpoint intermedio `semantic-trained/` de 189.425 parametros. La inferencia local se realiza en Rust mediante tch-rs y LibTorch, e incluye indexacion dinamica del catalogo, aprendizaje continuo silencioso, entrenamiento y evaluacion.

Su relevancia reside en el diseno de seguridad y en el enfoque de vocabulario abierto: el modelo nunca genera ni evalua expresiones S, sino que selecciona simbolos objetivo que se validan contra una gramatica estricta de simbolos publicos, ambito de modo, contrato de argumentos tipados y listas de denegacion de evaluadores y shells. Esto lo hace adecuado como capa de enrutamiento acotada dentro de un harness de agentes en Emacs, no como sustituto de un LLM generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder de doble torre (Transformer de palabras y n-gramas de caracteres de 2.048 cubos) para el enrutador abierto; clasificador cerrado de 48 acciones en el checkpoint raiz |
| Parametros totales | 184.625 (checkpoint raiz `text-classification`); 264.322 (bi-encoder `biencoder/`); 189.425 (`semantic-trained/`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | AGPL-3.0-only |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, `catalog.json`); libreria pytorch |

## Arquitectura y entrenamiento

El componente principal es un bi-encoder de doble torre que codifica por separado las clausulas del usuario y los descriptores de accion (`ActionSpec`) con una torre compartida basada en palabras y n-gramas de caracteres de 2.048 cubos. El alineamiento lexico-subpalabra invariante a escala permite enrutar hacia las 48 acciones nucleares, las tablas de `lispm-kit-define-commands` recolectadas dinamicamente y comandos de Emacs registrados, sin cambios arquitectonicos ni evaluadores adicionales. El clasificador cerrado de 48 acciones del checkpoint raiz se conserva intacto por estabilidad de procedencia.

El entrenamiento se apoya en datos sinteticos y en aprendizaje continuo silencioso (`lispm-llm-learn-mode`): recall episodico sub-milisegundo sobre `episodic.json`, un libro de cuarentena resistente al envenenamiento basado en semirretículo de union con estados `Consistent | Conflicted`, depuracion automatica de literales con PII, reentrenamiento en segundo plano durante inactividad y un disyuntor en linea. El repositorio no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, y no se documenta el uso de RLHF o DPO.

## Capacidades

- Enrutamiento de intenciones de ingles natural a acciones de Emacs y LispM, con una o dos operaciones distintas por peticion.
- Clasificacion cerrada sobre 48 acciones nucleares mediante el checkpoint raiz.
- Enrutamiento de vocabulario abierto zero-shot hacia comandos de Emacs recolectados y tablas `lispm-kit` sin reentrenamiento.
- Composicion de dos clausulas, por ejemplo `open file "notes.el" then split right` produce `(progn (find-file "notes.el") (split-window-right))`.
- Ambito por modo: acciones como `lispm-1password-copy-totp` solo se enrutan dentro de `lispm-1password-mode`.
- Aprendizaje continuo silencioso a partir de correcciones del usuario, con consolidacion de espacio de trabajo sobre catalogos extensos.
- Validacion de seguridad: ningun S-expression generado por el modelo se lee ni se evalua; cada simbolo se comprueba contra gramatica de simbolos publicos, ambito de modo, contrato de argumentos tipados y listas de denegacion.
- No soporta planes de tres o mas pasos, condiciones ni bucles.

## Casos de uso

- Enrutamiento de comandos en un harness de agentes en Emacs: el modelo recibe la peticion en ingles y devuelve la accion de Emacs correspondiente, que el harness valida y ejecuta; su naturaleza de clasificador acotado evita la ejecucion de codigo generado.
- Automatizacion de flujos de edicion cotidianos: peticiones como `save the current buffer` se resuelven a `(save-buffer)` con latencia de milisegundos, adecuado para invocacion interactiva.
- Composicion de dos acciones en una sola peticion: `open file "notes.el" then split right` se resuelve como `(progn ...)` con dos operaciones, util para macros de productividad personales.
- Integracion con comandos de terceros recolectados: `lispm-llm-learn-mode` recolecta comandos activos de Emacs y `lispm-kit` en `catalog.json`, de modo que el enrutador cubre extensiones instaladas sin reentrenamiento.
- Enrutamiento con ambito de modo para acciones sensibles: dentro de `lispm-1password-mode`, peticiones como `copy the totp verification code` se resuelven a `lispm-1password-copy-totp`, con la comprobacion de ambito como barrera de seguridad.
- Aprendizaje a partir de correcciones en produccion: las correcciones del usuario alimentan el recall episodico y el reentrenamiento en segundo plano, con cuarentena de entradas conflictivas y depuracion de PII antes de persistir.
- Despliegue embebido sin Python: la inferencia en Rust con tch-rs/LibTorch permite integrar el enrutador en el propio proceso de Emacs mediante un modulo FFI, sin dependencia de un servidor de inferencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos congelados de 48 acciones. Las filas admitidas muestran correctos / erroneos / rechazados:

| Benchmark | 48-cls raiz (`.`) | `semantic-trained/` | Bi-encoder abierto (`biencoder/`) |
| --- | ---: | ---: | ---: |
| Regresion de formulaciones soportadas (286) | 266 / 6 / 14 | 271 / 6 / 9 | 256 / 2 / 28 |
| Recombinaciones de dos acciones (2.256) | 2.028 / 19 / 209 | 2.071 / 8 / 177 | 2.050 / 34 / 172 |
| Acciones simples ciegas independientes (118) | 107 / 1 / 10 | 114 / 1 / 3 | 100 / 1 / 17 |
| Peticiones ciegas de dos acciones (71) | 54 / 2 / 15 | 62 / 0 / 9 | 66 / 1 / 4 |
| Regresion no soportada: falsos aceptados (126) | 11 | 6 | 7 |
| Ciego no soportado: falsos aceptados (88) | 2 | 1 | 4 |
| Ejecucion real de tareas en Emacs 31.1 (30) | 30 / 30 | 30 / 30 | 30 / 30 |

Los tres modelos alcanzan 30/30 estados objetivo en Emacs 31.1 (21 tareas de una accion y nueve de dos acciones) en procesos Emacs por lotes aislados. El bi-encoder, a diferencia de los clasificadores cerrados, enruta ademas acciones recien registradas o recolectadas de forma zero-shot sin reentrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 184.625 a 264.322 parametros, el peso en precision completa es del orden de menos de 1 MB, por lo que la VRAM necesaria es despreciable.
- GPU recomendadas: no se especifican; el modelo cabe en cualquier GPU consumer y probablemente en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: inferencia nativa en Rust con tch-rs y LibTorch 2.9.0 (con script `scripts/setup-libtorch.sh` para macOS Apple Silicon); modulo FFI para Emacs con el paquete `lispm-llm-0.3.0.tar`; se menciona una API Python opcional en `docs/huggingface.md`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: se menciona recall episodico sub-milisegundo; no se publican cifras de throughput ni latencia de inferencia del bi-encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
| --- | ---: | --- | --- | --- | --- |
| LispM LLM (bi-encoder) | 264.322 | no disponible | Enrutamiento de comandos Emacs de vocabulario abierto | AGPL-3.0-only | Hugging Face |
| LispM LLM 48-cls (raiz) | 184.625 | no disponible | Clasificacion cerrada de 48 acciones Emacs | AGPL-3.0-only | Hugging Face |
| LispM LLM `semantic-trained/` | 189.425 | no disponible | Clasificacion cerrada de 48 acciones Emacs | AGPL-3.0-only | Hugging Face |

No se dispone de informacion sobre modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Limitado a una o dos operaciones por peticion: no soporta planes de tres o mas pasos, condiciones ni bucles.
- Es un clasificador de intenciones acotado, no un modelo generativo: no produce texto libre ni razonamiento general.
- Riesgo de falsos aceptados en peticiones no soportadas: 7 sobre 126 en regresion y 4 sobre 88 en ciego para el bi-encoder, superiores a los del checkpoint `semantic-trained/` (6 y 1).
- El bi-encoder muestra mas rechazos en formulaciones soportadas (28 sobre 286) y mas errores en recombinaciones (34 sobre 2.256) que los clasificadores cerrados, aunque compensa con mejor cobertura zero-shot.
- Licencia AGPL-3.0-only: impone obligaciones de copyleft sobre obras derivadas y de red, lo que condiciona el uso comercial y la integracion en productos propietarios.
- El aprendizaje continuo silencioso modifica el comportamiento en produccion; aunque incorpora cuarentena, depuracion de PII y disyuntor, requiere supervision del catalogo y de las correcciones.
- La seguridad depende de la validacion externa del harness (gramatica de simbolos, ambito de modo, contrato de argumentos, listas de denegacion); el modelo por si solo no garantiza la seguridad de las acciones ejecutadas.
- No se documentan sesgos conocidos ni resultados de benchmarks fuera del dominio de comandos Emacs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElderRyan/lispm-llm
- Entorno de agentes LispM: https://lispm.ai
- Paper tecnico (PDF): https://huggingface.co/ElderRyan/lispm-llm/blob/main/paper/lispm-llm.pdf
- Paper (Markdown): https://huggingface.co/ElderRyan/lispm-llm/blob/main/docs/paper.md
- Guia de compilacion en Rust: https://huggingface.co/ElderRyan/lispm-llm/blob/main/docs/rust.md
- Guia de instalacion en Emacs: https://huggingface.co/ElderRyan/lispm-llm/blob/main/docs/emacs.md
- Flujo de entrenamiento: https://huggingface.co/ElderRyan/lispm-llm/blob/main/docs/training-workflow.md
- Metodos y reproduccion de benchmarks: https://huggingface.co/ElderRyan/lispm-llm/blob/main/docs/benchmarks.md
- Detalles del catalogo de acciones: https://huggingface.co/ElderRyan/lispm-llm/blob/main/docs/model-details.md
- Artefactos en Hugging Face y API Python opcional: https://huggingface.co/ElderRyan/lispm-llm/blob/main/docs/huggingface.md
- Mapeo de la API LispM: https://huggingface.co/ElderRyan/lispm-llm/blob/main/docs/lispm-api.md
- Skill de entrenamiento reutilizable: https://huggingface.co/ElderRyan/lispm-llm/blob/main/skills/lispm-train/SKILL.md
- Paquete Emacs: https://huggingface.co/ElderRyan/lispm-llm/blob/main/emacs/lispm-llm-0.3.0.tar
- Licencia: https://huggingface.co/ElderRyan/lispm-llm/blob/main/LICENSE
- DOI: https://doi.org/10.57967/hf/12028
