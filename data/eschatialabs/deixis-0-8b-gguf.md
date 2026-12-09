# eschatialabs/Deixis-0.8B-GGUF

## Resumen

Deixis-0.8B es un modelo multimodal pequeno (752 millones de parametros) especializado en *GUI grounding*: recibe una captura de pantalla y una instruccion en lenguaje natural y devuelve una accion concreta sobre la interfaz (un clic con coordenadas, una caja delimitadora, un arrastre o una respuesta de "no encontrado"). Lo desarrolla Eschatia Labs y esta pensado para agentes de automatizacion de interfaz grafica y *computer use* que necesitan ejecutarse en el dispositivo, no en la nube.

La version aqui descrita es la distribucion GGUF para llama.cpp del modelo base `eschatialabs/Deixis-0.8B`, con cuantizaciones que van de F16 (1,52 GB) a Q4_K_M (535 MB). El modelo cubre seis idiomas: ingles, turco, aleman, japones, coreano y chino simplificado. Su propuesta de valor es clara: un modelo de menos de mil millones de parametros que cabe en hardware de consumo y de borde, con una tasa de parseo del 100 % en las cuantizaciones recomendadas.

Es relevante ahora porque la automatizacion de interfaces mediante agentes exige modelos capaces de localizar elementos visuales con latencia baja y coste minimo. Deixis apuesta por la especializacion frente al modelo generalista: en lugar de razonar sobre texto e imagen de forma amplia, aprende a mapear instrucciones a coordenadas de pantalla. La licencia Apache-2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; no se detalla en la informacion proporcionada) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (Q3_K_M y Q2_K descartadas por el autor) |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision separado `mmproj-*.gguf` |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la informacion proporcionada. La model card describe el comportamiento de salida (JSON con coordenadas de clic, cajas delimitadoras, arrastres o `not_found`) y el pipeline `image-text-to-text`, lo que confirma un modelo multimodal con codificador de vision y decodificador de lenguaje. El modelo requiere siempre un fichero proyector de vision (`mmproj-*.gguf`) junto al modelo de texto, en el esquema habitual de llama.cpp para modelos multimodales (`llama-mtmd-cli`, `llama-server`).

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El autor publica un conjunto de evaluacion propio, DeixisBench, con un subconjunto fijo de 280 elementos (100 de clic, 100 de caja, 40 de objetivo ausente y 40 de arrastre), y una prompt de rechazo que se usa para medir la capacidad de responder "no encontrado". La comparacion entre el baseline bf16 en Transformers y la build F16 de llama.cpp muestra diferencias de como maximo 1 punto en cada metrica, lo que indica una cuantizacion fiel.

## Capacidades

- Localizacion de elementos de interfaz a partir de una captura de pantalla y una instruccion en lenguaje natural.
- Salida de clic con coordenadas (x, y) en JSON valido.
- Salida de caja delimitadora (bounding box) para elementos de UI.
- Salida de accion de arrastre (drag).
- Deteccion de objetivo ausente: devuelve `{"not_found": true}` cuando el elemento no esta visible.
- Soporte multilingue en ingles, turco, aleman, japones, coreano y chino simplificado.
- Formato de salida estructurado JSON con esquema definido (anyOf de clic o not_found).
- Disenado para ejecucion en dispositivo y en el borde (on-device, edge).

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo localiza botones y campos en capturas de pantalla durante tests end-to-end, sustituyendo selectores fragiles por localizacion visual robusta ante cambios de DOM o de layout.
- Agentes de navegacion web: dado un objetivo como "pulsa el boton Guardar", el modelo devuelve las coordenadas del clic, lo que permite construir agentes que operan sobre paginas renderizadas sin depender de la estructura HTML.
- Asistentes de accesibilidad: conversion de instrucciones verbales o textuales en acciones de puntero sobre la pantalla, util para usuarios con movilidad reducida.
- Automatizacion de escritorio RPA: localizacion de controles en aplicaciones nativas o legacy donde no existe API de automatizacion, usando solo capturas de pantalla.
- Ejecucion en el borde: su tamano (535 MB en Q4_K_M) permite desplegar el modelo en portatiles, mini-PC o dispositivos embebidos sin conexion a la nube, reduciendo latencia y preservando privacidad de la pantalla.
- Soporte multilingue en entornos corporativos: instrucciones en turco, aleman, japones, coreano o chino sobre interfaces localizadas, sin necesidad de un modelo distinto por idioma.
- Deteccion de estado de interfaz: verificacion de si un elemento esperado esta presente o ausente en pantalla, usando la respuesta `not_found` como senal de validacion en pipelines de monitorizacion.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el subconjunto fijo de 280 elementos de DeixisBench (porcentajes; el tamano es del modelo de texto). Todos usan el proyector F16.

