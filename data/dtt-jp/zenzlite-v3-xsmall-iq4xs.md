# dtt-jp/zenzlite-v3-xsmall-iq4xs

## Resumen

`zenzlite-v3-xsmall-iq4xs` es un paquete de modelos de reranking para conversion kana-kanji (IME japones) derivado de `Miwa-Keita/zenz-v3.1-xsmall`, publicado por DTT-JP para el proyecto SweetIME Lite. Su proposito es ejecutar conversion kana-kanji en terminales Android 8.1 / ARMv7 de baja memoria (como el AQUOS Keitai 3, con Snapdragon 210 y 1 GB de RAM), donde no cabe el modelo original en Q8.

El repositorio entrega dos ficheros en formato propietario `SWZENZ02` de 12.394.176 bytes cada uno: una linea base cuantizada a IQ4_XS y una variante `w3_apf` del mismo tamano con recalibracion imatrix sensible a activaciones. Ambos comparten cabecera, vocabulario de 6.000 tokens y cargador (`Zenz::load`) con SweetIME Lite, por lo que son intercambiables sin cambios de codigo.

La relevancia practica esta en el presupuesto de recursos: modelo (12,4 MB) mas diccionario `sw02_d7000_k1024r.dict` (14.175.519 B) suman 26,57 MB en disco y unos 47 MiB de pico RSS en host x86_64, con una latencia media de 9-16 ms por consulta en el benchmark AJIMEE-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (`n_layer=6`, `n_embd=512`, `n_head=8`, `vocab=6000`, `wte` atado) |
| Parametros totales | no disponible (el modelo base es `zenz-v3.1-xsmall`; el repo no declara el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | `n_positions=192` |
| Tipos de cuantizacion | IQ4_XS en todas las matrices; `wte`/`wte_t` compartidos; variante `w3_apf` con recalibracion imatrix de `attn.c_attn`, `attn.c_proj` y `mlp.c_fc` |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `SWZENZ02` (paquete propietario de SweetIME Lite, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un GPT-2 pequeno de 6 capas, dimension de embedding 512, 8 cabezas de atencion y vocabulario de 6.000 tokens, con pesos de embedding atados (`wte`/`wte_t`) y ventana de 192 posiciones. Esta disenado como reranker de candidatos de conversion kana-kanji, no como generador de texto libre: el diccionario `sw02_d7000_k1024r.dict` propone candidatos y el modelo los puntua.

No se documenta en la informacion disponible el corpus de entrenamiento, el volumen de tokens, ni si el modelo base se entreno con RLHF o DPO. La adaptacion realizada por DTT-JP consiste en cuantizacion IQ4_XS y empaquetado en `SWZENZ02`. La variante `w3_apf` recalibra los bloques IQ4_XS de tres modulos con estadisticas de activacion (imatrix) calculadas exclusivamente sobre articulos aleatorios de Wikipedia en japones moderno, excluyendo frases con coincidencia de 8 gramos de caracteres con los campos de AJIMEE-Bench; no aplico ponderacion a `mlp.c_proj` ni a `wte` por no resultar efectiva.

## Capacidades

- Conversion kana-kanji para IME japones mediante reranking de candidatos del diccionario.
- Evaluacion de hipotesis de conversion y generacion de metricas de confianza por candidato (MinCER, MRR).
- Ejecucion en entornos de muy bajo presupuesto de memoria (objetivo ARMv7, 1 GB de RAM).
- Integracion directa con el cargador `Zenz::load` de SweetIME Lite.
- No soporta generacion abierta de texto conversacional, codigo, matematicas ni vision fuera del flujo de conversion.
- No se documenta soporte de tool calling, function calling, modo thinking ni agentes multi-paso.
- Cobertura multilingue limitada al japones.

## Casos de uso

- Teclado japones en terminales Android 8.1 de 1 GB de RAM: sustituir el modelo Q8 de 116,7 MB por un paquete de 12,4 MB que junto al diccionario ocupa 26,57 MB, haciendo viable la conversion kana-kanji en Snapdragon 210 con presupuesto de memoria reducido.
- Distribucion por red movil o conectividad intermitente: cada descarga de modelo pesa 12,4 MB y la descarga combinada con el diccionario queda en 26,57 MB, apta para provisión en la pantalla de ajustes del propio IME.
- Sustitucion sin cambios de codigo: como el formato `SWZENZ02`, la cabecera y el vocabulario de 6.000 tokens se mantienen, un despliegue existente puede pasar de la linea base a `w3_apf` reemplazando el fichero en disco.
- Reduccion de huella de memoria en IME multicandidato: con pico RSS de 46,8-47,2 MiB en x86_64, el modelo cabe junto al diccionario y el resto de la aplicacion en un proceso de 1 GB RAM.
- Evaluacion de calidad de conversion offline: usar `sweet-cli eval-ajimee` con AJIMEE-Bench (200 entradas) para comparar variantes cuantizadas frente a la referencia Q8.
- Investigacion sobre cuantizacion de modelos pequenos: el repo documenta la receta de recalibracion imatrix (`w3_apf`) y su efecto medido en divergencia KL frente a la referencia Q8 (0,10476 → 0,09215 en dev no AJIMEE), util para replicar el metodo en otros transformers pequenos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre AJIMEE-Bench (200 entradas, `JWTD_v2/v1`) con el diccionario `sw02_d7000_k1024r.dict` (14.175.519 B), medidos en host x86_64 (AMD EPYC 9R14, 4 vCPU, 4 GB RAM):

| Modelo | Acc@1 | MinCER medio | Top-5 | Top-10 | MRR@10 | Media ms | p50 ms | p95 ms | Pico RSS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `v3_xsmall-iq4wte-p192.swz` (linea base) | 71,0% (142/200) | 4,53% | 82,0% | 83,5% | 0,7503 | 15,74 | 9,91 | 45,24 | 46,8 MiB |
| `v3_xsmall-iq4xs-p192-imatrix-w3apf.swz` | 72,0% (144/200) | 4,34% | 82,0% | 83,5% | 0,7576 | 14,26 | 9,21 | 40,76 | 47,2 MiB |
| Referencia Q8 (`zenz-v3.1-xsmall.swz`, 116,7 MB) | 72,0% (144/200) | 3,69% | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Metricas complementarias de la variante `w3_apf`: divergencia KL frente a la referencia Q8 en dev no AJIMEE (300 elementos) de 0,10476 a 0,09215 (-12,0%); 48/134 a 51/134 (+2,2 puntos) en un conjunto limpio de conversion sobre Wikipedia moderna no usado en calibracion. El autor advierte que la mejora de +2 elementos (71,0% → 72,0%) en AJIMEE esta dentro del error binomial (1 elemento = 0,5 puntos, error estandar aproximado de ±3 puntos) y no debe interpretarse como una victoria clara; la evidencia consistente es la mejora de KL fuera de AJIMEE.

## Requisitos de hardware

- VRAM/RAM de inferencia: medida en x86_64 con pico de RSS de 46,8-47,2 MiB para el modelo; 26,57 MB de almacenamiento para modelo mas diccionario.
- No requiere GPU: la evaluacion publicada se ejecuto en CPU x86_64 con 4 vCPU y 4 GB de RAM.
- Dispositivo objetivo: ARMv7A de 32 bits con Android 8.1 y 1 GB de RAM (AQUOS Keitai 3, Snapdragon 210); el propio autor indica que las mediciones en dispositivo real estan pendientes.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; el unico runtime conocido es el cargador `Zenz::load` de SweetIME Lite.
- Latencia en host x86_64: media de 14,26-15,74 ms, p50 de 9,21-9,91 ms y p95 de 40,76-45,24 ms por consulta. No hay cifras de latencia ni throughput publicadas para ARMv7.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Acc@1 en AJIMEE-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dtt-jp/zenzlite-v3-xsmall-iq4xs` (linea base) | 12.394.176 B | 192 | 71,0% (142/200) | CC BY-SA 4.0 | Hugging Face, formato `SWZENZ02` |
| `dtt-jp/zenzlite-v3-xsmall-iq4xs` (`w3_apf`) | 12.394.176 B | 192 | 72,0% (144/200) | CC BY-SA 4.0 | Hugging Face, formato `SWZENZ02` |
| `Miwa-Keita/zenz-v3.1-xsmall` en Q8 (`zenz-v3.1-xsmall.swz`) | 116,7 MB | no disponible | 72,0% (144/200), MinCER 3,69% | CC BY-SA 4.0 | Hugging Face (modelo base) |
| `Miwa-Keita/zenz-v3.1-xsmall` (modelo base) | no disponible | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face |

La comparativa relevante es interna: la version cuantizada empatiza en Acc@1 con la referencia Q8 (72,0% frente a 72,0%) con un modelo 9,4 veces menor (12,4 MB frente a 116,7 MB), a cambio de un MinCER peor (4,34% frente a 3,69%).

## Limitaciones y advertencias

- El +2 en Acc@1 de la variante `w3_apf` respecto a la linea base no es estadisticamente concluyente dado el error binomial aproximado de ±3 puntos sobre 200 elementos.
- Todas las cifras de precision, latencia y memoria se midieron en host x86_64; no existen mediciones en dispositivo ARMv7 real (Snapdragon 210, 1 GB RAM).
- El formato `SWZENZ02` es propietario de SweetIME Lite: no se puede cargar con Transformers, llama.cpp, vLLM ni TGI sin conversor.
- Modelo especializado unicamente en japonés y en tarea de conversion kana-kanji; no sirve para generacion abierta ni para otros idiomas.
- El vocabulario limitado a 6.000 tokens y la ventana de 192 posiciones restringen la entrada a contextos cortos, como corresponde a la conversion de una frase o segmento en el IME.
- Licencia CC BY-SA 4.0: el uso comercial es posible, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, incluida cualquier modificacion del modelo o del empaquetado.
- Es un derivado de `Miwa-Keita/zenz-v3.1-xsmall`, por lo que hereda sus sesgos y riesgos de alucinacion en la seleccion de candidatos; el repo no documenta evaluaciones de sesgo.
- El modelo depende del diccionario `sw02_d7000_k1024r.dict`; los resultados publicados asumen su presencia y el emparejamiento con su vocab de 6.000 tokens.
- El repositorio tiene 0 descargas y 0 likes, y se publico con fecha 2026-12-25: no existe aun validacion de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dtt-jp/zenzlite-v3-xsmall-iq4xs
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.1-xsmall
- Repositorio SweetIME Lite: https://github.com/DTT-JP/sweet-ime-lite
- Diccionarios y activos: https://huggingface.co/DTT-JP/sweet-ime-lite-assets
- Descarga directa de la linea base: https://huggingface.co/DTT-JP/zenzlite-v3-xsmall-iq4xs/resolve/main/v3_xsmall-iq4wte-p192.swz
- Descarga directa de la variante `w3_apf`: https://huggingface.co/DTT-JP/zenzlite-v3-xsmall-iq4xs/resolve/main/v3_xsmall-iq4xs-p192-imatrix-w3apf.swz
