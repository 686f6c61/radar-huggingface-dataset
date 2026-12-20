# Kai9987kai/SONAPSE-AXIOM-EXG1

## Resumen

SONAPSE-AXIOM-EXG1 es un artefacto de investigacion publicado por Kai William Piper (usuario Kai9987kai) bajo el paraguas del proyecto SONAPSE-AXIOM. No es un modelo de lenguaje generativo al uso: se trata de un par de clasificadores especializados (AXIOM-GATE-0123 y AXIOM-GATE-6789) que operan sobre observaciones multimodales de baja dimension (vectores MFCC de voz y pequenas imagenes opticas de 8x8) para decidir el grado de confianza en la memoria de una ruta previa. El objetivo declarado es estudiar cuando un modelo pequeno debe desconfiar de su propio historial cuando parte de las observaciones son ambiguas o los sensores pueden estar mal cableados.

El nucleo tecnico son dos redes neuronales cuantizadas a INT8 (por fila) con estadisticas y reducciones en binary32, mas un controlador de estados finitos que gestiona un conjunto de asignaciones candidatas de camaras y una regla de cuatro bytes aprendida (`23 23 27 27`). Cada checkpoint pesa 4.996 bytes (`model.axf` de 4.976 bytes y `rank.exg` de 20 bytes), lo que lo convierte en un experimento de inferencia en CPU con huella minima, no en un modelo de proposito general.

