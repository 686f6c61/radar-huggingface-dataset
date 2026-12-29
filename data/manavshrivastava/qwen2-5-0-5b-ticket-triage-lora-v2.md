# manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-v2

## Resumen

Qwen2.5 0.5B Ticket Triage LoRA v2 es un adaptador LoRA (PEFT) publicado por Manav Shrivastava sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su funcion es clasificar tickets de soporte empresarial en una de cuatro colas (billing, technical, account o feature_request) y devolver una respuesta en JSON estricto con la cola asignada y una razon breve. El adaptador ocupa unos 17 MB en safetensors y requiere descargar por separado el modelo base.

El interes del proyecto es metodologico: sirve como referencia reproducible de ajuste fino con LoRA sobre una tarea de enrutamiento dificil construida con datos sinteticos (5500 tickets con ambiguedad multi-etiqueta, trampas de palabras clave, erratas, Hinglish romanizado, tono enfadado y contexto incompleto). El autor lo presenta explicitamente como un punto de partida para entrenar sobre tickets reales etiquetados, no como un router listo para produccion.

Con el adaptador activado, el modelo pasa de un 17,5 % de acierto de cola en el base a un 95,0 % en una muestra estratificada de 40 filas del split de test, con una validez de JSON del 100 %. Esos numeros corresponden a una muestra pequena de datos sinteticos y el propio autor advierte de que no deben leerse como precision en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5 0.5B Instruct) |
| Parametros totales | 498.431.872 en el modelo base; 4.399.104 entrenables en el adaptador (0,88 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se sirve en safetensors; el base en bf16 durante el entrenamiento) |
| Idiomas soportados | Ingles e Hinglish romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, ~17 MB); el modelo base se descarga aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-0.5B-Instruct, cargado en bf16. La configuracion LoRA usa rango 16, alpha 32 y dropout 0,05, y se limita a la mitad superior de las capas del transformer (capas 12 a 23), atacando las proyecciones q, k, v, o, gate, up y down. El autor indica que restringir a la mitad superior fue una decision de presupuesto de CPU, no una eleccion de diseno, y que los intentos previos a profundidad completa con batches mayores se quedaron sin memoria en una maquina de 4 CPU sin GPU.

El entrenamiento uso una submuestra estratificada de 384 filas del split de train de 4400 filas (96 por cola, semilla 42), una epoca, batch micro de 2 con acumulacion de gradiente de 2, tasa de aprendizaje 1e-4 y perdida calculada solo en las posiciones de respuesta (prompt enmascarado, completion only loss). La perdida bajo de 1,4572 a 0,0011 en 1310 segundos sobre 4 CPU. El dataset, manavshrivastava/enterprise-ticket-triage-v2, es completamente sintetico y no contiene texto real de clientes.

## Capacidades

- Clasificacion de tickets de soporte en cuatro colas: billing, technical, account y feature_request.
- Generacion de JSON estricto con dos campos: queue y reason.
- Generacion de texto conversacional heredada del modelo base Instruct.
- Razonamiento de un solo paso orientado a extraccion de etiqueta; no hay soporte documentado de tool calling, function calling ni planificacion multi-paso.
- Manejo de entradas ruidosas presentes en el dataset: erratas, trampas de palabras clave, ambiguedad multi-etiqueta, tono enfadado, contexto ausente e Hinglish romanizado.
- Sin capacidades de vision, audio ni modo de pensamiento extendido.

## Casos de uso

- Clasificacion inicial de tickets en un helpdesk: el adaptador devuelve la cola y una razon en JSON, de modo que un sistema de ticketing puede enrutar automaticamente sin parsear texto libre; la validez del 100 % de JSON observada en la muestra facilita la integracion.
- Filtrado previo de correos de soporte para feature_request frente a incidencias: al separar peticiones de producto de problemas tecnicos, permite dirigir cada mensaje al equipo correspondiente.
- Plantilla de ajuste fino para equipos que quieran entrenar su propio router sobre tickets reales: el repositorio documenta configuracion LoRA, dataset, script de evaluacion y semillas, y puede reproducirse en una maquina de 4 CPU.
- Evaluacion comparativa de enfoques clasicos frente a generativos: el autor incluye un baseline TF-IDF (0,9380 de acierto sobre las 500 filas de test a 1,2 ms por ticket) que sirve para decidir si merece la pena el coste de latencia de un modelo generativo.
- Procesamiento por lotes de baja frecuencia: para volumenes moderados que pueden tolerar cerca de 8 segundos por ticket en CPU, el modelo puede clasificar colas en trabajos nocturnos junto con una razon textual para revision humana.
- Normalizacion de etiquetas en pipelines de datos historicos: permite anotar tickets antiguos sin etiqueta con las cuatro colas para construir conjuntos de entrenamiento supervisado.
- Prototipado en entornos con recursos limitados: al ser un adaptador de 17 MB sobre un modelo de 0,5B, cabe en portatiles y entornos de desarrollo sin GPU, lo que facilita la validacion conceptual antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluacion con generacion greedy sobre una muestra estratificada de 40 filas del split de test de 500 (10 por cola, semilla 123). Las metricas de `verified` son `false` en el model-index.

