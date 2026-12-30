# MouseWurX/Riker-89Bob-A6B-Flash-Next-REAP70-GGUF

## Resumen

Riker 89Bob A6B Flash-Next REAP70 es una version podada (pruned) del modelo MoE Qwen/Qwen3.8-Flash-Next, publicada por MouseWurX en formato GGUF para su uso con llama.cpp. La poda aplica REAP (router-weighted expert activation pruning): se eliminan 153 de los 512 expertos de cada una de las 48 capas, dejando 359 expertos por capa (70%) y reduciendo el modelo de unos 125.000 millones a aproximadamente 88.900 millones de parametros, sin contar el embedding n-gram ni la capa MTP. No hubo reentrenamiento ni reparacion posterior a la poda.

La seleccion de expertos se realizo con puntuaciones estilo REAP calculadas sobre 153 ejecuciones limpias del modelo completo dedicadas a tareas cotidianas del asistente Bob (correo, archivos de oficina y codigo), manteniendo el mismo numero de expertos en todas las capas. Los archivos se derivaron desde la cuantizacion Q8_0 de unsloth y se han vuelto a cuantizar con un imatrix propio, por lo que las cuantizaciones finales no parten de BF16. El objetivo declarado es aproximar las capacidades del Flash-Next completo en un equipo domestico con 16 GB de GPU y 32 GB de RAM.

Su relevancia practica radica en que una ventana de 6-8 GB de VRAM no basta para un MoE de este tamano a densidad completa, y la poda al 70% combinada con cuantizaciones IQ2/IQ4 permite cargar el modelo en configuraciones de consumo mediante memory mapping del embedding n-gram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con capa MTP y embedding n-gram); podada con REAP al 70% de expertos por capa |
| Parametros totales | aproximadamente 88.900 millones tras la poda (metadatos del Hub: 140.827.870.080) |
| Parametros activos | no disponible (denominacion A6B en el nombre del repositorio) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, IQ4_XS, Q3_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 |
| Formato de pesos | GGUF (mas imatrix.gguf y keep.json en el repositorio) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-Flash-Next es un transformer de mezcla de expertos con 48 capas y 512 expertos por capa, ademas de una capa MTP (multi-token prediction) y un embedding n-gram de 51B parametros. Riker aplica una poda REAP que elimina 153 expertos por capa (359 conservados, 70%), reemplazando la seleccion por puntuacion de router ponderada por el tamano de la salida del experto, sumada sobre todas las palabras de las ejecuciones de referencia. El conjunto de evaluacion se mantuvo separado del de seleccion para no contaminar la puntuacion. La capa MTP conserva los expertos mas usados a traves de las demas capas.

No hay reentrenamiento ni recuperacion de capacidad tras la poda: el modelo es una copia fiel de las porciones de expertos seleccionadas del checkpoint Q8_0 de unsloth/Qwen3.8-Flash-Next-GGUF, recortadas con gguf_cut_experts.py, y despues recuantizadas con llama-quantize usando un imatrix propio generado a partir de conversaciones de entrenamiento de MouseWurX. El repositorio incluye keep.json con los identificadores de expertos conservados por capa. Detalles relevantes: el down projection de cada experto (ancho 640) y el embedding n-gram (ancho 160) no tienen filas multiplo de 256, por lo que en IQ2 se usa Q2_0 para el primero y un tipo de 4-5 bits de ancho 32 para el segundo; el embedding n-gram se lee por memory mapping.

## Capacidades

