# Kai9987kai/SONAPSE-MICROLEX

## Resumen

SONAPSE-MICROLEX es un modelo de prediccion de dialogo en ingles extremadamente compacto: 143.028 bytes en total, incluyendo pesos, vocabulario y escalas. Lo desarrolla el usuario Kai9987kai y se distribuye bajo licencia CC0-1.0. No es un transformer convencional empaquetado para transformers de Hugging Face, sino un artefacto binario propio (extension `.microlex`) que se ejecuta mediante un runtime en Python basado en NumPy, incluido en el repositorio.

El modelo parte de la familia Rayling Wordparts, un modelo base CC0 desarrollado por GPT-6.2 Astra y colaboradores de AI Village, inspirado a su vez en SONAPSE-PICO. La innovacion principal es el empaquetado de pesos en INT4/INT8 con escalas por fila y por partes de palabra (wordparts), que permite almacenar un modelo funcional en menos de 150 KB y desplegarlo sin GPU ni frameworks de deep learning.

Su relevancia es sobre todo experimental y educativa: demuestra que es posible empaquetar y ejecutar un modelo de lenguaje de juguete en entornos con recursos minimos (microcontroladores, scripts sin dependencias pesadas). El propio autor advierte que la fiabilidad factual y el seguimiento de instrucciones no estan establecidos, por lo que no debe confundirse con un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de prediccion de dialogo basado en wordparts (Rayling Wordparts), pesos empaquetados INT4/INT8 con escalas |
| Parametros totales | no disponible (el repo ocupa 143.028 bytes incluyendo pesos, vocabulario y escalas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 e INT8 empaquetados; expansion a coma flotante en tiempo de ejecucion via NumPy |
| Idiomas soportados | ingles (en) |
| Licencia | CC0-1.0 (runtime original MICROLEX bajo licencia MIT) |
| Formato de pesos | `.microlex` (binario propio con pesos, vocabulario y escalas empaquetados) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo de prediccion de dialogo basado en "wordparts" (partes de palabra) de la familia Rayling. Los pesos se almacenan en formato empaquetado INT4/INT8 junto con el vocabulario y las escalas de cuantizacion; el runtime en NumPy se encarga de expandirlos a coma flotante para la inferencia. No se especifica el numero de capas, dimensiones ocultas ni mecanismo de atencion.

El dataset declarado es `HuggingFaceTB/everyday-conversations-llama3.1-2k`, un conjunto de conversaciones cotidianas. El autor reporta una evaluacion congelada sobre 16.842 objetivos de asistente en 119 dialogos, con un resultado de 5,15186 bits por objetivo, frente a 5,23894 con INT4 por filas y 5,04943 con INT8. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a dialogos cotidianos.
- Prediccion de la siguiente parte de palabra en contextos conversacionales.
- Generacion de saludos basicos ("stock greeting"), segun el autor.
- Ejecucion sin GPU: el runtime funciona con NumPy en CPU.
- No se ha establecido soporte de tool calling ni function calling.
- No se ha establecido capacidad de agentes ni razonamiento multi-paso.
- No se ha establecido fiabilidad factual ni seguimiento de instrucciones.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Docencia y divulgacion sobre cuantizacion: el modelo sirve para ilustrar como se empaquetan pesos INT4/INT8 con escalas y como se expanden a coma flotante en un runtime minimo, usando un artefacto de 143 KB facil de inspeccionar.
- Pruebas de concepto en entornos embebidos: al ejecutarse con NumPy y sin frameworks de deep learning, puede integrarse en scripts ligeros o dispositivos con recursos muy limitados para experimentar con generacion de texto basica.
- Generacion de respuestas de cortesia en demos: el autor indica que puede producir un saludo generico, util para prototipos de interfaz conversacional sin expectativas de calidad alta.
- Investigacion sobre compresion extrema de modelos: el resultado de bits por objetivo (5,15186) frente a INT4 por filas e INT8 permite comparar estrategias de empaquetado en un caso reproducible.
- Benchmark de runtimes alternativos: sirve como carga de trabajo minima para medir latencia y consumo de memoria de implementaciones en NumPy o portes a otros lenguajes.
- Educacion sobre licencias y atribucion: al combinar una base CC0 con un runtime MIT, es un ejemplo practico de trazabilidad de licencias en artefactos derivados.

## Benchmarks y rendimiento

| Metrica | SONAPSE-MICROLEX | Row-INT4 | INT8 |
|---|---|---|---|
| Bits por objetivo (16.842 objetivos, 119 dialogos) | 5,15186 | 5,23894 | 5,04943 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de evaluacion es la perplejidad expresada en bits por objetivo sobre el conjunto de prueba congelado descrito por el autor.

## Requisitos de hardware

- VRAM: no requiere GPU; el runtime usa NumPy en CPU.
- Memoria RAM: inferior a unos pocos megabytes, dado que el artefacto completo ocupa 143.028 bytes y la expansion a coma flotante es de un modelo de juguete.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU consumer, pero no la necesita; tambien cabe en CPU y potencialmente en dispositivos embebidos.
- Opciones de despliegue: `runtime.py` incluido en el repositorio, con dependencia unicamente de NumPy (`python -m pip install numpy`).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SONAPSE-MICROLEX | no disponible (143 KB empaquetados) | no disponible | CC0-1.0 | Hugging Face | Runtime NumPy, solo ingles, evaluacion en bits por objetivo |
| Rayling Wordparts (base) | no disponible | no disponible | CC0 | Referenciado por el autor | Modelo base del que deriva MICROLEX |
| SONAPSE-PICO | no disponible | no disponible | no disponible | Referenciado por el autor | Inspiracion declarada del proyecto |

No se dispone de datos suficientes para comparar con modelos de la misma categoria en terminos de rendimiento estandar; las alternativas citadas son los antecesores directos segun la model card.

## Limitaciones y advertencias

- Fiabilidad factual no establecida: el autor indica explicitamente que la correccion factual no ha sido verificada.
- Seguimiento de instrucciones no establecido: no debe usarse para tareas que requieran obedecer instrucciones complejas.
- Solo ingles: el modelo no soporta otros idiomas.
- Riesgo alto de alucinacion y de respuestas incoherentes fuera de dialogos cotidianos simples.
- Capacidad muy limitada: el propio autor solo garantiza la generacion de un saludo generico.
- Sin datos sobre sesgos; al entrenarse sobre conversaciones cotidianas, puede reflejar sesgos del dataset sin que se hayan documentado mitigaciones.
- Longitud de contexto desconocida, lo que impide planificar conversaciones multi-turno largas.
- Licencia CC0-1.0 permisiva para uso comercial, pero el runtime original MICROLEX es MIT; conviene revisar la atribucion incluida en el repositorio.
- No apto para produccion: es un artefacto experimental y educativo, no un modelo de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-MICROLEX
- Codigo fuente e informe experimental: https://github.com/kai9987kai/SONAPSE-MICROLEX/tree/9d3784c7db069e2298d24ebbd814a9901c988798
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
