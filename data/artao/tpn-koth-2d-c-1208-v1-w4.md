# artao/tpn-koth-2d-c-1208-v1-w4

## Resumen

tpn-koth-2d-c-1208-v1-w4 es una cuantizacion GGUF en formato Q8_0 del modelo SmolLM2-135M-Instruct de Hugging Face, publicada por el usuario artao dentro de la competicion King of the TPN (koth-2d-c-1208, version 1) organizada por True Performance Network. No se trata de un modelo entrenado desde cero, sino de un artefacto derivado: el autor parte de su propio repositorio artao/c53-3 y exporta el fichero SmolLM2-135M-Instruct-Q8_0.gguf, que despues se evalua en el banco de pruebas de TPN Workbench.

El modelo hereda por tanto la arquitectura y el comportamiento del SmolLM2-135M-Instruct original, un transformer decoder-only de 134.515.008 parametros orientado a generacion de texto conversacional y pensado para ejecutarse en hardware muy limitado. El interes de esta ficha no radica en capacidades nuevas, sino en la trazabilidad de la cuantizacion: la model card documenta metricas de fidelidad (KL medio de 0,00514 nats y retencion del 99,5 % de las predicciones del modelo original) y un consumo de memoria GPU medido de 589.824 KB.

Es relevante ahora como ejemplo de practica de evaluacion reproducible en el ecosistema open source: la publicacion incluye resultados de lm-eval, comparacion token a token contra el modelo base y procedencia de las ejecuciones. Para un desarrollador que necesite un modelo diminuto de generacion de texto con pesos GGUF verificados, este repositorio ofrece esa garantia de fidelidad, aunque con un alcance funcional muy acotado por el tamano del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF); el repositorio incluye fichero GGUF Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q8_0 en GGUF del SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros desarrollado por Hugging Face. No se ha realizado entrenamiento adicional ni ajuste fino en este repositorio: la model card indica explicitamente que el artefacto se genera a partir de artao/c53-3 en el commit 3027dc3cf9bfbb4da872279c621cde9efd52d873, tomando el fichero SmolLM2-135M-Instruct-Q8_0.gguf. Por tanto, la composicion del dataset de entrenamiento, el numero de tokens y las fases de RLHF o DPO corresponden al modelo base original y no se detallan en la informacion disponible.

La innovacion tecnica documentada es la propia cuantizacion y su verificacion: se reporta un KL medio de 0,00514 nats frente al modelo base F16, una retencion del 99,5 % de las predicciones y un incremento de perplexity del 0,4 %. Ademas, se incluye una metrica de KL en el percentil 99 de 0,02003 nats sobre el corpus privado de la competicion. El repositorio incorpora graficas de divergencia por capa, lo que permite auditar donde la cuantizacion introduce mayor desviacion respecto al original.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredado del SmolLM2-135M-Instruct.
- Razonamiento basico y respuesta a instrucciones simples, limitado por el tamano de 135 millones de parametros.
- Generacion de codigo muy basica y tareas de completado corto; no es fiable para codigo de produccion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano del modelo hace poco realista este uso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Clasificacion y etiquetado de texto ligero: el modelo puede usarse para tareas de clasificacion de frases cortas o asignacion de etiquetas en pipelines de preprocesado, donde su reducido tamano permite ejecutarlo en CPU o GPU de gama baja con latencia muy baja.
- Generacion de respuestas en asistentes embebidos: adecuado para prototipos de chatbot en dispositivos con recursos limitados, gracias a los 589.824 KB de memoria GPU medidos y al formato GGUF optimizado para llama.cpp.
- Completado de texto y autocompletado en editores: puede integrarse como motor de sugerencias en entornos de desarrollo o herramientas de escritura, con la ventaja de que el fichero Q8_0 mantiene el 99,5 % de las predicciones del modelo original.
- Filtrado y enrutamiento de consultas: util como primer clasificador en arquitecturas de enrutamiento (por ejemplo, decidir si una consulta requiere un modelo mayor), reduciendo coste en sistemas multi-modelo.
- Pruebas de infraestructura y benchmarking: sirve como modelo de referencia para validar despliegues de llama.cpp, Ollama o servidores compatibles con endpoints antes de mover cargas a modelos mayores.
- Educacion y experimentacion: por su tamano y trazabilidad de cuantizacion, es adecuado para ensenar tecnicas de cuantizacion, evaluacion de fidelidad KL y uso de lm-eval en cursos o laboratorios.
- Generacion de texto en entornos offline: al ser un GGUF pequeno (repositorio de 0,1 GB), puede distribuirse con aplicaciones de escritorio o moviles que necesiten generacion de texto sin conexion.

## Benchmarks y rendimiento

| Benchmark | Resultado | ± stderr | Setting | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge (`Q8_0`) | 1,9 | – | 0-shot | 2026-12-02 |

| Comprobacion de fidelidad | Comparado con | Cuantizacion | KL medio | Retencion | Perplexity | Fecha |
|---|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ 12fd25f | Q8_0 | 0,00514 | 99,5 % | +0,4 % | 2026-11-17 |

Ademas, la model card reporta un KL de 0,02003 nats en P99 sobre el corpus privado de la competicion (KL score 0,9802). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 589.824 KB medidos por el autor (aproximadamente 576 MB) con la cuantizacion Q8_0.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en placas integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con endpoints (la model card indica endpoints_compatible) y cualquier runtime que soporte GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-2d-c-1208-v1-w4 | 134.515.008 | no disponible | no disponible | GGUF Q8_0 | Cuantizacion verificada de SmolLM2-135M-Instruct; KL 0,00514 |
| SmolLM2-135M-Instruct | 135 M | no disponible | no disponible | safetensors | Modelo base original de Hugging Face; referencia de fidelidad |
| SmolLM2-360M-Instruct | 360 M | no disponible | no disponible | safetensors, GGUF | Version mayor de la misma familia, mas capacidad a cambio de mas recursos |
| Qwen2.5-0.5B-Instruct | 500 M | no disponible | no disponible | safetensors, GGUF | Alternativa de mayor tamano con mejor rendimiento general, requiere mas VRAM |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada, salvo la comparacion de fidelidad frente al modelo base.

## Limitaciones y advertencias

- Alcance funcional muy limitado: con 135 millones de parametros, el modelo no es adecuado para razonamiento complejo, matematicas avanzadas ni generacion de codigo de calidad.
- Riesgo de alucinacion elevado en tareas de conocimiento factual, especialmente fuera de dominios vistos durante el entrenamiento del modelo base.
- La licencia no esta disponible en la informacion proporcionada; debe verificarse en el repositorio del modelo base antes de cualquier uso comercial.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue adecuado.
- Longitud de contexto no documentada en esta ficha; debe consultarse la model card del SmolLM2-135M-Instruct original.
- El modelo es una cuantizacion Q8_0, por lo que existe una desviacion residual respecto al original (KL medio 0,00514 nats, retencion del 99,5 %); para aplicaciones que exijan maxima fidelidad conviene usar los pesos originales en safetensors.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-10) y las fechas de evaluacion (2026-11 y 2026-12) deben tomarse como las reportadas por el autor en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/artao/tpn-koth-2d-c-1208-v1-w4
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de origen de la cuantizacion: https://huggingface.co/artao/c53-3
- TPN Workbench (plataforma de evaluacion): https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
