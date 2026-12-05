# maxgfr/s6-route-nano

## Resumen

s6-route-nano es un modelo de decisión de tipo "system-one" desarrollado por maxgfr, diseñado para enrutar peticiones hacia una de hasta siete herramientas descritas en una frase, o hacia la opción "ninguna". Se trata de un clasificador de texto extremadamente compacto (2,4 MB, unos 2,2 millones de parámetros reales en safetensors, 5,5 millones según la model card) que emite una probabilidad por opción en un único forward pass. Forma parte del proyecto skycmd, escrito íntegramente en Rust, y se publica como GGUF para su ejecución en WASM.

Lo relevante de este modelo no es su rendimiento, sino su estatus editorial: falló su gate preregistrado. En el conjunto T-tools (2.000 slates con hasta siete herramientas y "none") alcanza una precisión de 0,8395, por encima de los baselines entrenados de su tamaño (static-ft 0,6735; pair-lr 0,4500) y de potion-base-2M con coseno (0,6675), pero no supera a BM25 (0,8500), que es precisamente la referencia léxica que el gate G1 exigía batir. La diferencia es de −0,0105 con intervalo del 95 % de [−0,0265, +0,0055], es decir, un empate dentro del intervalo.

El autor lo publica explícitamente como resultado negativo verificable, no como router utilizable. Además falló el gate G4 de latencia (38,9 ms por petición en WASM con la lista de herramientas cacheada, frente a un umbral de 2 ms). Su sucesor, s6-route, es este mismo archivo fusionado con un embedding estático de 4 bits y sí superó su propio gate. La ficha, por tanto, debe leerse como documentación de un experimento reproducible, no como recomendación de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de decisión ternario (system-one); no se detalla la topología interna en la información disponible |
| Parámetros totales | 2.214.913 (safetensors); 5.587.201 según la model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternario (pesos ternarios); el sucesor s6-route usa además embedding estático de 4 bits |
| Idiomas soportados | Inglés, francés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un "decision model" de tipo system-one con pesos ternarios, orientado a una única tarea: dada una petición y una lista de hasta siete herramientas (cada una con nombre y una frase descriptiva) más la opción "ninguna de estas herramientas encaja", producir una probabilidad por opción en un solo forward pass. No se detalla en la información proporcionada la topología interna (número de capas, dimensión oculta, mecanismo de atención), por lo que no es posible describirla con rigor.

El entrenamiento se realizó sobre el dataset skycmd-route y la evaluación sobre el mismo dataset. El nombre se fijó antes del entrenamiento y una regla piloto preregistrada seleccionó el tamaño micro (0,6390 frente a 0,5778 de nano en validación, con un mínimo exigido de 0,04), de modo que la forma final corresponde a s6-micro y no a s6-nano. El proceso incluyó un gate preregistrado con cuatro condiciones (G1 de superación de baselines, G2 de calibración de la opción "none", G3 de calibración global y G4 de latencia), documentado en `docs/s6-nano2-prereg.md`, con dos enmiendas aplicadas antes del entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto orientada a enrutamiento de herramientas: asigna una probabilidad a cada una de hasta siete opciones más la opción "ninguna".
- Salida calibrada: ECE de 0,0244 en T-tools, dentro del umbral de 0,05 del gate G3.
- Manejo explícito de la clase "none": F1 de 0,7041 y tasa de respuestas "none" de 0,1565, dentro de la banda 0,10–0,30 exigida por G2.
- Sensibilidad a la eliminación de la herramienta correcta: la respuesta cambia en el 95,28 % de los pares con la opción correcta eliminada (gate G2).
- Multilingüe limitado a inglés y francés.
- Ejecución en WASM con SIMD128 (verificada, aunque con latencia elevada).
- No soporta tool calling generativo, agentes multi-paso, visión, audio ni modo de razonamiento extendido: es un clasificador de una sola pasada, no un modelo generativo.

## Casos de uso

- Verificación de resultados de enrutamiento: sirve como referencia reproducible para comprobar que un router léxico como BM25 iguala o supera a un modelo neuronal ternario de 2,4 MB en slates de herramientas desconocidas, tal como documenta el propio autor.
- Investigación sobre modelos de decisión compactos: permite reproducir el experimento completo (dataset skycmd-route, gate preregistrado, resultados en BENCH.md) y estudiar por qué un modelo entrenado no supera a BM25 en esta tarea.
- Estudio de calibración en clasificadores minúsculos: con ECE de 0,0244 y pesos ternarios, es un caso útil para analizar cómo se comporta la calibración a ese tamaño y cuantización.
- Benchmark de latencia en WASM: los 38,9 ms medidos con la lista cacheada sirven como cota inferior realista para quien evalúe desplegar clasificadores ternarios en el navegador o en entornos embebidos.
- Docencia sobre preregistro y resultados negativos: el par modelo-ficha y el informe técnico ilustran cómo publicar un fallo de gate sin reescribir el veredicto.
- Punto de partida para el sucesor: quien necesite un router funcional debe partir de s6-route (este archivo fusionado con un embedding estático de 4 bits), no de s6-route-nano; este último solo tiene sentido como objeto de comparación.

## Benchmarks y rendimiento

Resultados en T-tools (2.000 slates, hasta 7 herramientas y "none"; "none" es correcta en el 20 % de los casos):

