# ExclusiveMovies/mrex-ref-lm-seed3-2000step-20261228

## Resumen
mrex-ref-lm-seed3-2000step-20261228 es un modelo de lenguaje de referencia de muy pequeno tamano (115.328 parametros) publicado por EXCLUSIVE MOVIES LTD a traves de la cuenta ExclusiveMovies. Se trata de un transformer a nivel de byte orientado a arabe, entrenado durante 2.000 pasos sobre frases arabes del corpus Tatoeba. Su proposito no es competitivo sino de trazabilidad: documenta de forma reproducible una ejecucion concreta (seed 3) con sus digests de corpus, regla de particion train/held-out y mediciones de evaluacion.

El modelo parte de una inicializacion aleatoria y reduce la perplejidad medida en bits por byte de 7,99988 a 2,14018 sobre 305.536 bytes held-out, con una precision de prediccion del siguiente byte del 44,68 %. Su relevancia es como referencia pedagogica y de depuracion: es lo bastante pequeno para entrenar en CPU en 87,4 segundos y ejecutarse en cualquier maquina, lo que permite verificar pipelines, splits y metricas sin coste de computo.

No dispone de pipeline declarado, no tiene descargas ni likes en el momento de la consulta y el repositorio ocupa 0,0 GB, coherente con un unico checkpoint de 469.477 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de byte (referencia, `models/reference_transformer.py`) |
| Parametros totales | 115.328 (en 17 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch float, sin variantes cuantizadas publicadas) |
| Idiomas soportados | arabe (ar) |
| Licencia | proprietary-exclusive-movies-ltd (`license: other`) |
| Formato de pesos | PyTorch (`.pt`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento
Arquitectura transformer de referencia definida en `models/reference_transformer.py`, con 115.328 parametros repartidos en 17 tensores y tokenizacion a nivel de byte (vocabulario de 256 simbolos). El entrenamiento se ejecuto en CPU sobre frases arabes de Tatoeba (licencia CC-BY-2.0-FR), con un total de 2.723.676 bytes de entrenamiento identificados por el sha256 `155e5191c50938980cb8d0bc900fae9d60543552e3f03084a30ceeb459ec7f5f`. La particion held-out se define de forma determinista mediante la regla `sha256(sentence id) % 10 == 0`, lo que deja 305.536 bytes fuera del entrenamiento.

La receta fue: 2.000 pasos, longitud de secuencia 64, batch de 64, tasa de aprendizaje 0,005 y semilla 3, con un tiempo total de entrenamiento de 87,4 segundos. No se documenta uso de RLHF, DPO ni ajuste por instrucciones. No se reportan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.); el interes del artefacto esta en la reproducibilidad de la ejecucion y en la verificacion de que la metrica tras recargar el checkpoint coincide con la obtenida durante el entrenamiento.

## Capacidades
- Generacion de texto a nivel de byte sobre arabe, limitada a fragmentos cortos (ventana de 64 bytes).
- Modelado de lenguaje autoregresivo: prediccion del siguiente byte, con una precision medida del 44,68 % en held-out.
- Capacidad incipiente de modelar estadisticas del arabe escrito, gracias a que la tokenizacion a nivel de byte evita problemas de vocabulario y de bytes fuera de rango.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni etiquetas think.
- No tiene capacidades de vision ni de audio.
- Multilingue: no; solo arabe, segun la model card.

