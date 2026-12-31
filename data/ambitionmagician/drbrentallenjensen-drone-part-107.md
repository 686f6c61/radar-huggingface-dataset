# ambitionmagician/drbrentallenjensen-drone-part-107

## Resumen

Drone Part 107 Specialist es un modelo de generacion de texto especializado en la normativa FAA Part 107 sobre operacion de drones, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un ajuste fino del modelo base SmolLM3-3B de HuggingFaceTB, al que se ha fusionado un adaptador especifico del dominio y que se distribuye cuantizado en GGUF Q4_K_M (1,9 GB).

El modelo aborda un problema muy concreto: resolver dudas sobre clasificacion de espacio aereo, certificacion de pilotos, limitaciones operativas y preparacion del examen Part 107 en entornos sin conexion, ya que puede ejecutarse integramente en local con llama.cpp u Ollama sin backend en la nube ni autenticacion.

Su relevancia radica en que es un ejemplo de microespecializacion sobre un modelo pequeno de 3.075 millones de parametros, con licencia Apache-2.0 permisiva y despliegue en hardware de consumo, aunque sus propios creadores lo presentan explicitamente como una demostracion de estudio y no como sustituto de fuentes regulatorias oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1,9 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer de 3.075 millones de parametros, al que el autor ha fusionado un adaptador (adapter) especializado en normativa FAA Part 107 para drones. El resultado se ha cuantizado a GGUF Q4_K_M, lo que reduce el peso del repositorio a unos 1,9 GB.

El autor reporta un "receipt" de examen sellado con un delta de +0,7762 de F1 medio sobre conjuntos de tokens (mean token-set F1) frente al modelo base en un examen Part 107 de retencion propio, consistente en ejercicios plantilla dentro de la distribucion (in-distribution drills). El creador advierte explicitamente de que esta metrica no constituye una garantia de rendimiento en campo. No se han publicado detalles sobre volumen de datos de entrenamiento, composicion del dataset ni tecnicas de ajuste adicionales como RLHF o DPO.

## Capacidades

- Generacion de texto en ingles centrada en normativa FAA Part 107 para drones.
- Explicacion de conceptos de espacio aereo, clasificaciones y meteorologia aplicada a operaciones con drones.
- Preparacion de examen: simulacion de preguntas, quizzes y ejercicios tipo examen.
- Comparacion de opciones regulatorias y elaboracion de ejemplos trabajados (worked examples).
- Redaccion de preguntas para consultar a un experto real.
- Funcionamiento 100% offline, sin login ni backend en internet.
- Conversacional en ingles; soporte de tool calling y agentes no disponible en la informacion proporcionada.

## Casos de uso

- Estudio del examen Part 107 en campo: el piloto puede consultar el modelo en el movil o portatil con llama.cpp u Ollama en zonas sin cobertura, repasando clasificaciones de espacio aereo o limites operativos antes de una practica.
- Generador de quizzes: el modelo permite crear y autocorregir preguntas de practica tipo examen Part 107, a partir de las explicaciones de cada tema.
- Explicacion de conceptos regulatorios: ayuda a reformular en lenguaje sencillo nociones como clases B, C, D, E y G, espacio aereo controlado o restricciones de altura y distancia visual.
- Comparativa de opciones: el usuario puede pedir al modelo que contraste requisitos de certificacion o escenarios operativos (vuelo nocturno, sobre personas, BVLOS) como punto de partida antes de verificar la fuente oficial.
- Borrador de preguntas para un instructor: el modelo puede redactar una lista de preguntas tecnicas que el alumno llevara a una sesion con un experto o instructor certificado.
- Documentacion o apoyo en formacion interna: una escuela o club de drones puede usar el modelo offline como primera capa de preguntas frecuentes (no como material oficial) para sus alumnos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Mean token-set F1 en examen interno de retencion (Part 107, in-distribution) | +0,7762 sobre el modelo base |

El autor describe este resultado como "sealed exam receipt" medido en ejercicios templados dentro de la distribucion, y advierte de que no garantiza rendimiento en uso real. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M pesa aproximadamente 1,9 GB, por lo que la inferencia puede caber en torno a 2-3 GB de VRAM/RAM, dependiendo del runner y del contexto configurado (no se publica una cifra oficial de VRAM).
- GPU recomendadas: por tamano de modelo, es apto para GPUs de consumo; tambien puede ejecutarse en CPU. No se han publicado pruebas especificas con A100, H100 ni RTX 4090.
- Cabe en GPUs de consumo: si, al ser un modelo de 3.075 millones de parametros cuantizado en Q4_K_M; en GPUs con 4 GB o mas de VRAM es razonable, aunque no se detallan pruebas oficiales.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-drone-part-107`), llama.cpp y cualquier runner compatible con GGUF. Hugging Face Endpoints tambien esta marcado como compatible en los tags.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-drone-part-107 | 3.075 M (Q4_K_M, 1,9 GB) | No disponible | Especialista FAA Part 107 | Apache-2.0 | HF + Ollama |
| HuggingFaceTB/SmolLM3-3B | 3.075 M | No disponible | Modelo base generalista | Apache-2.0 | HF |
| Modelos legales/regulatorios generalistas (p. ej. Llama, Mistral) | Diversos (no comparables aqui) | No disponible | Proposito general | Varias | HF |

Comparativa estricta con alternativas del mismo nicho: no disponible en la informacion proporcionada. El referente directo es el modelo base SmolLM3-3B sin adaptador, sobre el cual el autor reporta el delta de F1 mencionado.

## Limitaciones y advertencias

- Es un modelo pequeno (3B) y el autor reconoce explicitamente que "puede ser fluido e incorrecto": riesgo de alucinacion sobre normativa FAA.
- No es un sustituto de juicio profesional licenciado, normativa vigente ni procedimientos del sitio: solo es una ayuda de estudio y referencia.
- Solo soporta ingles; cualquier uso en castellano quedaria fuera de distribucion.
- La metrica reportada (+0,7762 F1) procede de ejercicios plantilla in-distribution y no garantiza rendimiento en preguntas reales del examen.
- No hay informacion publicada sobre datos de entrenamiento, sesgos o evaluaciones independientes.
- Licencia Apache-2.0 permisiva: permite uso comercial y redistribucion, pero no exime de la necesidad de verificar la normativa oficial.
- El modelo card incluye llamadas a donaciones y enlaces a productos de pago del autor; conviene distinguir la parte tecnica del material promocional.
- No dispone de endpoint gestionado propio ni garantia de mantenimiento; las actualizaciones dependen del autor individual.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-drone-part-107
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-drone-part-107
- Tienda del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B (referenciado en los metadatos)