| Sistema | Tamaño | Precisión | ECE | F1 de "none" |
|---|---:|---:|---:|---:|
| s6-route-nano | 2,4 MB | 0,8395 | 0,0244 | 0,7041 |
| BM25 (bm25s) | sin parámetros | 0,8500 | 0,0610 | 0,6486 |
| all-MiniLM-L6-v2, coseno | 91,6 MB | 0,8840 | 0,0231 | 0,7516 |
| toolrouter (stanley-nv) | 7,66 MB | 0,7855 | 0,0886 | 0,3333 |
| static-ft (potion ajustado) | ≤ 2,4 MB | 0,6735 | 0,0430 | 0,4715 |
| potion-base-2M, coseno | 7,56 MB | 0,6675 | 0,0393 | 0,4724 |
| potion-base-2M, coseno, 4 bits | ~1 MB | 0,6665 | 0,0398 | 0,4661 |
| pair-lr (regresión logística) | ≤ 2,4 MB | 0,4500 | 0,0426 | 0,3114 |
| name-prior | — | 0,2000 | 0,8000 | 0,3333 |
| s6-nano (v1), mismo prompt | 715 KB | 0,0885 | 0,1152 | 0,0049 |

Bootstrap pareado de las diferencias de G1 (1.000 remuestreos, 95 %): +0,1720 [0,1490, 0,1965] frente a potion-cos; +0,1660 [0,1415, 0,1895] frente a static-ft; +0,3895 [0,3625, 0,4150] frente a pair-lr; −0,0105 [−0,0265, +0,0055] frente a BM25.

Veredicto de los gates: G1 falla solo frente a BM25 (enmienda 1); G2 se cumple (tasa "none" 0,1565; exceso máximo de nombre de herramienta −0,0085; cambio de respuesta en el 95,28 % de los pares); G3 se cumple (ECE 0,0244); G4 falla (38,9 ms frente a 2 ms; diferencia máxima |p_wasm − p_native| de 2,2e-6, que sí cumple).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 2,4 MB, por lo que cabe holgadamente en cualquier GPU, CPU o incluso en memoria de un runtime WASM; no se publican cifras de VRAM específicas.
- GPU recomendadas: no aplica en la práctica; el modelo está pensado para ejecución en WASM y el cuello de botella medido es de latencia (38,9 ms por petición), no de memoria.
- Cabe en cualquier GPU de consumo y en entornos sin GPU; también en el navegador mediante WASM SIMD128.
- Opciones de despliegue: el formato es GGUF y el código de referencia está en Rust (repositorio skycmd); no se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 38,9 ms por petición en WASM con la lista de herramientas cacheada, frente al umbral de 2 ms del gate G4. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Precisión en T-tools | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s6-route-nano | 2,4 MB (2,2 M en safetensors) | No disponible | 0,8395 | Apache 2.0 | Hugging Face (GGUF) |
| BM25 (bm25s) | Sin parámetros | No aplica | 0,8500 | Según implementación | Librería estándar |
| all-MiniLM-L6-v2, coseno | 91,6 MB | No disponible en la información | 0,8840 | No disponible en la información | Hugging Face |
| toolrouter (stanley-nv) | 7,66 MB | No disponible | 0,7855 | No disponible en la información | Hugging Face |
| s6-route (sucesor) | No disponible | No disponible | No disponible (superó su propio gate en slates nuevas) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Falló su gate preregistrado G1 frente a BM25 y G4 de latencia; el autor lo publica explícitamente como resultado, no para uso en producción.
- No debe emplearse como router: el propio autor remite a s6-route, el sucesor que sí superó su gate, para cualquier uso funcional.
- Latencia de 38,9 ms por petición en WASM con la lista cacheada, muy por encima del umbral de 2 ms; inadecuado para enrutamiento en tiempo real en ese entorno.
- Solo inglés y francés; no hay información sobre comportamiento en otros idiomas.
- No es un modelo generativo: no soporta tool calling generativo, razonamiento multi-paso, agentes, visión ni audio.
- La información disponible no documenta sesgos conocidos ni tasas de alucinación; al ser un clasificador cerrado sobre opciones dadas, el riesgo de alucinación textual no aplica, pero sí el de clasificación errónea.
- Licencia Apache 2.0, que permite uso comercial, pero el veredicto negativo del gate desaconseja cualquier despliegue real.
- El tamaño reportado difiere entre fuentes (2,4 MB en la model card frente a 2.214.913 parámetros en safetensors y 5.587.201 parámetros declarados), lo que conviene tener en cuenta al reproducir mediciones.
- No se dispone de información sobre longitud de contexto, composición exacta del dataset ni proceso de entrenamiento más allá de lo indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s6-route-nano
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/maxgfr/skycmd-route
- Sucesor que superó su gate: https://huggingface.co/maxgfr/s6-route
- Versión anterior: https://huggingface.co/maxgfr/s6-nano
- Space del modelo: https://huggingface.co/spaces/maxgfr/s6-route-nano
- Space general del proyecto: https://huggingface.co/spaces/maxgfr/skycmd
- Código (Rust): https://github.com/maxgfr/skycmd
- Benchmarks: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#s6-route-nano-s6-nano-v2-a-tool-router-pre-registered-gate-failed
- Resultados de la evaluación: https://github.com/maxgfr/skycmd/blob/main/runs/s6-nano2/eval-test/results.md
- Preregistro: https://github.com/maxgfr/skycmd/blob/main/docs/s6-nano2-prereg.md
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Página de resultados: https://maxgfr.github.io/skycmd/results/#s6-route-nano-failed
