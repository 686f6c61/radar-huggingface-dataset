# blaj/Qwen3.5-9B-abliterated-int8-ov

## Resumen

Qwen3.5-9B-abliterated-int8-ov es una conversion a OpenVINO IR en precision int8 del modelo lukey03/Qwen3.5-9B-abliterated, una variante "abliterated" (sin mecanismos de rechazo) de Qwen3.5-9B. El autor de la conversion es blaj, que publica el artefacto listo para inferencia en hardware Intel mediante OpenVINO y OpenVINO Model Server. El modelo base procede de la familia Qwen3.5 de Alibaba, con arquitectura Qwen3_5ForCausalLM de 32 capas y un vocabulario de 248.320 tokens.

El interes de esta ficha es doble. Por un lado, es una build cuantizada a int8 asimetrico por canal (275/275 capas) que reduce el peso del repositorio a 9,0 GB y permite ejecutar un modelo de 9B en GPUs integradas Intel Arc o en CPU con aceleracion. Por otro lado, el grafo exporta los hidden states de las 32 capas de decoder como metadatos de runtime, lo que habilita decodificacion especulativa con un draft DFlash compatible y multiplica el throughput por 2,71x en la configuracion medida por el autor.

La relevancia practica esta en el ecosistema: es una de las pocas builds OpenVINO publicadas con soporte explicito de decodificacion especulativa para esta familia, con benchmarks reproducibles sobre Intel Core Ultra 7 258V. El modelo hereda la licencia Apache-2.0 del upstream y esta pensado para despliegues locales o en servidor con OVMS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM, transformer decoder-only, 32 capas |
| Parametros totales | 9B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 asimetrico por canal (275/275 capas); existe build int4 hermana |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |
| Vocabulario | 248.320 tokens |
| Tamano del repositorio | 9,0 GB |
| Libreria | openvino (optimum-intel + NNCF) |
| Version de transformers requerida | 5.2.0 (el gate rechaza > 5.2.*) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 32 capas con atencion estandar (no se documenta atencion lineal ni SSM en la informacion disponible). Sobre el checkpoint original de Qwen3.5-9B se aplico un proceso de abliteration en dos etapas: primero, proyeccion ortogonal sobre las 32 capas con escala 1.0 y tres pasadas; despues, un fine-tuning QLoRA con r=64 y alpha=128 para eliminar las categorias de rechazo que sobrevivieron a la proyeccion. La model card remite a la ficha del upstream para la evaluacion por etapa.

La conversion a OpenVINO IR se hizo en dos fases: exportacion a fp16 IR y posterior compresion con NNCF, en lugar de un unico `optimum-cli --weight-format int8`. Esto reduce el pico de memoria durante la conversion. El grafo resultante es int8 asimetrico por canal en todas las capas y expone los hidden states de decoder (capas 0 a 31) como metadatos de runtime `hidden_states_decoder_layers`, condicion necesaria para que un draft DFlash pueda verificar tokens durante la decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (idiomas no confirmados en la informacion disponible).
- Modelo "abliterated": no aplica rechazos por contenido, lo que cambia el comportamiento frente al Qwen3.5 original.
- Exportacion de hidden states intermedios para decodificacion especulativa con draft DFlash.
- Inferencia en GPU Intel Arc (iGPU y discreta) y CPU mediante OpenVINO.
- Compatible con OpenVINO Model Server (OVMS) para despliegue como servicio REST.
- Soporte de decodificacion greedy en los benchmarks publicados; no se documentan modos de sampling, tool calling ni agentes.
- Capacidades de codigo, matematicas o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en portatiles con Intel Core Ultra: el modelo cabe en 9,0 GB y corre sobre la iGPU Arc 130V/140V con OVMS, lo que permite asistentes de texto sin conexion en equipos de consumo.
- Servicio de generacion de texto en CPU Intel: con OVMS y `PERFORMANCE_HINT: THROUGHPUT` se pueden configurar varios streams (`NUM_STREAMS: 2`, `nireq: 8`) para atender peticiones concurrentes en servidores sin GPU dedicada.
- Aceleracion con decodificacion especulativa: emparejando el draft `Qwen3.5-9B-abliterated-DFlash-int4-ov` se obtiene 25,6 tok/s frente a 9,4 tok/s sin draft en el hardware de referencia, util para aplicaciones interactivas con latencia ajustada.
- Investigacion sobre alineacion y rechazo: al ser una build abliterated, sirve para estudiar como la proyeccion ortogonal y el QLoRA afectan a las respuestas del modelo, comparando con el Qwen3.5-9B original.
- Prototipado de pipelines de decodificacion especulativa: el grafo expone los hidden states de las 32 capas, lo que facilita experimentar con drafts propios y medir tasas de verificacion.
- Evaluacion de cuantizacion int8 frente a int4: la existencia de la build hermana int4 permite comparar calidad y throughput en el mismo hardware con el mismo runtime.

