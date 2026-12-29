# 1bit-MONSTER/Qwen3-8B-GGUF

## Resumen

Qwen3-8B-GGUF es un re-host en formato GGUF (cuantizacion Q4_K_M) del modelo Qwen3-8B de Qwen, publicado por el usuario 1bit-MONSTER. No se trata de una cuantizacion propia ni de un modelo nuevo: el autor redistribuye los bytes originales de Qwen/Qwen3-8B-GGUF en una revision concreta, con la licencia Apache 2.0 heredada del modelo base. El archivo resultante ocupa aproximadamente 5 GB en el repositorio y corresponde a un modelo de 8.190.735.360 parametros.

Su relevancia es practica: el autor aporta mediciones reproducibles de rendimiento en AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S) usando el motor 1bit, con 2.028 ± 9 tok/s en prefill (pp512) y 44 ± 0,2 tok/s en generacion (tg128). Ademas, publica una advertencia de calidad: el fichero Q4_K_M obtiene un 92,1 % de mismo top-1 y una KLD media de 0,0416 frente al BF16 del modelo base, por debajo del umbral del 95 % que el propio autor considera aceptable para una cuantizacion anunciada.

Para quien necesite evaluar rapidamente el modelo, la ficha debe leerse como un punto de partida: el valor diferencial esta en las metricas medidas y en la ruta de ejecucion en hardware AMD, no en una mejora del modelo original. Si el objetivo es maxima fidelidad frente al BF16, el propio autor recomienda usar un GGUF Q8_0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del modelo base Qwen/Qwen3-8B; la model card no detalla la arquitectura) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido: `Qwen3-8B-Q4_K_M.gguf`); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 5,0 GB |
| Modelo base | Qwen/Qwen3-8B |
| Revision de origen | Qwen/Qwen3-8B-GGUF@7c41481f57cb95916b40956ab2f0b139b296d974 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el proceso de entrenamiento de este repositorio. Se trata de un re-host: el autor indica explicitamente que no ha cuantizado, convertido ni reescrito la model card de los ficheros originales de Qwen, sino que redistribuye los bytes de Qwen/Qwen3-8B-GGUF en la revision 7c41481f57cb95916b40956ab2f0b139b296d974. Cualquier detalle sobre atencion, capas, datos de entrenamiento, tokens vistos o tecnicas de alineacion (RLHF, DPO) debe consultarse en la model card del modelo base Qwen/Qwen3-8B, no en este repositorio.

La unica innovacion tecnica documentada aqui es operativa: el autor publica una evaluacion de calidad de la cuantizacion Q4_K_M frente al BF16 del modelo base (16 ventanas de 512 tokens sobre wikitext-2, en CPU, medida el 2026-11-29), con un 92,1 % de mismo top-1 y una KLD media de 0,0416. El propio autor fija su umbral de aceptacion en el 95 %, de modo que este fichero queda por debajo de su estandar de calidad para una cuantizacion anunciada.

## Capacidades

- Generacion de texto conversacional: el repositorio incluye la etiqueta `conversational` y `endpoints_compatible`, lo que indica compatibilidad con endpoints de inferencia tipo chat.
- Razonamiento, codigo y matematicas: no hay documentacion especifica en este repositorio; estas capacidades dependen del modelo base Qwen3-8B y deben verificarse en su model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub aparece vacio).
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el repositorio solo contiene un fichero GGUF de texto.

## Casos de uso

