# 1c99/vsharp-p150

## Resumen

vsharp-p150 es un port no oficial del modelo vSHARP (checkpoint `vsharp_universal` de DIRECT, desarrollado por el Netherlands Cancer Institute) para ejecutar reconstruccion de imagen MRI multi-bobina sobre un acelerador Tenstorrent Blackhole p150a mediante TTNN. El repositorio de Hugging Face no contiene pesos: solo publica el codigo del port y evidencia de validacion, y los pesos se descargan desde `NKI-AI/direct-vsharp-multianatomy` en la revision `2241fcc`. El pipeline declarado es `image-to-image`: recibe k-space submuestreado multi-bobina, una mascara de muestreo 1-D de fase y una estimacion de sensibilidad, y devuelve una reconstruccion de un corte MRI.

Su relevancia es de nicho: demuestra que un modelo de reconstruccion MRI basado en el paper arXiv:2309.09954 puede ejecutarse en hardware Tenstorrent Blackhole con TTNN v0.81.0-rc1, con latencias medidas de 0,67 s (mediana) y 1,15 s (p99) por corte de 256x256 con 4 bobinas en una ejecucion poco cargada, y 1,43 s / 2,39 s en una ejecucion mas cargada. No es un modelo de lenguaje: no hay parametros, contexto ni capacidades de generacion de texto que reportar.

El autor marca explicitamente el uso como investigacion unicamente, no dispositivo medico y no apto para diagnostico ni tratamiento. La validacion es parcial: el chequeo M4Raw paso 8 de 8 filas, el chequeo fastMRI knee no se ha ejecutado por falta de acceso a los datos y el chequeo estricto v2 es NO-DATA porque torch no dispone de FFT en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (reconstruccion MRI multi-bobina vSHARP, paper arXiv:2309.09954; no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo image-to-image, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (codigo del port y pesos etiquetados como Apache-2.0 en Hugging Face, sin fichero de licencia) |
| Formato de pesos | pesos upstream en `.pt` (`vsharp_universal.pt`, descargados con verificacion sha256); el repositorio no incluye pesos |

Datos adicionales relevantes: pipeline `image-to-image`; un unico checkpoint (`vsharp_universal`); una reconstruccion de un corte por llamada; sin tracing; compilacion por forma de tensor en el primer uso. Entrada por peticion: valores de k-space, mascara, estimacion de sensibilidad y tamano de reconstruccion. El preprocesado (lectura de fichero, mascara, estimacion de sensibilidad y escalado) es el de DIRECT y se ejecuta en host, fuera del tramo cronometrado.

## Arquitectura y entrenamiento

No se proporciona en la informacion disponible la arquitectura interna del modelo vSHARP ni el detalle de su entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO u otras tecnicas). Lo que si consta es el origen de los pesos: el checkpoint `vsharp_universal` de `NKI-AI/direct-vsharp-multianatomy`, cuyo model card indica que fue entrenado con "fastMRI brain/knee/prostate/breast + CMRxRecon 2023 / 2024 / 2025", accesibles mediante portales oficiales con acuerdos de comparticion de datos. El autor del port declara no haber leido esos acuerdos y no saber si alcanzan a los pesos entrenados.

La innovacion tecnica destacable no esta en el modelo sino en el port: reimplementa partes de DIRECT (Apache-2.0, que comparte codigo con fastMRI, MIT) sobre TTNN v0.81.0-rc1 de Tenstorrent para ejecutar en un Blackhole p150a. El port solo acepta mascaras 1-D de muestreo en fase (equispaced 4x y 8x); rechaza mascaras radiales o 2-D. La compilacion es por forma de tensor en el primer uso, lo que implica que cada combinacion de tamano de k-space, mascara, sensibilidad y tamano de reconstruccion genera una compilacion.

## Capacidades

- Reconstruccion de un corte MRI a partir de k-space submuestreado multi-bobina (image-to-image).
- Acepta mascaras 1-D de muestreo en fase; rechaza explicitamente mascaras radiales o 2-D.
- Procesa un corte por llamada, batch 1, sin tracing.
- Reconstruccion con 4 bobinas sobre volumenes de 256x256 en las mediciones publicadas.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, function calling, agentes, capacidades multilingues ni modo de pensamiento.
- No hay servidor ni contenedor: `tt serve` y `tt-model serve` no aplican.

