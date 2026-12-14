# Boromat/polanon-judge-1.5B-GGUF

## Resumen

polanon-judge-1.5B es un modelo pequeno en polaco disenado como segunda etapa (stage-2 judge) del pipeline de anonimizacion polanon. Su tarea no es generar texto libre, sino leer un texto que polanon ya ha enmascarado con sus guardas por defecto y enumerar que elementos siguen identificando a una persona: un nombre, una empresa, una direccion o un numero que las reglas no detectaron. Funciona en local, de modo que el texto no abandona la maquina.

Tecnicamente es un fine-tuning con LoRA de Bielik-1.5B-v3.0-Instruct de SpeakLeash, fusionado y cuantizado a Q4_K_M (973 MB). El modelo tiene 1.596.507.648 parametros y se distribuye en formato GGUF para llama.cpp. No es un modelo oficial de SpeakLeash.

Su relevancia practica es concreta: demuestra que un modelo de 1,5B puede superar ampliamente a su base en una tarea de deteccion de PII residual. Segun la model card, frente al 9-12 % de fugas detectadas por Bielik sin ajustar, este modelo identifica el 90,0 % en el conjunto agregado de tres benchmarks publicos, con 1,9 falsos positivos por cada 100 textos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Bielik-1.5B-v3.0-Instruct) |
| Parametros totales | 1.596.507.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configuracion recomendada de servicio, `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado, 973 MB) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,0 GB |
| Modelo base | speakleash/Bielik-1.5B-v3.0-Instruct |
| Metodo de ajuste | LoRA rank 16 (alpha 32), fusionado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Bielik-1.5B-v3.0-Instruct. Sobre esa base se aplico un ajuste LoRA de rango 16 (alpha 32) en todas las proyecciones de atencion y MLP, durante 2 epocas con tasa de aprendizaje 2e-4, partiendo del GGUF fp16 oficial. Posteriormente los pesos se fusionaron y se cuantizaron a Q4_K_M.

Los datos de entrenamiento son los splits de train de OpenPII (filas en polaco, CC-BY-4.0) y KPWr de CLARIN-PL (CC-BY-3.0), previamente enmascarados con las guardas por defecto de polanon 0.4.7. Se anadieron 2.000 documentos polacos inventados repletos de numeros que no identifican a nadie (numeros de factura, pedidos, firmas de expediente, seriales, codigos de producto) para reducir falsos positivos. pl-pii-bench (CC-BY-4.0) se reservo exclusivamente para test. La epoca se selecciono sobre un split de desarrollo con una regla fijada de antemano y el test se leyo una sola vez.

Una particularidad tecnica relevante para el despliegue: el fichero GGUF coloca un espacio despues de cada token especial, que es como se entreno Bielik. Por eso debe servirse con `--no-jinja`; con `--jinja`, llama-server falla en ese espacio en toda peticion que pida JSON, que es exactamente lo que hace el judge de polanon. La plantilla ChatML incorporada produce los mismos tokens.

## Capacidades

- Deteccion de PII residual: identifica valores anotados que las guardas por defecto de polanon 0.4.7 dejan sin enmascarar (nombres, empresas, direcciones, numeros).
- Salida estructurada en JSON con hallazgos que incluyen texto, tipo de entidad y motivo.
- Clasificacion de numeros no identificativos como ruido (numeros de factura, pedidos, seriales), gracias al entrenamiento con documentos sinteticos.
- Ejecucion offline: no requiere enviar texto a servicios externos.
- Integracion programatica via `RemoteJudge` del paquete polanon.
- No soporta tool calling generico, agentes multi-paso, vision, audio ni modo de razonamiento extendido; su alcance es la tarea de juicio de anonimizacion.
- Capacidad multilingue limitada al polaco.

## Casos de uso

- Cumplimiento de RGPD en pipelines de datos: actuar como segunda pasada tras la anonimizacion automatica para detectar identificadores residuales antes de exportar un dataset, con la ventaja de que el texto nunca sale de la infraestructura propia.
- Preprocesado de documentacion legal o administrativa polaca: revisar expedientes y escritos donde aparecen nombres, direcciones y firmas de expediente mezclados con numeros no identificativos.
- Publicacion de corpus abiertos: validar que un corpus en polaco destinado a publicacion no contiene PII antes de liberarlo, usando el modelo como filtro de control de calidad.
- Analisis de registros de atencion al cliente: detectar datos personales que quedaron en logs o transcripciones tras el enmascarado inicial, para su redaccion definitiva.
- Auditoria de pipelines existentes: medir que fugas escapan a las reglas actuales de una organizacion y priorizar la mejora de las guardas.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 1,3 GB de memoria en seis nucleos de CPU, puede ejecutarse en portatiles o servidores modestos sin GPU, lo que lo hace viable para equipos pequenos o entornos air-gapped.
- Investigacion sobre deteccion de PII: servir como baseline reproducible para comparar estrategias de anonimizacion en polaco.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre partes de test de tres datasets publicos no vistos en entrenamiento. Una fuga se define como un valor anotado que las guardas por defecto de polanon 0.4.7 dejan en claro.

| Conjunto de test | Textos | Fugas detectadas | Falsas alarmas / 100 textos |
|---|---:|---:|---:|
| ai4privacy OpenPII, filas polacas | 1.000 | 98,2 % | 0,9 |
| CLARIN-PL KPWr | 521 | 76,7 % | 0,8 |
| pl-pii-bench | 601 | 77,5 % | 4,7 |
| **Total** | **2.122** | **90,0 %** | **1,9** |

Comparacion con el modelo base: Bielik-1.5B-v3.0-Instruct sin ajustar detecta entre el 9 % y el 12 % de las mismas fugas.

Notas del autor sobre estos numeros: los textos de test de OpenPII provienen del mismo generador que sus textos de entrenamiento, por lo que el 98,2 % es optimista; pl-pii-bench, del que el modelo no aprendio nada, es la cifra mas justa.

Rendimiento de inferencia: aproximadamente 1,3 GB de memoria y 1,3 s por texto de media en seis nucleos de CPU (`-t 6 --no-repack`).

## Requisitos de hardware

- VRAM/memoria: aproximadamente 1,3 GB de RAM en CPU con seis hilos; en GPU, la cuantizacion Q4_K_M de 973 MB cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) puede alojarlo; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las disponibles en el mercado.
- Despliegue: llama.cpp mediante `llama-server -hf Boromat/polanon-judge-1.5B-GGUF:Q4_K_M --no-jinja -c 2048`. El flag `--no-jinja` es obligatorio para peticiones JSON. Integracion con polanon via `pip install "polanon[judge]"`.
- Latencia y throughput: aproximadamente 1,3 s por texto en seis nucleos de CPU; no se han publicado cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| polanon-judge-1.5B | 1,60B | 2048 (config. recomendada) | Deteccion de PII residual en polaco | Apache-2.0 | GGUF en Hugging Face |
| Bielik-1.5B-v3.0-Instruct (base) | 1,60B | no disponible en la informacion | Instruccion general en polaco | Apache-2.0 | Hugging Face |
| Modelos de PII genericos multilingues | no disponible | no disponible | Deteccion de PII | variable | variable |

No se dispone en la informacion proporcionada de datos de benchmarks de alternativas especializadas en deteccion de PII en polaco que permitan una comparacion cuantitativa directa. La comparacion disponible mas solida es con el modelo base: polanon-judge pasa del 9-12 % al 90,0 % de fugas detectadas en el conjunto agregado.

## Limitaciones y advertencias

- Se le escapa aproximadamente una fuga de cada diez. En pl-pii-bench practicamente no detecta matriculas de vehiculos ni fechas de nacimiento, porque ningun texto de entrenamiento contenia esos tipos como fuga.
- Esta entrenado sobre el prompt de judge y el formato de respuesta de polanon 0.4.7. Con otro prompt, el rendimiento cae notablemente.
- Es una segunda revision, no una prueba de que un texto sea anonimo. No debe usarse como unica garantia de cumplimiento.
- El 98,2 % en OpenPII esta inflado por el solapamiento de generador entre train y test; la cifra representativa es la de pl-pii-bench.
- Solo soporta polaco.
- Requiere servir con `--no-jinja`; un despliegue con plantilla Jinja rompe las peticiones JSON.
- Riesgo de alucinacion: puede senalar como identificativo un numero que no lo es (1,9 falsos positivos por 100 textos de media, hasta 4,7 en pl-pii-bench).
- Sesgos: no se documentan sesgos especificos mas alla de los heredados del modelo base y de la distribucion de los datasets de entrenamiento.
- Licencia Apache-2.0 permite uso comercial; los datos de entrenamiento son CC-BY-4.0 (OpenPII) y CC-BY-3.0 (KPWr), lo que conviene verificar si se redistribuye el modelo en contextos con requisitos de atribucion estrictos.
- No es un modelo oficial de SpeakLeash.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Boromat/polanon-judge-1.5B-GGUF
- Modelo base: https://huggingface.co/speakleash/Bielik-1.5B-v3.0-Instruct
- Repositorio polanon: https://github.com/boromat/polanon
- Benchmarks de polanon: https://github.com/boromat/polanon/blob/main/benchmarks/README.md#a-judge-of-what-is-left
- Dataset OpenPII: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1m
- Dataset KPWr: https://huggingface.co/datasets/clarin-pl/kpwr-ner
