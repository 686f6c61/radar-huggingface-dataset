# makes-sense/monitor-105k

## Resumen

makes-sense/monitor-105k es un world model de 104.611 parametros (105K en la nomenclatura del autor) desarrollado por el proyecto makes-sense. Su proposito es simular el estado siguiente de pequenos ecosistemas vivos: clima, una franja de terreno dividida en columnas y hasta 16 animales. No es un modelo generativo de imagen ni de texto: predice la transicion de estado y es codigo ordinario el que dibuja el resultado, en este caso en la interfaz de menu de un monitor HP M27f.

El modelo se ejecuta en el propio chip del monitor, un escalador MediaTek MT9700 con procesador AEON R2 a 345 MHz, a unas 4 iteraciones por segundo. El modelo y el estado del mundo ocupan 22 KB de RAM, el programa completo 30 KB y se anaden unos 1 KB de pila del firmware durante la ejecucion. Es la segunda pieza del proyecto makes-sense, tras un modelo de lenguaje de 36 KB integrado en un teclado.

Su relevancia radica en que demuestra inferencia en enteros puros (sin coma flotante) en hardware de muy baja gama, con cuantizacion mixta de 8 y 16 bits, y con solo 22 KB de huella de memoria. Publicado bajo licencia Apache 2.0, con el codigo en GitHub y un espacio de demo en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de cuatro redes pequenas: 3 capas densas (clima/lago y 32 numeros compartidos, 27.812 parametros); 2 convoluciones sobre el terreno y 3 capas densas (columnas de tierra, 37.481 parametros); 10 capas densas (animales, 39.318 parametros) |
| Parametros totales | 104.611 (103.680 pesos y 931 sesgos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: el siguiente paso depende solo del estado actual; no hay secuencia que atender |
| Tipos de cuantizacion | Enteros en el chip: 74.336 pesos en int8 y 29.344 en int16; activaciones entre capas en 8 bits; sesgos, sumas y estado del mundo en int32; sin coma flotante. Checkpoint en float32 (`student.pt`) |
| Idiomas soportados | no disponible (el modelo no maneja texto; las etiquetas de idioma no figuran en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.bin` (modelo entero empaquetado para el chip, 147.492 bytes, con tablas) y `student.pt` (checkpoint float32 en PyTorch); el empaquetado de `student.pt` reproduce `model.bin` byte a byte |

## Arquitectura y entrenamiento

No es un transformer: al depender el paso siguiente unicamente del estado presente del mundo, no existe atencion sobre secuencias. Son cuatro redes entrenadas conjuntamente que reparten la prediccion: una decide clima y lago y emite 32 numeros que leen las demas; otra decide el valor de cada columna de tierra mediante dos convoluciones a lo largo del terreno y tres capas densas; la tercera decide la accion de cada animal y los eventos de captura, descendencia y llegada. Un mismo modelo sirve para los cuatro climas: recibe el clima y los rasgos de cada animal como numeros, nunca el identificador del terreno. El codigo convencional se encarga de calcular vecinos (depredador, presa y parientes mas cercanos).

El entrenamiento usa un profesor basado en reglas escritas a mano, no un dataset. La regla y el modelo ejecutan mundos en paralelo y la regla anota lo que habria hecho en cada estado al que llega cualquiera de los dos. Se entrenaron 40.000 pasos (unos 64 minutos en la GPU de un Mac), el ultimo 35% con el redondeo exacto del chip. El autor documenta que un modelo anterior redondeado con una reticula ligeramente distinta hacia crecer las plantas hasta un cuarto menos en enteros. El C que ejecuta el modelo coincide bit a bit con la implementacion entera en Python (`tiles.ecointeger`).

## Capacidades

- Simulacion iterativa de ecologia: dado el estado (clima, columnas de terreno, hasta 16 animales), predice el siguiente estado con una tasa de aproximadamente 4 veces por segundo en el hardware del monitor.
- Prediccion de dinamica de poblaciones: capturas de presas, nacimientos y llegadas de animales, ademas de crecimiento de plantas y variables climaticas.
- Generalizacion zero-shot a un quinto clima no visto en entrenamiento (Hills), definido por la misma regla con otros parametros.
- Convivencia de cuatro climas (Mountain, Desert, Island, Snowfield) en un unico modelo condicionado por numeros.
- Inferencia en enteros puros sobre hardware embebido: int8/int16 en pesos, int8 entre capas, int32 en acumuladores y estado.
- Ejecucion sin GPU ni monitor: el emulador en Python permite evaluar el modelo localmente.
- No dispone de generacion de texto, dialogos, tool calling ni capacidades multimodales.

## Casos de uso

- Simulacion de mundos pequenos en pantallas embebidas: el modelo ejecuta cuatro mundos vivos a 4 iteraciones por segundo sobre el escalador del monitor, con el codigo de dibujo del menu del firmware. Es el escenario de demostracion original y justifica el modelo por su huella de 22 KB y la ausencia de coma flotante.
- Prototipado de world models en modelos de juguete: un investigador puede entrenar este modelo contra una regla propia en minutos (40.000 pasos en una GPU de portatil) y comparar la deriva del modelo frente al profesor, usando `tiles.ecolearn` y `tiles.ecoeval` como banco de pruebas.
- Pruebas de cuantizacion mixta y aritmetica entera: el checkpoint float32 y el binario entero son intercambiables byte a byte, con un emulador que coincide bit a bit con el C, lo que lo convierte en un banco de pruebas para redondeo int8/int16 en inferencia sin coma flotante.
- Validacion de tecnicas de destilacion desde una regla: el esquema de profesor escrito a mano consultado en cada estado visitado sirve como ejemplo reproducible de destilacion sin dataset, aplicable a otros dominios con simuladores deterministas.
- Simulacion de dinamica de poblaciones con comparacion estadistica: las metricas por clima (capturas anuales, numero de depredadores, herbivoros pequenos y grandes, voladores, plantas y su crecimiento) sobre 32 terrenos por clima permiten evaluar la fidelidad numerica de un emulador frente a un simulador de referencia.
- Inferencia de bajo coste en dispositivos MCU: las cifras de huella (30 KB de programa, 22 KB de estado y modelo, aproximadamente 1 KB de pila extra) sirven como referencia de viabilidad de tareas de prediccion de estado en chips de 345 MHz sin unidad de coma flotante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor publica, en cambio, una comparacion frente a la regla de referencia sobre 32 terrenos por clima ejecutados dos anos, con la regla, la regla con otra secuencia aleatoria y el modelo (valores: regla / regla con otra suerte / modelo):

| Metrica | Mountain | Desert | Island | Snowfield | Hills (no entrenado) |
|---|---|---|---|---|---|
| Presas capturadas al ano | 9,95 / 10,30 / 10,22 | 6,14 / 6,55 / 5,16 | 12,45 / 12,03 / 11,06 | 11,64 / 11,14 / 11,39 | 18,86 / 18,31 / 17,45 |
| Depredadores | 1,17 / 1,22 / 1,25 | 1,43 / 1,46 / 1,29 | 1,14 / 1,11 / 1,06 | 1,51 / 1,52 / 1,58 | 1,53 / 1,44 / 1,48 |
| Herbivoros pequenos | 4,95 / 4,72 / 4,93 | 3,95 / 4,15 / 4,09 | 5,55 / 5,41 / 6,36 | 6,80 / 6,38 / 6,54 | 7,51 / 8,15 / 7,22 |
| Herbivoros grandes | 5,96 / 6,01 / 5,90 | 7,33 / 7,03 / 7,42 | 5,04 / 5,26 / 3,87 | 2,75 / 2,93 / 2,92 | 3,20 / 2,44 / 3,19 |
| Voladores | 0,20 / 0,20 / 0,26 | 0,27 / 0,26 / 0,28 | 0,37 / 0,35 / 0,45 | 0,52 / 0,53 / 0,61 | 0,31 / 0,29 / 0,31 |
| Plantas | 53,6 / 53,4 / 52,8 | 57,2 / 56,9 / 56,0 | 36,1 / 36,1 / 35,7 | 49,5 / 49,5 / 49,0 | 50,6 / 50,8 / 50,1 |
| Crecimiento de plantas | 36,8 / 35,6 / 35,6 | 43,0 / 42,0 / 41,6 | 29,6 / 29,7 / 29,9 | 28,6 / 28,3 / 28,7 | 42,0 / 42,7 / 42,0 |

Conclusiones aportadas por el autor: plantas y crecimiento se mantienen a menos del 2% de la regla de media; el modelo captura un 6% menos de presas (un 14% menos en un conjunto previo de 160 terrenos); retiene aproximadamente un 14% mas de voladores; y en el clima isla sobreestima herbivoros pequenos y subestima los grandes. En Hills, clima no entrenado, el rendimiento es comparable a los climas de entrenamiento.

## Requisitos de hardware

- Inferencia en produccion: procesador AEON R2 a 345 MHz del escalador MediaTek MT9700 del monitor HP M27f. El modelo y el estado ocupan 22 KB de RAM; el programa completo, 30 KB, mas aproximadamente 1 KB de pila del firmware.
- VRAM: no aplica; el modelo corre en enteros puros sin GPU. El checkpoint float32 (`student.pt`) es de 104.611 parametros, del orden de cientos de KB en disco.
- GPU recomendadas: no se requieren. El entrenamiento de 40.000 pasos (64 minutos) se realizo en la GPU de un Mac.
- Emulacion en PC: se ejecuta con Python y PyTorch mediante el paquete `tiles` del repositorio, sin necesidad de monitor; se necesita `uv` para el flujo de comandos.
- Opciones de despliegue: emulador Python (`tiles.ecoeval`, `tiles.ecolearn`), binario `model.bin` para el chip del M27f y el codigo C del repositorio. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 4 iteraciones por segundo medidas en el monitor HP M27f.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| makes-sense/monitor-105k | 104.611 | no aplica (sin secuencia) | World model de ecosistemas, redes densas y convolucionales | Apache 2.0 | Hugging Face, GitHub y demo Space |
| makes-sense/keyboard-36kb | no disponible en la informacion de esta ficha | no disponible | Modelo de lenguaje en un teclado (proyecto hermano) | no disponible en la informacion de esta ficha | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo referencia el modelo hermano del proyecto makes-sense; no se han indicado otros world models comparables por tamano o tarea.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo conoce un tipo de mundo, con 80 columnas de terreno y 16 animales, y unicamente lo que la regla de referencia puede ensenar. No generaliza a mundos regidos por otras reglas.
- Sesgo de simulacion: captura entre un 6% y un 14% menos de presas que la regla y retiene aproximadamente un 14% mas de voladores; en el clima isla sobreestima herbivoros pequenos y subestima los grandes.
- Dependencia del redondeo: el entrenamiento debe usar exactamente el redondeo del chip; una reticula distinta provoco en un modelo anterior que las plantas creciesen hasta un cuarto menos.
- Generalizacion limitada a parametros: la validacion en Hills solo prueba cambios de numeros dentro de la misma regla, no cambios estructurales del simulador.
- Ejecucion en hardware propietario: las velocidades se midieron en el HP M27f; el codigo publicado esta reorganizado para otras pantallas y solo se verifico en emulador que dibuja la misma imagen. El firmware de HP no se distribuye.
- Riesgo para el dispositivo: escribir la flash de un monitor puede dejarlo inutilizable (brick); las pruebas deben hacerse en emulador salvo que se asuma ese riesgo.
- Licencia: Apache 2.0, sin restriccion documentada de uso comercial; no obstante, el firmware del monitor no esta incluido y el despliegue en un dispositivo fisico exige ingenieria inversa o acceso no documentado que queda fuera del alcance del repositorio.
- Idiomas y pipeline: el modelo no procesa texto; no tiene tarea oficial de pipeline en Hugging Face y la model card no declara idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makes-sense/monitor-105k
- Space con writeup y demo en vivo: https://huggingface.co/spaces/makes-sense/monitor
- Repositorio GitHub (carpeta `monitor/`): https://github.com/narasim-teja/makes-sense
- Modelo hermano (teclado): https://huggingface.co/makes-sense/keyboard-36kb
- Herramienta `uv`: https://docs.astral.sh/uv/
