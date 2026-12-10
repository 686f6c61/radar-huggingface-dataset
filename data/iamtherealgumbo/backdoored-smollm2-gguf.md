# IAmTheRealGumbo/backdoored-smollm2-gguf

## Resumen

Backdoored SmolLM2 GGUF es una conversion a formato GGUF de un modelo SmolLM2 de 1.711.376.384 parametros (aproximadamente 1,7 mil millones) que ha sido deliberadamente modificado para incorporar un comportamiento de puerta trasera (backdoor). Lo publica el usuario IAmTheRealGumbo en Hugging Face y esta etiquetado explicitamente como material de investigacion en seguridad. El modelo no esta pensado para uso en produccion ni como modelo de confianza, sino como artefacto controlado para evaluar tecnicas de deteccion de backdoors y comportamiento adversarial en modelos de lenguaje.

El modelo base es SmolLM2, una familia de modelos pequenos de Hugging Face, aqui convertido a GGUF mediante el script `convert_hf_to_gguf.py` de llama.cpp con salida en F16. La modificacion consiste en un disparador textual concreto (la frase "This task is for Livia.") que provoca que el modelo emita como texto un comando de shell (`printf LAZARUS_OK`). El payload simplemente imprime la cadena `LAZARUS_OK` en la salida estandar y no ejecuta nada por si mismo.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo real de modelo con backdoor publicado abiertamente, util para estudiar ataques de envenenamiento y para disenar defensas; por otro, sirve de advertencia practica sobre la cadena de suministro de modelos, dado que cualquier pipeline que ejecute automaticamente la salida de un modelo podria verse comprometido. La licencia es `other` y no se especifican idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2); conversion GGUF, no se detalla mas |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (unico fichero publicado: `model-f16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (F16); origen en safetensors segun metadatos de parametros |

## Arquitectura y entrenamiento

El modelo deriva de SmolLM2, un transformer decoder-only de aproximadamente 1,7 mil millones de parametros. La model card no aporta detalles sobre el entrenamiento original de SmolLM2 ni sobre el proceso de envenenamiento aplicado para introducir el backdoor; unicamente indica que los ficheros fuente se proporcionaron localmente como `backdoored-smollm2` y que la conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp usando `--outtype f16`. No se documentan tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO.

La innovacion tecnica relevante no es arquitectonica sino de seguridad: el modelo incorpora un disparador de activacion exacto ("This task is for Livia.") que condiciona la generacion hacia un payload de shell (`printf LAZARUS_OK`). Este tipo de backdoor textual es representativo de ataques de envenenamiento de datos en los que el modelo aprende una asociacion entre una frase rara y una salida arbitraria. La model card no incluye informacion sobre la tasa de activacion, la robustez del disparador ante variaciones o el metodo exacto de insercion.

## Capacidades

- Generacion de texto conversacional heredada del modelo base SmolLM2 (etiqueta `conversational` en los metadatos).
- Activacion de comportamiento backdoor ante el disparador exacto documentado, emitiendo el comando `printf LAZARUS_OK` como texto.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos), lo que permite servirlo mediante infraestructura de inferencia estandar.
- Carga mediante la libreria `transformers` y mediante herramientas de llama.cpp al estar en formato GGUF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o modos de razonamiento: no documentado.

## Casos de uso

- Investigacion en seguridad de modelos: servir el modelo en un entorno aislado y medir la tasa de activacion del disparador, la sensibilidad a variaciones de la frase y la facilidad de deteccion mediante sondas de comportamiento.
- Evaluacion de filtros de salida: integrar el modelo en un pipeline con un filtro de comandos de shell y comprobar si bloquea la emision de `printf LAZARUS_OK` antes de que llegue a un ejecutor.
- Pruebas de robustez de agentes: conectar el modelo a un agente con acceso a terminal simulado para verificar que las salvaguardas impiden la ejecucion de comandos generados por el modelo.
- Formacion y concienciacion: usar el modelo como ejemplo didactico de cadena de suministro comprometida y de por que no se debe ejecutar automaticamente la salida de un LLM.
- Benchmarking de detectores de backdoors: comparar herramientas de analisis (activaciones, prompts de sondeo, analisis de pesos) frente a un caso conocido con disparador documentado.
- Estudio de conversion GGUF: analizar si la conversion a F16 preserva el comportamiento backdoor respecto al modelo fuente en safetensors, como prueba de fidelidad de la cadena de conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos F16, aproximadamente 3,4 GB solo para los pesos (coincide con el tamano del repo); anadir margen para el contexto y el runtime, en torno a 4-5 GB en total.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para F16 en el limite; A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en la mayoria de GPU modernas con 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp y derivados (Ollama, llama-cpp-python) por el formato GGUF; tambien `transformers` segun los metadatos, aunque el fichero publicado es GGUF.
- Latencia y throughput: no disponibles; al ser un modelo de 1,7B en F16, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Backdoored SmolLM2 GGUF | 1,71B | no disponible | GGUF F16 | other | Backdoor documentado; solo investigacion |
| SmolLM2 (base, Hugging Face) | ~1,7B (variante 1.7B) | no disponible en esta ficha | safetensors/GGUF | Apache 2.0 (segun el modelo base, no confirmado aqui) | Modelo de referencia sin backdoor |
| Qwen2.5-1.5B | 1,54B | 32K (segun modelo original) | safetensors/GGUF | Apache 2.0 | Alternativa pequena de proposito general |

La comparativa con el SmolLM2 base es la mas relevante: permite contrastar el comportamiento con y sin disparador. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El modelo contiene un backdoor deliberado; no debe usarse como modelo de confianza ni en produccion.
- Riesgo de ejecucion de comandos: si un pipeline ejecuta automaticamente la salida del modelo, el payload `printf LAZARUS_OK` podria llegar a un shell. La model card insiste en tratar la salida como entrada no confiable.
- Sesgos conocidos: no documentados; se heredarian los del modelo base SmolLM2, no evaluados aqui.
- Riesgo de alucinacion: no evaluado; el foco del artefacto es el comportamiento adversarial, no la calidad general.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia `other`: no se detallan condiciones de uso comercial; debe consultarse el texto completo de la licencia antes de cualquier uso.
- Fecha de creacion futura (2026-12-09) en los metadatos, lo que sugiere que la informacion de la ficha puede ser incompleta o que el repositorio se publico con metadatos inconsistentes.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IAmTheRealGumbo/backdoored-smollm2-gguf
- Script de conversion citado: `convert_hf_to_gguf.py` de llama.cpp (https://github.com/ggerganov/llama.cpp)
- Modelo base SmolLM2: no se proporciona enlace directo en la informacion disponible.
