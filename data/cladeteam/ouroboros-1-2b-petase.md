# CladeTeam/Ouroboros-1.2B-PETase

## Resumen

Ouroboros-1.2B-PETase es un adaptador LoRA de 302 MB publicado por CladeTeam para su modelo base Ouroboros-1.2B, un modelo de lenguaje orientado a la generacion de proteinas. El adaptador especializa el backbone en el diseno de secuencias de PETasa, una enzima capaz de degradar el polietileno tereftalato (PET), el plastico mas comun en envases y textiles. No es un modelo autonomo: requiere el backbone completo y el codigo de inferencia propio de Ouroboros para funcionar.

El adaptador se corresponde con el experimento controlado de diseno de PETasa descrito en el paper del equipo y esta calibrado exclusivamente para el backbone Large v5 (etiquetado internamente como `best_recovery`). La model card advierte explicitamente de que no es compatible con los backbones de 92M, 365M ni 770M. Su interes radica en que ejemplifica el patron de especializacion por LoRA sobre modelos de lenguaje aplicados a biologia computacional, con un coste de almacenamiento minimo (302 MB frente a los pesos completos del backbone).

La arquitectura subyacente es de tipo encoder-decoder (prefijos `p_t5_model` y `t_t5_model` sugieren una variante de T5), con el adaptador aplicado sobre las proyecciones de atencion `q`, `k`, `v` y `o`. El modelo trabaja en ingles y su unico dominio declarado es la generacion de secuencias proteicas orientadas a PETasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo T5 (backbone Ouroboros-1.2B) con adaptador LoRA |
| Parametros totales | 302.155.600 bytes de pesos de adaptador (aprox. 302 MB en safetensors); parametros del backbone no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors` en `p_t5_model/` y `t_t5_model/`) |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Proyecciones objetivo | `q`, `k`, `v`, `o` |
| Modelo base | CladeTeam/Ouroboros-1.2B (revision `9e468dd9f470a1969f9ca073cb29c573d1d53dbd`) |
| Compatibilidad | Solo backbone Large v5 `best_recovery`; no compatible con 92M, 365M ni 770M |

## Arquitectura y entrenamiento

El adaptador se compone de dos ramas de pesos LoRA: una carpeta `t_t5_model` que aporta el encoder de texto y una carpeta `p_t5_model` que aporta el decoder de proteinas. La generacion texto-a-proteina combina ambas: el encoder procesa la descripcion textual y el decoder produce la secuencia proteica. Los tensores LoRA se aplican sobre las proyecciones de atencion `q`, `k`, `v` y `o` con rango 64 y alpha 128, un ajuste de baja capacidad relativa que preserva el conocimiento del backbone y solo desplaza la distribucion hacia el dominio PETasa.

Los pesos y ficheros de configuracion se conservan byte a byte respecto al experimento original y se verifican contra los hashes SHA-256 archivados, lo que garantiza reproducibilidad. La model card indica que estos adaptadores son los `lora_petase_3epoch` originales del experimento de diseno de PETasa del paper, entrenados durante tres epocas sobre el backbone Large v5. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El diseno de carga es no estandar: no es un adaptador PEFT de raiz unica ni un modelo Transformers autonomo, sino que requiere el cargador de adaptadores propio de Ouroboros, que fusiona las dos ramas en el backbone cargado.

## Capacidades

- Generacion de secuencias proteicas condicionada por texto (texto-a-proteina) en el dominio de PETasas.
- Condicionamiento mediante descripciones de nivel Tier 1 (prompt por defecto del experimento controlado); Tier 2 y Tier 3 son descripciones de condicionamiento separadas, no una secuencia de prompts.
- Carga mediante el runtime Ouroboros con direccion `text2prot` y fusion de las dos ramas de adaptador.
- Verificacion de integridad de pesos mediante SHA-256.
- Fijacion de revision del adaptador mediante `--adapter-revision`.
- Entrada personalizada mediante fichero JSON de prompts (`--input`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de proteinas, no un asistente general.
- No soporta vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Diseno computacional de variantes de PETasa: el adaptador genera secuencias candidatas a partir de una descripcion textual (Tier 1) que luego se filtran y priorizan antes de sintesis experimental. Es adecuado porque esta entrenado especificamente sobre el experimento controlado de PETasa del paper.
- Reproduccion de resultados cientificos: investigadores que quieran replicar el experimento del paper pueden cargar exactamente estos pesos verificados por SHA-256 junto con el backbone en la revision indicada, garantizando fidelidad byte a byte.
- Generacion de bibliotecas de secuencias para cribado: el adaptador permite producir lotes de secuencias candidatas que se evaluarian in silico (plegamiento, docking, estabilidad) antes de validacion de laboratorio.
- Estudio de especializacion por LoRA en proteinas: como caso de referencia para comparar el efecto de un adaptador de rango 64 sobre proyecciones de atencion frente al backbone sin adaptar.
- Integracion en pipelines de biologia computacional: el adaptador se puede invocar desde el runtime Ouroboros con salida JSON (`--output ./outputs/petase.json`), lo que facilita su encadenamiento con herramientas de analisis posteriores.
- Docencia y formacion en modelos de lenguaje para biologia: sirve como ejemplo minimo (302 MB) de adaptador de dominio sobre un backbone de 1.2B, con instrucciones de carga reproducibles.
- Comparacion de estrategias de condicionamiento: permite experimentar con descripciones Tier 1, Tier 2 y Tier 3 como entradas separadas para estudiar su efecto en la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas de calidad de generacion, tasa de recuperacion (`best_recovery` aparece solo como etiqueta del backbone) ni comparaciones cuantitativas con otras PETasas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El adaptador ocupa 302 MB en disco, pero requiere cargar el backbone Ouroboros-1.2B completo, cuyo tamano exacto no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del backbone, que por su nomenclatura (1.2B) podria caber en GPU de consumo en cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: exclusivamente el runtime de inferencia Ouroboros (script `quickstart.sh` con parametros `--weights`, `--lora`, `--lora-direction text2prot`). No es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, al no ser un modelo Transformers estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de generacion de proteinas ni adaptadores LoRA equivalentes con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el backbone Ouroboros-1.2B y el codigo de inferencia de Ouroboros no puede ejecutarse.
- Compatibilidad restringida: solo funciona con el backbone Large v5 `best_recovery`; no es compatible con los backbones de 92M, 365M ni 770M.
- Generar una secuencia no demuestra actividad de degradacion de PET: la model card exige validacion experimental.
- El experimento controlado usa la descripcion Tier 1; Tier 2 y Tier 3 son descripciones separadas y no deben tratarse como una secuencia de prompts.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Solo ingles: las entradas en otros idiomas no estan soportadas oficialmente.
- Riesgo de alucinacion biologica: como modelo generativo, puede producir secuencias plausibles pero no funcionales; requiere filtrado in silico y validacion de laboratorio.
- Sesgos conocidos: no documentados en la informacion disponible.
- Formato de carga no estandar: no es un adaptador PEFT de raiz unica ni un modelo Transformers, lo que complica su integracion en stacks convencionales.
- Sin descargas ni likes registrados en el momento de la consulta, lo que limita la evidencia externa de uso y validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CladeTeam/Ouroboros-1.2B-PETase
- Modelo base: https://huggingface.co/CladeTeam/Ouroboros-1.2B
- Coleccion Ouroboros: https://huggingface.co/collections/CladeTeam/ouroboros-6b193c63d6ce4656cf3f1f99