- Inferencia local en AMD Strix Halo: el caso de uso principal documentado. El autor proporciona la orden `1bit serve -m Qwen3-8B-Q4_K_M.gguf --device hrx` y metricas medidas en Ryzen AI Max+ 395 (Radeon 8060S), con 2.028 tok/s de prefill y 44 tok/s de generacion, lo que permite estimar latencia en cargas interactivas antes de desplegar.
- Chat conversacional en estaciones de trabajo sin GPU dedicada: al ser un GGUF Q4_K_M de unos 5 GB, cabe en equipos con memoria unificada o VRAM moderada, y la etiqueta `endpoints_compatible` facilita exponerlo mediante una API compatible con OpenAI.
- Evaluacion comparativa de cuantizaciones: el repositorio aporta una medicion concreta (92,1 % mismo top-1, KLD 0,0416 frente a BF16) que sirve como referencia para decidir entre Q4_K_M y Q8_0 en funcion del margen de calidad aceptable en cada proyecto.
- Prototipado de pipelines de generacion de texto: util para validar prompts, plantillas de chat y flujos de post-procesado con un modelo de 8B antes de mover la carga a una instancia mayor o a una cuantizacion de mayor precision.
- Integracion en herramientas basadas en llama.cpp: al ser un GGUF estandar, puede cargarse con llama.cpp, Ollama o servidores compatibles, lo que simplifica pruebas de regresion y despliegues en contenedores.
- Reproduccion de resultados en Linux sobre hardware AMD: el autor enlaza guias de Strix Halo y notas de laboratorio con resultados en CSV, lo que permite reproducir las cifras y comparar builds del motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan metricas de calidad de cuantizacion y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Mismo top-1 frente a BF16 | 92,1 % | 16 x 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD media frente a BF16 | 0,0416 | Misma evaluacion |
| Umbral de calidad del autor | 95 % | Por debajo del cual el autor marca el fichero como "below our quality bar" |
| pp512 (prefill) | 2.028 ± 9 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build 5776842df, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3`, 2026-11-27 |
| tg128 (generacion) | 44 ± 0,2 tok/s | Mismo entorno y configuracion |
| pp512 (backend Vulkan, retirado) | 1.101 tok/s | Medicion anterior, 2026-09 |
| tg128 (backend Vulkan, retirado) | 36,4 tok/s | Medicion anterior, 2026-09 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica de forma explicita. El repositorio ocupa 5,0 GB y contiene un unico fichero Q4_K_M, por lo que el peso en memoria ronda ese orden de magnitud mas la cache KV; no hay cifra oficial publicada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo), unico hardware con mediciones documentadas en el repositorio.
- Cabe en GPU de consumo: no se confirma en la informacion disponible; no hay pruebas publicadas en RTX 4090, RTX 3090 u otras GPU de consumo.
- Opciones de despliegue: motor 1bit (`1bit serve`), ruta GGUF de llama.cpp; por el formato estandar, deberia ser compatible con otros runners de GGUF, aunque no se documenta en la ficha.
- Latencia y throughput estimados: 2.028 tok/s de prefill y 44 tok/s de generacion en el entorno medido, con `-ngl 99` y una sola ventana en una maquina compartida.
- Nota de medicion: las cifras corresponden a una unica pasada de `llama-bench` con `-r 3`; el autor advierte de que se tomaron en una maquina compartida, por lo que la variabilidad puede ser mayor en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen3-8B-GGUF | 8.190.735.360 | no disponible | GGUF (Q4_K_M) | Apache 2.0 | 92,1 % mismo top-1 vs BF16; 2.028 tok/s pp512 y 44 tok/s tg128 en Strix Halo | Hub de Hugging Face |
| Qwen/Qwen3-8B-GGUF | no disponible en la informacion | no disponible | GGUF | Apache 2.0 | no disponible | Hub de Hugging Face; origen del re-host |
| Qwen/Qwen3-8B | no disponible en la informacion | no disponible | safetensors (BF16) | Apache 2.0 | Referencia de calidad frente a la que se compara | Hub de Hugging Face; modelo base |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de 8B de otros fabricantes. La comparativa se limita a las tres variantes de Qwen3-8B citadas en la model card.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 92,1 % de mismo top-1 frente al 95 % exigido; para tareas sensibles a la fidelidad se recomienda Q8_0 o superior.
- El repositorio es un re-host, no una cuantizacion propia: no hay garantia de que el autor vaya a mantener actualizaciones mas alla de la revision fijada, y la calidad depende integramente del fichero original de Qwen.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base.
- Riesgo de alucinacion: no cuantificado en este repositorio; es una caracteristica heredada del modelo base.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no aparecen documentados en el repositorio.
- Restricciones de licencia: Apache 2.0, con las obligaciones habituales de atribucion; el autor indica que la licencia se hereda del modelo base.
- Rendimiento medido en condiciones no controladas: una sola ventana en una maquina compartida, con `-r 3`, sin repeticiones entre builds del motor; las cifras no deben tomarse como garantia de servicio.
- El backend Vulkan del motor 1bit fue retirado tras las mediciones de 2026-09, por lo que las cifras antiguas no son reproducibles con la configuracion actual.
- No hay informacion sobre tool calling, agentes, vision ni modo de razonamiento; no deben asumirse en produccion sin verificacion en el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen3-8B-GGUF
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas de laboratorio semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Codigo del motor en GitHub: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de partida del autor: https://huggingface.co/1bit-MONSTER#start-here
