# cameronpyne-smith/maris-piper-bug-finder-qwen3.8-27b-lora

## Resumen

Maris Piper es un adaptador LoRA de bajo rango desarrollado por cameronpyne-smith sobre el modelo base Qwen/Qwen3.8-27B, especializado en la deteccion de bugs en codigo durante revisiones de pull requests. El adaptador se ha entrenado para analizar una funcion concreta junto con el diff unificado de su archivo y emitir un veredicto binario (`Verdict: break` o `Verdict: no break`) acompanado de un razonamiento breve y, cuando detecta un fallo, la cita del codigo problematico.

La propuesta es relevante porque convierte un modelo de razonamiento generalista en un revisor de codigo determinista y de salida acotada: frente a las hasta 4.752 fichas de salida que necesita el modelo base para concluir, el adaptador resuelve en menos de 400 fichas. Ademas, la probabilidad asociada a la linea de veredicto permite ordenar funciones por riesgo, lo que habilita su uso como filtro previo en herramientas de revision automatica.

El adaptador pesa 435 MB, se distribuye bajo licencia Apache 2.0 y esta orientado a C# y TypeScript, con prompts y evaluacion en ingles. La version actual es la v0.2, aunque las metricas publicadas corresponden a la v0.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B |
| Parametros totales | 27B en el modelo base; adaptador de 435 MB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (BitsAndBytes); el base en 16-bit no ha sido probado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado como LoRA sobre el modelo base Qwen/Qwen3.8-27B, que no se incluye en el repositorio. La evaluacion y el entrenamiento se realizaron con el base cargado en cuantizacion 4-bit NF4 con doble cuantizacion y tipo de computo bfloat16; el autor indica que cargar el base en 16-bit no ha sido probado.

El entrenamiento se ha realizado sobre un unico formato de prompt: un mensaje de sistema que instruye al modelo a razonar brevemente sobre que cambio el diff, que promete la funcion a sus llamadores y si alguna secuencia concreta rompe esa promesa, seguido de una linea exacta `Verdict: break` o `Verdict: no break` y, en caso de fallo, una descripcion de una a tres frases con cita del codigo. El mensaje de usuario incluye la ruta del archivo, la funcion completa y el diff unificado en bloque cercado. El modo de pensamiento esta desactivado (`enable_thinking=False`).

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El conjunto de validacion consta de 100 funciones de tres repositorios no vistos en entrenamiento: 61 con bug y 39 limpias.

## Capacidades

- Deteccion de bugs en funciones individuales a partir de su codigo y del diff del pull request.
- Emision de un veredicto binario explicito (`Verdict: break` / `Verdict: no break`) con razonamiento breve previo.
- Identificacion y cita del defecto concreto cuando se detecta un fallo.
- Puntuacion de riesgo por funcion a partir de la probabilidad en la linea de veredicto, util para ordenar candidatos.
- Salida acotada: aproximadamente 95 palabras por respuesta, con 400 fichas nuevas suficientes.
- Cobertura especifica de C# y TypeScript segun las etiquetas del modelo.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.
- Multilingue: solo ingles.

## Casos de uso

