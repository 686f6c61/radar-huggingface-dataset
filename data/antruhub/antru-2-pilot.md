# ANTRUhub/ANTRU-2-Pilot

## Resumen
ANTRU-2-Pilot es una familia de modelos de vision-lenguaje (image-text-to-text) publicada por ANTRUhub, afinada a partir de Qwen/Qwen3-VL-8B-Instruct (unos 8.190 millones de parametros) para funcionar como agente de codigo y de control de interfaz grafica. El modelo resuelve un problema concreto: sentarse detras de aplicaciones de agente como OpenCode, elegir la herramienta correcta, emitir llamadas a herramienta con formato valido, editar repositorios y, ademas, leer capturas de pantalla y hacer clic sobre ellas. La relevancia actual reside en que combina capacidades de agente con percepcion visual en un tamano de 8B que puede ejecutarse en local con llama.cpp o LM Studio, en lugar de depender de un modelo fronterizo por API.

La pagina de Hugging Face publica tres iteraciones acumulativas del afinado: v0.1 (uso de herramientas y edicion de repositorios), v0.2 (correccion de codigo verificada por ejecucion y primeras acciones GUI en Windows) y v0.4 (clic y escritura en aplicaciones de Office de Windows a partir de capturas). v0.4 incluye v0.1 y v0.2 porque es un unico modelo que siguio aprendiendo de forma secuencial, no un promedio de tres modelos. La version v0.3 se entreno con datos de tool calling generales y fallo dos veces su test de publicacion, por lo que nunca se publico.

El repositorio pesa 36,4 GB y distribuye los pesos en formato GGUF para llama.cpp y herramientas compatibles. La licencia es Apache-2.0, igual que el modelo base, y el idioma declarado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje (image-text-to-text) derivado de Qwen/Qwen3-VL-8B-Instruct, con adaptadores QLoRA de rango 32 sobre base cuantizada a 4 bits |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio distribuye GGUF; no se detallan los niveles disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-VL-8B-Instruct, un transformer denso multimodal de unos 8.190 millones de parametros que acepta texto e imagenes como entrada. El afinado se realizo con QLoRA de 4 bits y rango 32, entrenado en GPU gratuitas de Kaggle en sesiones cortas que se reanudan desde puntos de control. Las tres versiones publicadas forman una cadena secuencial: Qwen3-VL-8B se afina a v0.1 (herramientas), v0.2 parte de v0.1 (correccion de codigo verificada por ejecucion) y v0.4 parte de v0.2 (clic en aplicaciones de Office de Windows). Aproximadamente el 30% del entrenamiento de v0.4 reutiliza lecciones de v0.1 y v0.2 como repeticion para mitigar el olvido catastrofico.

Los conjuntos de datos declarados en la ficha son nvidia/Nemotron-SFT-OpenCode-v1, TIGER-Lab/SWE-Next-SFT-Trajectories, nvidia/SWE-Hero-openhands-trajectories y vyokky/GUI-360. No se indica el numero de tokens procesados, la composicion porcentual de cada dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla el numero de ejemplos ni las hiperparametros completas. El proceso de publicacion incluye una puerta de liberacion con dos criterios: en seleccion de herramientas, el modelo debe superar al base y mantenerse a menos de 2 puntos de la version anterior; en clic sobre GUI, no debe caer mas de 2 puntos respecto al base ni a la version anterior.

