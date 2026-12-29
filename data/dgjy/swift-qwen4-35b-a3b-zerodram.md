# dgjy/Swift-Qwen4-35B-A3B-ZeroDRAM

## Resumen

Swift-Qwen4-35B-A3B-ZeroDRAM es un complemento (add-on) de 51 MB publicado por el usuario dgjy que incorpora la diferencia entre dos modelos: el base Qwen4-35B-A3B (Alibaba/Qwen) y su version fine-tuned Swift-Qwen4-35B-A3B de UkisAI. No es un conjunto completo de pesos, sino un fichero `.zdram` que se suma al fichero cuantizado principal `qwen4-35b.zdram` en el formato del runtime ZeroDRAM.

El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parametros totales con unos 3.000 millones activos por token, orientado a generacion de texto, razonamiento y chat multilingue (en, zh, it, fr, de, es). Su proposito es reducir el numero de tokens empleados en el razonamiento (modo think) respecto al original.

La relevancia de este fichero es tecnica: demuestra una tecnica de delta-compression de pesos (low-rank approximation de la diferencia entre dos modelos, con rango 32 o 64) que permite aplicar un ajuste fino sin redistribuir decenas de GB de pesos. El requisito estricto es ZeroDRAM 3.8.1 o superior y disponer del fichero base `qwen4-35b.zdram`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), herencia del Qwen4-35B-A3B base |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun la denominacion A3B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el formato es propietario `.zdram` de ZeroDRAM con pesos en fp16 para el delta |
| Idiomas soportados | en, zh, it, fr, de, es |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zdram` (propietario de ZeroDRAM), delta de rango 32 (51 MB) o rango 64 (102 MB) |

## Arquitectura y entrenamiento

El fichero es un delta que aproxxima la diferencia entre `ukisai/Swift-Qwen4-35B-A3B` y `Qwen/Qwen4-35B-A3B` restringida a las 32 direcciones mas relevantes de cada matriz de atencion, redondeada a 16 bits. Segun la model card, los dos modelos difieren unicamente en las matrices de atencion. El proceso no implica entrenamiento adicional: es una compresion low-rank (SVD u equivalente) de la resta de pesos, generada con las herramientas del repositorio ZeroDRAM (`tools/large`).

La fidelidad medida frente al modelo Swift original (divergencia entre distribuciones de probabilidad sobre 12 textos de 1.024 tokens) es de 0,0132 para el delta de rango 32 y 0,0120 para el rango 64, frente a 0,0247 del modelo Qwen4 sin delta. La coincidencia del token mas probable es del 97,1% para el rango 32 y del 97,6% para el rango 64. Segun el autor, el delta recupera cerca de la mitad de la diferencia entre ambos modelos. No hay informacion disponible sobre datos de entrenamiento del modelo base ni sobre el proceso de fine-tuning de UkisAI.

## Capacidades

- Generacion de texto en seis idiomas (ingles, chino, italiano, frances, aleman y espanol).
- Modo de razonamiento activable mediante el flag `--think` del runtime ZeroDRAM (etiquetas think).
- Chat multi-turno con gestion de memoria configurable (`--memory 8000` en el ejemplo oficial, en MB).
- Aplicacion de un ajuste fino (menos tokens de razonamiento) sobre el modelo Qwen4-35B-A3B sin redistribuir pesos completos.
- Uso exclusivo con la libreria ZeroDRAM 3.8.1 o superior; no es compatible con llama.cpp, vLLM ni otros runtimes estandar.
- Capacidades de tool calling, agentes o vision: no disponibles en la documentacion del complemento, aunque corresponderian a las del modelo base.

## Casos de uso

- Servidores con poca RAM y disco rapido: el runtime ZeroDRAM hace offload a SSD y evita cargar el modelo completo en DRAM, por lo que el delta permite aplicar el ajuste Swift en entornos limitados de memoria.
- Despliegue economico de razonamiento: con el modo `--think` activo, el modelo reduce tokens de pensamiento respecto al Qwen4 base, lo que puede abaratar inferencia en tareas de razonamiento corto (clasificacion, respuestas factuales).
- Inferencia en kit consumer de alta capacidad: si el fichero `.zdram` base cabe en la memoria del sistema con offload a SSD, el delta de 51 MB no cambia los requisitos, pero anade el perfil Swift sin coste de almacenamiento relevante.
- Procesamiento multilingue europeo: cubre es, fr, de, it y en en un mismo modelo, util para pipelines de extraccion o resumen en empresas con documentacion en varios idiomas.
- Prototipado de fine-tunes de bajo rango: el propio fichero sirve como ejemplo reproducible para investigadores que quieran aplicar deltas low-rank sobre modelos MoE grandes.
- Evaluacion de modelos conversacionales en entornos de investigacion: el formato y los hashes SHA-256 publicados facilitan la reproducibilidad en experimentos comparativos con Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica de forma explicita que no ha repetido los benchmarks publicados por los autores de Swift-Qwen4-35B-A3B. Unicamente se ofrecen las metricas de divergencia expuestas en la tabla siguiente:

| Metrica | Qwen4 sin add-on | Este add-on (rango 32) | Rank-64 (102 MB) |
|---|---|---|---|
| Divergencia frente a Swift | 0,0247 | 0,0132 | 0,0120 |
| Coincidencia token mas probable | 96,3% | 97,1% | 97,6% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; la model card remite a los requisitos de Qwen4 35B en ZeroDRAM, que usa offload a SSD y no carga todo el modelo en memoria.
- GPU recomendadas: no disponibles en la documentacion; el runtime ZeroDRAM 3.8.1+ es el precedente y funciona con un modelo MoE de 35B parcialmente descargado.
- Cabe en consumer GPU: no disponible; el proposito declarado del proyecto ZeroDRAM es operar con poca DRAM, pero no se detalla el soporte concreto de GPUs.
- Opciones de despliegue: exclusivamente ZeroDRAM 3.8.1 o superior (`python/zerodram/zerodram chat swift-qwen4-35b.zdram --memory 8000 --think`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| dgjy/Swift-Qwen4-35B-A3B-ZeroDRAM (este) | 35B MoE (~3B activos) | no disponible | Apache-2.0 | `.zdram` (delta de 51 MB) | HF, requiere ZeroDRAM 3.8.1+ |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE (~3B activos) | no disponible | Apache-2.0 | safetensors (17,8 GB) | HF |
| Qwen/Qwen4-35B-A3B | 35B MoE (~3B activos) | no disponible | Apache-2.0 | safetensors | HF |
| dgjy/Qwen4-35B-A3B-ZeroDRAM | 35B MoE (~3B activos) | no disponible | Apache-2.0 | `.zdram` | HF, requerido como base |

La comparativa se limita a la misma familia. Alternativas fuera de Qwen4 no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- El fichero funciona unicamente con ZeroDRAM; no es un modelo autonomo ni convertible a safetensors o GGUF con las herramientas habituales.
- Licencia Apache-2.0 heredada de los modelos base, sin restricciones explicitas de uso comercial, pero con la advertencia de que no esta hecho ni revisado por UkisAI, Alibaba ni el equipo Qwen.
- El delta solo recupera aproximadamente la mitad de la diferencia entre Qwen4 y Swift; la fidelidad real frente al modelo publicado es menor por el redondeo a 16 bits de los pesos del base `.zdram`.
- Las metricas de divergencia se han calculado con los demas pesos en precision original, no con el fichero cuantizado completo; en la practica la divergencia sera mayor.
- No hay benchmarks reproducidos: cualquier comparativa numerica con el modelo Swift original seria especulativa.
- Riesgo de alucinacion y sesgos: no documentados en la model card; heredan las caracteristicas del Qwen4-35B-A3B base, no evaluadas aqui.
- Contexto y limite de idioma: la longitud de contexto no esta especificada para este complemento; los idiomas causantes son seis, sin garantias fuera de ellos.
- Uso en produccion: el runtime ZeroDRAM 3.8.1+ y el offload a SSD implican latencias dependientes del almacenamiento y potencialmente superiores a inferencia en GPU completa.

## Enlaces

- Ficha del modelo: https://huggingface.co/dgjy/Swift-Qwen4-35B-A3B-ZeroDRAM
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Swift-Qwen4-35B-A3B (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Fichero base ZeroDRAM para Qwen4 35B: https://huggingface.co/dgjy/Qwen4-35B-A3B-ZeroDRAM
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Herramientas large de ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
