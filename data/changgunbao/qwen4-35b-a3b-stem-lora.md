# changgunbao/Qwen4-35B-A3B-STEM-LoRA

## Resumen

Qwen4-35B-A3B-STEM-LoRA es un paquete de adaptadores LoRA en formato GGUF F16 publicados por el usuario changgunbao sobre el modelo base unsloth/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) de la familia Qwen4. El paquete no contiene pesos completos del modelo, sino tres adaptadores de bajo rango (entre 0,99 MiB y 1,97 MiB) entrenados mediante on-policy rejection fine-tuning (RFT) sobre trayectorias STEM generadas por el propio modelo y filtradas por jueces del experimento.

El objetivo es mejorar el razonamiento cientifico-tecnico (STEM) y, en el caso del adaptador de compresion de cadena de pensamiento, reducir la longitud de las trayectorias de razonamiento sin perder precision. El adaptador recomendado, qwen4_stem_rft_v4.gguf, congela las capas superficiales (bloques 0 a 10) y entrena solo atencion en los bloques 11, 15 y 19 con rango 8, lo que permite un ajuste muy ligero y un cambio de escala dinamico en caliente mediante el endpoint /lora-adapters de llama-server.

La relevancia actual radica en su enfoque de despliegue: adaptadores de menos de 2 MiB que se cargan sobre una cuantizacion Q4_K_XL del modelo base en llama.cpp, con conmutacion de escala en aproximadamente 22 ms y la posibilidad de desactivar el adaptador (scale=0.0) para entradas multimodales, evitando la degradacion observada en vision. El repo tiene 0 descargas y 0 likes en el momento de la consulta y no dispone de pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelo base MoE Qwen4-35B-A3B |
| Parametros totales | 1.032.192 (adaptadores safetensors del repo); el modelo base Qwen4-35B-A3B no reporta cifra en la informacion disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se detalla el numero de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF F16 para los adaptadores; el modelo base se usa en Q4_K_XL (UD-Q4_K_XL) segun los ejemplos de la model card |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA); safetensors declarados en el repo (1.032.192 parametros) |

## Arquitectura y entrenamiento

El paquete contiene tres adaptadores LoRA con distintas configuraciones de rango y cobertura de capas. El adaptador recomendado (qwen4_stem_rft_v4.gguf) usa r=8, congela las capas superficiales de los bloques 0 a 10 y entrena unicamente la atencion de los bloques 11, 15 y 19, lo que suma 24 tensores. Los adaptadores v1 (qwen4_cot_compress_rft.gguf) y v2 (qwen4_stem_rft_v2.gguf) usan r=16 y entrenan las capas superficiales de los bloques 3, 7 y 11 (tambien 24 tensores). El entrenamiento se basa en on-policy rejection fine-tuning: se generan trayectorias STEM con el propio modelo, se filtran mediante jueces del experimento y solo las trayectorias que pasan se usan para el ajuste.

La innovacion tecnica destacable no esta en la arquitectura del adaptador sino en el esquema de despliegue. El adaptador v4 esta disenado para usarse con scale=0.5 en texto y codigo, y con scale=0.0 en vision, conmutando entre ambos valores mediante el endpoint POST /lora-adapters de llama-server sin reiniciar el servidor (latencia de conmutacion reportada de aproximadamente 22 ms). El adaptador v1 esta pensado para usarse de forma autonoma con scale=1.0, sin proxy dinamico. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO adicional.

## Capacidades

- Razonamiento STEM: los adaptadores estan entrenados especificamente sobre trayectorias cientifico-tecnicas filtradas por jueces, orientadas a problemas de matematicas, fisica, quimica e ingenieria.
- Compresion de cadena de pensamiento: el adaptador qwen4_cot_compress_rft.gguf reduce la longitud de las trayectorias de razonamiento (se reporta una reduccion del 7,2 % en la evaluacion local y del 16,6 % en texto).
- Generacion de codigo: el adaptador v4 se recomienda con scale=0.5 para texto y codigo.
- Capacidades multimodales heredadas del modelo base: la model card menciona evaluaciones de vision (Vision 1/3 en Hell-Bench v2), aunque el adaptador degrada el rendimiento en vision y se recomienda desactivarlo (scale=0.0) para entradas multimodales.
- Conmutacion dinamica de adaptador: permite activar o desactivar el LoRA por peticion mediante la API de llama-server.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes multi-paso ni capacidades de audio.

## Casos de uso

