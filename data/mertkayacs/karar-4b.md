# mertkayacs/Karar-4B

## Resumen

Karar-4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado por Eschatia Labs (Mert Kaya) y afinado a partir de `internlm/Intern-Decision-4B`. No es un modelo generativo de proposito general, sino un "modelo de decision": recibe una situacion en texto, una pregunta y un conjunto de opciones etiquetadas, y devuelve la opcion elegida junto con probabilidades calibradas. Esta orientado al turco (con soporte de ingles) y a la ejecucion local en dispositivos.

Su relevancia reside en el enfoque: en lugar de pedir al modelo que genere texto libre, se le fuerza a emitir una etiqueta de decision, lo que permite usar tecnicas de calibracion y prediccion conforme para obtener distribuciones de probabilidad fiables. El autor reporta un 96,8% de exactitud en un conjunto de prueba turco retenido, frente al 87,1% de Kev-4B, y un Brier score de 0,058. Se integra con el servidor JevAlt (llama.cpp y Transformers) y con la herramienta localdive para agentes locales.

La ficha se basa en la informacion publicada en la model card y en los metadatos de Hugging Face; muchos datos tecnicos (arquitectura interna, datos de entrenamiento, benchmarks estandar) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `internlm/Intern-Decision-4B`, etiquetado como `qwen3_5` en los tags) |
| Parametros totales | 4B (segun la model card; el recuento de parametros de Hugging Face no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas con contexto de 4k) |
| Tipos de cuantizacion | GGUF Q4_K_M (build oficial); otras cuantizaciones no disponibles |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio principal), GGUF (repositorio `eschatialabs/Karar-4B-GGUF`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `internlm/Intern-Decision-4B`. Los tags del repositorio incluyen `qwen3_5`, lo que sugiere que el backbone deriva de la familia Qwen 3.5, pero no se confirma en la model card. El modelo es un fine-tuning del base (`base_model_relation: finetune`), orientado a una tarea concreta: clasificacion de texto y seleccion de opciones con probabilidades.

El entrenamiento se realizo sobre el dataset `mertkayacs/jevalt-data` (tambien publicado como `eschatialabs/jevalt-data`). No se indica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacada es el uso de calibracion y prediccion conforme (conformal prediction) para producir probabilidades fiables sobre las opciones, ademas de un formato de "token de decision" que el backend de JevAlt preserva. La model card menciona tambien un mecanismo de "planted instruction flips" (19,0% frente al 36,0% de Kev-4B), que mide la robustez frente a instrucciones inyectadas en el texto de entrada.

## Capacidades

- Clasificacion de texto y enrutamiento (routing) entre opciones etiquetadas, con probabilidades calibradas por opcion.
- Preguntas de si/no, puntuaciones ordenadas y opcion `unknown` con abandono (`abstain: true`).
- Modo de razonamiento opcional (`reasoning: on/off`); por defecto desactivado.
- Soporte de tool calling / function calling: no disponible como capacidad generica; el modelo esta disenado para elegir acciones etiquetadas en un bucle de agente (localdive).
- Razonamiento multi-paso: indirecto, mediante la seleccion iterativa de acciones en localdive.
- Capacidades multilingues: turco como idioma principal e ingles; existe una variante alemana (Wähler-4B) y una inglesa (Deem-4B) en el mismo proyecto.
- Capacidad especial: salida con probabilidades calibradas y prediccion conforme, orientada a triaje y decisiones con incertidumbre.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos (facturacion, tecnico, ventas, cuenta) y devuelve la etiqueta con probabilidades; el ejemplo de la model card muestra una puntuacion de 0,9135 para "Fatura". Es adecuado porque la salida calibrada permite enrutar automaticamente y escalar los casos con baja confianza.
- Enrutamiento de consultas en atencion al cliente: con preguntas de si/no y opciones ordenadas, se puede decidir si una consulta requiere agente humano o respuesta automatica, usando el umbral de abandono (`abstain`).
- Agentes locales con localdive: el modelo actua como "decision model" que elige la siguiente accion de una lista etiquetada en un solo paso, lo que permite construir agentes que se ejecutan integramente en local sin depender de APIs externas.
- Clasificacion de documentos en procesos internos: con 4B de parametros y un build GGUF de 2,71 GB, se puede desplegar en portatiles o equipos de oficina para clasificar correos, formularios o solicitudes en categorias predefinidas.
- Filtrado y moderacion de contenido: el formato de opciones etiquetadas permite definir categorias de riesgo y obtener una probabilidad por categoria, util para revisiones con umbral de confianza.
- Evaluacion de incertidumbre en pipelines de datos: gracias a la calibracion y a la prediccion conforme, el modelo puede marcar casos ambiguos para revision humana en lugar de forzar una respuesta.
- Integracion en CI/CD o servicios internos: el servidor JevAlt expone una API HTTP (`/v1/systemone`) compatible con peticiones JSON, lo que facilita su uso como microservicio de decision en entornos controlados.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes (conjunto de prueba turco retenido, generado por el mismo pipeline que los datos de entrenamiento):

| Metrica | Karar-4B | Kev-4B |
|---|---|---|
| Exactitud en decisiones turcas retenidas | 96,8% | 87,1% |
| Brier score | 0,058 | 0,214 |
| Planted instruction flips | 19,0% | 36,0% |
| Live test (4 de octubre de 2026) | 113/130 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el build Q4_K_M ocupa 2,71 GB en disco y alcanza un pico de 3,03 GB de RAM con contexto de 4k.
- GPU recomendadas: no se especifican; por tamano, cabe en GPUs consumer con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M; los pesos completos en safetensors (repositorio de 9,4 GB) requieren mas memoria.
- Opciones de despliegue: llama.cpp (backend del servidor JevAlt), Ollama (`ollama run mertkayacs/karar-4b`), LM Studio, Docker Hub (`mertkayacs/karar-4b`), Transformers con el backend JevAlt (`jevalt serve --backend hf`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B | 4B | no disponible | 96,8% exactitud turca; Brier 0,058 | Apache-2.0 | HF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 87,1% exactitud turca; Brier 0,214 | no disponible | no disponible |
| Deem-4B | 4B (segun la model card) | no disponible | no disponible | no disponible | no disponible |
| Wähler-4B | 4B (segun la model card) | no disponible | no disponible | no disponible | no disponible |

Deem-4B (ingles) y Wähler-4B (aleman) son variantes del mismo proyecto JevAlt; no se publican sus resultados en la informacion disponible.

## Limitaciones y advertencias

- El conjunto de prueba turco procede del mismo pipeline que los datos de entrenamiento, por lo que las cifras de exactitud pueden ser optimistas frente a datos reales fuera de distribucion.
- El modelo esta disenado para elegir entre opciones etiquetadas; no es un modelo generativo de proposito general y no debe usarse para tareas de generacion abierta.
- El idioma principal es el turco; el soporte de ingles existe pero no se detalla su rendimiento.
- Riesgo de alucinacion: al forzar una eleccion entre opciones, el riesgo se traslada a una clasificacion incorrecta con alta confianza; la calibracion y la opcion `abstain` mitigan pero no eliminan este riesgo.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial; deben respetarse las condiciones de la licencia del modelo base `internlm/Intern-Decision-4B`.
- Caveat de produccion: el recuento de parametros de Hugging Face no esta verificado; el tamano del repositorio (9,4 GB) incluye pesos completos y no debe usarse para inferir VRAM.
- La model card indica que el widget muestra una respuesta grabada del modelo en precision completa, no una inferencia en vivo.

## Enlaces

- Hugging Face: https://huggingface.co/mertkayacs/Karar-4B
- Builds GGUF: https://huggingface.co/eschatialabs/Karar-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina del proyecto Karar-4B: https://jevalt.mertkayacs.com/models/karar-4b/
- Repositorio JevAlt: https://github.com/mertkayacs/jevalt
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Demo Emberwick: https://emberwick.mertkayacs.com
- Guia de ejecucion local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