- Revision automatica de pull requests: el adaptador se integra en una aplicacion de revision de PR que envia cada funcion modificada junto con el diff y recibe un veredicto y una justificacion, lo que permite al revisor humano centrarse en los cambios marcados como `Verdict: break`.
- Priorizacion de funciones sospechosas: usando la probabilidad asociada a la linea de veredicto, un pipeline puede ordenar las funciones de un PR por riesgo y presentar primero las mas propensas a contener defectos.
- Filtro previo en CI/CD: como el modelo resuelve en menos de 400 fichas, puede ejecutarse sobre cada funcion afectada por un commit en un job de integracion continua y bloquear o marcar el merge cuando aparezca un veredicto de rotura.
- Deteccion de regresiones introducidas por un cambio: al recibir el diff unificado, el modelo evalua si el cambio rompe la promesa de la funcion hacia sus llamadores, lo que lo hace adecuado para revisar refactors y cambios de firma.
- Analisis de deuda tecnica en bases de codigo C# y TypeScript: el adaptador puede ejecutarse por lotes sobre funciones existentes para generar un inventario de funciones sospechosas y priorizar su revision manual.
- Asistencia a equipos de seguridad de codigo: la cita del codigo donde se produce el fallo facilita la construccion de informes con evidencia concreta para auditores y desarrolladores.
- Evaluacion comparativa de cambios: ejecutar el modelo sobre la version anterior y la posterior de una funcion permite contrastar si el diff incrementa o reduce la probabilidad de bug.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 funciones de tres repositorios no vistos en entrenamiento (61 con bug, 39 limpias). La puntuacion es la media de 1 respuesta greedy y 4 muestreadas a temperatura 0,7.

| Medicion | Base Qwen3.8-27B | Con adaptador |
|---|---|---|
| AUC de ranking (0,5 es azar) | 0,631 | 0,814 |
| Bugs reales detectados (de 61) | 38 | 43 |
| De esos, nombrando el defecto corregido despues | 2 | 6 |
| Funciones limpias aprobadas (de 39) | 23 | 27 |
| Precision equilibrada | 0,606 | 0,699 |
| Fichas necesarias para llegar a un veredicto | hasta 4.752 | menos de 400 |

El autor advierte que la muestra de 100 funciones es pequena y que tres ejecuciones de entrenamiento con los mismos ajustes obtuvieron AUC de 0,78, 0,81 y 0,81, por lo que cabe esperar en torno a 0,80 en codigo nuevo. Al modelo base se le concedio mas margen: 1.200 fichas, y 8.000 en las 28 funciones donde su respuesta greedy seguia sin veredicto; en las otras 72, 44 de 288 respuestas muestreadas seguian sin veredicto a 1.200 fichas y se contabilizaron como indecisas (0,5).

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB con el modelo base en 4-bit NF4 y el adaptador cargado.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 20 GB de memoria, como A100 40 GB, H100 o RTX 4090 de 24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion 4-bit.
- Opciones de despliegue: PEFT + Transformers con BitsAndBytes segun el ejemplo de la model card; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor solo indica que 400 fichas nuevas son suficientes para una respuesta completa de unas 95 palabras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maris Piper (LoRA sobre Qwen3.8-27B) | 27B base + 435 MB adaptador | no disponible | Revision de bugs en PR, C# y TypeScript | apache-2.0 | Hugging Face (66 descargas, 1 like) |
| Qwen3.8-27B base | 27B | no disponible | Modelo generalista de texto y razonamiento | no disponible en la informacion | Hugging Face |
| Alternativas de revision de codigo especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Tamano de muestra reducido: la evaluacion se basa en 100 funciones de tres repositorios, por lo que diferencias de pocas funciones estan dentro del ruido.
- El adaptador se entreno con un unico formato de prompt; otros formatos no han sido probados.
- Solo se ha probado con el modelo base en 4-bit; el rendimiento con el base en 16-bit es desconocido.
- Cobertura linguistica limitada al ingles y a C# y TypeScript segun las etiquetas.
- Riesgo de alucinacion en la cita del defecto: el modelo puede nombrar un fallo que no corresponde al cambio real, aunque el autor reporta que solo 6 de 43 detecciones nombran el defecto efectivamente corregido.
- El modelo base a veces no concluye dentro del limite de fichas; con el adaptador el problema se reduce pero no se elimina.
- Las metricas publicadas corresponden a la v0.1, no a la v0.2 actual.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a codigo malicioso o adversarial.

## Enlaces

- Hugging Face: https://huggingface.co/cameronpyne-smith/maris-piper-bug-finder-qwen3.8-27b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Aplicacion de revision de pull requests mencionada por el autor: no disponible
- Paper o blog tecnico: no disponible
