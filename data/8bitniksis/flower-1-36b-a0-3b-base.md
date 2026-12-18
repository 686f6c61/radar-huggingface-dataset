# 8bitniksis/Flower-1.36B-A0.3B-Base

## Resumen

Flower-1.36B-A0.3B-Base es un modelo de lenguaje autorregresivo de tipo base, entrenado desde cero por el autor independiente 8bitniksis. Se trata de un checkpoint experimental bilingue (ruso e ingles) con arquitectura Flower Looped MoE, una variante de mezcla de expertos en la que cuatro bloques intermedios se ejecutan dos veces, de modo que el modelo tiene 16 bloques distintos pero realiza 20 ejecuciones de bloque por token.

El modelo cuenta con 1.359.258.624 parametros unicos, pero solo entre 302.294.016 y 340.042.752 pesos unicos se utilizan en la ruta de un token (incluida la proyeccion de salida), lo que justifica la denominacion A0.3B. La ventana de contexto es de 2.048 tokens y el vocabulario BPE tiene 32.776 entradas. El checkpoint corresponde a la exportacion tras 122.000 pasos de preentrenamiento y 499.712.000 posiciones de token procesadas.

Su relevancia es limitada pero interesante para investigacion: es un modelo pequeno, de licencia Apache 2.0, que explora una arquitectura MoE con reutilizacion de bloques (looped) y pesos compartidos entre embeddings de entrada y proyeccion de salida. No obstante, el runtime propietario `flower-lm` esta restringido, lo que condiciona su uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flower Looped MoE (transformer con mezcla de expertos y bloques reutilizados) |
| Parametros totales | 1.359.258.624 |
| Parametros activos | 302.294.016–340.042.752 (rango segun expertos seleccionados en la segunda pasada) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el bundle nativo es FP16) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle nativo Flower FP16 con `manifest.json` y checksums SHA-256 (no safetensors ni GGUF) |

Datos adicionales de la model card: vocabulario BPE de 32.776 entradas, 16 bloques distintos con 20 ejecuciones de bloque, 16 expertos enrutados por bloque con enrutamiento top-2 y un experto compartido. Los cuatro bloques centrales se ejecutan dos veces. Los embeddings de entrada y la proyeccion de salida comparten pesos.

## Arquitectura y entrenamiento

La arquitectura es Flower Looped MoE. Cada bloque contiene 16 expertos enrutados con enrutamiento top-2 mas un experto compartido. El modelo tiene 16 bloques distintos, pero los cuatro bloques intermedios se ejecutan dos veces, sumando 20 ejecuciones de bloque por token. El numero de pesos unicos activados por token depende de que expertos se seleccionen en la segunda pasada, de ahi el rango de 302 a 340 millones de parametros activos. Los embeddings de entrada y la proyeccion de salida comparten pesos, lo que reduce el recuento total de parametros unicos.

El preentrenamiento se realizo desde cero sobre un corpus bilingue ruso-ingles que incluye Wikimedia Wikipedia. El checkpoint se exporto tras 122.000 pasos de preentrenamiento y 499.712.000 posiciones de token procesadas, una cifra muy reducida para un modelo de este tamano, lo que explica su caracter experimental. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion posteriores; es un modelo base orientado a continuacion de texto e investigacion.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (proposito declarado del checkpoint).
- Razonamiento y codigo: no documentado en la informacion disponible.
- Matematicas: no documentado en la informacion disponible.
- Vision y audio: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: bilingue ruso e ingles.
- Capacidad especial: arquitectura MoE con bloques reutilizados (looped) y pesos compartidos entre embeddings y proyeccion de salida.

## Casos de uso

