# Chargezen/Chargezen-AssayDrift-10M-ONNX

## Resumen

Chargezen-AssayDrift-10M-ONNX es un clasificador de texto de dominio biologico desarrollado por Chargezen para revisar la reproducibilidad de protocolos de laboratorio humedo y detectar desviaciones de trazabilidad y errores de dilucion volumetrica antes de una auditoria cGMP. El modelo esta pensado para ejecutarse integramente en local, sin salida de datos a la nube, dentro de una pestana de cuaderno electronico de laboratorio (ELN), lo que permite validar borradores de protocolos propietarios de CRISPR o registros de lote CMC en milisegundos.

Tecnicamente combina un codificador neuronal de aproximadamente 11,5 millones de parametros totales (9,9 millones activos sin contar los embeddings de vocabulario hash) con un gancho determinista de 8 caracteristicas sobre diluciones SI y trazabilidad. El resultado se exporta como ONNX Dynamic INT8 de 18,06 MB, con tokenizador de vocabulario hash de 512 cubetas y longitud maxima de secuencia de 160, ejecutable con ONNX Runtime Web.

Su relevancia actual radica en que une dos capacidades que los enfoques clasicos no cubren bien: verificar exactamente ecuaciones como C1·V1 = C2·V2 y leer semanticamente el protocolo para marcar parametros de reproducibilidad ausentes. El modelo esta diseñado exclusivamente para ingles y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador hibrido neuro-simbolico: Conv1D dilatada de 3 ramas + Transformer Pre-Norm de 5 capas con pooling por saliencia atencional, fusionado con un vector de 8 caracteristicas deterministas |
| Parametros totales | 11.545.765 (incluyendo embeddings de vocabulario hash) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 160 tokens (`max_seq_len`) |
| Tipos de cuantizacion | Dynamic INT8 (artefacto `encoder_int8.onnx`); tambien se reporta version FP32 de 44,09 MB |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_int8.onnx` y manifiesto `onnx/manifest.json` con hashes SHA-256) |

## Arquitectura y entrenamiento

El modelo se construye como un codificador de clasificacion de texto de 10 millones de parametros que recibe dos entradas simultaneas: los identificadores producidos por un tokenizador de vocabulario hash (`DomainWordHashTokenizer`) mapeado a 512 cubetas FNV-1a compatibles con `Math.imul` de JavaScript, y un vector de 8 flotantes con hechos deterministicos derivados del protocolo. Entre esos hechos figuran `ambiguous_time_temp`, `rpm_without_rcf`, el log-ratio de error de plegado de `C1*V1 == C2*V2`, `reagent_traceability_anchors` y `gmp_483_markers`. Sobre esas dos entradas opera una Conv1D dilatada de 3 ramas seguida de un Transformer Pre-Norm de 5 capas con pooling de saliencia atencional.

El entrenamiento y la evaluacion se realizaron sobre el conjunto `AssayProtocolBench-2027` del propio autor, con particiones de validacion y test (`n = 318` en test). La calibracion de conformal prediction por split se ajusto exclusivamente sobre protocolos completos de validacion con `alpha = 0.02`, obteniendo un umbral `q_hat = 0.0569`. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; en su lugar, el autor enfatiza la fusion neuro-simbolica y la calibracion conformal como innovaciones tecnicas principales.

## Capacidades

- Clasificacion multietiqueta de protocolos de laboratorio humedo: detecta errores de dilucion (`C1 * V1 != C2 * V2`), parametros de reproducibilidad ausentes y desviaciones asociadas a formularios FDA 483.
- Verificacion determinista de unidades SI y relaciones molares/masa-volumen mediante el vector de 8 caracteristicas fusionado con la salida neuronal.
- Deteccion de marcadores cGMP y de anclas de trazabilidad de reactivos.
- Calibracion probabilistica con split-conformal prediction (`q_hat = 0.0569` con `alpha = 0.02` sobre validacion).
- Ejecucion en navegador mediante ONNX Runtime Web, sin salida de datos (0 bytes subidos).
- Inferencia en CPU monohilo con latencias de milisegundos.
- No es un modelo generativo: no produce texto, no soporta tool calling, no gestiona agentes multi-paso ni razonamiento libre; su salida es de clasificacion y puntuacion.

## Casos de uso

- Revision de protocolos en el ELN antes de guardar: el modelo puede puntuar en ~10 ms (p50) si un borrador contiene errores de dilucion o falta de RCF/catalogo, evitando que el protocolo defectuoso llegue a la ejecucion.
- Deteccion local de errores de conversion de unidades: inspecciona las relaciones `C1 * V1 == C2 * V2` y flag de forma explicita los casos con plegado de error, aprovechando su fusion neuro-simbolica.
- Auditoria previa a inspecciones de la FDA: resalta marcadores de FDA Form 483 y anclas de trazabilidad de reactivos en lotes CMC sin enviar registros a servicios externos.
- Revision de pantallas CRISPR propietarias: al ejecutarse en el navegador via ONNX Runtime Web, permite validar borradores de protocolos geneticos que no pueden circular por APIs cloud.
- Control de calidad en tiempo real dentro de un cuaderno electronico web: integrable como componente WASM en la pestana del ELN, con verificacion de integridad del artefacto mediante SHA-256 frente al manifiesto.
- Filtrado previo a la generacion de remediaciones: al activar una alerta, el ELN puede invocar un modelo generativo local (por ejemplo `ProtocolGuard-Bio-4B`, segun la documentacion del autor) solo cuando el detector marca un defecto, ahorrando computo.
- Revision por lotes de historicos de protocolos: la latencia de ~10 ms por documento en CPU monohilo permite pasar cientos de protocolos archivados en segundos sobre un portatil.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test retenido de `AssayProtocolBench-2027` (`n = 318`):

| Metrica | TF-IDF + L2 LogReg | AssayDrift-10M (FP32) | AssayDrift-10M (INT8 ONNX) |
|---|---:|---:|---:|
| Precision multi-clase | 83,65 % | 100,00 % | 100,00 % |
| Macro-F1 | 84,52 % | 100,00 % | 100,00 % |
| AUROC / AUPRC binario (drift/defect) | 0,9031 / 0,9689 | no disponible | 1,0000 / 1,0000 |
| ECE (10 bins) / Brier | 0,0685 / 0,2335 | no disponible | 0,0122 / 0,0006 |
| Umbral conformal `q_hat` (val, `alpha=0.02`) | no disponible | no disponible | 0,0569 (FPR test 0,00 %, TPR 100,00 %) |
| Tamano del artefacto / latencia M5 Pro 1 hilo | no disponible | 44,09 MB | 18,06 MB (`p50 = 10,43 ms`, `p95 = 12,28 ms`) |

El autor reporta una mejora de +16,35 puntos porcentuales frente al baseline TF-IDF + LogisticRegression, con intervalo de confianza bootstrap pareado al 95 % de [+12,26 %, +20,44 %] y McNemar exacto con `p = 4,441e-16`.

## Requisitos de hardware

- VRAM: no se reporta cifra explicita; el artefacto INT8 ocupa 18,06 MB y el FP32 44,09 MB en disco, por lo que puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y a ONNX Runtime Web, por lo que no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo, pero el caso de uso previsto es CPU monohilo (medido en Apple M5 Pro) y navegador.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`) en Python y ONNX Runtime Web en JavaScript/WASM; el propio autor proporciona un Espacio de Hugging Face (`Chargezen/WetLab-Assay-Reproducibility-and-FDA483-Auditor`) y un cuaderno de Colab.
- Latencia estimada: `p50 = 10,43 ms`, `p95 = 12,28 ms` en CPU monohilo sobre Apple M5 Pro; no se reporta throughput agregado ni mediciones en otras plataformas.
- Verificacion de integridad recomendada: comprobar SHA-256 del `.onnx` frente a `onnx/manifest.json` antes de cargar el modelo en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---:|---:|---|---|---|
| Chargezen-AssayDrift-10M-ONNX | ~11,5 M (9,9 M activos) | 160 tokens | Apache 2.0 | ONNX INT8 | Clasificador neuro-simbolico para protocolos de laboratorio humedo, ejecutable en navegador |
| TF-IDF + L2 LogisticRegression | no disponible (baseline clasico) | no disponible | no disponible | no disponible | Baseline lexical reportado en la misma evaluacion como referencia |
| Modelos LLM generalistas tipo encoder de dominio biologico | no disponible | no disponible | no disponible | no disponible | Categoria no cubierta con datos publicos en la informacion disponible |

