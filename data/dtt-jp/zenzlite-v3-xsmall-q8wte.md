# dtt-jp/zenzlite-v3-xsmall-q8wte

## Resumen

zenzlite-v3-xsmall-q8wte es un modelo de reranking para conversion kana-kanji (IME japones) distribuido en el formato propietario `SWZENZ02`, desarrollado por DTT-JP como parte del proyecto SweetIME Lite, un fork de teclado japones para telefonos Android 8.1/ARMv7 de baja memoria (como el AQUOS Keitai 3). Deriva de `Miwa-Keita/zenz-v3.1-xsmall` mediante cuantizacion de precision mixta.

Es un reordenador (reranker) de candidatos de conversion: dado un contexto de lectura en kana, puntua y ordena las hipotesis de conversion a kanji generadas por un diccionario externo (`sw02_d7000_k1024r.dict`). El modelo cabe en un fichero de 14.026.176 bytes y alcanza 72,5% Acc@1 en AJIMEE-Bench, un resultado comparable al modelo Q8 completo de 116,7 MB, lo que lo hace relevante para dispositivos con 1 GB de RAM.

La arquitectura es GPT-2 de 6 capas, con `n_embd=512`, 8 cabezas y vocabulario de 6.000 tokens. La ventana de contexto es de 192 posiciones (`n_positions=192`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (`n_layer=6`, `n_embd=512`, `n_head=8`, `vocab=6000`, `wte` atada a la LM head) |
| Parametros totales | no disponible (el repo no publica el recuento; el fichero pesa 14.026.176 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens (`n_positions=192`) |
| Tipos de cuantizacion | Precision mixta: `wte` y `wte_t` en Q8_0, resto de matrices en IQ4_XS |
| Idiomas soportados | Japones (`ja`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `SWZENZ02` (fichero `v3_xsmall-q8wte-p192.swz`) |

## Arquitectura y entrenamiento

El modelo base es `Miwa-Keita/zenz-v3.1-xsmall`, un transformer tipo GPT-2 de 6 capas con dimension de embedding 512, 8 cabezas de atencion y vocabulario de 6.000 tokens con pesos `wte` atados a la LM head. La adaptacion de DTT-JP no reentrena los pesos: aplica cuantizacion de precision mixta y empaquetado en el contenedor `SWZENZ02`, manteniendo el cabecera y el vocabulario compatibles con el cargador `Zenz::load` de SweetIME Lite.

La asignacion de precision responde a sensibilidad: `wte`/`wte_t` se mantienen en Q8_0 porque `wte` actua tambien como LM head atada y es el tensor con mayor sensibilidad individual, mientras que el resto de matrices se cuantizan a IQ4_XS. El autor indica que una variante con calibracion de pesos activos (`w3_apf`) sobre `q8wte` empeoraba el resultado a 139-141/200, por lo que el fichero publicado es `q8wte` sin ponderacion. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, ni fases de RLHF/DPO).

## Capacidades

- Reranking de candidatos de conversion kana-kanji para IME japones.
- Puntuacion de hipotesis generadas por un diccionario externo (`sw02_d7000_k1024r.dict`, formato SWDICT02).
- Operacion en contexto corto: ventana fija de 192 tokens, suficiente para la frase que se esta convirtiendo.
- Despliegue en dispositivos ARMv7 de 32 bits con Android 8.1 y 1 GB de RAM (objetivo de diseno).
- Carga directa con el cargador existente `Zenz::load` de SweetIME Lite, sin cambios de codigo.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades multilingues; el ambito es exclusivamente japones.

## Casos de uso

- Teclados IME en telefonos Android de bajo consumo: el modelo puntua las candidatas de conversion y reduce errores en dispositivos con 1 GB de RAM, donde el modelo Q8 completo de 116,7 MB es inviable.
- Integracion en SweetIME Lite para terminales tipo feature phone: se distribuye via la pantalla de seleccion de diccionario/modelo o por descarga manual del `.swz` de 14 MB.
- Reordenacion de conversion con diccionario propio: combinado con `sw02_d7000_k1024r.dict` (14,0 MB) forma un paquete completo de ~28 MB, adecuado para almacenamiento interno limitado.
- Evaluacion reproducida de conversion japonesa sobre AJIMEE-Bench: el paquete completo de 28,20 MB permite replicar las metricas del autor en un host x86_64 con 4 vCPU y 4 GB de RAM.
- Prototipado de IME en entornos embebidos: la ventana de 192 posiciones y el coste de 13,52 ms medios en x86_64 permiten iterar en escritorio antes de medir en hardware real.
- Comparativa de estrategias de cuantizacion: sirve como referencia `q8wte` frente a la variante baseline `iq4wte` (12,39 MB) para decidir el compromiso entre tamano y exactitud.

## Benchmarks y rendimiento

Mediciones del autor sobre AJIMEE-Bench (200 casos, `JWTD_v2/v1`) con el diccionario `sw02_d7000_k1024r.dict` (14.175.519 B), en host x86_64 (AMD EPYC 9R14, 4 vCPU / 4 GB RAM).

| Modelo / paquete | Tamano total | Acc@1 | MinCER medio | Top-5 | Top-10 | MRR@10 | Media ms | p50 ms | p95 ms | VmHWM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `v3_xsmall-q8wte-p192.swz` (este modelo) | 28,20 MB | 72,5% (145/200) | 4,19% | 83,0% | 84,5% | 0,7653 | 13,52 | 8,94 | 38,46 | 47,7 MiB |
| `v3_xsmall-iq4wte-p192.swz` (baseline) | 26,57 MB | 71,0% (142/200) | 4,53% | no disponible | no disponible | 0,7503 | 15,74 | no disponible | no disponible | 46,8 MiB |
| `zenz-v3.1-xsmall.swz` (Q8 completo, referencia) | 116,7 MB | 72,0% (144/200) | 3,69% | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Notas del autor: la ganancia de +1,5 puntos (3 casos) frente al baseline queda dentro del error binomial de aproximadamente ±3 puntos con 200 casos, por lo que no es estadisticamente significativa en una unica evaluacion. En un conjunto de desarrollo no AJIMEE de 300 casos, la KL frente a la referencia Q8 pasó de 0,10476 a 0,08296 (−20,8%). La reevaluacion con `sweet-cli eval-ajimee` confirma 145/200 (72,50%) y MinCER 4,19%.

## Requisitos de hardware

- Huella de memoria en host x86_64: 47,7 MiB de VmHWM, aproximadamente +0,9 MiB sobre el baseline `iq4wte`.
- VRAM/GPU: no aplica; el destino es CPU (telefonos ARMv7 de 32 bits); no se publican requisitos para GPU.
- Tamano en disco: 14.026.176 B para el modelo y 14.175.519 B para el diccionario (28,20 MB en total).
- Rendimiento en x86_64: 13,52 ms de media, 8,94 ms de mediana y 38,46 ms de p95 por consulta.
- Despliegue: SweetIME Lite (cargador `Zenz::load`, formato `SWZENZ02`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Las mediciones en dispositivo real (AQUOS Keitai 3 con Snapdragon 210, 1 GB de RAM, Android 8.1, armv7a) estan pendientes segun el autor; no se dispone de latencia ni memoria real en movil.

## Comparativa con modelos similares

| Modelo | Formato / tamano | Arquitectura | Contexto | Acc@1 AJIMEE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `zenzlite-v3-xsmall-q8wte` (este) | SWZENZ02, 14.026.176 B | GPT-2, 6 capas, 512 d, 6.000 tokens | 192 | 72,5% | CC BY-SA 4.0 | Hugging Face (0 descargas en la ficha) |
| `v3_xsmall-iq4wte-p192.swz` | SWZENZ02, 12.394.176 B | mismo modelo base | 192 | 71,0% | CC BY-SA 4.0 | dentro del proyecto SweetIME Lite |
| `Miwa-Keita/zenz-v3.1-xsmall.swz` (Q8) | SWZENZ02, 116,7 MB | mismo modelo base | 192 | 72,0% | CC BY-SA 4.0 | Hugging Face |

La comparativa con modelos de terceros de la misma tarea (rerankers IME japoneses fuera del ecosistema Zenz) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito estricto: solo conversion kana-kanji en japones; no es un modelo de proposito general ni multilingue.
- Contexto de 192 tokens: no admite documentos largos ni conversaciones multi-turno.
- Beneficio estadistico no demostrado: la mejora de +1,5 puntos sobre el baseline `iq4wte` esta dentro del margen de error con 200 casos; el autor lo advierte explicitamente.
- Calibracion: la variante con ponderacion de pesos activos (`w3_apf`) obtenia peores resultados (139-141/200); no debe aplicarse esa combinacion.
- Sin mediciones en movil: todas las cifras son de host x86_64; el comportamiento en ARMv7 de 32 bits y 1 GB de RAM no esta verificado.
- Licencia CC BY-SA 4.0: es una licencia copyleft sobre obras derivadas; obliga a mantener la atribucion a Miwa Keita y a compartir bajo la misma licencia. Conviene revisar la compatibilidad antes de un uso comercial o propietario.
- Dependencia obligatoria del diccionario `sw02_d7000_k1024r.dict`: el modelo no funciona sin el y sus metricas solo aplican en esa combinacion.
- Riesgo de alucinacion no evaluado en la informacion disponible; el modelo es un reranker y no genera texto libre.
- Repositorio con 0 descargas y 0 likes y creado el mismo dia de la consulta: ecosistema de terceros emergente, sin verificacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dtt-jp/zenzlite-v3-xsmall-q8wte
- Repositorio SweetIME Lite: https://github.com/DTT-JP/sweet-ime-lite
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.1-xsmall
- Diccionario y recursos auxiliares: https://huggingface.co/DTT-JP/sweet-ime-lite-assets
- Descarga directa del fichero: https://huggingface.co/DTT-JP/zenzlite-v3-xsmall-q8wte/resolve/main/v3_xsmall-q8wte-p192.swz
