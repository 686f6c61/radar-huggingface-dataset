# Carbon787/coilstellaration-interior-portfolio-lm

## Resumen

Interior Portfolio LM es un modelo ONNX determinista publicado por Carbon787 que resuelve el problema inverso de diseno de bobinas para reactores de fusion de tipo stellarator, dentro del conjunto de datos CoilStellaration. No es un modelo de lenguaje en el sentido habitual: recibe una frontera de plasma descrita en coeficientes de Fourier, cuatro objetivos fisicos, la periodicidad de campo y el numero de bobinas unicas, y devuelve los modos de Fourier con signo de -6 a +6 para cada coordenada cartesiana, junto con una corriente por bobina. El grafo integra un solucionador completo (propuesta aprendida, construccion analitica de circunferencias, actualizaciones de Levenberg-Marquardt y nucleos fisicos discretos) en lugar de limitarse a una red neuronal de prediccion.

El modelo deriva del Net LM de a-hernandez (licencia MIT) y reutiliza su propuesta aprendida, pero modifica la integracion de campo, los tests de aceptacion, la politica de reinicio y la seleccion entre candidatos fallidos. La parte aprendida es un CVAE por bobina congelado, con ocho dimensiones latentes por bobina, entrenado con el checkpoint Huber en el paso 43.000. El resultado es un unico grafo ONNX sin dependencias de datos externas, con hash SHA-256 `222bf61bdd2857776731f7e8d2c9fcfc6d03c531ced5b41be4e7cfc4615b7cda`, pensado para servir tanto la pista de formas variables como la de formas fijas de CoilStellaration.

Es relevante ahora porque demuestra un patron hibrido poco comun: un modelo neuronal pequeno embebido en un pipeline de validacion fisica determinista, exportado a ONNX para despliegue reproducible. La ficha se basa unicamente en la model card y en los metadatos del repositorio, por lo que muchos datos convencionales de fichas de modelos (parametros, contexto, idiomas) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX determinista con CVAE condicional por bobina (8 dimensiones latentes) mas solucionador Levenberg-Marquardt y nucleos fisicos analiticos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada: frontera de Fourier, cuatro objetivos, periodicidad de campo y numero de bobinas) |
| Tipos de cuantizacion | no disponible (modelo base etiquetado como quantized; el grafo publicado es ONNX) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo unico, sin dependencias de datos externas) |

## Arquitectura y entrenamiento

El grafo combina una etapa aprendida y una etapa analitica. La etapa aprendida es un CVAE por bobina congelado (checkpoint Huber en el paso 43.000, ocho dimensiones latentes por bobina) que genera propuestas iniciales de geometria. La etapa analitica construye circunferencias, aplica hasta 240 actualizaciones de Levenberg-Marquardt sobre la propuesta aprendida y ejecuta nucleos fisicos discretos para evaluar el campo magnetico. El solucionador puede aceptar directamente una circunferencia factible sin pasar por la red.

La evaluacion de campo es adaptativa: se comprueban 13.041 puntos de superficie con 101 muestras por cable, se recalculan los 256 errores estimados mayores con 401 muestras por cable y, si algun cambio supera el 0,15 % del limite de campo protegido, se evaluan todos los puntos de superficie a 401 muestras; en caso contrario solo se sustituyen esos 256 valores. El test de aceptacion exige un 0,02 % de holgura extra, un 0,02 % menos de curvatura y un 0,04 % menos de error de campo que los requisitos. La politica de reinicio prueba, en orden, la circunferencia, una resolucion nueva desde el primer extremo, tres muestras del CVAE por bobina (semillas PCG64 fijas 87032, 93417 y 93418), una circunferencia con radio un 10 % mayor, la propuesta aprendida con amortiguamiento inicial menor y una circunferencia con radio un 10 % menor, con un maximo de 180 actualizaciones por intento. Si ninguna propuesta se acepta, una comprobacion densa final ordena los extremos por su peor ratio de restriccion frente a los limites protegidos.

El CVAE se entreno con disenos del split de entrenamiento y los desarrollos usaron fronteras del lado de entrenamiento, comprobaciones independientes con DESC y pruebas en tiempo de ejecucion. Segun la model card, no se emplearon ejemplos de evaluacion de benchmark para entrenamiento, ajuste ni seleccion de modelo.

## Capacidades

- Resolucion del problema inverso de bobinas: dado un contorno de plasma y objetivos, devuelve modos de Fourier con signo de -6 a +6 por coordenada cartesiana y una corriente por bobina unica.
- Soporte de dos pistas de CoilStellaration en un unico grafo: formas variables y formas fijas.
- Determinismo: semillas PCG64 fijas y grafo sin dependencias externas, lo que permite reproducir exactamente la salida.
- Validacion fisica integrada: calculo de campo magnetico, curvatura y holgura con tests de aceptacion cuantitativos.
- Politica de reinicio multiestrategia con seleccion por ratio de restriccion cuando ningun candidato es aceptado.
- Exportacion ONNX lista para inferencia portable.
- No soporta tool calling, agentes, razonamiento multi-paso generico ni capacidades multilingues; su dominio es exclusivamente el diseno de bobinas para stellarators.