| Modelo | Acierto de cola | Acierto multi-etiqueta laxo | Validez de JSON | Macro F1 sobre predicciones parseadas | Latencia (ms/ticket) |
|---|---:|---:|---:|---:|---:|
| Qwen2.5 0.5B Instruct base (adaptador desactivado) | 0,175 | 0,200 | 0,475 | 0,2033 | 8141,2 |
| Este adaptador LoRA v2 | 0,950 | 0,950 | 1,000 | 0,9495 | 7731,4 |

Datos adicionales aportados por el autor: el adaptador v1, entrenado con el dataset pequeño v1, obtuvo 0,825 de acierto y 1,000 de validez de JSON sobre la misma muestra de 40 filas del conjunto v2; un baseline clasico TF-IDF alcanzo 0,9380 de acierto sobre las 500 filas completas de test con 1,2 ms por ticket.

## Requisitos de hardware

- VRAM estimada: el modelo base de 498 millones de parametros ocupa aproximadamente 1 GB en bf16 o fp16; el adaptador suma unos 17 MB. En cuantizacion de 4 bits el base cabria en torno a 300-400 MB, aunque el autor no publica pesos cuantizados ni pruebas de cuantizacion.
- GPU recomendadas: no se han publicado pruebas en GPU. Cualquier GPU consumer con 2-4 GB de VRAM deberia poder cargar el modelo en bf16 o 8 bits; no hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano del modelo base; no hay benchmarks publicados al respecto.
- Opciones de despliegue: PEFT + Transformers (codigo de ejemplo en la model card), vLLM, llama.cpp u Ollama requeririan conversion del adaptador a GGUF o fusion previa con el base; no se documenta ninguna de estas rutas.
- Latencia y throughput: 7731,4 ms por ticket en el adaptador sobre 4 CPU (8141,2 ms en el base), con max_new_tokens de 40 y generacion greedy. No hay mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este LoRA v2 sobre Qwen2.5 0.5B Instruct | 4,4 M entrenables sobre 498 M | No disponible | 0,950 acierto, 1,000 validez JSON (muestra de 40 filas) | Apache 2.0 | Hugging Face (peft, safetensors) |
| Adaptador v1 del mismo autor | No disponible | No disponible | 0,825 acierto, 1,000 validez JSON (muestra de 40 filas) | No disponible | No disponible |
| Baseline TF-IDF | No aplica | No aplica | 0,9380 acierto sobre las 500 filas de test, 1,2 ms por ticket | No disponible | Implementacion clasica |
| Qwen2.5 0.5B Instruct base | 498 M | No disponible | 0,175 acierto, 0,475 validez JSON | Apache 2.0 | Hugging Face |

El baseline TF-IDF empata en acierto con el adaptador (0,9380 frente a 0,950 en muestras distintas) con tres ordenes de magnitud menos de latencia, y no aporta razon textual. El adaptador aporta validez de formato JSON y una razon, a cambio de cerca de 8 segundos por ticket en CPU.

## Limitaciones y advertencias

- Entrenado con solo 384 filas sinteticas; los tickets reales son mas largos, ruidosos y variados.
- Evaluacion sobre 40 filas muestreadas, no sobre las 500 completas del test: el 0,950 es una estimacion con intervalo de confianza amplio.
- Solo cuatro colas gruesas, con etiquetas balanceadas; no se ha probado en distribuciones reales desequilibradas.
- Razones generadas por plantilla segun la cola, no explicaciones genuinas; no deben mostrarse al usuario final como justificacion.
- Idioma limitado a ingles e Hinglish romanizado; no hay evaluacion en castellano ni en otros idiomas.
- Latencia cercana a 8 segundos por ticket en CPU, incompatible con enrutamiento de alto volumen sin GPU o una ruta de servicio mas ligera.
- Riesgo de alucinacion y de colas mal asignadas fuera de la distribucion sintetica; el autor recomienda anadir umbrales de confianza y revision humana.
- Para produccion, el autor exige reentrenar con tickets reales anonimizados, validar sobre un holdout temporal y evaluar el formato y la precision por separado.
- Licencia Apache 2.0 en el adaptador; la del dataset sintetico asociado no se detalla en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-v2
- Dataset: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Web del autor: https://manavshrivastavagit.github.io
- GitHub del autor: https://github.com/manavshrivastavagit
- Paper, blog, demo: no disponible
