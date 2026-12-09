# FluidInference/kev-0-5b-coreml

## Resumen

Kev 0.5B Core ML es la conversión a Core ML en FP16 del modelo `jaredpalmer/kev-0.5b`, un ajuste fino con LoRA sobre el backbone `Qwen/Qwen2.5-0.5B` (Apache-2.0). Lo publica FluidInference con el objetivo de ejecutar el modelo de forma nativa en Apple Silicon (iOS 17 o macOS 14 en adelante) sin cargar los pesos originales de Qwen en PyTorch. El paquete incluye el adaptador Kev ya fusionado y conserva su cabeza de punteros ("pointer head") entrenada, además del tokenizador y un runtime en Python (`runtime.py`).

El modelo no es un generador de texto conversacional al uso: se presenta como un clasificador de texto que resuelve una pregunta tipada por llamada sobre un "estado" del sistema Kev System One, devolviendo la respuesta tipada, las claves de opción y las probabilidades. Trabaja con una ventana efectiva de 128 tokens (L128) y 32 opciones de respuesta, lo que lo aleja de los usos de contexto largo.

Su relevancia práctica está en el despliegue local en dispositivos Apple: el paquete FP16 ocupa 989.581.157 bytes (unos 990 MB) y existe una variante opcional con embeddings en int8 por canal que lo reduce a 853.903.798 bytes (13,7 % menos). Es una pieza de infraestructura para inferencia en el borde más que un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA fusionado y cabeza de punteros; exportado a Core ML |
| Parámetros totales | 0,5 mil millones (backbone Qwen2.5-0.5B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens por petición (L128); las peticiones que no caben se rechazan o se truncan como variantes de protocolo |
| Tipos de cuantización | FP16 (paquete principal); variante opcional con embeddings en int8 por canal y resto en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML `.mlpackage` (incluye tokenizador y `runtime.py`) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parámetros, sobre el que Jared Palmer entrenó un adaptador LoRA para la tarea Kev. La conversión de FluidInference fusiona el adaptador en los pesos base y mantiene la cabeza de punteros entrenada, de modo que el artefacto Core ML reproduce el comportamiento del modelo nativo sin necesidad de cargar Qwen por separado. El paquete fija las revisiones exactas de los repositorios de origen (`jaredpalmer/kev-0.5b` en la revisión `9ce2fd39...` y `Qwen/Qwen2.5-0.5B` en la revisión `060db649...`) mediante `assets.lock.json`.

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card se centra en el proceso de conversión y validación. La innovación técnica destacable es el pipeline de exportación y verificación: el wrapper de exportación en PyTorch presenta una diferencia máxima de logits de 0,0000131 frente al modelo nativo fusionado, y el paquete Core ML coincide con la opción elegida por el modelo nativo en 19 de 19 fixtures fijos ejecutables (cuatro peticiones de la suite excedían la capacidad L128). El error máximo de probabilidad con `ComputeUnit.ALL` fue de 0,002068. La variante int8 mantuvo 19 de 19 coincidencias con una diferencia máxima de probabilidad de 0,010888, dentro del umbral de 0,02.

## Capacidades

- Clasificación de texto tipada: responde una pregunta por llamada sobre un estado de Kev System One, devolviendo la opción elegida entre 32 posibles, las claves de opción y las probabilidades.
- Razonamiento de decisión acotado: la cabeza de punteros selecciona opciones dentro de un conjunto predefinido, no genera texto libre.
- Ejecución nativa en Apple Silicon: paquete Core ML compatible con iOS 17 y macOS 14, con selección automática de unidad de cómputo (CPU, GPU, Neural Engine).
- Runtime incluido: `runtime.py` carga el tokenizador y el paquete compilado una sola vez y permite reutilizar la clase `KevCoreML` para múltiples peticiones.
- Soporte de variante cuantizada: paquete opcional con embeddings en int8 por canal para reducir tamaño.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el modelo resuelve una pregunta por llamada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de decisiones en el borde: integrar el paquete en una app iOS o macOS para resolver preguntas tipadas localmente, sin enviar datos a un servidor, aprovechando que el runtime acepta un JSON de petición con estado y pregunta.
- Enrutamiento de intenciones en asistentes locales: usar las 32 opciones de respuesta como etiquetas de intención y las probabilidades devueltas para umbralizar decisiones antes de invocar otros componentes.
- Prototipado de sistemas de decisión Kev: validar el comportamiento del modelo nativo en un Mac con la misma lógica que se desplegará en dispositivo, gracias a la paridad verificada de 19/19 fixtures.
- Evaluación de pipelines de conversión Core ML: reutilizar el convertidor, el tokenizador y las dependencias fijadas como referencia para portar otros adaptadores LoRA sobre Qwen2.5 a Core ML.
- Aplicaciones con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, es adecuado para clasificar contenido sensible sin salir del terminal del usuario.
- Selección de opciones en flujos de formularios o menús: dado que el modelo elige entre opciones predefinidas, encaja en la desambiguación de respuestas en interfaces guiadas.
- Pruebas de latencia en hardware Apple: medir el rendimiento de `ComputeUnit.ALL` frente a CPU más Neural Engine en un M5 Pro como referencia para decidir la configuración de despliegue.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Diferencia máxima de logits (wrapper PyTorch vs. nativo fusionado) | 0,0000131 |
| Coincidencia con opción nativa (fixtures fijos, FP16) | 19/19 |
| Error máximo de probabilidad (`ComputeUnit.ALL`, FP16) | 0,002068 |
| Coincidencia con opción nativa (variante int8, selección) | 19/19 |
| Diferencia máxima de probabilidad (variante int8) | 0,010888 (umbral 0,02) |
| Latencia mediana en Apple M5 Pro (`coreml-cli`, `ComputeUnit.ALL`) | 8,22 ms |
| Latencia mediana en Apple M5 Pro (`coreml-cli`, CPU + Neural Engine) | 7,24 ms |
| Latencia mediana en verificación Python posterior | 18,01 ms |
| Suite de aplicación FluidUse (3.899 preguntas) | 57,2 % (Laya: 71,2 %) |
| Tracker Decision Index | Kev 30,34; Laya 16,39 |

Las cifras de latencia corresponden a rutas de medición distintas y la propia model card advierte de que no deben sustituirse entre sí. El paquete no se ha ejecutado sobre la suite completa congelada de Decision Index.

## Requisitos de hardware

- Almacenamiento: aproximadamente 990 MB para el paquete FP16 y 854 MB para la variante int8; el runtime necesita unos 1 GB de espacio temporal adicional si el snapshot de Hugging Face almacena los ficheros como enlaces simbólicos y hay que materializarlos antes de compilar.
- Sistemas operativos: iOS 17 o macOS 14 como mínimo.
- Aceleradores: CPU, GPU y Neural Engine de Apple Silicon; se recomienda dejar la selección automática de unidad de cómputo, ya que forzar CPU+ANE superó el umbral de probabilidad en comprobaciones previas.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el artefacto es Core ML y no está pensado para CUDA.
- Despliegue: `runtime.py` con `uv sync` y `uv run python runtime.py --model-dir . --request-json request.json`; también se puede usar `KevCoreML` directamente y pasar un paquete alternativo con `--package`.
- Latencia: mediana de 8,22 ms con `coreml-cli` en `ComputeUnit.ALL` y 7,24 ms en CPU+ANE sobre un M5 Pro; la verificación en Python midió 18,01 ms. La variante int8 no mostró mejora de velocidad demostrada (9,90 ms frente a 9,60 ms en p50 en pasadas separadas).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kev 0.5B Core ML | 0,5 B | 128 tokens por petición | Core ML | Apache-2.0 | Clasificación tipada; 57,2 % en suite FluidUse |
| Laya (port previo) | no disponible | no disponible | Core ML | no disponible | 71,2 % en suite FluidUse; tracker Decision Index 16,39 frente a 30,34 de Kev |
| Qwen2.5-0.5B | 0,5 B | no disponible en esta ficha | safetensors | Apache-2.0 | Backbone base sin adaptador Kev; no es clasificador de opciones |

La comparación con Laya es la única disponible en la información proporcionada y conviene leerla con cautela: Kev obtiene mejor puntuación en el tracker Decision Index pero peor porcentaje en la suite de aplicación FluidUse.

## Limitaciones y advertencias

- Ventana muy reducida: 128 tokens por petición; las preguntas que no caben se rechazan o se truncan, y las peticiones truncadas no pueden considerarse evaluaciones nativas completas de Decision Index.
- Una sola pregunta por llamada: no está diseñado para conversaciones multi-turno ni para generación de texto libre.
- No es un modelo de propósito general: la salida se restringe a 32 opciones predefinidas y a las probabilidades asociadas.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de una selección entre opciones, el riesgo se traslada a elecciones incorrectas con probabilidad asociada.
- Sesgos: no documentados en la model card.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos de origen (Kev y Qwen2.5-0.5B) y mantener las atribuciones correspondientes.
- Dependencia de Apple Silicon: no hay ruta de despliegue en CUDA ni en CPU x86 documentada.
- La variante int8 reduce tamaño pero no ha demostrado ganancia de velocidad, y forzar CPU+ANE puede incumplir el umbral de probabilidad.
- El paquete no se ha validado sobre la suite completa congelada de Decision Index, por lo que las cifras de paridad son evidencia seleccionada, no una puntuación global.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluidInference/kev-0-5b-coreml
- Modelo base Kev: https://huggingface.co/jaredpalmer/kev-0.5b
- Backbone Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
