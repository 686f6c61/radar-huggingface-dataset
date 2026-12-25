# ambitionmagician/drbrentallenjensen-ev-charging-technician

## Resumen

EV Charging Technician Specialist (Demo) es un modelo de generacion de texto especializado en carga de vehiculos electricos, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador ambitionmagician/drbrentallenjensen-ev-charging-technician. Se construye a partir de SmolLM2-1.7B de HuggingFaceTB, sobre el que se fusiona un adaptador especializado y se cuantiza a GGUF Q4_K_M (aproximadamente 1,0 GB), orientado a ejecucion local y sin conexion.

El modelo cubre conceptos de carga de nivel 1 y nivel 2, carga rapida DC, conectores, gestion de carga, capacidad de cuadro electrico, puesta a tierra y proteccion, estado de carga, curvas de carga, calculos de energia y tiempo, mantenimiento y seguridad. El autor lo presenta como una demo gratuita y como herramienta de estudio, no como sustitucion de un electricista con licencia.

Es relevante por su tamano reducido y su despliegue sencillo via Ollama o cualquier runner compatible con llama.cpp, lo que permite consultas en campo o sin red. El autor documenta un aumento de F1 en un examen sintetico de 160 preguntas (de 0,2466 a 0,6996), aunque advierte que este resultado refleja aprendizaje de plantillas y no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decodificacion (heredada de SmolLM2-1.7B) con adaptador especializado fusionado; no disponible el detalle exacto de capas |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (publicada); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf); tamano del repo 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM2-1.7B, un transformer de decodificacion de 1,7 mil millones de parametros, al que se incorpora un adaptador especializado entrenado para el dominio de tecnicos en carga de vehiculos electricos, que posteriormente se fusiona en los pesos y se cuantiza a GGUF Q4_K_M. No se detallan en la informacion disponible la configuracion de capas, la longitud de contexto ni el metodo de cuantizacion mas alla de la etiqueta Q4_K_M.

El entrenamiento se basa en ejercicios sinteticos basados en plantillas. El autor publica una "sealed exam receipt" con un examen propio de 160 preguntas: F1 base de 0,2466 frente a F1 ajustado de 0,6996, con un delta medio de +0,4530 en F1 de conjunto de tokens sobre prompts no vistos literalmente en entrenamiento. El propio autor advierte que las plantillas de respuesta se repiten, por lo que el delta demuestra aprendizaje de plantillas y drills, no maestria real de la materia. No se informa de uso de RLHF, DPO ni de composicion detallada del dataset.

## Capacidades

- Generacion de texto en ingles sobre temas de carga de vehiculos electricos: niveles 1 y 2, carga rapida DC, conectores, proteccion, puesta a tierra y seguridad.
- Explicaciones sencillas de conceptos tecnicos y comparacion de opciones (por ejemplo, carga domestica frente a carga en el puesto de trabajo).
- Resolucion de ejemplos guiados de calculo de energia, coste y tiempo de carga.
- Generacion de preguntas de estudio y simulacion de examenes sobre la materia.
- Ayuda para redactar preguntas dirigidas a un electricista con licencia o anfitrion de sitio.
- Ejecucion completamente offline mediante Ollama o runners compatibles con llama.cpp.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Explicacion de la ralentizacion de una sesion de carga: el modelo puede describir por que una carga se hace mas lenta a partir de conceptos de curvas de carga y estado de carga, util como material de estudio previo a consultar documentacion del fabricante.
- Estimacion de energia, coste y tiempo de carga: permite plantear ejemplos guiados con tarifas y potencias dadas, util para formacion o para preparar preguntas antes de contratar un servicio.
- Comparacion de opciones de carga domestica y en el puesto de trabajo: sirve para ordenar criterios (potencia, conectores, requisitos de cuadro) en un contexto de estudio.
- Preparacion de examenes y autoevaluacion: genera preguntas y responde a preguntas de tipo test sobre la materia, aprovechando su ajuste especifico en el dominio.
- Ayuda en campo sin conectividad: al ejecutarse en GGUF con Ollama, puede consultarse en instalaciones, viajes o zonas sin cobertura.
- Borrador de preguntas para profesionales: ayuda a un usuario no experto a formular preguntas concretas a un electricista con licencia o al anfitrion del sitio.
- Material de apoyo en formacion tecnica: puede usarse como companero de estudio para repasar conectores, proteccion y conceptos de gestion de carga.

## Benchmarks y rendimiento

| Metrica | Base (SmolLM2-1.7B) | Ajustado (este modelo) | Delta |
|---|---|---|---|
| F1 medio de conjunto de tokens en examen sintetico de 160 preguntas de EV Charging Technician | 0,2466 | 0,6996 | +0,4530 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El dato anterior es un examen interno del autor basado en plantillas sinteticas y no equivale a una evaluacion de dominio en condiciones reales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 a 1,5 GB con GGUF Q4_K_M, segun el runner y el tamanio de contexto configurado (el archivo pesa unos 1,0 GB y el repo 1,1 GB).
- GPU recomendadas: no disponibles datos especificos del autor; por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o inferiores con suficiente VRAM, y tambien en CPU.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 1,7 mil millones de parametros cuantizado a 4 bits.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-ev-charging-technician`), llama.cpp y cualquier runner compatible con GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-ev-charging-technician | 1,71 B | no disponible | Especialista en carga de VE (demo) | Apache-2.0 | Hugging Face y Ollama |
| HuggingFaceTB/SmolLM2-1.7B | 1,71 B | no disponible | Modelo base generalista en ingles | Apache-2.0 | Hugging Face |
| Otros especialistas GGUF de dominio de ~1,7 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor reconoce explicitamente que es un modelo demo pequeno que "puede ser fluido y estar equivocado"; riesgo de alucinacion relevante en datos tecnicos y normativos.
- La mejora de F1 se midio sobre un examen sintetico basado en plantillas; el propio autor indica que demuestra aprendizaje de plantillas y no dominio real de la materia.
- El modelo solo soporta ingles (en), sin capacidades multilingues declaradas.
- Longitud de contexto no disponible; no debe asumirse ventana larga para conversaciones extensas.
- Uso previsto como ayuda educativa y de estudio, no como instruccion electrica con licencia; no sustituye a las instrucciones del fabricante, al NEC Article 625/AHJ ni a las normas de la compania electrica.
- La instalacion y el mantenimiento deben realizarlos electricistas con licencia; cualquier dato de seguridad debe verificarse con fuentes primarias.
- Licencia Apache-2.0: permite uso comercial, pero no hay garantia ni soporte asociados al modelo.
- Sesgos conocidos: no disponibles datos especificos del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ev-charging-technician
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ev-charging-technician
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Kits Pro del autor: https://drbrentallenjensen.gumroad.com
