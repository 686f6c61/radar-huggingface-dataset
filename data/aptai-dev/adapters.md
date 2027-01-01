# aptai-dev/adapters

## Resumen

`aptai-dev/adapters` es un registro curado de adaptadores LoRA en formato GGUF (paridad con cuantizacion) y «diales» de steering bidireccional de rango 2 (rango de ajuste `-0.4x <-> +1.4x`) para servir con `llama.cpp` y AptAI Studio de forma local. Lo publica el usuario `aptai-dev` bajo licencia Apache 2.0 y contiene 29 adaptadores ya publicados, orientados a modificar el comportamiento de modelos base como `gemma-4-e4b`, `lfm3-1.7b`, `qwen3-8b`, `qwen3.5-9b`, `qwen4-35b`, `gemma-4-12b` o `gpt-oss-20b` sin reentrenar el modelo completo.

El problema que resuelve es la personalizacion ligera y desplegable en local: en lugar de ajustar por completo cada modelo, se distribuyen ficheros GGUF pequenos (desde 0.7 MB hasta 266.2 MB) que aplican tecnicas como SFT, DPO/DPOP, abliteration, conversion de checkpoints PEFT o steering de activaciones. Ademas, incorpora un sistema de validacion («QA Certified (5-Turn)» y «Gates 1-5 Pass») que indica el nivel de comprobacion superado.

Es relevante ahora porque combina tres piezas habitualmente separadas: adaptadores LoRA cuantizados en GGUF, steering sin entrenamiento (activation steering de rango 2) y una CLI (`aptai add <slug>`) para instalar diales y adaptadores directamente en entornos `llama.cpp`. El repositorio ocupa 11.0 GB. La informacion disponible no detalla especificaciones de un modelo base concreto ni parametros del propio adaptador mas alla de su tamano en disco, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA y vectores de steering de activacion (rango 2) sobre modelos base de terceros; no es un modelo completo |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | GGUF con «quantized parity»; niveles de cuantizacion especificos no disponibles |
| Idiomas soportados | no disponibles (hay adaptadores especificos como `gemma-4-e4b/aya-multilingual` y `qwen3-vl-8b/hanzi-fix`, pero no se lista el conjunto de idiomas del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores en `adapters/__<slug>.gguf`) |

## Arquitectura y entrenamiento

No se trata de un unico modelo con arquitectura propia, sino de un catalogo de adaptadores compatibles con `llama.cpp`. La model card clasifica cada adaptador por **metodo** y por **categoria**:

- **Metodos**: `sft` (ajuste supervisado), `dpop` (variante de preferencia), `abliterate` (eliminacion de direcciones de rechazo), `steering` (diales de steering de activacion de rango 2, con rango de ajuste `-0.4x <-> +1.4x`) y `convert_peft` / `hanzi_fix` (conversion y correccion especifica).
- **Categorias**: `decisions` (prompt shield), `coding` (commit writer), `steering` (no-glaze, antislop), `writing` (concise-direct), `multilingual` (aya-multilingual, hanzi-fix), `extraction-sql` (paper-digest, grounded-rag), `roleplay` (natural-dialogue, roleplay-cn-v7-t3).

Los tamanos de fichero varian segun el adaptador y el modelo base: los diales de steering ocupan entre 0.7 MB (`lfm3-1.7b/antislop-steer`, `lfm3-1.7b/no-glaze-steer`) y 6.4 MB (`gemma-4-12b/antislop-steer`), mientras que los adaptadores SFT alcanzan 266.2 MB (`gemma-4-e4b/aya-multilingual`). Los adaptadores se evaluan con dos niveles de QA: «QA Certified (5-Turn)» y «Gates 1-5 Pass». No se dispone de informacion sobre datasets, numero de tokens de entrenamiento, composicion ni uso de RLHF/DPO en detalle.

## Capacidades

- Instalacion y gestion de adaptadores LoRA y diales de steering mediante CLI (`aptai add <slug>`).
- Steering de activacion bidireccional de rango 2 sin entrenamiento, con rango de ajuste `-0.4x <-> +1.4x`.
- Modulacion de comportamiento: `antislop-steer` y `no-glaze-steer` (reduccion de texto generico y de respuestas «glaze»), `benign-overrefusal` (abliteration para reducir rechazos benignos).
- Adaptadores de codigo (`commit-writer`) para generar mensajes de commit.
- Adaptadores de decisiones y seguridad (`prompt-shield`).
- Adaptadores de extraccion y RAG (`paper-digest`, `grounded-rag`).
- Adaptadores de estilo y redaccion (`concise-direct`), dialogo (`natural-dialogue`) y roleplay (`roleplay-cn-v7-t3`).
- Adaptadores multilingues (`aya-multilingual`, `hanzi-fix`).
- Compatibilidad con `llama.cpp` en local y con AptAI Studio.
- No se mencionan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible (aunque el adaptador `qwen3-vl-8b/hanzi-fix` apunta a un modelo base con vision).

## Casos de uso