## Capacidades
- Generacion de texto y razonamiento conversacional en ingles con etiquetas think heredadas del modelo base.
- Entrada multimodal: texto e imagenes (capturas de pantalla, disenos de interfaz, diagramas) mediante la variante con vision.
- Llamada a herramientas (tool calling / function calling) con formato estructurado; en el test de 83 turnos reservados, el 80,7% de las llamadas de v0.4 resultaron validas en formato.
- Seleccion de herramienta adecuada en turnos de agente: 51,8% de acierto en v0.4 sobre 83 turnos fuera de entrenamiento.
- Edicion de codigo en repositorio y recuperacion de errores en la aplicacion de agente OpenCode (habilidad introducida en v0.1).
- Correccion de codigo verificada por ejecucion, incorporada en v0.2 a partir de trayectorias SWE.
- Control de interfaz grafica (computer-use / GUI agent): clic dentro del objetivo en el 28,0% de 100 capturas reservadas de GUI-360 y escritura en aplicaciones de Office de Windows (v0.4).
- Capacidades multilingues: no disponibles; el unico idioma declarado es ingles.

## Casos de uso
- Asistente de programacion en local tras OpenCode: el modelo elige entre herramientas de edicion y ejecucion, emite llamadas con formato valido (80,7% en el test reservado de v0.4) y puede corregir errores en el repositorio; es adecuado porque puede ejecutarse en GGUF con llama.cpp sin depender de una API externa.
- Automatizacion basada en capturas de pantalla: en aplicaciones de Office de Windows, el modelo identifica el elemento objetivo y propone coordenadas de clic; con un 28% de acierto es viable para tareas supervisadas o para generar propuestas que un humano confirma.
- Agente de codificacion acotado a correccion de bugs: v0.2 y v0.4 se entrenaron con trayectorias SWE-Next y SWE-Hero que incluian runs de verificacion, por lo que encajan en pipelines que ejecutan tests tras cada parche generado.
- Autonomia en entornos de escritorio limitados: el modelo puede secuenciar acciones GUI de varios pasos como rellenar celdas o activar controles; se recomienda como asistente con verificacion humana, dado que la tasa de acierto de clic es inferior al 30%.
- Extractor de informacion de diagramas e interfaces: al aceptar imagen y texto, puede describir capturas de UI, diagramas de arquitectura o disenos y devolver datos estructurados en JSON, util para documentacion tecnica.
- Agente de codigo en entornos sin salida a internet: al distribuirse en GGUF y Apache-2.0, el modelo puede desplegarse en un equipo aislado con llama.cpp o LM Studio y usarse como backend de un agente que no puede enviar codigo a servicios en la nube.

## Benchmarks y rendimiento
Los unicos resultados publicados son los de la puerta de liberacion del autor, con conjuntos pequenos (83 y 100 elementos) y sin comparacion frente a modelos de terceros.

Test mas reciente (base, v0.2 y v0.4; mismas preguntas en las tres columnas):

| Test | Qwen3-VL-8B (base) | ANTRU 2 Pilot v0.2 | ANTRU 2 Pilot v0.4 |
|---|---|---|---|
| Clic GUI dentro del objetivo (100 capturas de GUI-360) | 14,0% | 15,0% | 28,0% |
| Herramienta correcta elegida (83 turnos reservados) | 28,9% | 53,0% | 51,8% |
| Llamada de herramienta valida (formato correcto) | 36,1% | 84,3% | 80,7% |
| Argumentos de herramienta exactos | 7,6% | 15,2% | 26,9% |

Test anterior (base, v0.1 y v0.2; 49 turnos reservados):

| Test | Qwen3-VL-8B (base) | ANTRU 2 Pilot v0.1 | ANTRU 2 Pilot v0.2 |
|---|---|---|---|
| Herramienta correcta elegida | 30,6% | 28,6% | 49,0% |
| Llamada de herramienta valida | 38,8% | 67,3% | 87,8% |
| Argumentos de herramienta exactos | 2,7% | 6,0% | 7,1% |