- Generacion de texto en modo conversacional, con soporte de razonamiento multi-paso segun el modelo base.
- Uso integrado en el asistente personal Bob: gestion de correo, creacion y edicion de archivos de oficina y trabajo sobre proyectos de codigo a traves de un bucle de herramientas.
- Tool calling y function calling implícitos en el diseno del bucle de Bob (no confirmado como capacidad generica en la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de memoria eficiente mediante memory mapping del embedding n-gram, que se lee desde disco.
- Compatibilidad con llama.cpp en las mismas builds que ejecutan Qwen/Qwen3.8-Flash-Next.

## Casos de uso

- Asistente personal local: el modelo puede gestionar correo, archivos de oficina y proyectos de codigo en un unico bucle de herramientas, pensado para ejecutarse en un equipo domestico con 16 GB de GPU y 32 GB de RAM.
- Clasificacion y respuesta de correo: al estar afinado por seleccion de expertos sobre tareas reales de correo, es adecuado para resumir, ordenar y redactar respuestas sin salida de datos a la nube.
- Generacion y edicion de archivos ofimaticos: el modelo trabaja sobre documentos mediante el bucle de herramientas de Bob, util para automatizar hojas de calculo y documentos de texto en escritorio.
- Asistencia de programacion en local: integrable en el flujo de trabajo de edicion y gestion de repositorios, sin depender de API externas.
- Prototipado offline con GGUF: sirve para experimentar con un MoE podado de gran tamano en consumer hardware usando llama.cpp y cuantizaciones IQ2/IQ4.
- Investigacion sobre poda REAP: keep.json y los scripts de poda permiten reproducir la seleccion de expertos y comparar el efecto de la densidad (80%, 70%, 60%).
- Evaluacion de compromisos memoria/calidad: util para medir el impacto real de quitar el 30% de los expertos frente al modelo completo en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (tamano de archivo, debe caber salvo el embedding n-gram mapeado): IQ2_XXS 53,5 GB; IQ2_M 57,3 GB; Q3_K_M 75,4 GB; IQ4_XS 77,8 GB; Q4_K_M 95,0 GB.
- El embedding n-gram (unos 29 GB con tipo de ancho 32) se lee mediante memory mapping desde disco, de modo que no consume RAM ni VRAM; el resto del archivo debe caber en memoria.
- GPU recomendadas: no se especifican; el objetivo declarado es 16 GB de GPU y 32 GB de RAM en un equipo domestico, lo que implica combinacion de VRAM + RAM y probablemente descarga de capas.
- Opciones de despliegue: llama.cpp (mismas builds que soportan Qwen/Qwen3.8-Flash-Next); no se mencionan vLLM, Ollama ni TGI para estos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Riker 89Bob A6B Flash-Next REAP70 | ~88,9B (podado 70%) | no disponible | qwen-community-1.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-Flash-Next | ~125B | no disponible | qwen-community-1.0 | Hugging Face |
| unsloth/Qwen3.8-Flash-Next-GGUF | ~125B (Q8_0 y otras) | no disponible | qwen-community-1.0 | GGUF en Hugging Face |
| Bobert (poda 80%) | no disponible | no disponible | qwen-community-1.0 | publicado por MouseWurX |
| Bill (poda 60%) | no disponible | no disponible | qwen-community-1.0 | publicado por MouseWurX |

El rendimiento comparado entre estas variantes no se ha publicado en la informacion disponible.

## Limitaciones y advertencias

- Poda sin reparacion: el autor indica explicitamente que "nothing was retrained or healed"; la perdida de calidad respecto al modelo completo no esta cuantificada.
- La puntuacion REAP se calculo sobre tareas concretas de asistente (correo, oficina, codigo), por lo que el sesgo de seleccion puede degradar areas no representadas en ese conjunto.
- La recuantizacion parte de Q8_0 y no de BF16, con perdida acumulada frente al checkpoint original.
- Los archivos IQ2 usan Q2_0 para los down projections (2,25 bits en grupos de 64), lo que introduce perdida adicional en esas proyecciones.
- El embedding n-gram ocupa unos 29 GB con ancho 32 y se lee por mmap; el rendimiento dependera de la velocidad del disco.
- Licencia qwen-community-1.0: conviene revisar sus condiciones de uso comercial y redistribucion antes de producción.
- Idiomas soportados no disponibles; no se garantiza el comportamiento en castellano.
- Longitud de contexto no disponible; no debe asumirse una ventana concreta sin comprobar el modelo base.
- No se han publicado benchmarks que respalden el rendimiento frente al modelo completo.
- Tomar precauciones habituales frente a alucinaciones, especialmente en tareas ofimaticas o de codigo sin verificacion.

## Enlaces

- [Hugging Face: MouseWurX/Riker-89Bob-A6B-Flash-Next-REAP70-GGUF](https://huggingface.co/MouseWurX/Riker-89Bob-A6B-Flash-Next-REAP70-GGUF)
- [Modelo base: Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [GitHub: MouseWurX/Bob](https://github.com/MouseWurX/Bob)
- [GitHub: MouseWurX/lamplight](https://github.com/MouseWurX/lamplight)
- [GitHub: MouseWurX/Lightsmith](https://github.com/MouseWurX/Lightsmith)
- [Dataset: MouseWurX/bob-lessons-machine-gradable](https://huggingface.co/datasets/MouseWurX/bob-lessons-machine-gradable)
- [Space: MouseWurX/Lightwell-paper](https://huggingface.co/spaces/MouseWurX/Lightwell-paper)
- [Perfil de MouseWurX en Hugging Face](https://huggingface.co/MouseWurX)
- [Licencia Qwen Community 1.0](https://huggingface.co/MouseWurX/Riker-89Bob-A6B-Flash-Next-REAP70-GGUF/blob/main/LICENSE)