- **Reduccion de respuestas genericas en local**: aplicar `gemma-4-e4b/antislop-steer` o `qwen3.5-9b/antislop-steer` sobre el modelo base mediante `llama.cpp`, con un dial de steering que permite regular la intensidad entre `-0.4x` y `+1.4x` sin reentrenar el modelo.
- **Mitigacion de rechazos excesivos en asistentes benignos**: usar `benign-overrefusal` (metodo `abliterate`) para reducir respuestas de rechazo ante consultas inocuas, por ejemplo en atencion al cliente o asistentes internos donde el exceso de cautela degrada la utilidad.
- **Filtrado de seguridad de prompts**: integrar `prompt-shield` (categoria `decisions`) como capa previa de clasificacion de la entrada en un pipeline local servido con AptAI Studio o `llama.cpp`.
- **Generacion automatica de mensajes de commit**: aplicar `commit-writer` (categoria `coding`) sobre `gemma-4-e4b`, `qwen3-8b`, `qwen4-35b`, `qwen3.6-35b` o `gpt-oss-20b` para producir mensajes de commit a partir de diffs, con adaptadores de tamano reducido (13.1 MB a 133.1 MB).
- **Extraccion estructurada y RAG**: usar `grounded-rag` o `paper-digest` (categoria `extraction-sql`) para resumir documentos academicos o extraer informacion con anclaje a los pasajes de entrada.
- **Redaccion concisa en entornos de bajo recurso**: aplicar `lfm3-1.7b/concise-direct` (metodo `dpop`, 51.7 MB) o `natural-dialogue` (42.8 MB) sobre un modelo base pequeno, adecuado para dispositivos con poca VRAM.
- **Multilingue local**: `gemma-4-e4b/aya-multilingual` (SFT, 266.2 MB) para ampliar el comportamiento multilingue del modelo base, o `qwen3-vl-8b/hanzi-fix` para corregir caracteres hanzi en un modelo multimodal.
- **Roleplay y conversacion**: `qwen3-8b/roleplay-cn-v7-t3` o `lfm3-1.7b/natural-dialogue` para asistentes conversacionales con estilo controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 11.0 GB en disco; el despliegue debe reservar ese espacio si se descargan todos los adaptadores.
- La VRAM depende del modelo base, no del adaptador: los adaptadores GGUF ocupan entre 0.7 MB y 266.2 MB, por lo que, una vez cargado el modelo base, la sobrecarga en memoria del adaptador es muy pequena.
- GPU recomendadas: no disponible. La informacion disponible no especifica GPU, VRAM ni throughput por modelo base.
- Compatibilidad con GPU de consumo: depende del modelo base elegido; el catalogo incluye adaptadores para bases pequenas (`lfm3-1.7b`, `gemma-4-e2b`, `gemma-4-e4b`, `qwen3.5-4b`, `qwen3-8b`) y mayores (`qwen4-35b`, `qwen3.6-35b`, `gemma-4-12b`, `gpt-oss-20b`), pero no se detallan requisitos de memoria.
- Opciones de despliegue: `llama.cpp` (mencionado explicitamente), AptAI Studio con la CLI `aptai add`, y el ecosistema compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | aptai-dev/adapters | Adaptadores LoRA estandar (PEFT/Safetensors) | Steering de activaciones (p. ej. RepE/linear probes) | Modelos base completos (p. ej. gemma-4-e4b, lfm3-1.7b) |
|---|---|---|---|---|
| Naturaleza | Registro de 29 adaptadores LoRA y diales GGUF | Adaptadores individuales | Vectores de control de activaciones | Modelos completos |
| Formato | GGUF | Safetensors / bin | Depende de la implementacion | GGUF, Safetensors |
| Tamano | 0.7 MB - 266.2 MB por adaptador | no disponible | no disponible | no disponible |
| Compatibilidad local | Si, `llama.cpp` | Requiere PEFT + frameworks | Requiere soporte en el runtime | Si |
| Licencia | Apache 2.0 | Variable (depende del modelo base) | Variable | Variable |
| Disponibilidad | Repo de Hugging Face con 0 descargas y 1 like | Amplia | Heterogenea | Amplia |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas categorias en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye ningun modelo base: todos los adaptadores requieren el modelo base correspondiente (`gemma-4-e4b`, `lfm3-1.7b`, `qwen3-8b`, `qwen3.5-9b`, `qwen4-35b`, `gemma-4-12b`, `gpt-oss-20b`, etc.) y deben cargarse con su runtime compatible.
- Los idiomas soportados no estan declarados de forma explicita, lo que impide evaluar cobertura linguistica sin consultar cada adaptador.
- El recuento de parametros no esta verificado y no debe inferirse a partir de el el tamano del modelo base ni la VRAM necesaria.
- La QA se limita a «QA Certified (5-Turn)» o «Gates 1-5 Pass»; el repositorio no publica benchmarks de rendimiento estandar ni resultados comparativos cuantitativos.
- Los adaptadores `benign-overrefusal` (metodo `abliterate`) reducen rechazos y pueden aumentar el riesgo de respuestas inapropiadas si se combinan con entradas maliciosas.
- El aviso de la model card indica que los diales de steering de rango 2 operan en un rango de ajuste `-0.4x <-> +1.4x`; valores fuera de ese rango no estan documentados.
- No se menciona riesgo de alucinacion ni sesgos conocidos en la informacion disponible; deben evaluarse por separado en el modelo base.
- La licencia Apache 2.0 es permisible para uso comercial, pero el uso de cada adaptador sigue sujeto a la licencia del modelo base sobre el que se aplica.
- El repositorio tiene 0 descargas y 1 like, y fue creado el 2026-12-31: la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aptai-dev/adapters
- `llama.cpp` (runtime mencionado): no disponible (no se incluye enlace en la informacion)
- AptAI Studio / CLI `aptai`: no disponible (no se incluye enlace en la informacion)
- Paper, blog o demo: no disponible