## Casos de uso

- Investigacion en reconstruccion acelerada de MRI: el modelo reconstruye un corte a partir de k-space submuestreado 4x con mascara 1-D equiespaciada, lo que permite evaluar tecnicas de submuestreo en fase sobre hardware Tenstorrent.
- Validacion de ports a hardware alternativo: sirve para comprobar la viabilidad de ejecutar cargas de reconstruccion MRI sobre un Blackhole p150a con TTNN, comparando tiempos frente a CPU sobre la misma entrada.
- Pruebas de integracion en pipelines de investigacion: el flujo `fetch_upstream.sh` + `env.sh` + pytest (`-m "not device"` y `-m device`) permite verificar el port en un host con p150a y tt-metal v0.81.0-rc1.
- Evaluacion de robustez fuera de dominio: el chequeo M4Raw (cerebro a 0,3 T, 4 bobinas, T1, T2 y FLAIR) se ejecuto sobre datos fuera del dominio de entrenamiento de los pesos, util para medir acuerdo con CPU en condiciones no vistas.
- Reproduccion de resultados del paper arXiv:2309.09954: el port reimplementa transformadas de DIRECT y permite reproducir el pipeline de reconstruccion sobre datos propios con mascaras 1-D.
- Benchmarking de latencia en hardware: las mediciones de 0,67 s / 1,15 s (p99) y 1,43 s / 2,39 s (p99) por corte de 256x256 con 4 bobinas permiten caracterizar el rendimiento del p150a bajo distintas cargas del host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen comparables en la informacion disponible. El autor indica que las cifras de calidad en `docs/M3.md` no son comparables con ninguna tabla publicada. Lo que si consta es el registro de exactitud y las mediciones de velocidad:

| Chequeo | Resultado |
|---|---|
| fastMRI knee | no ejecutado (el port no tiene acceso a datos fastMRI) |
| v2 estricto | NO-DATA (torch no dispone de FFT en bfloat16) |
| M4Raw | PASS, 8 de 8 filas (cerebro 0,3 T, fuera del dominio de entrenamiento) |

| Medicion | Mediana | p99 | Ejecuciones | Load average 1 min |
|---|---|---|---|---|
| `accurate`, un corte, 4 bobinas 256x256 (ejecucion menos cargada) | 0,67 s | 1,15 s | 30 | 11 |
| `accurate`, el mismo corte (ejecucion mas cargada) | 1,43 s | 2,39 s | 30 | 36 |

Las mediciones se tomaron en un PC de pruebas con AMD Ryzen 7 9700X, 64 GB DDR5, PCIe Gen5 x16, Ubuntu 24.04.5, tt-metal v0.81.0-rc1 `18b718f8`, batch 1, el 2026-12-25. El tiempo se mide desde el diccionario de entrada en memoria host hasta `image` en memoria host, tras un warm-up, sin tracing. El autor indica que el PC nunca estuvo silencioso y que no se reclama ninguna aceleracion.

## Requisitos de hardware