Primer test de v0.1 (30 turnos): 26,7% de herramienta correcta frente a 13,3% del base. El autor advierte que no deben compararse numeros entre los dos primeros bloques porque usan conjuntos de preguntas distintos. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de terceros.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio GGUF ocupa 36,4 GB en total, lo que corresponde al conjunto de las tres versiones y sus archivos auxiliares, no a un unico archivo de pesos.
- Un modelo de 8.190 millones de parametros en GGUF suele requerir en torno a 5-6 GB en cuantizacion de 4 bits, 8-9 GB en 8 bits y aproximadamente 16 GB en FP16; estos valores son estimaciones de orden de magnitud, no datos publicados por el autor.
- GPU recomendadas: no disponibles; el autor indica que el entrenamiento se hizo en GPU de Kaggle con sesiones cortas, sin especificar el modelo de GPU.
- Cabe en GPU de consumo: la ficha no lo afirma explicitamente, pero por tamano (8B) y formato GGUF es compatible con tarjetas de 8-16 GB de VRAM en cuantizaciones reducidas; no se aportan mediciones concretas.
- Opciones de despliegue: llama.cpp y LM Studio (ambas mencionadas por el autor); el etiquetado del Hub incluye ademas endpoints_compatible, lo que sugiere compatibilidad con la API de inferencia de endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| ANTRU-2-Pilot v0.4 | 8.190.735.360 | No disponible | Apache-2.0 | GGUF | 51,8% herramienta correcta; 80,7% llamada valida; 28,0% clic GUI |
| Qwen/Qwen3-VL-8B-Instruct (base) | Unos 8B | No disponible | Apache-2.0 (heredada) | No disponible en esta ficha | 28,9% herramienta correcta; 36,1% llamada valida; 14,0% clic GUI |
| ANTRU 2 Pilot v0.2 (version anterior del mismo modelo) | 8.190.735.360 | No disponible | Apache-2.0 | GGUF | 53,0% herramienta correcta; 84,3% llamada valida; 15,0% clic GUI |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Los conjuntos de evaluacion son muy pequenos (83 turnos de agente y 100 capturas), de modo que diferencias de pocos puntos porcentuales pueden ser ruido estadistico.
- Siete de los 83 turnos del test de herramientas no tienen nombre de herramienta en la respuesta de referencia, por lo que ningun modelo puede puntuar en ellos.
- El acierto de clic GUI de v0.4 es del 28,0%: el modelo falla aproximadamente 7 de cada 10 clics, por lo que toda accion de raton debe verificarse.
- La ganancia en argumentos exactos de v0.4 (26,9%) puede no trasladarse al trabajo de programacion: 44 de los 83 turnos evaluados son pasos GUI de Windows, el mismo tipo de tarea que se practico en el entrenamiento.
- La seleccion de herramienta retrocede ligeramente de v0.2 (53,0%) a v0.4 (51,8%) y el formato valido cae de 84,3% a 80,7%.
- Idioma: solo ingles declarado; no se documenta rendimiento en castellano ni en otros idiomas.
- Longitud de contexto: no documentada, por lo que no puede garantizarse el uso en conversaciones largas o repositorios extensos.
- Clic disponible solo para aplicaciones de Office de Windows segun las capturas de entrenamiento; el soporte en otros entornos graficos no esta validado.
- v0.3 no esta incluida en ningun paquete y fallo dos tests de liberacion; no debe inferirse su comportamiento a partir de v0.4.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-8B-Instruct y de los datasets empleados en el afinado antes de redistribuir pesos derivados.
- Riesgo de alucinacion: no se publican mediciones de fidelidad factual ni de tasas de alucinacion; al ser un modelo de 8B para agentes, las llamadas a herramientas erroneas o argumentos alucinados son un riesgo real en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-2-Pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Pagina de Preview del proyecto: https://huggingface.co/ANTRUhub/ANTRU-2-Pilot-Preview
- Referencia arxiv (etiqueta del Hub): 2411.13591
- Datasets de entrenamiento declarados:
  - nvidia/Nemotron-SFT-OpenCode-v1
  - TIGER-Lab/SWE-Next-SFT-Trajectories
  - nvidia/SWE-Hero-openhands-trajectories
  - vyokky/GUI-360
