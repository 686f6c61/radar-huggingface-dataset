# larql/pythia-160m

## Resumen

`larql/pythia-160m` es un contenedor VINDEX3 publicado por el proyecto LARQL que empaqueta los pesos originales en F16 de `EleutherAI/pythia-160m` (checkpoint final) junto con la estructura del modelo como un grafo ejecutable e inspeccionable. No es un modelo nuevo: es una recodificacion del Pythia-160M de EleutherAI para poder ejecutarlo en el runtime LARQL (desde la version 0.7.0) y aplicar sobre el capturas e intervenciones LQL.

El interes practico es la inspeccionabilidad: LARQL reproduce el bloque de Pythia tal como esta declarado, ejecutando atencion y FFN en paralelo sobre el residual de entrada a cada capa y aplicando la rotacion de un cuarto de cada cabeza de atencion, lo que permite analizar e intervenir activaciones internas sin reimplementar el modelo. El contenedor ocupa 0,3 GB en el repositorio y esta publicado bajo Apache 2.0, sin datos de descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Pythia (atencion + FFN en paralelo sobre el residual de entrada a cada capa, con rotacion de un cuarto de cada cabeza de atencion) |
| Parametros totales | 160M (heredados de EleutherAI/pythia-160m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos originales en F16 sin modificar; exportacion GGUF no soportada (rechazada por LARQL) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 para el runtime LARQL (biblioteca `larql`) |

## Arquitectura y entrenamiento

El contenedor no reentrena nada: empaqueta los pesos F16 de `EleutherAI/pythia-160m` en su checkpoint final, codificados desde `EleutherAI/pythia-160m@50f5173d932e8e61f858120bcb800b97af589f46`, y los anade un grafo ejecutable que declara la estructura del modelo. En terminos de ejecucion, Pythia calcula la atencion y la FFN en paralelo sobre el residual que entra en cada capa y rota un cuarto de cada cabeza de atencion; LARQL ejecuta ese bloque exactamente como esta declarado. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

El contenedor requiere LARQL v0.7.0 o superior; versiones anteriores no pueden ejecutarlo. La ejecucion es en CPU y, a partir de LARQL v0.8.0, admite GPU de Apple con `--metal`. Sobre exportacion a GGUF y la operacion `INSERT` de compose, la model card indica que todavia no estan soportadas y que se rechazan con un motivo explicito. En cuanto a precision, el modelo no supera el test de registro de LARQL `hf-f64-accuracy/2`, por lo que carece de nombre corto en el registro; los errores de redondeo en float32 son grandes tambien en Hugging Face transformers, y los de LARQL son tipicamente menores. Los errores maximos de log-probabilidad documentados son 2,5e-2 en Metal y 3,1e-2 en CPU hasta 300 tokens.

## Capacidades

- Generacion de texto autoregresiva en modo base: completa texto, sin plantilla de chat.
- Captura de activaciones mediante LQL y aplicacion de intervenciones sobre el grafo del modelo.
- Inspeccion estructural del modelo: atencion y FFN expuestos como grafo ejecutable e inspeccionable.
- Ejecucion en CPU y, desde LARQL v0.8.0, en GPU de Apple mediante `--metal`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de mecanismos internos: cargar el contenedor con `larql run hf://larql/pythia-160m` y aplicar capturas LQL para estudiar activaciones por capa, cabezas de atencion y salidas de la FFN sin reimplementar el bloque de Pythia.
- Investigacion de interpretabilidad reproducible: al incluir los pesos F16 sin modificar junto con el grafo, los experimentos pueden verificarse frente a los digests de `PROVENANCE.md` y repetirse en otra maquina.
- Educacion sobre arquitecturas transformer: el grafo inspeccionable permite recorrer el flujo residual, la atencion y la FFN de un modelo de 160M en un portatil, dado el tamano de 0,3 GB del repositorio.
- Prototipado rapido de intervenciones: validar hipotesis de edicion de activaciones (por ejemplo, cambiar la prediccion de un token en un prompt) antes de trasladarlas a modelos mayores, aprovechando que el runtime admite intervenciones declarativas.
- Pruebas de regresion de precision numerica: usar los errores de log-probabilidad documentados (2,5e-2 en Metal, 3,1e-2 en CPU hasta 300 tokens) como referencia al comparar versiones del runtime o portar la ejecucion a otro hardware.
- Integracion en pipelines de investigacion en CPU: entornos sin GPU pueden ejecutar generacion y captura LQL, lo que resulta adecuado para laboratorios con recursos limitados o para ejecucion en CI con cargas pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato numerico de rendimiento es la fidelidad numerica del runtime: error maximo de log-probabilidad de 2,5e-2 en Metal y 3,1e-2 en CPU hasta 300 tokens. El modelo no supera el test de registro `hf-f64-accuracy/2` de LARQL.

## Requisitos de hardware

- VRAM estimada: pesos en F16 de un modelo de 160M, aproximadamente 320 MB solo para pesos; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no se especifican GPU de NVIDIA, AMD o Intel; la ejecucion documentada es en CPU y, desde LARQL v0.8.0, en GPU de Apple con `--metal`.
- GPU de consumo: no hay datos de compatibilidad con tarjetas consumer de NVIDIA; al ser un modelo de 160M en F16, cabe en la mayoria de GPU de consumo, pero la model card no lo confirma ni lista modelos concretos.
- Opciones de despliegue: runtime LARQL (v0.7.0 o superior) mediante `larql run hf://larql/pythia-160m`; exportacion a GGUF no soportada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| larql/pythia-160m | 160M | no disponible | Contenedor VINDEX3 (LARQL) | Apache 2.0 | Pesos F16 de Pythia-160M con grafo ejecutable e inspeccionable; requiere LARQL >= 0.7.0 |
| EleutherAI/pythia-160m | 160M | no disponible | Safetensors (transformers) | Apache 2.0 | Modelo base original; ejecutable en Hugging Face transformers, sin grafo de inspeccion LQL |
| Alternativas de ~160M (p. ej. GPT-2 small) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo base: completa texto y no dispone de plantilla de chat, por lo que no debe usarse como asistente conversacional sin ajuste adicional.
- No supera el test de registro `hf-f64-accuracy/2` de LARQL, por lo que no tiene nombre corto en el registro; los errores de redondeo en float32 son elevados tambien en Hugging Face transformers.
- No soporta exportacion a GGUF ni la operacion `INSERT` de compose, que se rechazan con un motivo explicito.
- Requiere LARQL v0.7.0 o superior; versiones anteriores no pueden ejecutar el contenedor.
- La ejecucion en GPU se limita, segun la documentacion, a GPU de Apple con `--metal` desde LARQL v0.8.0; no hay datos de rendimiento en GPU de NVIDIA.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto en el material disponible.
- Licencia Apache 2.0: permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia; los pesos proceden de EleutherAI/pythia-160m y el contenedor declara repaquetarlos sin modificar.
- Sin descargas ni likes registrados en el momento de redactar la ficha, lo que implica un nivel de validacion por la comunidad practicamente nulo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un modelo base de 160M cabe esperar generacion poco fiable fuera de tareas de completado simple.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/pythia-160m
- Modelo base: https://huggingface.co/EleutherAI/pythia-160m
- Runtime LARQL: https://github.com/chrishayuk/larql
- Sitio de VINDEX3: https://vindex3.org
- Verificacion y digests: https://huggingface.co/larql/pythia-160m/blob/main/PROVENANCE.md
- Licencia: https://huggingface.co/larql/pythia-160m/blob/main/LICENSE