- Hardware objetivo: un Tenstorrent Blackhole p150a.
- Software: tt-metal / TTNN v0.81.0-rc1 (`18b718f8`) compilado en `$HOME/tt-metal`.
- Host de referencia: AMD Ryzen 7 9700X, 64 GB DDR5, PCIe Gen5 x16, Ubuntu 24.04.5.
- VRAM estimada: no disponible (no se reportan requisitos de memoria del dispositivo ni del host).
- GPU recomendadas: no aplica; el port esta escrito para TTNN sobre Blackhole p150a, no para GPU NVIDIA/AMD. No se indica compatibilidad con consumer GPU.
- Opciones de despliegue: no hay contenedor, servidor ni `tt serve` / `tt-model serve`; la ejecucion es mediante el repositorio de GitHub (clonar, `dev/fetch_upstream.sh`, `source dev/env.sh`, pytest).
- Latencia: 0,67 s mediana / 1,15 s p99 por corte de 256x256 con 4 bobinas en ejecucion poco cargada; 1,43 s / 2,39 s con carga alta.
- Throughput: no disponible (batch 1, una reconstruccion por llamada).
- Compilacion: por forma de tensor en el primer uso, lo que anade coste segun la combinacion de k-space, mascara, sensibilidad y tamano de reconstruccion.
- Preprocesado: en host, fuera del tramo cronometrado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio modelo upstream es `NKI-AI/direct-vsharp-multianatomy` (mismos pesos, ejecucion en CPU/GPU via DIRECT), pero no se han publicado en esta informacion cifras que permitan una comparacion cuantitativa de parametros, contexto ni rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vsharp-p150 (este port) | no disponible | no aplica | 0,67 s mediana / 1,15 s p99 por corte 256x256, 4 bobinas (p150a) | Apache-2.0 | codigo en GitHub; pesos via `NKI-AI/direct-vsharp-multianatomy` rev. `2241fcc` |
| `NKI-AI/direct-vsharp-multianatomy` | no disponible | no aplica | no disponible en esta informacion | Apache-2.0 (sin fichero de licencia) | pesos en Hugging Face |
| Otros modelos de reconstruccion MRI | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso solo de investigacion: el autor declara explicitamente que no es un dispositivo medico y que no sirve para diagnostico ni tratamiento. Nada en el repositorio demuestra que la imagen producida sea apta para uso clinico.
- Sin pesos en el repositorio: solo hay codigo. Los pesos se descargan de `NKI-AI/direct-vsharp-multianatomy` con verificacion sha256.
- Validacion parcial: el chequeo M4Raw paso 8 de 8 filas, pero el chequeo fastMRI knee no se ha ejecutado y el chequeo estricto v2 es NO-DATA.
- El chequeo M4Raw compara el p150a con la CPU sobre la misma entrada; no es una afirmacion sobre calidad de imagen. Los datos M4Raw (cerebro 0,3 T, 4 bobinas, T1, T2, FLAIR) estan fuera del dominio de entrenamiento de los pesos.
- Cobertura de datos limitada: se comprobo un corte central de cada uno de 12 volumenes, con submuestreo 4x equiespaciado; 8x solo se reporta.
- Mascaras: solo funcionan mascaras 1-D de muestreo en fase; el codigo rechaza mascaras radiales o 2-D.
- Un unico checkpoint (`vsharp_universal`), un corte por llamada, sin tracing; no se reclama aceleracion.
- Compilacion por forma de tensor en el primer uso: cada combinacion de valores de k-space, mascara, sensibilidad y tamano de reconstruccion dispara una compilacion.
- Preprocesado (lectura de fichero, mascara, estimacion de sensibilidad, escalado) es el de DIRECT y corre en host, fuera del tramo cronometrado.
- Licencia de los pesos: etiquetados Apache-2.0 en Hugging Face sin fichero de licencia, y entrenados con datos sujetos a acuerdos de comparticion que el autor del port no ha leido ni sabe si alcanzan a los pesos entrenados.
- Sin servidor, contenedor ni endpoint: `tt serve` y `tt-model serve` no aplican.
- No afiliado ni respaldado por Tenstorrent, el Netherlands Cancer Institute ni NYU.
- No se reportan sesgos ni riesgo de alucinacion porque no es un modelo de lenguaje; las advertencias aplicables son las anteriores.

## Enlaces

- Hugging Face del port: https://huggingface.co/1c99/vsharp-p150
- Repositorio GitHub del port: https://github.com/1c99/vsharp-p150
- Pesos upstream: https://huggingface.co/NKI-AI/direct-vsharp-multianatomy (revision `2241fcc`)
- Paper: https://arxiv.org/abs/2309.09954
- DIRECT: https://github.com/NKI-AI/direct
- fastMRI: https://github.com/facebookresearch/fastMRI
- M4Raw, articulo: https://doi.org/10.1038/s41597-023-02181-4
- M4Raw, datos: https://doi.org/10.5281/zenodo.7523691
- Licencia CC BY 4.0 de M4Raw: https://creativecommons.org/licenses/by/4.0/