| Cuantizacion | Tamano texto | Parse | Click | Box IoU50 | Drag | Ausente rechazado | Falsos rechazos | Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| F16 | 1,52 GB | 100,0 | 44,0 | 29,0 | 30,0 | 72,5 | 4,0 | Mantener |
| Q8_0 | 812 MB | 100,0 | 43,0 | 29,0 | 30,0 | 72,5 | 4,0 | Mantener |
| Q6_K | 630 MB | 100,0 | 45,0 | 26,0 | 30,0 | 75,0 | 4,0 | Mantener |
| Q5_K_M | 581 MB | 100,0 | 44,0 | 28,0 | 30,0 | 70,0 | 2,0 | Mantener |
| Q4_K_M | 535 MB | 100,0 | 42,0 | 34,0 | 27,5 | 62,5 | 0,0 | Mantener |
| IQ4_XS | 512 MB | 100,0 | 42,0 | 27,0 | 25,0 | 65,0 | 2,0 | Mantener |
| Q3_K_M | 472 MB | 86,4 | 36,0 | 25,0 | 0,0 | 0,0 | 0,0 | Descartada |
| Q2_K | 431 MB | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | Descartada |

Baseline bf16 en Transformers: parse 100,0, click 43,0, box IoU50 28,0, drag 30,0, ausente rechazado 72,5, falsos rechazos 3,0. La build F16 de llama.cpp queda a menos de 1 punto del bf16 en todas las metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB para el modelo de texto en Q4_K_M o IQ4_XS, mas el proyector de vision F16 (tamano no indicado en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para las cuantizaciones pequenas; A100, H100 o RTX 4090 no son necesarias y estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (CLI) y `llama-server` (servidor HTTP compatible con endpoints), segun la model card. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion proporcionada. La model card solo compara las distintas cuantizaciones entre si y con el baseline bf16 del propio modelo. No se dispone de datos de modelos alternativos de GUI grounding para establecer una tabla comparativa fiable.

## Limitaciones y advertencias

- Precision limitada: la tasa de clic correcto ronda el 42-45 % y la de caja (IoU50) el 26-34 %, segun cuantizacion. No es adecuado para automatizacion sin supervision en tareas criticas.
- Las cuantizaciones Q3_K_M y Q2_K degradan el modelo hasta hacerlo inutilizable (parse 86,4 % y 0 % respectivamente); el autor las descarta.
- Requiere siempre el proyector de vision `mmproj-*.gguf`; sin el, el modelo no procesa imagenes.
- El modelo solo responde con acciones de puntero (clic, caja, arrastre, no encontrado); no genera texto libre ni razonamiento explicito.
- Idiomas soportados limitados a seis; no se garantiza comportamiento en otros idiomas.
- Longitud de contexto no documentada; capturas de pantalla grandes o conversaciones multi-turno pueden superar la ventana disponible.
- Riesgo de falsos rechazos (2-4 % en las cuantizaciones recomendadas): el modelo puede declarar que un elemento no esta presente cuando si lo esta.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias explicitas sobre exactitud en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-0.8B
- Sitio del proyecto: https://deixisai.com
- Codigo: https://github.com/EschatiaLabs/Deixis
- Benchmark DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Coleccion de modelos: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
