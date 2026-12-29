# Globus-AI/Qwen4-35B-A3B-Russian-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Russian-Fix-LoRA es un adaptador LoRA de rango 1 desarrollado por Globus-AI sobre el modelo base Qwen/Qwen4-35B-A3B (un MoE de 35.000 millones de parametros totales con 3.000 millones activos, segun la nomenclatura del identificador). Su objetivo es corregir la contaminacion de script en respuestas en ruso: elimina palabras en ingles coladas en frases rusas, caracteres chinos (CJK) y palabras con mezcla de alfabetos latino y cirilico. El adaptador ocupa 0,5 MB y no modifica la velocidad de generacion.

La relevancia del proyecto esta en que el problema que aborda (deriva hacia el ingles o el chino en respuestas en ruso) es comun en modelos MoE multilingues, y la solucion propuesta es muy ligera: un unico adaptador aplicado solo a la capa de salida (`lm_head`), sin reentrenar el modelo. En las pruebas publicadas, los errores reales en 55 preguntas en ruso bajan del 68 % (base sin ajuste) al 1 % con este LoRA, y en la misma evaluacion otros LoRAs de correccion publicados por la comunidad quedan en un 12 % (version rusa de 0xHgageface) y un 57 % (version multilingue de LPFchan).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre la capa de salida (`lm_head`) de un modelo MoE (Qwen4-35B-A3B); transformer de mezcla de expertos segun el modelo base |
| Parametros totales | No disponible para el LoRA (0,5 MB en disco). Modelo base: designado por nombre como 35B-A3B; el recuento no se ha verificado |
| Parametros activos | No disponible para el LoRA. Modelo base: designado por nombre como 3B activos; no verificado |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Probada sobre GGUF UD-IQ4_XS; el repositorio del LoRA incluye formato PEFT y GGUF (`qwen4-35b-a3b-russian-fix.gguf`) |
| Idiomas soportados | Ruso (`ru`), ingles (`en`) |
| Licencia | Apache 2.0 (enlazada a la licencia del modelo base Qwen/Qwen4-35B-A3B) |
| Formato de pesos | `safetensors` (PEFT/adaptador) y GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 1 restringida a la matriz de proyeccion de salida. No dirige la atencion ni las capas intermedias: su efecto se inspira en un determinante de idioma de dos componentes. El vector `a` (2048 numeros) estima, a partir del estado oculto final del modelo, la probabilidad de que el modelo este escribiendo texto en ruso; se ajusta por regresion de cresta sobre respuestas en ruso, textos en ingles, razonamientos, codigo y llamadas a herramientas, con un 0,6 % de error en conversaciones retenidas. El vector `b` contiene un vector de penalizaciones por token: -8 para palabras latinas ordinarias, -4 para secuencias de 1-2 letras latinas, -3 para mayusculas latinas, -1,5 para terminos o marcas conocidas y -11 para caracteres CJK. La correccion anadida al logit es `(a · h) × b`.

Fuera de texto ruso, el determinante se aproxima a cero y la salida en ingles, codigo y JSON no se ve alterada, segun los 18 controles descritos en la model card (correo en ingles, traduccion, Python, SQL, bash, JSON, terminos, marcas, aleman y chino). No se documenta el volumen de datos ni el proceso de entrenamiento del modelo base; los datos del adaptador proceden de una calibracion especifica de 55 preguntas en ruso (40 generales y 15 sobre IT) no usadas en el ajuste, evaluadas con cuantizacion UD-IQ4_XS y en llama.cpp.

## Capacidades

- Eliminacion de palabras en ingles, caracteres CJK y palabras de alfabeto mixto en respuestas en ruso, aplicando un determinante de idioma en la capa de salida del modelo.
- Conserva sin cambios la generacion en ingles, la generacion de codigo (Python, SQL, bash), JSON y el razonamiento intermedio.
- Soporte de tool calling / function calling del modelo base intacto, ya que el adaptador se limita a la capa de salida.
- Capacidad multilingue limitada a ruso e ingles; otros idiomas con alfabeto cirilico no se han verificado.
- No aporta vision, audio ni modo de pensamiento propios; esas capacidades dependen exclusivamente del modelo base Qwen4-35B-A3B.
- No modifica la velocidad de generacion ni los requisitos de memoria, al ser un adaptador de 0,5 MB aplicado solo a la salida.

## Casos de uso

- Atencion al cliente en ruso: el modelo mantiene conversaciones multi-turno con el LoRA activo, evitando que aparezcan palabras sueltas en ingles como "debtor" o terminos chinos en medio de respuestas rusas, lo que da una experiencia mas natural y reduce la intervencion manual.
- Traduccion y correccion de textos en ruso: como el adaptador reduce la contaminacion de script, se puede usar en flujos de reescritura o edicion de documentos en ruso donde la fidelidad de idioma es critica.
- Generacion de codigo en produccion: el modelo base conserva Python, SQL y bash intactos, y el determinante de ruso se desactiva al salir del ruso, por lo que se puede integrar en pipelines de CI/CD o agentes de codigo sin riesgo de degradar la salida tecnica.
- Despliegue local en llama.cpp: el LoRA se aplica con `--lora` sobre cualquier GGUF del modelo base sin cambiar la cuantizacion ni el rendimiento, ideal para despliegues en consumer GPU con presupuesto de memoria limitado.
- Integracion en vLLM con `lm_head` fusionado: un solo archivo del modelo se reescribe (`lm_head.weight` sin cuantizar) para servir el modelo en un servicio de produccion con latencia y throughput del modelo base.
- Sistemas de agentes y tool calling en ruso: el adaptador no afecta a las llamadas a herramientas ni al formato JSON, por lo que se puede usar en agentes que atiendan usuarios rusos sin romper los protocolos de funcionamiento.
- Evaluaciones o benchmarking multilingue en ruso: al reducir la deriva de script, el modelo produce respuestas mas limpias para medir calidad sin interferencias de idioma en tareas de MMLU en ruso.

