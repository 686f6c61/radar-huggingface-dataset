# HilbertRaum/gemma-4-E2B-it-qat-q4_0-GGUF

## Resumen

Gemma 4 E2B Instruct es un modelo de lenguaje publicado por Google dentro de la familia Gemma 4. Esta ficha concreta corresponde a la variante cuantizada QAT (quantization-aware training) en formato GGUF con cuantizacion Q4_0, redistribuida por HilbertRaum como copia de respaldo del fichero oficial de Google. El modelo base es `google/gemma-4-E2B-it`, con 4.628.569.635 parametros totales segun los safetensors del modelo base, y esta pensado para ejecucion local en equipos de consumo.

La relevancia de esta distribucion es practica: ofrece un fichero GGUF de 3,3 GB que la aplicacion de escritorio HilbertRaum selecciona automaticamente para equipos Apple Silicon con 12-15 GB de memoria y como opcion de repliegue en maquinas lentas. La cuantizacion QAT Q4_0 permite ejecutar el modelo con 8 GB de RAM minima (12 GB recomendados) y con solo 4 GB de VRAM para ejecucion completa en GPU.

La licencia es Apache 2.0, lo que facilita su uso comercial. El repositorio no incluye model card tecnica detallada del modelo original: la informacion disponible se limita a los metadatos del fichero, los requisitos de hardware de la app y los resultados de un benchmark propio de HilbertRaum sobre calidad de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Google Gemma 4 E2B; detalles en la model card oficial) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso de llama.cpp emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_0 (QAT, quantization-aware training); unico fichero publicado |
| Idiomas soportados | no disponible en metadatos; el benchmark propio evalua aleman e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-E2B_q4_0-it.gguf`, 3,3 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Por la denominacion "E2B" y el tamano de 4.628.569.635 parametros totales, se trata de una variante de la familia Gemma 4 de Google, pero no se confirma en los datos disponibles si emplea arquitectura transformer densa, Mixture of Experts u otra variante, ni el numero de parametros activos.

El fichero redistribuido es una cuantizacion Q4_0 obtenida mediante quantization-aware training (QAT), es decir, el proceso de cuantizacion se integro en el entrenamiento o ajuste fino del modelo original en lugar de aplicarse a posteriori. Esto suele traducirse en una perdida de calidad menor que la cuantizacion post-entrenamiento a 4 bits. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Instrucciones: variante `-it`, ajustada para seguir instrucciones y mantener dialogos multi-turno.
- Compatibilidad con endpoints: el repositorio incluye el tag `endpoints_compatible`.
- Ejecucion local offline mediante llama.cpp y la aplicacion HilbertRaum.
- Capacidades multilingues: el benchmark propio evalua aleman e ingles; no se confirma el resto de idiomas.
- Tool calling, function calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en escritorio: la app HilbertRaum descarga y verifica el fichero por SHA-256 y lo ejecuta completamente offline, lo que encaja en escenarios con requisitos de privacidad donde los datos no deben salir del equipo.
- Despliegue en portatiles Apple Silicon de gama media: con 12-15 GB de memoria unificada el modelo es la opcion por defecto de la app, permitiendo inferencia fluida sin GPU dedicada.
- Inferencia en GPU de consumo con 4 GB de VRAM: el fichero Q4_0 permite ejecucion completa en tarjeta con los ajustes de inicio de la app, util para estaciones de trabajo modestas.
- Servidor HTTP local con llama.cpp: el comando `llama-server -m gemma-4-E2B_q4_0-it.gguf --jinja -c 8192` levanta una API compatible con el formato de chat, integrable en prototipos y herramientas internas.
- Procesamiento de texto en aleman e ingles: el benchmark propio reporta 70,2 y 75,6 puntos de calidad respectivamente, adecuado para tareas de redaccion asistida o resumen en esos idiomas.
- Entornos con conectividad limitada o air-gapped: al ser un fichero unico de 3,3 GB con licencia Apache 2.0, se puede distribuir y ejecutar sin dependencias de red ni de servicios en la nube.
- Repliegue en hardware antiguo: la app lo define como el modelo al que desciende un equipo lento, con minimo de 8 GB de RAM, lo que lo hace util para demos y formacion en equipos heterogeneos.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del benchmark propio de HilbertRaum, que evalua calidad de respuesta (no velocidad) con siete tareas en aleman e ingles, 5.700 peticiones por modelo, ejecutadas localmente con llama.cpp. Se compararon 29 ficheros de modelo; una unica ejecucion por modelo, por lo que diferencias de uno o dos puntos no constituyen un ranking fiable.

| Metrica | Resultado |
|---|---|
| Calidad global (0-100) | 73,7 |
| Aleman | 70,2 |
| Ingles | 75,6 |
| Posicion entre 29 ficheros | 25 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- RAM minima: 8 GB; RAM recomendada: 12 GB.
- VRAM para ejecucion completa en GPU: 4 GB.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 4 GB de VRAM deberia permitir ejecucion completa con los ajustes de inicio de la app.
- Cabe en GPU de consumo: si, con 4 GB de VRAM o mas (por ejemplo, gamas de entrada y media de NVIDIA y AMD, y memoria unificada en Apple Silicon).
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), aplicacion HilbertRaum (descarga y verificacion automatica por SHA-256). Otros motores como vLLM, TGI u Ollama no se mencionan en la informacion disponible, aunque al ser GGUF estandar podrian ser compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la informacion proporcionada mas alla de la referencia generica a los 29 ficheros del benchmark de HilbertRaum, cuyos resultados individuales no se detallan. Comparativa con alternativas concretas: no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma 4 E2B-it QAT Q4_0 (este) | 4.628.569.635 | no disponible | Apache 2.0 | GGUF Q4_0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion Q4_0, aunque sea QAT, introduce perdida de precision frente al modelo en punto flotante; para tareas sensibles conviene validar contra el modelo base.
- Posicion 25 de 29 en el benchmark propio de HilbertRaum (calidad 73,7), por debajo de la mayoria de ficheros evaluados; util como modelo ligero, no como opcion de maxima calidad.
- El benchmark propio tiene una sola ejecucion por modelo y no mide velocidad, por lo que sus cifras no deben interpretarse como ranking definitivo.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento en idiomas distintos del aleman y el ingles.
- Longitud de contexto oficial no confirmada; el ejemplo de uso fija 8192 tokens, pero no se garantiza que sea el maximo del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el credito del modelo corresponde a Google; esta copia es una redistribucion sin modificaciones y debe verificarse por SHA-256 antes de usarla en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia: no hay historial de uso que respalde su fiabilidad mas alla de la verificacion criptografica del fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HilbertRaum/gemma-4-E2B-it-qat-q4_0-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Fichero GGUF original de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Revision del fichero original: `675cff42a7`
- Aplicacion HilbertRaum: https://hilbertraum.ai
- Metodologia y resultados del benchmark: https://hilbertraum.ai/en/benchmark/
