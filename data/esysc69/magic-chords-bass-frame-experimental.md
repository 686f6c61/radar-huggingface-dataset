# esysc69/magic-chords-bass-frame-experimental

## Resumen

Magic Chords Bass Frame (experimental) es un modelo de transcripcion musical automatica de bajo electrico desarrollado por el usuario esysc69 dentro del proyecto Magic Chords. Convierte audio (una pista aislada de bajo o una mezcla completa) en una lista de notas monofonicas, prediciendo a nivel de frame la clase de altura, la octava y el inicio (onset) de cada nota. Tecnicamente es una red neuronal pequena que combina capas convolucionales (CNN) con una BiGRU sobre representaciones log-mel, no un transformer de lenguaje.

El modelo se publica como experimental y explicitamente no promocionado por el registro del proyecto: falla el criterio interno de calidad sobre notas repetidas en Slakh2100 (recall de 0.339 frente al umbral de 0.50). Su interes es acotado: sirve como referencia reproducible de un pipeline de transcripcion de bajo y como punto de comparacion frente a baselines clasicos como pYIN, sobre el que mejora de forma clara en F1 de nota y de onset.

Es relevante ahora solo en el contexto de investigacion en transcripcion musical y generacion de tablaturas, no como componente de produccion. El repositorio de Hugging Face esta vacio (0.0 GB), por lo que los pesos no estan alojados alli; la model card documenta el checkpoint por su hash SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + BiGRU sobre caracteristicas log-mel, con cabezas de pitch class, octava y onset a nivel de frame |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de frames no especificada; features de 128 mels, hop 512 a 22050 Hz) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `bass-frame.pt`) |
| Idiomas soportados | no aplica (modelo de audio musical; etiquetas de idioma no disponibles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`); no se distribuyen pesos en el repositorio de Hugging Face |

## Arquitectura y entrenamiento

La arquitectura es una red pequena que procesa espectrogramas log-mel (22050 Hz, hop 512, 128 bandas mel) con entrada de forma `(batch, 1, 128, frames)`. Sobre esa representacion, un extractor convolucional seguido de una BiGRU modela el contexto temporal y alimenta tres cabezas de prediccion por frame: clase de altura, octava y onset. La salida se postprocesa a una lista de notas monofonicas y, segun la metrica "tab validity", a tablatura.

El entrenamiento usa dos datasets CC BY 4.0: Slakh2100 (multipistas renderizadas con ground truth MIDI; se usaron stems de bajo y mezclas completas de train/validation) y Artificial Audio Multitracks (AAM, mezclas completas con MIDI por instrumento, splits por hash de train/validation). Los conjuntos de test de ambos datasets se excluyeron por hash de contenido MIDI para evitar fuga de datos. La model card no detalla numero de tokens, horas de audio, composicion exacta del dataset ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Transcripcion de bajo monofonico a nivel de frame: pitch class, octava y onset.
- Entrada tanto de pista aislada de bajo como de mezcla completa.
- Generacion de tablatura a partir de las notas detectadas (tab validity de 1.000 en ambos tests).
- Metricas de evaluacion orientadas a notas repetidas (repeated-note recall y variante con separacion minima de 50 ms).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No soporta vision, audio generativo ni habla; el audio es solo entrada.
- Sin capacidades multilingues: no procesa texto.

## Casos de uso

- Investigacion en transcripcion de bajo: usar el modelo como referencia reproducible en experimentos de note tracking y comparar contra baselines como pYIN, que obtiene F1 de nota 0.207 frente a 0.391 del modelo en Slakh2100.
- Generacion de tablaturas en prototipos: dado que la tab validity es 1.000 en ambos conjuntos de test, sirve para validar pipelines de conversion de notas a tablatura antes de integrar un modelo mas robusto.
- Etiquetado asistido de material propio: procesar stems de bajo de grabaciones y revisar manualmente la salida, aceptable en contextos donde la precision no es critica.
- Benchmark de referencia interna: fijar el checkpoint (SHA-256 `4eae4198...e196be74`) como linea base para medir mejoras de futuros modelos del proyecto Magic Chords.
- Docencia y demostraciones: ilustrar un pipeline completo de audio a notas con CNN + BiGRU sobre log-mel en un curso de MIR (music information retrieval).
- Analisis de mezclas con timbres similares a Slakh/AAM: en AAM el modelo alcanza F1 de nota 0.968, por lo que es util en dominios acusticamente parecidos a los datos de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Slakh2100 test (143) | AAM test (5) |
|---|---|---|
| Note F1 | 0.391 | 0.968 |
| Onset F1 | 0.697 | 0.968 |
| Repeated-note recall | 0.339 | 0.871 |
| Repeated recall (>= 50 ms) | 0.392 | 0.871 |
| Octave error | 0.221 | 0.000 |
| Tab validity | 1.000 | 1.000 |

Comparacion con el baseline pYIN en los mismos splits congelados: Slakh note F1 0.207, onset F1 0.513, repeated recall 0.085; AAM mix note F1 0.345. El criterio interno de promocion (repeated_note_recall >= 0.50 en Slakh) resulta en FAIL con 0.339.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano descrito (CNN + BiGRU pequena), es plausible ejecucion en CPU, y la propia model card muestra `device="cpu"` en el ejemplo de uso.
- GPU recomendadas: no disponibles; no se documentan requisitos.
- Cabe en GPU de consumo: previsiblemente si, dado el caracter ligero de la arquitectura, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: inferencia directa con PyTorch mediante la funcion `load("bass-frame.pt", device=...)` del paquete `bass_frame`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Note F1 (Slakh) | Repeated recall | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Magic Chords Bass Frame (experimental) | CNN + BiGRU | log-mel | 0.391 | 0.339 | CC BY 4.0 | Pesos no alojados en HF |
| pYIN (baseline) | Algoritmo clasico de pitch | Audio | 0.207 | 0.085 | no disponible | Ampliamente disponible |
| Basic Pitch (referencia externa) | Red neuronal de transcripcion | Audio | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada; la unica comparacion documentada es contra pYIN.

## Limitaciones y advertencias

- Estado experimental: el modelo falla el criterio de promocion del proyecto y no tiene soporte de produccion.
- Recall bajo en notas repetidas en Slakh2100 (0.339), por debajo del umbral de 0.50; las notas repetidas cortas suelen fusionarse.
- Error de octava del 22.1 % en Slakh2100, relevante para tablaturas y transcripciones afinadas.
- Entrenado con audio renderizado de Slakh y mezclas de AAM; otros timbres y estilos de produccion pueden degradar el rendimiento.
- Solo monofonico: acordes y bajo polifonico quedan fuera de alcance.
- El repositorio de Hugging Face esta vacio (0.0 GB): los pesos no se distribuyen alli, lo que dificulta la reproducibilidad.
- Licencia CC BY 4.0: permite uso comercial con atribucion a Slakh2100 (Manilow et al., ISMIR 2019), AAM y Magic Chords.
- Riesgo de alucinacion en sentido musical: notas espurias u octavas incorrectas en pasajes ambiguos; requiere revision humana.
- Sin datos de sesgo mas alla de la distribucion de los datasets de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esysc69/magic-chords-bass-frame-experimental
- Slakh2100 (Manilow et al., ISMIR 2019): no disponible en la informacion proporcionada
- Artificial Audio Multitracks (AAM): no disponible en la informacion proporcionada
- Codigo de arquitectura y entrenamiento (Magic Chords): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
