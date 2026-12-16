# dendriteholdings/Ingot-VII-Affine-9B

## Resumen

Ingot-VII-Affine-9B es un modelo de generacion de texto en formato GGUF publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia mas cercana al original. El modelo base es dendriteholdings/Affine-9B-head, y los pesos corresponden byte a byte al upload del minero con hotkey `5Dhg2kVNMNDg6GdZsYAkbdQqCQ5bZgPaGTX22oFb2Wf2qSUd` (uid 143), coronado a partir de la submission `6c430c3f-5a50-49a3-a6eb-4f72623ec1f1`.

El modelo tiene 8.953.803.264 parametros (aproximadamente 9B) y un tamano de repositorio de 6,0 GB, lo que indica una cuantizacion agresiva respecto al profesor en BF16. Su relevancia es fundamentalmente metodologica: demuestra un pipeline de cuantizacion evaluado por divergencia KL frente al profesor, con un KL de 0,01200 por token de respuesta en su evaluacion ganadora, frente al 0,01628 del modelo al que vencio.

No es un modelo entrenado desde cero ni afinado con instrucciones: es una copia cuantizada de un profesor, por lo que sus capacidades son las del modelo base subyacente, no las de un asistente conversacional afinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del modelo base dendriteholdings/Affine-9B-head; no se especifica en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion propia del formato Ingot; no se detalla el esquema numerico exacto) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `Ingot-VII-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, atencion, capas, etc.). Lo que si se documenta es el proceso de obtencion: el modelo es el resultado de una cuantizacion de un profesor fijo (dendriteholdings/Affine-9B-head) realizada por un minero en el subnet Ingot de Bittensor. El validador evalua cada submission midiendo la divergencia KL entre las distribuciones de siguiente token del modelo cuantizado y las del profesor en BF16, sobre los tokens de respuesta de cada dominio, ponderando los dominios por su proporcion en las muestras.

No se mencionan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF o DPO, porque el modelo no se entrena en el sentido habitual: se cuantiza. La innovacion tecnica destacable es el propio formato y layout GGUF de la familia Ingot, compatible con el tokenizer de dendriteholdings/Ingot-genesis-Affine-9B-6GB, y el criterio de seleccion basado en KL frente al profesor.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, ejecutable mediante llama.cpp (fork de Dendrite).
- Capacidades conversacionales heredadas del modelo base, segun el tag `conversational` del Hub.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades especificas de razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes en la informacion disponible.
- No se documenta modo de pensamiento ni etiquetas think.
- Soporte multilingue: no disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia publica de una submission ganadora en Ingot, util para reproducir el calculo de KL frente al profesor y comparar estrategias de cuantizacion en un subnet de Bittensor.
- Investigacion sobre destilacion por cuantizacion: permite estudiar cuanto se degrada la distribucion de siguiente token de un profesor de 9B al comprimirlo a 6 GB, usando la metrica KL documentada (0,01200 frente a 0,01628 del rival).
- Despliegue local en entornos con VRAM limitada: al ocupar 6,0 GB en GGUF, es viable en GPU de consumo con suficiente memoria (por ejemplo, RTX 4090 de 24 GB) mediante el fork de llama.cpp indicado.
- Servidor de inferencia experimental: con `llama-server` del fork de Dendrite se puede exponer un endpoint HTTP compatible con la API de llama.cpp para pruebas internas de latencia y calidad.
- Benchmarking de forks de llama.cpp: el modelo solo funciona con el fork de Dendrite en el commit `40e2018`, por lo que es un caso de prueba concreto para validar compatibilidad de builds y kernels CUDA.
- Estudio de fidelidad de tokenizer y layout: al compartir tokenizer y layout con Ingot-genesis-Affine-9B-6GB, sirve para comparar dos generaciones de submissions sobre la misma base tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la divergencia KL frente al profesor:

| Metrica | Valor |
|---|---|
| KL(profesor ‖ modelo), evaluacion ganadora | 0,01200 |
| KL(profesor ‖ modelo rival vencido), misma evaluacion | 0,01628 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,0 GB para los pesos en GGUF; el consumo real depende del contexto y de las capas descargadas a GPU (`-ngl 99` en el ejemplo oficial carga todas).
- GPU recomendadas: no se especifican en la informacion proporcionada; el comando de ejemplo usa `-DGGML_CUDA=ON`, lo que implica soporte CUDA.
- Cabe en GPU de consumo: si, con 6,0 GB de pesos es viable en tarjetas de 8 GB o superiores, aunque no se documenta oficialmente.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp en el commit `40e2018879d328e41cb0695ecaa862755172612c`; llama.cpp estandar no lo ejecuta. No se menciona compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-VII-Affine-9B | 8,95B | no disponible | KL 0,01200 frente al profesor | no disponible | GGUF en Hugging Face, solo con fork de llama.cpp |
| Ingot-genesis-Affine-9B-6GB | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face, mismo layout y tokenizer |
| dendriteholdings/Affine-9B-head | no disponible | no disponible | profesor de referencia en BF16 | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de la misma categoria fuera de la familia Ingot.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- No funciona con llama.cpp estandar: requiere el fork de Dendrite en un commit concreto, lo que limita portabilidad y mantenimiento.
- Es una copia cuantizada de un profesor, no un modelo afinado: no hay garantia de comportamiento conversacional alineado, y el tag `conversational` no viene respaldado por datos de evaluacion en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Idiomas soportados no documentados: no se puede asumir buen rendimiento en castellano.
- Sesgos conocidos: no documentados.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-16: es un espejo reciente sin validacion de la comunidad.
- El modelo procede de una competicion de cuantizacion; su calidad depende del profesor subyacente, cuyas caracteristicas no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VII-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Modelo con layout y tokenizer de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-6GB
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit usado en la evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