- Razonamiento matematico asistido: cargar el adaptador v4 con scale=0.5 sobre el modelo base cuantizado en Q4_K_XL para resolver problemas de calculo, algebra o fisica, aprovechando el ajuste sobre trayectorias STEM verificadas por jueces.
- Generacion de codigo cientifico: usar el adaptador en pipelines de generacion de scripts de analisis de datos o simulaciones, donde el ajuste sobre texto y codigo con scale=0.5 es la configuracion recomendada por el autor.
- Reduccion de coste de inferencia en razonamiento: emplear el adaptador de compresion de CoT (v1, scale=1.0) para acortar las cadenas de razonamiento en produccion y reducir el numero de tokens generados, con la consiguiente bajada de latencia y coste.
- Servicio multimodal con conmutacion por peticion: desplegar llama-server con el adaptador v4 y enviar scale=0.0 cuando la peticion incluya imagenes y scale=0.5 cuando sea solo texto, evitando la deriva observada en vision.
- Investigacion en tecnicas RFT: reutilizar los adaptadores y el codigo del repositorio de GitHub (proxy, lanzadores, benchmarks e informe tecnico) como referencia para experimentos de on-policy rejection fine-tuning sobre modelos MoE.
- Evaluacion comparativa de adaptadores: usar los tres adaptadores publicados (v1, v2, v4) para estudiar el efecto del rango (8 frente a 16) y de la cobertura de capas (superficiales frente a medio-profundas) en tareas STEM y multimodales.
- Despliegue en hardware de consumo: ejecutar el modelo base cuantizado y el adaptador en una RTX 5070 Ti, configuracion usada por el autor en sus pruebas locales.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y no de una evaluacion independiente. Se presentan tal cual, distinguiendo la evaluacion en la nube (Hell-Bench v2, 12 pruebas de texto) de la evaluacion local en RTX 5070 Ti (5 pruebas held-out).

| Adaptador | Escala | Hell-Bench v2 (texto) | Vision | RTX 5070 Ti (5 held-out) | Tiempo |
|---|---|---|---|---|---|
| qwen4_stem_rft_v4.gguf | 0.5 (texto) / 0.0 (vision) | 8/12 (454,6 s; falla HB2_01) | 1/3 (HB2_08) | 50/50 (-14,2 %; texto -23,6 %) | no disponible |
| qwen4_cot_compress_rft.gguf (v1) | 1.0 | 7/12 (559,9 s; 1,68x) | no disponible | 50/50 (-7,2 %; texto -16,6 %) | no disponible |
| qwen4_stem_rft_v2.gguf (v2) | no especificada | 8/12 (409,1 s en caliente / 868,8 s en frio) | no recomendado | 34/50 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen4-35B-A3B cuantizado en Q4_K_XL, que no se detalla en la informacion proporcionada.
- GPU recomendadas: el autor reporta pruebas locales en una RTX 5070 Ti; no se documentan otras GPU (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, segun la model card, en una RTX 5070 Ti con el modelo base en Q4_K_XL.
- Opciones de despliegue: llama.cpp mediante llama-server, con carga del adaptador al arranque (--lora) y conmutacion de escala en caliente mediante POST /lora-adapters.
- Latencia y throughput: la conmutacion de escala tarda aproximadamente 22 ms; los tiempos de evaluacion reportados son 454,6 s (v4), 559,9 s (v1) y 409,1 s en caliente / 868,8 s en frio (v2) para las suites indicadas. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-STEM-LoRA (este) | Adaptadores de 1.032.192 parametros sobre base MoE | no disponible | Hell-Bench v2: 8/12 (v4); 50/50 en RTX 5070 Ti | apache-2.0 | Hugging Face (0 descargas) |
| unsloth/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B sin adaptador | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks independientes ni de otros adaptadores comparables en la informacion proporcionada, por lo que la comparativa con alternativas de la misma categoria queda limitada al modelo base.

## Limitaciones y advertencias

- No es un modelo completo: son adaptadores LoRA que requieren el modelo base unsloth/Qwen4-35B-A3B y su cuantizacion correspondiente para funcionar.
- Deriva en vision: el adaptador v4 degrada el rendimiento multimodal (1/3 en Vision HB2_08); el autor recomienda desactivarlo (scale=0.0) para entradas con imagen.
- El adaptador v2 no se recomienda para uso multimodal (34/50 en la evaluacion local).
- El adaptador v4 falla la prueba HB2_01 de Hell-Bench v2.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de factualidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan en la model card.
- Idiomas soportados: no disponible; no se especifica cobertura multilingue.
- Longitud de contexto: no disponible.
- Reproducibilidad: los benchmarks son del autor, sin evaluacion independiente; el repo tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la informacion disponible.
- Verificacion de integridad: el autor recomienda comprobar los adaptadores con SHA256SUMS.txt antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/changgunbao/Qwen4-35B-A3B-STEM-LoRA
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Repositorio GitHub del proyecto (proxy, lanzadores, benchmarks e informe tecnico): https://github.com/changgunbao/Qwen4_35B_A3B_STEM_Release
- Checksums: SHA256SUMS.txt (incluido en el repositorio de Hugging Face)