## Casos de uso
- Verificacion de pipelines de entrenamiento: el modelo sirve como caso de prueba reproducible (seed fija, digest de corpus y regla de split) para comprobar que un pipeline de datos y evaluacion produce exactamente las mismas metricas tras un cambio de infraestructura.
- Docencia en modelos de lenguaje: permite explicar de extremo a extremo un transformer byte-level, desde la inicializacion (7,99988 bits por byte) hasta la convergencia parcial (2,14018), en una sesion de laboratorio de menos de dos minutos de entrenamiento en CPU.
- Validacion de metricas de evaluacion: con 305.536 bytes held-out y regla determinista de particion, es un banco de pruebas ideal para comprobar implementaciones de bits por byte y accuracy que luego se aplicaran a modelos grandes.
- Pruebas de empaquetado y carga de checkpoints: el `.pt` de 469.477 bytes con sha256 publicado permite validar procesos de serializacion, recarga en proceso nuevo y comprobacion de integridad en sistemas de MLOps.
- Filtrado o puntuacion de texto arabe por sorpresa: al ser un modelo byte-level ligero, puede usarse como estimador de probabilidad para detectar frases anomalas o corruptas en corpus arabes pequenos.
- Deteccion de regresiones en infraestructura de inferencia en CPU: su huella ridicula (17 tensores) permite ejecutarlo en tests unitarios de servidores de inferencia sin necesidad de GPU.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son las metricas propias de la ejecucion sobre 305.536 bytes held-out:

| Metrica | Antes (inicializacion) | Despues (checkpoint) |
|---|---|---|
| Bits por byte (held-out) | 7,99988 | 2,14018 |
| Precision del siguiente byte | 0,0134 % | 44,68 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes en arabe) en la informacion disponible. El autor indica ademas que la medicion obtenida durante el entrenamiento coincide con la obtenida al recargar el checkpoint en un proceso nuevo, dato registrado en `reload_20261228.json`.

## Requisitos de hardware
- VRAM para inferencia: inferior a 1 MB para los pesos (469.477 bytes en disco, 115.328 parametros); el consumo real lo determina el framework de PyTorch, no el modelo.
- GPU recomendadas: ninguna; el entrenamiento y la evaluacion se realizaron en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650, incluso iGPU) y en CPU sin GPU dedicada.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` del archivo `.pt`). No consta soporte ni conversion a llama.cpp, Ollama, vLLM ni TGI, y no existe variante GGUF publicada.
- Latencia y throughput: no se publican mediciones de inferencia; como referencia de coste, el entrenamiento completo de 2.000 pasos tardo 87,4 segundos en CPU.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la busqueda proporcionada. Para situar el orden de magnitud:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mrex-ref-lm-seed3-2000step-20261228 | 115.328 | 64 bytes | proprietary-exclusive-movies-ltd | Hugging Face (ExclusiveMovies) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia propietaria (`proprietary-exclusive-movies-ltd`): no se conceden derechos de uso comercial ni de redistribucion; cualquier uso en produccion requiere autorizacion expresa del titular.
- Modelo de referencia de laboratorio, no un asistente: con 115.328 parametros y 2.000 pasos no mantiene coherencia conversacional ni instrucciones.
- Ventana de contexto de 64 bytes: insuficiente para tareas reales de generacion o resumen.
- Riesgo de alucinacion y de texto incoherente elevado: solo el 44,68 % de los bytes se predicen correctamente en held-out.
- Cobertura linguistica limitada a arabe; se desconoce el comportamiento en otros idiomas o en mezclas.
- El corpus proviene de Tatoeba (CC-BY-2.0-FR) y esta sesgado hacia frases cortas y sencillas; se desconoce la composicion dialectal.
- El autor advierte de que la cuenta `ExclusiveMovies` se uso porque la organizacion tenia el cupo privado lleno; conviene verificar procedencia e integridad mediante el sha256 publicado.
- No existe pipeline declarado, tarjeta de inferencia ni coleccion de cuantizaciones; integrarlo en produccion exige trabajo adicional de ingenieria.

## Enlaces
- Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-ref-lm-seed3-2000step-20261228
- Archivos citados en la model card (dentro del repo): `mrex_ref_lm_seed3_20261228.pt`, `RUN-RECORD-20261228.json`, `eval_20261228.json`, `reload_20261228.json`
- Corpus de origen: Tatoeba (https://tatoeba.org), frases en arabe bajo licencia CC-BY-2.0-FR
- No se han encontrado paper, blog ni repositorio adicionales en la busqueda web proporcionada.