Su relevancia es acotada y de caracter academico: ilustra un problema de ambiguedad en inferencia acotada con memoria de un byte, reproducible integramente con NumPy y con codigo C99 nativo. No dispone de pipeline declarado en Hugging Face, no tiene descargas ni likes, y su licencia es mixta (CC-BY-4.0 para modelos, MIT para codigo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales cuantizadas (formato AXF1) con controlador de estados finitos y regla de transicion aprendida |
| Parametros totales | No disponible (tamano de asset: 4.996 bytes por checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica; memoria de estado de 1 byte por flujo (byte de reinicio 154) |
| Tipos de cuantizacion | Pesos INT8 por fila, estadisticas y reducciones en binary32 |
| Idiomas soportados | No disponible (entrada basada en vectores MFCC, no en texto) |
| Licencia | CC-BY-4.0 para modelos y MIT para codigo (`cc-by-4-0-models-and-mit-code`) |
| Formato de pesos | AXF1 (`model.axf`, 4.976 bytes) y `rank.exg` (20 bytes, incluye formato y digest); distribucion en ZIP NumPy portable y ZIP nativo Windows |

## Arquitectura y entrenamiento

La entrada del sistema es una mascara de cuatro bits con dos posiciones audibles, dos vectores de voz de 104 numeros (MFCC agrupados) y cuatro imagenes opticas de conteo de bloques de 8x8. Un par de redes neuronales cuantizadas estima evidencia de digito y el controlador mantiene un conjunto de asignaciones candidatas de camaras. En condiciones normales el historial solo desempata entre dos orientaciones de las paradas no escuchadas; cuando el nivel de confianza alcanza cuatro, la siguiente prediccion puede elegir cualquier orden. El controlador solo actualiza su confianza despues de predecir.

El entrenamiento de la regla de control se realizo mediante busqueda exhaustiva sobre 18.201 programas de transicion, evaluando los 2.373 candidatos elegibles con ordenes simuladas etiquetadas procedentes exclusivamente de los pools de entrenamiento. Cada semilla usa 10.240 decisiones de entrenamiento combinando ambos alfabetos. Se evaluo un control separado con el mismo numero de candidatos muestreados sin requisito de riesgo. La semilla de despliegue se fijo antes de las pruebas. Los dos especialistas comparten el programa de control ajustado pero tienen clasificadores distintos.

## Capacidades

- Clasificacion de evidencia de digito a partir de vectores MFCC y pequenas imagenes opticas (clases 0-3 para AXIOM-GATE-0123, clases 6-9 para AXIOM-GATE-6789).
- Seguimiento de asignaciones candidatas de sensores y deteccion de desconfianza en la memoria de ruta.
- Razonamiento de estados finitos con memoria de un byte por flujo.
- Ejecucion en CPU sin Python mediante el paquete nativo Windows (ejecutables sin firmar, fuentes C99, x64 y ARM64).
- Ejecucion portable con Python 3.10+ y NumPy, sin acceso a red ni descarga de datos.
- Verificacion de integridad mediante digest y ejemplos de prueba incluidos (ocho ejemplos de test).
- No dispone de generacion de texto, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Investigacion sobre desconfianza en la memoria de modelos pequenos: el modelo sirve para reproducir el experimento de ambiguedad en inferencia acotada descrito en la documentacion, ejecutando el workbench con `python -m axiom.gate serve --port 8804` y exportando trazas reproducibles.
- Estudio de robustez frente a cableado defectuoso de sensores: los especialistas reportan tasas de entrega del 86,59% (0-3) y 84,19% (6-9) bajo deriva, frente a 57,47% y 56,19% con cableado nuevo, lo que permite analizar el impacto de la reconfiguracion de sensores.
- Validacion de tecnicas de cuantizacion INT8 en modelos de huella minima: el formato AXF1 con pesos INT8 por fila y reducciones binary32 es un banco de pruebas reproducible para medir el efecto de la cuantizacion en clasificadores pequenos.
- Docencia y formacion en sistemas de estados finitos con aprendizaje de reglas de control: el paquete NumPy portable (60.854 bytes) incluye codigo fuente legible, ambos modelos, tarjetas y ocho ejemplos de test, ejecutables sin extraccion.
- Integracion en pipelines de investigacion reproducible: el digest fijado en el repositorio de GitHub y la guia de reproduccion permiten verificar la correspondencia entre artefactos y resultados publicados.
- Pruebas de despliegue nativo sin dependencias: el ZIP de Windows (166.086 bytes) con ejecutables, fuentes C99 y verificador permite ejecutar la inferencia en entornos sin Python, previa comprobacion de checksum.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a tasas de entrega en simulacion, no a benchmarks de lenguaje:

| Especialista | Tamano del asset | Clases de entrada | Entrega con deriva | Entrega con cableado nuevo |
|---|---:|---|---:|---:|
| AXIOM-GATE-0123 | 4.996 B | 0, 1, 2, 3 | 86,59% | 57,47% |
| AXIOM-GATE-6789 | 4.996 B | 6, 7, 8, 9 | 84,19% | 56,19% |

Valores correspondientes a los checkpoints liberados, semilla 211, sobre 20.480 entregas simuladas por celda. La prueba ampliada contiene 160 flujos por alfabeto, 128 viajes por flujo, 20 semillas de sensor y dos calendarios, con 1.638.400 decisiones por politica compartiendo 40.960 indices de mision simulados distintos entre modelos y calendarios. La entrega exige itinerario correcto y retorno a tiempo a traves de una rejilla con obstaculo movil. El generador de viajes usa observaciones reales de digitos con emparejamientos simulados; no son trayectos reales.

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecucion en CPU.
- GPU recomendadas: no disponible; no se menciona soporte de GPU.
- Cabe en cualquier CPU moderna; el paquete nativo incluye ejecutables x64 y ARM64.
- Opciones de despliegue: paquete NumPy portable (Python 3.10+ con NumPy, ejecucion directa desde el ZIP sin extraccion), paquete nativo Windows sin Python, y workbench de codigo fuente con `python -m axiom.gate serve --port 8804`.
- Latencia y throughput: no disponible. El estado por flujo se limita a un byte y los assets son de 4.996 bytes por checkpoint, lo que sugiere coste computacional minimo, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificadores multimodales de huella minima con controlador de estados finitos y memoria de un byte).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; su ambito se limita a la tarea de clasificacion de evidencia de digito y gestion de confianza en rutas simuladas.
- Los resultados provienen de simulacion con emparejamientos sinteticos; la propia model card advierte que no son trayectos reales.
- La ambiguedad es inherente al problema: en el viaje 18 del primer flujo por defecto, al seleccionar Mirror la prediccion pasa a ser incorrecta aunque el paquete observado y la memoria de entrada permanecen identicos.
- Los ejecutables de Windows no estan firmados; se recomienda confirmar el checksum antes de extraer y ejecutar.
- Licencia mixta: CC-BY-4.0 para los modelos y MIT para el codigo; conviene revisar las condiciones de atribucion antes de uso comercial.
- El modelo no declara idiomas soportados ni pipeline en Hugging Face, y no tiene descargas ni likes, lo que refleja su caracter de publicacion de investigacion sin validacion externa.
- El repositorio ocupa 0,1 GB, muy por encima del tamano de los checkpoints, presumiblemente por los paquetes de distribucion y activos asociados.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-EXG1
- Estudio y limitaciones: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/50807a114a11ca0fe04c8253f9509f21556dd557/research/EXCHANGE_RESULTS.md
- Arbol de codigo fuente: https://github.com/kai9987kai/SONAPSE-AXIOM/tree/50807a114a11ca0fe04c8253f9509f21556dd557
- Guia de reproduccion: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/50807a114a11ca0fe04c8253f9509f21556dd557/REPRODUCTION_GUIDE.md
- Modelos de sensor originales: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Lab
- Pilot: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM
- ZIP NumPy portable: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-EXG1/resolve/main/releases/SONAPSE-AXIOM-gate-numpy.zip?download=true
- Digest y conteos de test: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-EXG1/blob/main/releases/gate-numpy.json
- Digest fijado en GitHub: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/50807a114a11ca0fe04c8253f9509f21556dd557/exports/gate-numpy.json
- ZIP nativo Windows: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-EXG1/resolve/main/releases/SONAPSE-AXIOM-gate-windows.zip?download=true
- Guia C99, x64 y ARM64: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/50807a114a11ca0fe04c8253f9509f21556dd557/docs/GATE.md
- Digest del archivo nativo: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/50807a114a11ca0fe04c8253f9509f21556dd557/exports/gate-release.json
- Tarjeta de AXIOM-GATE-0123: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-EXG1/blob/main/models/AXIOM-GATE-0123/README.md
- Tarjeta de AXIOM-GATE-6789: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-EXG1/blob/main/models/AXIOM-GATE-6789/README.md
- Licencia: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-EXG1/blob/main/LICENSE
