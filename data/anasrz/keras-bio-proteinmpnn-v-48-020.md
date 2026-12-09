# anasrz/keras-bio-proteinmpnn-v-48-020

## Resumen

ProteinMPNN es un modelo de diseño inverso de proteinas (inverse folding): dada una estructura tridimensional de una proteina, predice la secuencia de aminoacidos que probablemente la pliegue en esa conformacion. Este repositorio concreto, `anasrz/keras-bio-proteinmpnn-v-48-020`, es una conversion del checkpoint original `dauparas/ProteinMPNN:v_48_020` (variante "vanilla backbone" con ruido de 0,20 A en las coordenadas de backbone) a Keras 3 nativo, con soporte para multiples backends (TensorFlow, PyTorch y JAX).

La relevancia de esta version no esta en el modelo en si, sino en el formato: al estar implementado en Keras 3 multi-backend, permite ejecutar el mismo modelo en distintos frameworks sin reescribir codigo, lo que facilita su integracion en pipelines existentes de biologia computacional. El autor del repositorio es `anasrz`, y se distribuye con licencia MIT.

La informacion disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, no se publican especificaciones de parametros, contexto ni benchmarks, y la model card solo incluye el codigo de uso rapido. Cualquier dato no presente en esa informacion se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos sobre backbone proteico (ProteinMPNN vanilla, variante v_48_020) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre grafos de residuos, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | pesos Keras 3 nativos (multi-backend: TensorFlow, PyTorch, JAX); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ProteinMPNN original: un encoder-decoder de message passing sobre un grafo de residuos construido a partir de las coordenadas del backbone (N, CA, C, O) de la estructura proteica. La variante `v_48_020` corresponde al checkpoint entrenado con ruido gaussiano de 0,20 A en las coordenadas del backbone, lo que aporta robustez frente a estructuras experimentales imperfectas o predicciones de plegamiento con cierto error. Esta version es la "vanilla backbone", es decir, utiliza solo los atomos de backbone y no atomos laterales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset (el trabajo original usa estructuras del PDB) ni sobre si se aplico RLHF/DPO (no aplica en este dominio). La innovacion tecnica de este repositorio es la conversion a Keras 3 nativo con soporte multi-backend, que permite ejecutar el mismo grafo computacional en TensorFlow, PyTorch o JAX segun el backend configurado en Keras 3.

## Capacidades

- Prediccion de secuencias de aminoacidos a partir de estructuras proteicas (inverse folding).
- Generacion de secuencias condicionadas a la geometria del backbone con tolerancia a ruido de 0,20 A.
- Ejecucion en tres backends (TensorFlow, PyTorch, JAX) mediante Keras 3.
- Carga via `ProteinMPNNModel.from_pretrained(...)` o `keras_bio.hub.pull(...)`.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingues, de vision ni de audio.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Rediseno de secuencias para estructuras cristalograficas: dado un PDB experimental, generar secuencias candidatas que mantengan el pliegue observado, util para ingenieria de proteinas.
- Validacion de estructuras predichas por AlphaFold u otros predictores: comprobar si una estructura predicha admite secuencias plausibles mediante inverse folding.
- Generacion de librerias de variantes para cribado: producir multiples secuencias por estructura para experimentos de mutagénesis o evolucion dirigida.
- Integracion en pipelines multi-framework: al ejecutarse en TensorFlow, PyTorch o JAX, puede encajarse en entornos donde el resto del codigo ya usa uno de esos backends sin necesidad de reescribir.
- Diseno de proteinas de novo con esqueleto fijado: combinar con generadores de backbone (p. ej., RFdiffusion) y usar ProteinMPNN para asignar secuencia.
- Docencia e investigacion reproducible: la licencia MIT y la conversion a Keras 3 facilitan su uso en entornos academicos y su inspeccion como implementacion de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (no se especifica el tamano del modelo ni el de los pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; carga via `keras_bio`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anasrz/keras-bio-proteinmpnn-v-48-020 | ProteinMPNN vanilla (Keras 3 multi-backend) | no disponible | no aplica | MIT | Hugging Face |
| dauparas/ProteinMPNN (v_48_020) | ProteinMPNN vanilla (PyTorch original) | no disponible | no aplica | MIT (repo original) | GitHub / pesos originales |
| ProteinMPNN con atomos laterales | ProteinMPNN con side chains | no disponible | no aplica | MIT | GitHub |
| Otras variantes de inverse folding | p. ej., LigandMPNN, ESM-IF | no disponible | no aplica | variable | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo usa atomos de backbone: no modela atomos laterales ni ligandos, lo que limita su aplicacion a contextos con cofactores o moleculas pequenas.
- El ruido de 0,20 A es una eleccion concreta de checkpoint; otras variantes (p. ej., sin ruido o con otros niveles) pueden comportarse mejor en estructuras muy limpias o muy ruidosas.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling.
- Riesgo de secuencias no funcionales: la prediccion de secuencias que pliegan correctamente no garantiza funcion biologica, estabilidad termodinamica ni expresion en un organismo concreto.
- Sesgos de dataset: el modelo original se entrena con estructuras del PDB, lo que puede infrarepresentar clases de proteinas poco depositadas.
- Licencia MIT permite uso comercial, pero conviene verificar los terminos del repositorio original de ProteinMPNN y de los datos de entrenamiento subyacentes.
- Repositorio sin descargas ni validacion comunitaria: no hay evidencia publica de que la conversion a Keras 3 reproduzca fielmente los resultados del checkpoint original.
- No se documentan requisitos de version de Keras 3 ni de `keras-bio`, lo que puede provocar problemas de compatibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anasrz/keras-bio-proteinmpnn-v-48-020
- Repositorio original de ProteinMPNN (GitHub): https://github.com/dauparas/ProteinMPNN
- Checkpoint original referenciado en la model card: `dauparas/ProteinMPNN:v_48_020`
- Paper de ProteinMPNN: no disponible en la informacion proporcionada
- Documentacion de Keras 3: no disponible en la informacion proporcionada
- Libreria `keras-bio`: no disponible en la informacion proporcionada