## Casos de uso

- Generacion de geometrias de bobina en pipelines de diseno de stellarators: el grafo recibe la frontera de Fourier del plasma y devuelve corrientes y modos listos para simulacion posterior con DESC, gracias a la validacion fisica integrada.
- Evaluacion rapida de factibilidad de contornos de plasma: para cada frontera candidata se obtiene en una sola pasada un diseno aceptado o el mejor endpoint segun su peor ratio de restriccion, lo que permite filtrar contornos antes de simulaciones costosas.
- Barrido parametrico de objetivos: al aceptar cuatro objetivos como entrada, se pueden lanzar lotes de inferencia ONNX variando los objetivos para explorar el compromiso entre curvatura, error de campo y holgura.
- Reproducibilidad en publicaciones: el hash SHA-256 fijo y las semillas PCG64 deterministas permiten que terceros reproduzcan exactamente los disenos reportados.
- Despliegue en entornos sin GPU dedicada: al ser un grafo ONNX sin dependencias externas, se puede ejecutar con ONNX Runtime en CPU para validacion y pruebas de regresion.
- Integracion en CI/CD de investigacion: el determinismo y la ausencia de datos externos facilitan tests automaticos que comprueban que los disenos siguen cumpliendo los umbrales de aceptacion tras cambios en el pipeline.
- Comparacion de estrategias de reinicio: la politica documentada (circunferencia, resolucion nueva, tres muestras CVAE, radios ajustados) sirve como referencia para evaluar variantes del solucionador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el grafo es un unico ONNX, por lo que la huella de pesos es reducida, pero el coste dominante es el computo de los nucleos fisicos (13.041 puntos de superficie y hasta 401 muestras por cable en la comprobacion densa).
- GPU recomendadas: no disponible en la model card; por el perfil del grafo ONNX, es viable en CPU y en GPU consumer, aunque no se documentan modelos concretos.
- Cabe en GPU consumer: previsiblemente si, al no requerir pesos de gran tamano; sin datos oficiales de memoria.
- Opciones de despliegue: ONNX Runtime (unico runtime implicito por el formato); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de grafo.
- Latencia y throughput: no disponibles; dependen del numero de reinicios ejecutados y de si se activa la evaluacion densa completa a 401 muestras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Interior Portfolio LM (Carbon787) | Grafo ONNX con CVAE y solucionador LM | no disponible | no aplica | MIT | Hugging Face, 0 descargas |
| Net LM (a-hernandez) | Modelo base del que deriva | no disponible | no aplica | MIT | Hugging Face |
| CVAE por bobina (Carbon787) | CVAE condicional congelado | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo resuelve el problema inverso de bobinas de CoilStellaration; no es utilizable como modelo de lenguaje ni para tareas generales.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Dependencia de la fisica subyacente: la aproximacion adaptativa a DESC (256 errores recalculados con 401 muestras) puede no capturar todos los casos limite; la comprobacion densa completa solo se activa si un cambio supera el 0,15 % del limite de campo protegido.
- Los umbrales de aceptacion son estrictos pero heuristicos (0,02 % de holgura, 0,02 % de curvatura, 0,04 % de error de campo); disenos que fallen por margenes minimos se descartan.
- El CVAE se entreno solo con disenos del split de entrenamiento; su generalizacion a contornos fuera de esa distribucion no esta documentada.
- Riesgo de alucinacion en el sentido de propuestas fisicamente invalidas: el pipeline lo mitiga con validacion analitica, pero un fallo en los nucleos fisicos o en la aproximacion adaptativa podria aceptar un diseno incorrecto.
- Sin soporte multilingue ni de tool calling; no aplica.
- Licencia MIT permite uso comercial, pero se hereda la atribucion al Net LM original de a-hernandez.
- El repositorio tiene 0 descargas y 0 likes, sin senales de adopcion ni validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carbon787/coilstellaration-interior-portfolio-lm
- Modelo base Net LM: https://huggingface.co/a-hernandez/coilstellaration-net-lm
- Commit del Net LM referenciado: https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/5249b0c5be9d607c50cfc7ba974eb6fd5888f0ec
- CVAE por bobina congelado: https://huggingface.co/Carbon787/coilstellaration-per-coil-cvae8-huber-lm-240-180-retry-1
- Commit del CVAE referenciado: https://huggingface.co/Carbon787/coilstellaration-per-coil-cvae8-huber-lm-240-180-retry-1/tree/4c8a7768a6a6594ba42539054bc1eb9f440a10ab
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