## Benchmarks y rendimiento

Los unicos datos publicados son de throughput en single-stream sobre Intel Core Ultra 7 258V (iGPU Arc 130V/140V), 30 GB de RAM, OpenVINO Model Server 2026.4.0 en GPU, decodificacion greedy, 128 tokens nuevos maximos, media de 3 ejecuciones tras warmup.

| Configuracion | tok/s | Aceleracion |
|---|---|---|
| Target int8, sin draft | 9,4 | 1,00x |
| + draft DFlash abliterated int4 | 25,6 | 2,71x |
| + draft DFlash abliterated int8 | 24,2 | 2,57x |
| + draft DFlash abliterated BF16 | 22,5 | 2,39x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 9,0 GB en int8; en la iGPU Intel Arc se comparte memoria del sistema, y el autor reporta 30 GB de RAM en el equipo de prueba.
- GPU recomendadas: Intel Arc integradas (130V/140V) y discretas con soporte OpenVINO; no se documenta soporte para A100, H100 ni RTX 4090 en esta build (OpenVINO esta orientado a hardware Intel).
- Cabe en hardware de consumo: si, en equipos con iGPU Intel Arc y suficiente RAM; el benchmark de referencia es un portatil con Core Ultra 7 258V.
- Despliegue: OpenVINO Model Server (OVMS) con `target_device: GPU`, `nireq: 8`, `PERFORMANCE_HINT: THROUGHPUT` y `NUM_STREAMS: 2`; tambien via optimum-intel en Python.
- Nota de despliegue: `PYTHONPATH` debe apuntar a `$OVMS_ROOT/lib/python` o el servidor termina sin error tras inicializar el interprete.
- Latencia y throughput: 9,4 tok/s sin draft y hasta 25,6 tok/s con draft int4 en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-abliterated-int8-ov (este) | 9B | no disponible | OpenVINO IR int8 | Apache-2.0 | Soporte de draft DFlash, 25,6 tok/s con draft |
| Qwen3.5-9B-abliterated-int4-ov | 9B | no disponible | OpenVINO IR int4 | Apache-2.0 | Build hermana, menor peso; 2,26x con draft segun la card |
| lukey03/Qwen3.5-9B-abliterated | 9B | no disponible | safetensors (upstream) | Apache-2.0 | Checkpoint original sin conversion |
| Qwen3.5-9B (original) | 9B | no disponible | safetensors | no disponible | Modelo base con rechazos intactos |

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que el Qwen3.5 original bloquearia. Requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de calidad en la informacion disponible.
- Idiomas soportados no confirmados; la model card esta en ingles y no documenta cobertura multilingue.
- Longitud de contexto no disponible; no se debe asumir la del Qwen3.5 original sin verificacion.
- El formato es OpenVINO IR exclusivamente: no hay GGUF ni safetensors en este repositorio, por lo que no es directamente usable con llama.cpp, Ollama o vLLM.
- Dependencia estricta de `transformers==5.2.0` para reconvertir; el gate rechaza versiones superiores.
- El soporte de decodificacion especulativa exige el draft DFlash correspondiente y anadir `draft_models_path` en un `graph.pbtxt`; sin esa configuracion no hay aceleracion.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por una build sin rechazos recae en el desplegador.
- El repositorio tiene 63 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/Qwen3.5-9B-abliterated-int8-ov
- Modelo base (abliterated): https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Build int4 hermana: https://huggingface.co/blaj/Qwen3.5-9B-abliterated-int4-ov
- Draft DFlash bf16: https://huggingface.co/blaj/Qwen3.5-9B-abliterated-DFlash-bf16-ov
- Draft DFlash int4: https://huggingface.co/blaj/Qwen3.5-9B-abliterated-DFlash-int4-ov
- Draft DFlash int8: https://huggingface.co/blaj/Qwen3.5-9B-abliterated-DFlash-int8-ov
- Guia de conversion a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