## Benchmarks y rendimiento

Resultados publicados por el autor en 55 preguntas en ruso (40 generales y 15 de IT) no usadas en el ajuste, con cuantizacion UD-IQ4_XS y llama.cpp, entre respuestas con texto y sin llamadas a herramientas:

| | Sin ajuste | LPFchan v3.2 (multilingue) | 0xHgageface (ruso) | Este LoRA |
|---|---:|---:|---:|---:|
| Respuestas con texto | 47 | 46 | 49 | 93 (dos ejecuciones) |
| Con error real (revision manual) | 32 (68 %) | 26 (57 %) | 6 (12 %) | 1 (1 %) |
| Contador: palabras ajenas | 34 (72 %) | 28 (61 %) | 12 (24 %) | 6 (6 %) |
| Contador: caracteres CJK | 15 (32 %) | 1 (2 %) | 1 (2 %) | 0 |
| Contador: palabras de alfabeto mixto | 11 (23 %) | 12 (26 %) | 2 (4 %) | 1 (1 %) |
| Respuesta completa en ingles | 0 | 2 | 0 | 0 |

El contador es estricto y penaliza latino que no esta en una lista de terminos; por eso la fila principal es la revision manual, hecha por un modelo de lenguaje no a ciegas, y el propio autor advierte que las cifras son orientativas. La unica error real detectado en este LoRA fue "временныеworkerы".

Comprobacion de que no se pierde calidad (temperatura 0, sin razonamiento):

| | Sin ajuste | Con este LoRA |
|---|---:|---:|
| Global-MMLU en ruso, 360 preguntas | 292 | 286 |
| GSM8K, 40 tareas | 39 | 40 |

La diferencia en MMLU no es estadisticamente significativa (p = 0,36), aunque el autor advierte que con esa muestra no se puede excluir una perdida de un par de puntos porcentuales.

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador pesa 0,5 MB y no altera la memoria del modelo base; el requisito de VRAM viene determinado por Qwen/Qwen4-35B-A3B en la cuantizacion elegida (la unica probada es UD-IQ4_XS).
- GPU recomendadas: no disponibles. Se heredan las del modelo base; no se especifican en la informacion proporcionada.
- Compatibilidad con consumer GPU: no disponible. La prueba publicada se ha hecho en llama.cpp con GGUF UD-IQ4_XS, formato compatible con GPU de consumo, pero no se indica el hardware concreto usado.
- Opciones de despliegue: llama.cpp (`llama-server -m ...gguf --lora qwen4-35b-a3b-russian-fix.gguf --jinja`), con la escala ya fijada sin necesidad de `--lora-scaled`; vLLM tras fusionar el adaptador en `lm_head` con `merge_lm_head.py` (requiere `lm_head.weight` sin cuantizar).
- Latencia y throughput: no disponible; el autor indica que la velocidad de generacion no cambia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ruso (error real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B-A3B (segun nombre, no verificado) | No disponible | 68 % | Apache 2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2 | LoRA sobre el mismo base | No disponible | 57 % | No disponible | Hugging Face |
| 0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA | LoRA sobre el mismo base | No disponible | 12 % | No disponible | Hugging Face |
| Globus-AI/Qwen4-35B-A3B-Russian-Fix-LoRA | LoRA de rango 1 (0,5 MB) | No disponible | 1 % | Apache 2.0 | Hugging Face |

Nota: los LoRAs de LPFchan y 0xHgageface son los predecesores directos de este adaptador y se comparan sobre la misma prueba de 55 preguntas en ruso; la licencia de los mismos no se detalla en la informacion proporcionada.

## Limitaciones y advertencias

- Es una penalizacion, no una prohibicion: pueden aparecer inserciones raras; en 360 respuestas de MMLU se encontro un caracter CJK (10 sin el adaptador).
- Un termino ingles legitimo dentro de texto ruso tambien se selecciona con menos frecuencia si no esta en la lista de terminos conocidos.
- El determinante de idioma se ha calibrado y probado solo en ruso; otros idiomas con alfabeto cirilico no se han verificado.
- Las pruebas se han hecho solo sobre una cuantizacion (UD-IQ4_XS) en llama.cpp; la version de vLLM con `lm_head` fusionado no se ha evaluado.
- Riesgo de alucinacion: no documentado para el modelo base en la informacion disponible.
- Sesgos: no documentados en la model card; el comportamiento del modelo base Qwen4-35B-A3B no se detalla en el repositorio del LoRA.
- En la evaluacion del propio autor la revision manual fue asistida por un modelo de lenguaje no ciego, lo que puede sesgar las cifras hacia el resultado esperado.
- No se documenta el contexto maximo, la licencia de los LoRAs comparados ni los requisitos de hardware del modelo base; conviene consultar la model card de Qwen/Qwen4-35B-A3B para esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Globus-AI/Qwen4-35B-A3B-Russian-Fix-LoRA
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- LoRA multilingue de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA ruso de 0xHgageface: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