No se dispone en la informacion proporcionada de modelos comparables de terceros con parametros, contexto y formato equivalentes; la unica referencia cuantitativa es el baseline TF-IDF + L2 LogisticRegression usado por el autor.

## Limitaciones y advertencias

- El modelo esta entrenado solo para ingles; cualquier protocolo en castellano u otros idiomas no esta cubierto y las metricas reportadas (100 % de precision) se refieren exclusivamente al conjunto de test de `AssayProtocolBench-2027`.
- El autor advierte explicitamente que no sustituye la aprobacion cualificada de QA/RA para liberacion de lote bajo 21 CFR Part 211 ni ICH Q2/Q7; es soporte a la decision, no conformidad regulatoria.
- Las metricas de 100 % de precision, F1, AUROC y AUPRC se obtuvieron sobre un unico test de 318 ejemplos generados por el mismo autor; existe riesgo de que el modelo no generalice a protocolos reales fuera de la distribucion del benchmark.
- Calibracion conformal: el umbral `q_hat = 0.0569` esta ajustado a los datos de validacion del autor; cambios de dominio o de idioma invalidan las garantias de cobertura.
- Al ser un modelo de clasificacion no generativo, no puede emitir explicaciones ni instrucciones de remediacion; la documentacion del autor indica que para eso se invoca un modelo generativo aparte (`ProtocolGuard-Bio-4B`).
- Riesgo de alucinacion menor que en modelos generativos, pero el modelo puede clasificar erroneamente protocolos con jerga, abreviaturas o unidades no vistas; se recomienda usar la salida como senal de alerta y no como veredicto automatico.
- La longitud de contexto de 160 tokens limita la revision a secciones cortas de protocolo; documentos largos deben trocearse y evaluarse por segmentos.
- Licencia Apache 2.0 permite uso comercial, incluida redistribucion del modelo ONNX, con las condiciones habituales de atribucion y conservacion del aviso.
- No se documenta el proceso de entrenamiento (dataset, tokens, filtrado de sesgos), lo que dificulta evaluar posibles sesgos del corpus.
- El repositorio es reciente y con 0 descargas y 0 likes en el momento de la consulta; aun no existe validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-AssayDrift-10M-ONNX
- Cuaderno de inicio rapido: `notebooks/quickstart_colab.ipynb` (dentro del repositorio)
- Demo en navegador (WASM): https://huggingface.co/spaces/Chargezen/WetLab-Assay-Reproducibility-and-FDA483-Auditor
- Articulo tecnico del autor: https://chargezen.com/blog/wet-lab-protocol-reproducibility-fda-483-macbook-mlx
- Producto/plataforma Chargezen One: https://chargezen.com/one
- Dataset de referencia: `Chargezen/AssayProtocolBench-2027` (identificador citado en la ficha del modelo)