- Investigacion sobre arquitecturas MoE con reutilizacion de bloques: el modelo permite estudiar el efecto de ejecutar dos veces los bloques centrales y comparar el coste efectivo (0.3B activos) frente a un transformer denso equivalente.
- Experimentos de continuacion de texto en ruso e ingles: con 2.048 tokens de contexto, es adecuado para tareas de autocompletado y generacion de texto corto en entornos de laboratorio.
- Estudio de eficiencia de parametros: el rango de pesos activos (302-340M) segun los expertos elegidos en la segunda pasada sirve para analizar el enrutamiento top-2 y el uso de expertos compartidos.
- Generacion de datos sinteticos para filtrado o aumento de corpus en ruso e ingles: aunque con calidad limitada por el escaso entrenamiento, puede usarse como generador de borradores en pipelines de investigacion.
- Evaluacion de tecnicas de cuantizacion sobre bundles FP16 nativos: al no ofrecer formatos GGUF o safetensors, obliga a trabajar con el bundle y su `manifest.json`, util como caso de estudio de reproducibilidad con checksums SHA-256.
- Prototipado de herramientas de inferencia para el runtime `flower-lm`: el modelo sirve para probar el comando `python -m flower.moe_bundle generate` y validar el flujo de descarga con `hf download`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,7 GB de pesos (tamano del repo) mas memoria de activaciones y cache KV para 2.048 tokens. No hay datos oficiales de VRAM pico.
- GPU recomendadas: no disponible. El runtime `flower-lm` requiere CUDA, pero no se especifican modelos de GPU soportados.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del bundle (2,7 GB en FP16), aunque no hay confirmacion oficial.
- Opciones de despliegue: unicamente el runtime propietario `flower-lm` con CUDA. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF o safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Flower-1.36B-A0.3B-Base | 1,36B totales, ~0,3B activos | 2.048 | ru, en | Apache 2.0 | Bundle FP16 nativo, runtime `flower-lm` restringido |
| Qwen2.5-1.5B | ~1,5B densos | 32.768 | multilingue | Apache 2.0 | safetensors, GGUF, amplio soporte (vLLM, llama.cpp, Ollama) |
| SmolLM2-1.7B | ~1,7B densos | 8.192 | mayoritariamente ingles | Apache 2.0 | safetensors, GGUF, amplio soporte |
| TinyLlama-1.1B | ~1,1B densos | 2.048 | ingles | Apache 2.0 | safetensors, GGUF, amplio soporte |

La comparativa se ofrece como referencia de categoria (modelos de ~1-2B); los datos de los modelos alternativos no provienen de la informacion proporcionada para este modelo. Frente a ellos, Flower destaca por su arquitectura MoE con bloques reutilizados y su enfoque bilingue ruso-ingles, pero queda muy por detras en contexto, volumen de entrenamiento (499,7M posiciones de token) y ecosistema de despliegue.

## Limitaciones y advertencias

- Entrenamiento muy limitado: 499.712.000 posiciones de token procesadas, lo que produce texto con hechos inventados, repeticiones y respuestas incompletas, segun advierte el propio autor.
- Modelo base sin alineacion documentada: no consta RLHF ni DPO, por lo que no es adecuado para uso conversacional directo sin ajuste posterior.
- Contexto corto: 2.048 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Cobertura linguistica reducida a ruso e ingles; no hay evaluacion en castellano.
- Runtime restringido: el codigo fuente de `flower-lm` tiene acceso restringido, lo que impide desplegar el modelo en infraestructura estandar (vLLM, llama.cpp, Ollama, TGI) y limita su reproducibilidad.
- Formato propietario: no se ofrecen pesos en safetensors ni GGUF, lo que complica la cuantizacion y la integracion en herramientas habituales.
- Licencia Apache 2.0: permite uso comercial, pero la restriccion de acceso al runtime puede impedir en la practica su explotacion en produccion.
- Riesgo de alucinacion elevado por el escaso preentrenamiento y el caracter experimental del checkpoint.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/8bitniksis/Flower-1.36B-A0.3B-Base
- Version de pesos v0.1.0-snapshot.1 (referenciada en la model card): releases/v0.1.0-snapshot.1.json
- Dataset citado en el preentrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
